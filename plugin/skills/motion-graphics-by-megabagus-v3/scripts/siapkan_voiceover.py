#!/usr/bin/env python3
"""
Siapkan voiceover untuk video panjang: ukur loudness, samakan level antar file,
dan gabungkan beberapa file voiceover (misalnya per bab) menjadi satu track.

Yang TIDAK dilakukan skrip ini (sesuai aturan skill):
- tidak mempercepat/memperlambat suara,
- tidak memotong kata,
- tidak memampatkan jeda di dalam file.
Satu-satunya perubahan adalah gain (volume) linear per file, dan jeda hening
yang ditambahkan DI ANTARA file (bukan di dalam rekaman).

Pemakaian:
  # cek saja (tidak menulis file)
  python3 siapkan_voiceover.py --cek "Suara Voiceover 1.mp3" "Suara Voiceover 2.mp3"

  # gabung berurutan dengan jeda 0,7 detik antar file
  python3 siapkan_voiceover.py --out build/voiceover.wav --jeda 0.7 \
      "Suara Voiceover 1.mp3" "Suara Voiceover 2.mp3" "Suara Voiceover 3.mp3"

Aturan gain:
- Gain hanya diterapkan kalau perlu: selisih loudness antar file > 1,5 LU,
  atau loudness di luar rentang -24 s.d. -12 LUFS.
- Kalau diterapkan, setiap file dibawa ke --target (default -16 LUFS),
  dibatasi supaya true peak tidak melewati -1,5 dBTP.
Output: WAV 48 kHz, 24-bit, mono. Skrip mencetak durasi akhir dan offset
mulai tiap file (dipakai sebagai patokan timeline per bab).
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

SR = 48000
MAX_VIDEO = 1200  # batas skill: 20 menit (voiceover + ±2,5 detik pembuka/penutup)


def probe_dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def measure(path):
    """Kembalikan (integrated LUFS, true peak dBTP)."""
    p = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af",
                        "ebur128=framelog=quiet:peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    txt = p.stderr
    summ = txt[txt.rfind("Summary:"):]
    i = re.search(r"I:\s+(-?[\d.]+|-inf)\s+LUFS", summ)
    tp = re.search(r"Peak:\s+(-?[\d.]+|-inf)\s+dBFS", summ)
    lufs = float(i.group(1)) if i and i.group(1) != "-inf" else float("-inf")
    peak = float(tp.group(1)) if tp and tp.group(1) != "-inf" else float("-inf")
    return lufs, peak


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+", help="file voiceover, urut sesuai naskah")
    ap.add_argument("--out", default="build/voiceover.wav")
    ap.add_argument("--jeda", type=float, default=0.7, help="jeda hening antar file (detik)")
    ap.add_argument("--target", type=float, default=-16.0, help="target LUFS bila gain diperlukan")
    ap.add_argument("--peak-max", type=float, default=-1.5)
    ap.add_argument("--cek", action="store_true", help="hanya ukur dan laporkan")
    ap.add_argument("--paksa-gain", action="store_true", help="selalu samakan ke target")
    a = ap.parse_args()

    # Decode dulu ke WAV 48 kHz mono: durasi metadata MP3/AAC bisa lebih panjang
    # puluhan milidetik karena padding encoder, dan selisih itu menumpuk antar bab.
    tmpdir = tempfile.mkdtemp(prefix="vo_")
    info = []
    for k, f in enumerate(a.files):
        if not os.path.exists(f):
            sys.exit(f"File tidak ditemukan: {f}")
        dec = os.path.join(tmpdir, f"{k:02d}.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f, "-vn",
                        "-ac", "1", "-ar", str(SR), "-c:a", "pcm_s24le", dec], check=True)
        d = probe_dur(dec)
        lufs, peak = measure(dec)
        info.append({"file": f, "dec": dec, "durasi": round(d, 3), "lufs": lufs, "peak": peak})

    vals = [x["lufs"] for x in info if x["lufs"] != float("-inf")]
    spread = (max(vals) - min(vals)) if vals else 0.0
    out_of_range = any(v < -24 or v > -12 for v in vals)
    need_gain = a.paksa_gain or spread > 1.5 or out_of_range

    for x in info:
        g = 0.0
        if need_gain and x["lufs"] != float("-inf"):
            g = a.target - x["lufs"]
            if x["peak"] != float("-inf"):
                g = min(g, a.peak_max - x["peak"])
        x["gain_db"] = round(g, 2)

    total = sum(x["durasi"] for x in info) + a.jeda * (len(info) - 1)
    print(json.dumps({"file": [{k: v for k, v in x.items() if k != "dec"} for x in info], "selisih_LU": round(spread, 2),
                      "gain_diterapkan": need_gain,
                      "perkiraan_durasi_gabungan": round(total, 3)}, indent=2, ensure_ascii=False))
    est_video = total + 2.5
    if est_video > MAX_VIDEO:
        print(f"PERINGATAN: perkiraan durasi video {est_video:.1f} detik melebihi batas "
              f"{MAX_VIDEO} detik (20 menit). Berhenti dan minta keputusan user "
              f"(persingkat naskah atau pecah jadi episode).", file=sys.stderr)
    if a.cek:
        return

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for x in info:
        cmd += ["-i", x["dec"]]
    parts, labels = [], []
    for k, x in enumerate(info):
        parts.append(f"[{k}:a]aresample={SR},aformat=sample_fmts=fltp:channel_layouts=mono,"
                     f"volume={x['gain_db']}dB[v{k}]")
        labels.append(f"[v{k}]")
        if k < len(info) - 1 and a.jeda > 0:
            parts.append(f"anullsrc=r={SR}:cl=mono,atrim=0:{a.jeda}[g{k}]")
            labels.append(f"[g{k}]")
    parts.append(f"{''.join(labels)}concat=n={len(labels)}:v=0:a=1[out]")
    cmd += ["-filter_complex", ";".join(parts), "-map", "[out]",
            "-c:a", "pcm_s24le", "-ar", str(SR), a.out]
    subprocess.run(cmd, check=True)

    offset, offs = 0.0, []
    for x in info:
        offs.append({"file": x["file"], "mulai_di_voiceover": round(offset, 3),
                     "mulai_di_video": round(offset + 1.0, 3)})
        offset += x["durasi"] + a.jeda
    final = probe_dur(a.out)
    lufs, peak = measure(a.out)
    print(json.dumps({"output": a.out, "durasi": round(final, 3), "lufs": lufs,
                      "true_peak": peak, "offset_per_file": offs}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
