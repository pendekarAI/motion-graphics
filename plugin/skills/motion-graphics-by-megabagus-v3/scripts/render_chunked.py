#!/usr/bin/env python3
"""
Render video motion graphics panjang (sampai 20 menit / 36.000 frame) per potongan (chunk).

Kenapa per chunk:
- Tidak perlu menyimpan ribuan PNG di disk (frame di-pipe langsung ke ffmpeg).
- Bisa dilanjutkan kalau proses terputus: chunk yang sudah lolos verifikasi tidak dirender ulang.
- Bisa paralel di beberapa core CPU.
- Setiap chunk diverifikasi jumlah frame-nya sebelum digabung.

Pemakaian:
  python3 render_chunked.py --scene scene.py --width 1920 --height 1080 \
      --frames 7410 --out build/chunks --chunk 600 --workers 2

  # render sebagian (uji, atau per babak): daftar dan/atau rentang nomor chunk
  python3 render_chunked.py ... --only 0,7,15        # chunk 0, 7, dan 15
  python3 render_chunked.py ... --only 0-14          # chunk 0 sampai 14 (babak 1)
  python3 render_chunked.py ... --only 15-29,45      # gabungan rentang dan daftar
Kalau proses terhenti (batas waktu, error), jalankan ulang perintah yang sama:
chunk yang sudah lolos verifikasi (.ok) dilewati. Progres juga ditulis ke
<out>/progress.log supaya bisa dipantau dari proses lain.

File scene (misalnya scene.py) wajib mendefinisikan:
  def render(t, W, H):  -> PIL.Image (RGB, ukuran W x H) atau numpy uint8 (H, W, 3)
Opsional:
  def setup(W, H):      dipanggil sekali per proses worker (memuat font, gambar, dll.)

render(t) harus deterministik: hasilnya hanya bergantung pada t = nomor_frame / 30.
Karena chunk dirender di proses berbeda dan urutannya tidak dijamin, jangan pakai
state yang dibawa dari frame sebelumnya atau angka acak tanpa seed tetap.

Hasil:
  <out>/chunk_0000.mp4 ... (video saja, H.264, parameter identik)
  <out>/list.txt          (daftar untuk concat demuxer ffmpeg)
Langkah gabung + audio ada di references/render-dan-verifikasi.md bagian 6.
"""
import argparse
import importlib.util
import os
import subprocess
import sys
import time
from multiprocessing import Pool

FPS = 30
MAX_DETIK = 1200  # batas skill: 20 menit
_scene = None
_args = None


def load_scene(path):
    spec = importlib.util.spec_from_file_location("scene", path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
    spec.loader.exec_module(mod)
    if not hasattr(mod, "render"):
        raise SystemExit("File scene harus punya fungsi render(t, W, H)")
    return mod


def init_worker(scene_path, args):
    global _scene, _args
    _args = args
    _scene = load_scene(scene_path)
    if hasattr(_scene, "setup"):
        _scene.setup(args.width, args.height)


def count_frames(path):
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
             "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", path],
            capture_output=True, text=True, check=True).stdout.strip()
        return int(out)
    except Exception:
        return -1


def to_bytes(img, W, H):
    try:
        import numpy as np
        if isinstance(img, np.ndarray):
            if img.shape != (H, W, 3) or img.dtype != np.uint8:
                raise ValueError(f"array frame harus uint8 {(H, W, 3)}, dapat {img.shape} {img.dtype}")
            return img.tobytes()
    except ImportError:
        pass
    if img.size != (W, H):
        raise ValueError(f"ukuran frame harus {W}x{H}, dapat {img.size}")
    if img.mode != "RGB":
        img = img.convert("RGB")
    return img.tobytes()


def render_chunk(job):
    idx, start, end = job
    a = _args
    W, H = a.width, a.height
    out = os.path.join(a.out, f"chunk_{idx:04d}.mp4")
    ok_marker = out + ".ok"
    expected = end - start
    if os.path.exists(ok_marker) and os.path.exists(out) and count_frames(out) == expected:
        return idx, expected, "skip (sudah ada)"
    tmp = out + ".part.mp4"
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-an", "-c:v", "libx264", "-preset", a.preset, "-crf", str(a.crf),
        "-pix_fmt", "yuv420p", "-r", str(FPS), "-g", str(FPS * 2),
        "-video_track_timescale", "15360",
        "-threads", str(a.threads), "-frames:v", str(expected), tmp,
    ]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    try:
        for f in range(start, end):
            p.stdin.write(to_bytes(_scene.render(f / FPS, W, H), W, H))
    finally:
        p.stdin.close()
        p.wait()
    if p.returncode != 0:
        raise RuntimeError(f"ffmpeg gagal di chunk {idx}")
    n = count_frames(tmp)
    if n != expected:
        raise RuntimeError(f"chunk {idx}: frame {n}, seharusnya {expected}")
    os.replace(tmp, out)
    open(ok_marker, "w").write(str(expected))
    return idx, expected, f"{expected / max(time.time() - t0, 1e-6):.1f} fps"


def parse_only(spec):
    """'0,5,10-14' -> {0, 5, 10, 11, 12, 13, 14}"""
    keep = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            a, b = int(a), int(b)
            if b < a:
                raise SystemExit(f"rentang --only tidak valid: {part}")
            keep.update(range(a, b + 1))
        else:
            keep.add(int(part))
    return keep


def fmt_dur(sec):
    sec = int(round(sec))
    h, r = divmod(sec, 3600)
    m, s = divmod(r, 60)
    return f"{h}j{m:02d}m{s:02d}d" if h else f"{m}m{s:02d}d"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scene", required=True)
    ap.add_argument("--width", type=int, required=True)
    ap.add_argument("--height", type=int, required=True)
    ap.add_argument("--frames", type=int, required=True, help="total frame = DUR x 30")
    ap.add_argument("--out", default="build/chunks")
    ap.add_argument("--chunk", type=int, default=600, help="frame per chunk (600 = 20 detik)")
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) // 2))
    ap.add_argument("--threads", type=int, default=2, help="thread x264 per worker")
    ap.add_argument("--crf", type=int, default=18)
    ap.add_argument("--preset", default="slow")
    ap.add_argument("--only", default="", help="render sebagian chunk saja: daftar/rentang, mis. '0,5' atau '0-14,30'")
    args = ap.parse_args()

    if args.frames > MAX_DETIK * FPS:
        raise SystemExit(f"{args.frames} frame melebihi batas 20 menit ({MAX_DETIK * FPS} frame)")
    if args.frames <= 0:
        raise SystemExit("--frames harus lebih dari 0")
    os.makedirs(args.out, exist_ok=True)
    jobs = []
    for i, s in enumerate(range(0, args.frames, args.chunk)):
        jobs.append((i, s, min(s + args.chunk, args.frames)))
    n_all = len(jobs)
    if args.only:
        keep = parse_only(args.only)
        bad = sorted(k for k in keep if k >= n_all or k < 0)
        if bad:
            raise SystemExit(f"nomor chunk di luar jangkauan 0-{n_all - 1}: {bad}")
        jobs = [j for j in jobs if j[0] in keep]

    log_path = os.path.join(args.out, "progress.log")

    def log(msg):
        line = f"[{time.strftime('%H:%M:%S')}] {msg}"
        print(line, flush=True)
        with open(log_path, "a") as fh:
            fh.write(line + "\n")

    log(f"{args.frames} frame ({args.frames / FPS:.0f} detik), {n_all} chunk total, "
        f"{len(jobs)} chunk dijadwalkan, {args.workers} worker")
    t0 = time.time()
    # ETA dihitung hanya dari chunk yang benar-benar dirender (chunk "skip" tidak dihitung)
    def sudah_ok(i):
        o = os.path.join(args.out, f"chunk_{i:04d}.mp4")
        return os.path.exists(o + ".ok") and os.path.exists(o)
    left_frames = sum(e - s for i, s, e in jobs if not sudah_ok(i))
    rendered_frames = 0
    with Pool(args.workers, initializer=init_worker, initargs=(args.scene, args)) as pool:
        for k, (idx, n, info) in enumerate(pool.imap_unordered(render_chunk, jobs), 1):
            el = time.time() - t0
            eta = ""
            if not info.startswith("skip"):
                left_frames = max(0, left_frames - n)
                rendered_frames += n
                if left_frames > 0 and rendered_frames > 0:
                    eta = f", sisa ~{fmt_dur(el / rendered_frames * left_frames)}"
            log(f"chunk {idx:04d}: {n} frame, {info} [{k}/{len(jobs)}{eta}]")

    if not args.only:
        names = [f"chunk_{i:04d}.mp4" for i, _, _ in jobs]
        with open(os.path.join(args.out, "list.txt"), "w") as fh:
            for n in names:
                fh.write(f"file '{n}'\n")
        total = sum(count_frames(os.path.join(args.out, n)) for n in names)
        log(f"total frame semua chunk: {total} (target {args.frames})")
        if total != args.frames:
            raise SystemExit("JUMLAH FRAME TIDAK SAMA: jangan lanjut ke ekspor")
    log(f"selesai dalam {fmt_dur(time.time() - t0)}")


if __name__ == "__main__":
    main()
