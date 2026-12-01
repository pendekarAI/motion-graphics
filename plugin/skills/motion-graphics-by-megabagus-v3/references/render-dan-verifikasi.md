# Render dan Verifikasi

Baca file ini sebelum membangun dan me-render. Semua perintah di bawah adalah contoh; sesuaikan nama file dengan aset user. Jangan menjalankan perintah yang bergantung pada tool yang belum dicek ada.

## Daftar isi
1. Cek lingkungan
2. Memilih pipeline render
3. Mengukur dan menganalisis voiceover
4. Menganalisis video referensi
5. Menyusun frame secara deterministik
6. Mixing audio dan ekspor
7. Verifikasi file hasil ekspor
8. Musik latar buatan sendiri
9. Jebakan umum

Bagian khusus video > 60 detik: 2b (render per chunk), 3b (voiceover multi-file dan loudness), 6b (ekspor dari chunk), 6c (loop musik dengan crossfade), 7b (verifikasi video panjang). Tambahan untuk video > 5 menit (sampai 20 menit): 2c (waktu, disk, dan render bertahap), 6d (musik per babak), 7c (verifikasi video sangat panjang).

## 1. Cek lingkungan

Jalankan dulu, dan sesuaikan rencana dengan hasilnya:

```bash
ffmpeg -version | head -1; ffprobe -version | head -1
python3 -c "import PIL, numpy; print('PIL+numpy ok')"
node -v
fc-list | head -20          # font yang tersedia
which espeak-ng pico2wave   # TTS offline (kemungkinan besar tidak ada)
nproc; df -h .              # jumlah core (untuk render paralel) dan sisa disk
```

Catatan: jaringan sandbox dibatasi. `pip` dan `npm` bisa dipakai, tetapi Google Fonts dan unduhan model dari situs lain biasanya diblokir. Untuk font tambahan, coba paket npm `@fontsource/<nama-font>` atau font yang sudah ada di sistem. Versi ffmpeg memengaruhi opsi yang boleh dipakai (lihat bagian 6).

## 2. Memilih pipeline render

Prinsipnya: render setiap frame secara deterministik dari fungsi waktu `t = nomor_frame / 30`, lalu satukan dengan ffmpeg. Cara ini membuat jumlah frame pasti sama dengan durasi total × 30 dan animasi mudah disinkronkan dengan timeline.

| Pipeline | Cocok untuk | Syarat |
|---|---|---|
| Python (Pillow/numpy, opsional cairosvg atau skia-python) | Teks, bentuk, gambar user, mask, parallax; paling mudah dijamin jalan | PIL dan numpy |
| HTML/CSS/JS + browser headless (screenshot per frame) | Tipografi kompleks, SVG, CSS blur dan bayangan | Browser headless tersedia dan bisa dijalankan |
| Remotion / Node | Komposisi berbasis React | Node dan browser headless |
| Filtergraph ffmpeg / MoviePy | Komposisi sederhana | ffmpeg |

Pilih yang benar-benar berjalan di lingkungan ini. Kalau pipeline pilihan gagal, ganti ke yang lain dan jangan mengorbankan kualitas diam-diam. Kalau semuanya gagal, ikuti bagian "Kejujuran soal hasil" di SKILL.md.

Simpan frame sebagai `frames/00000.png` sampai `frames/01199.png`. Untuk mengurangi memori, bisa juga di-pipe langsung ke ffmpeg (`-f rawvideo -pix_fmt rgb24 -s WxH -r 30 -i -`).

### 2b. Render per chunk untuk video > 60 detik

Untuk video panjang, jangan menyimpan seluruh frame sebagai PNG. Satu frame PNG 1080p bisa 1–3 MB, jadi 9.000 frame (5 menit) bisa memakan 10–25 GB disk, dan 36.000 frame (20 menit) bisa 40–100 GB. Pakai `scripts/render_chunked.py`:

- Frame di-pipe langsung ke ffmpeg per potongan (default 600 frame = 20 detik), tanpa PNG di disk.
- Setiap chunk di-encode dengan parameter identik (H.264, CRF 18, preset slow, yuv420p, 30 fps, GOP 60), lalu jumlah frame-nya diverifikasi. Chunk yang lolos diberi penanda `.ok`.
- Kalau proses terputus, jalankan ulang perintah yang sama: chunk yang sudah lolos dilewati.
- Chunk dirender paralel (`--workers`), jadi `render(t)` harus benar-benar deterministik dan tanpa state antar frame.

File scene cukup mendefinisikan `render(t, W, H)` yang mengembalikan gambar PIL RGB (atau array numpy uint8 `H×W×3`), dan opsional `setup(W, H)` untuk memuat font dan gambar sekali per worker.

```bash
# hitung DUR dan FRAMES dulu (bagian 6), lalu:

# 1) render uji: chunk pertama + satu chunk di tengah, periksa frame-nya
python3 scripts/render_chunked.py --scene scene.py --width 1920 --height 1080 \
  --frames $FRAMES --out build/chunks --only 0,$((FRAMES/600/2))
ffmpeg -y -i build/chunks/chunk_0000.mp4 -vf "fps=1,scale=640:-1" check/uji_%02d.png

# 2) render penuh (jalankan di background untuk video panjang; chunk uji tidak dirender ulang)
python3 scripts/render_chunked.py --scene scene.py --width 1920 --height 1080 \
  --frames $FRAMES --out build/chunks --workers $(( $(nproc) / 2 > 0 ? $(nproc) / 2 : 1 ))
```

Skrip berhenti dengan pesan error kalau total frame semua chunk tidak sama dengan `$FRAMES`; jangan lanjut ke ekspor kalau itu terjadi. Parameter `--crf` dan `--preset` sengaja sama dengan ekspor video pendek; jangan diubah demi kecepatan.

Perkiraan waktu: catat fps per chunk yang dicetak skrip saat render uji, lalu hitung `FRAMES / (fps × workers)` untuk memperkirakan lama render penuh. Kalau scene sangat berat, motion blur sub-frame dan efek blur besar paling memakan waktu; optimalkan kodenya (cache layer statis, gambar yang sudah di-resize) dan bukan kualitasnya.

Pipeline HTML/browser headless juga bisa dipakai per chunk: setiap worker membuka halaman sendiri, mengambil screenshot frame `start..end`, dan mengirim byte RGB ke ffmpeg dengan parameter yang sama.

### 2c. Video > 5 menit: waktu, disk, dan render bertahap

Video 10–20 menit berarti 18.000–36.000 frame (30–60 chunk @ 600 frame). Yang perlu direncanakan:

**Perkiraan waktu.** Skrip mencetak fps per chunk dan perkiraan sisa waktu (ETA). Dari render uji, hitung `FRAMES / (fps_per_chunk × workers)`. Contoh: scene yang dirender 12 fps per worker dengan 4 worker → 36.000 / 48 ≈ 750 detik ≈ 12,5 menit. Scene berat (blur besar, motion blur sub-frame, banyak layer) bisa turun ke 2–4 fps per worker → 36.000 / 12 ≈ 50 menit atau lebih. Sampaikan perkiraan ini ke user sebelum render penuh.

**Disk.** Chunk MP4 jauh lebih kecil dari PNG (motion graphics 1080p CRF 18 umumnya 1–10 MB per 20 detik, sekitar 0,1–0,6 GB untuk 20 menit), ditambah file final sebesar total chunk. Cek dengan `df -h .` dan pastikan sisa disk minimal 3× perkiraan ukuran final.

**Batas waktu proses.** Satu perintah background punya batas waktu (di lingkungan ini maksimal sekitar 2 jam). Render penuh tetap dijalankan dengan satu perintah; kalau terhenti, jalankan ulang perintah yang sama. Chunk yang sudah lolos (`.ok`) dilewati, jadi tidak ada kerja yang hilang selain chunk yang sedang berjalan. Pantau lewat file `progress.log` di folder output.

**Render bertahap per babak.** Opsi `--only` menerima daftar dan rentang chunk (misalnya `--only 0-14` atau `--only 15-29,45`). Untuk menentukan rentang chunk babak: `chunk_awal = floor(detik_mulai × 30 / 600)` dan `chunk_akhir = floor((detik_selesai × 30 − 1) / 600)`. Setelah semua rentang selesai, jalankan perintah tanpa `--only` sekali lagi: semua chunk akan dilewati (sudah `.ok`), lalu `list.txt` dibuat dan total frame diverifikasi.

```bash
# render uji per babak: chunk pertama dan tengah tiap babak
python3 scripts/render_chunked.py --scene scene.py --width 1920 --height 1080 \
  --frames $FRAMES --out build/chunks --only 0,7,15,22,30,37

# render penuh di background (jalankan ulang perintah yang sama bila terhenti)
python3 scripts/render_chunked.py --scene scene.py --width 1920 --height 1080 \
  --frames $FRAMES --out build/chunks --workers $(( $(nproc) / 2 > 0 ? $(nproc) / 2 : 1 ))

# pantau
tail -n 5 build/chunks/progress.log
```

**Revisi satu babak.** Hapus file `.ok` dan `.mp4` chunk babak itu saja, render ulang rentangnya, lalu ekspor ulang (6b). Ekspor ulang hanya menyalin video (`-c:v copy`) dan mixing audio, jadi cepat.

## 3. Mengukur dan menganalisis voiceover

Durasi asli:

```bash
ffprobe -v error -show_entries format=duration -of csv=p=0 "Suara Voiceover.mp3"
```

Jeda dan batas kalimat (turunkan `noise` kalau rekaman bising):

```bash
ffmpeg -i "Suara Voiceover.mp3" -af silencedetect=noise=-35dB:d=0.25 -f null - 2>&1 | grep silence_
```

Untuk video panjang dalam satu file voiceover, jeda yang lebih panjang (misalnya `d=0.6`) biasanya menandai pergantian bab; cocokkan dengan naskah untuk menentukan waktu mulai tiap bab.

Timing per kata: kalau ada alat ASR/forced alignment yang benar-benar bisa dijalankan, pakai itu. Kalau tidak, bagi waktu menurut batas jeda hasil `silencedetect`, lalu distribusikan kata di dalam tiap frasa secara proporsional menurut jumlah suku kata atau huruf. Katakan kepada user bahwa timing per kata adalah perkiraan. Untuk video panjang, lakukan distribusi ini per bab (bukan untuk seluruh video sekaligus) supaya kesalahan perkiraan tidak menumpuk ke bab-bab akhir. Untuk video > 5 menit ini wajib: pakai offset tiap file voiceover (per bab) sebagai jangkar, sehingga kesalahan perkiraan paling jauh hanya berlaku di dalam satu bab.

Kalau durasi total hasil hitungan (durasi voiceover + ±2,5 detik) melebihi 1.200 detik, berhenti dan tanya user (lihat Tahap 4 di SKILL.md).

Kalau user tidak punya voiceover dan TTS tidak tersedia, jangan mengarang suara. Sarankan user membuat suara dari naskah dan mengupload hasilnya. Kalau user minta draf tanpa suara, timing perkiraan boleh dihitung dari jumlah kata (sekitar 2,5 kata per detik), dengan label draf dan batas total tetap 1.200 detik.

### 3b. Voiceover multi-file dan loudness

Untuk video panjang, voiceover sering datang dalam beberapa file (TTS per bab). Gabungkan dengan `scripts/siapkan_voiceover.py`:

```bash
# cek durasi dan loudness tiap file, tanpa menulis apa pun
python3 scripts/siapkan_voiceover.py --cek "Suara Voiceover 1.mp3" "Suara Voiceover 2.mp3" "Suara Voiceover 3.mp3"

# gabungkan berurutan, jeda 0,7 detik antar file
python3 scripts/siapkan_voiceover.py --out build/voiceover.wav --jeda 0.7 \
  "Suara Voiceover 1.mp3" "Suara Voiceover 2.mp3" "Suara Voiceover 3.mp3"
```

Yang dilakukan skrip:
- Setiap file di-decode dulu ke WAV 48 kHz mono, lalu durasinya diukur dari hasil decode. Durasi metadata MP3/AAC bisa lebih panjang puluhan milidetik karena padding encoder; kalau dipakai langsung, selisih itu menumpuk dan bab akhir jadi tidak sinkron.
- Loudness (LUFS terintegrasi) dan true peak tiap file diukur dengan filter `ebur128`.
- Gain linear hanya diterapkan kalau perlu: selisih antar file > 1,5 LU, atau loudness di luar rentang -24 s.d. -12 LUFS. Kalau diterapkan, semua file dibawa ke -16 LUFS, dibatasi supaya true peak tidak melewati -1,5 dBTP.
- Jeda hening hanya ditambahkan di antara file. Tempo, kata, dan jeda di dalam rekaman tidak diubah.
- Mencetak durasi gabungan dan offset mulai tiap file, baik di voiceover maupun di video (sudah termasuk pergeseran 1 detik pembuka). Offset ini menjadi waktu mulai tiap bab di timeline.

Untuk video > 5 menit dengan banyak file, nama bernomor dua digit (`01`, `02`, …) memastikan urutan glob benar; tetap cetak daftar urutan file dan cocokkan dengan naskah sebelum menggabung. Skrip memberi peringatan kalau perkiraan durasi video melewati batas 1.200 detik.

Hasil `build/voiceover.wav` dipakai sebagai "Suara Voiceover" di semua perintah berikutnya. Voiceover satu file juga sebaiknya dicek dengan `--cek`; kalau loudness-nya sudah wajar, pakai file aslinya tanpa diproses.

Jangan memakai `loudnorm` mode dinamis atau kompresor berat pada voiceover: efek "napas" volume sangat terasa di video panjang. Gain linear sudah cukup, sisanya ditangani `alimiter` di mixing akhir.

## 4. Menganalisis video referensi

```bash
ffprobe -v error -show_entries stream=width,height,r_frame_rate,duration -of default=nw=1 "Referensi Motion Graphic.mp4"
mkdir -p ref && ffmpeg -i "Referensi Motion Graphic.mp4" -vf "fps=2,scale=480:-1" ref/%03d.png
```

Lihat frame hasil ekstrak (bisa disusun jadi contact sheet) untuk membaca palet, tipografi, komposisi, dan ritme potongan. Ambil prinsipnya, bukan salinannya. Orientasi dan rasio layar referensi menjadi default orientasi output.

## 5. Menyusun frame secara deterministik

- Tulis satu fungsi `render(t)` yang menggambar seluruh frame dari waktu saja, tanpa state tersembunyi atau angka acak yang berubah tiap panggilan (pakai seed tetap).
- Definisikan fungsi easing (ease-out, ease-in-out, overshoot) dan pakai di semua animasi. Hindari gerak linear kecuali memang disengaja.
- Motion blur bisa disimulasikan dengan merata-ratakan beberapa sub-frame pada waktu yang sedikit berbeda.
- Pasang timeline dari tahap 5 sebagai data (daftar segmen dengan waktu mulai/selesai) supaya mudah disetel ulang.
- Render frame 0 sampai (jumlah frame − 1). Frame terakhir harus tetap berisi visual penutup yang jelas, bukan layar kosong.
- Untuk video panjang: kalau butuh angka acak per elemen (partikel, jitter), turunkan seed dari ID elemen atau ID scene, bukan dari urutan pemanggilan, supaya hasilnya sama walaupun chunk dirender di proses berbeda. Muat font dan gambar sekali di `setup()`, jangan di setiap frame.

## 6. Mixing audio dan ekspor

Durasi video mengikuti voiceover. Hitung dulu durasi total dan jumlah frame (aturannya ada di Tahap 4 SKILL.md: suara + ±1 detik pembuka + ±1,5 detik penutup, dibulatkan ke atas ke detik penuh):

```bash
VO_DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "Suara Voiceover.mp3")
DUR=$(awk -v v="$VO_DUR" 'BEGIN{t=v+2.5; d=int(t); if (d<t) d++; print d}')
FRAMES=$((DUR*30))
FADE_ST=$(awk -v d="$DUR" 'BEGIN{print d-2.5}')
echo "voiceover=$VO_DUR  total=$DUR detik  frame=$FRAMES"
[ "$DUR" -gt 1200 ] && echo "MELEBIHI 1.200 DETIK (20 MENIT): berhenti dan tanya user"
```

Pakai `$DUR` dan `$FRAMES` itu untuk seluruh render (jumlah frame yang digambar, timeline, dan ekspor). Voiceover digeser mulai di detik ke-1 (`adelay`), di-pad sampai akhir video, dan musik diloop lalu dipotong sepanjang video, diturunkan volumenya, di-duck saat ada suara, dan fade-out 2,5 detik di akhir.

Contoh lengkap (voiceover + musik):

```bash
ffmpeg -y -framerate 30 -i frames/%05d.png \
  -i "Suara Voiceover.mp3" \
  -stream_loop -1 -i "Musik Latar.mp3" \
  -filter_complex "\
[1:a]adelay=1000:all=1,apad=whole_dur=$DUR,atrim=0:$DUR,asetpts=PTS-STARTPTS,asplit=2[vo1][vo2];\
[2:a]atrim=0:$DUR,asetpts=PTS-STARTPTS,volume=0.35,afade=t=out:st=$FADE_ST:d=2.5[bg];\
[bg][vo1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[duck];\
[duck][vo2]amix=inputs=2:duration=longest:dropout_transition=0,volume=2,alimiter=limit=0.95[aout]" \
  -map 0:v -map "[aout]" \
  -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -r 30 -frames:v $FRAMES \
  -c:a aac -b:a 192k -ar 48000 -t $DUR \
  -movflags +faststart "output.mp4"
```

Catatan:
- `amix` pada ffmpeg 6.x selalu menormalkan dengan membagi volume per jumlah input, makanya ada `volume=2` untuk mengembalikan level. Opsi `normalize=0` baru ada di ffmpeg 7.0 ke atas; pakai hanya kalau `ffmpeg -version` menunjukkan versi itu.
- Tanpa musik: hapus input musik dan cabang `[bg]`, lalu pakai `[1:a]adelay=1000:all=1,apad=whole_dur=$DUR,atrim=0:$DUR,afade=t=out:st=<DUR-0.5>:d=0.5[aout]` (hitung `DUR-0.5` dengan `awk` seperti `FADE_ST`).
- Tanpa voiceover (draf): gunakan hanya musik, dan beri label draf.
- Kalau yang diinput video mentah dan bukan urutan gambar, tetap paksa `-r 30` dan `-frames:v $FRAMES`.
- Kalau user menentukan target durasi sendiri, ganti nilai `DUR` dengan target itu (selama voiceover muat dan tidak lebih dari 1.200), lalu hitung `FRAMES` dan `FADE_ST` dengan rumus yang sama.

### 6b. Ekspor video panjang dari chunk

Setelah `render_chunked.py` selesai dan `build/chunks/list.txt` terbentuk, gabungkan chunk dengan concat demuxer lalu mix audio dalam satu langkah. Video disalin (`-c:v copy`), jadi tidak ada encode ulang dan kualitasnya identik dengan hasil render. Rantai audionya sama persis dengan contoh di atas; bedanya hanya input video dan input musik (pakai bed musik hasil 6c kalau musik perlu di-loop).

```bash
ffmpeg -y -f concat -safe 0 -i build/chunks/list.txt \
  -i build/voiceover.wav \
  -i build/musik_loop.wav \
  -filter_complex "\
[1:a]adelay=1000:all=1,apad=whole_dur=$DUR,atrim=0:$DUR,asetpts=PTS-STARTPTS,asplit=2[vo1][vo2];\
[2:a]atrim=0:$DUR,asetpts=PTS-STARTPTS,volume=0.35,afade=t=out:st=$FADE_ST:d=2.5[bg];\
[bg][vo1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[duck];\
[duck][vo2]amix=inputs=2:duration=longest:dropout_transition=0,volume=2,alimiter=limit=0.95[aout]" \
  -map 0:v -map "[aout]" \
  -c:v copy -frames:v $FRAMES \
  -c:a aac -b:a 192k -ar 48000 -t $DUR \
  -movflags +faststart "output.mp4"
```

Pipeline ini sudah diuji: sambungan antar chunk tidak menghasilkan frame dobel atau hilang, durasi container tepat `$DUR`, dan `nb_read_frames` sama dengan `$FRAMES`. Tetap verifikasi setiap hasil (bagian 7 dan 7b).

Setelah MP4 final lolos verifikasi, folder `build/chunks` boleh dihapus untuk mengosongkan disk.

### 6c. Loop musik dengan crossfade

`-stream_loop -1` menyambung musik secara kasar. Di video pendek sambungannya jarang terdengar, tetapi di video 5 menit dengan musik 1–2 menit sambungan itu bisa muncul 2–4 kali (dan 10–20 kali di video 20 menit) dan terdengar sebagai "patahan". Kalau durasi musik lebih pendek dari `$DUR`, buat bed musik dengan crossfade 2 detik di setiap sambungan:

```bash
MUSIK="Musik Latar.mp3"; XF=2
M_DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$MUSIK")
N=$(awk -v d="$DUR" -v m="$M_DUR" -v x="$XF" 'BEGIN{print int((d+x)/(m-x))+2}')
INPUTS=(); for i in $(seq 0 $((N-1))); do INPUTS+=(-i "$MUSIK"); done
FC=""; PREV="[0:a]"
for i in $(seq 1 $((N-1))); do FC="$FC${PREV}[$i:a]acrossfade=d=$XF:c1=tri:c2=tri[m$i];"; PREV="[m$i]"; done
FC="${FC}${PREV}atrim=0:$DUR,asetpts=PTS-STARTPTS[out]"
ffmpeg -y "${INPUTS[@]}" -filter_complex "$FC" -map "[out]" -ar 48000 -c:a pcm_s16le build/musik_loop.wav
```

Kalau musik sudah lebih panjang dari `$DUR`, lewati langkah ini dan pakai file musik langsung (cukup `atrim` di rantai mixing). Untuk video 20 menit dengan musik pendek, `N` bisa mencapai puluhan input; itu masih berjalan, tetapi kalau `N` > 30, buat dulu loop sepanjang ±5 menit dengan perintah di atas (ganti `$DUR` dengan 300), lalu jalankan perintah yang sama sekali lagi memakai hasil loop itu sebagai `MUSIK`.

### 6d. Musik per babak (video > 5 menit)

Kalau user memberi beberapa track (atau musik sintetis dibuat per babak), sambung track sesuai waktu mulai babak, dengan crossfade 3–4 detik yang selesai tepat di kartu babak. Setiap track dipotong ke panjang babaknya ditambah durasi crossfade, lalu disambung dengan `acrossfade`:

```bash
# contoh 3 babak: babak 2 mulai di detik 372, babak 3 di detik 801, total DUR detik, crossfade 4 detik
XF=4
ffmpeg -y -i "Musik Latar 1.mp3" -i "Musik Latar 2.mp3" -i "Musik Latar 3.mp3" -filter_complex "\
[0:a]atrim=0:$((372+XF/2)),asetpts=PTS-STARTPTS[a];\
[1:a]atrim=0:$((801-372+XF)),asetpts=PTS-STARTPTS[b];\
[2:a]atrim=0:$((DUR-801+XF/2)),asetpts=PTS-STARTPTS[c];\
[a][b]acrossfade=d=$XF:c1=tri:c2=tri[ab];[ab][c]acrossfade=d=$XF:c1=tri:c2=tri,atrim=0:$DUR[out]" \
  -map "[out]" -ar 48000 -c:a pcm_s16le build/musik_loop.wav
```

Kalau salah satu track lebih pendek dari babaknya, loop dulu track itu dengan cara 6c. Ukur durasi `build/musik_loop.wav` dengan `ffprobe` dan pastikan sama dengan `$DUR` (toleransi beberapa milidetik) sebelum mixing. Kalau musik punya intro dan outro yang jelas, pertimbangkan memotong intro/outro dari bagian yang di-loop supaya sambungan tidak terdengar seperti lagu mulai ulang.

## 7. Verifikasi file hasil ekspor

Jangan mengandalkan durasi yang tampil di editor atau skrip. Ukur file MP4-nya:

```bash
# durasi container, codec, resolusi, fps, jumlah frame
ffprobe -v error -show_entries format=duration:stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,duration,nb_frames -of default=nw=1 output.mp4

# hitung frame yang benar-benar terbaca (harus sama dengan $FRAMES)
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 output.mp4
```

Target: container ≈ `$DUR` detik (tepat sampai tiga angka desimal), `$FRAMES` frame video, 30 fps, H.264 + AAC, resolusi sesuai rencana. Encoder AAC menambah sedikit padding sehingga durasi stream audio bisa berbeda beberapa milidetik; yang dipakai sebagai bukti adalah durasi container dan jumlah frame video. Laporkan angka sebenarnya ke user. Kalau meleset, perbaiki dan ekspor ulang, jangan dibulatkan di laporan.

Deteksi masalah yang tidak disengaja:

```bash
# frame hitam
ffmpeg -i output.mp4 -vf blackdetect=d=0.1:pix_th=0.05 -an -f null - 2>&1 | grep black_
# frame beku
ffmpeg -i output.mp4 -vf freezedetect=n=-60dB:d=1.5 -an -f null - 2>&1 | grep freeze_
# keheningan tak disengaja dan level volume
ffmpeg -i output.mp4 -af silencedetect=noise=-50dB:d=0.5 -vn -f null - 2>&1 | grep silence_
ffmpeg -i output.mp4 -af volumedetect -vn -f null - 2>&1 | grep -E "mean_volume|max_volume"
```

Frame beku yang disengaja (jeda visual singkat) wajar; yang dicurigai adalah yang panjang atau di tempat yang tidak direncanakan. `max_volume` yang menyentuh 0 dB berarti ada risiko clipping.

Cek visual: ekstrak frame di titik-titik kunci (awal, tiap pergantian scene, akhir) dan lihat sendiri apakah teks terbaca, ejaan benar, aset tidak terpotong, dan tidak ada elemen bertabrakan.

```bash
ffmpeg -i output.mp4 -vf "fps=1/2,scale=640:-1" check/%02d.png
ffmpeg -ss $(awk -v d="$DUR" 'BEGIN{print d-0.1}') -i output.mp4 -frames:v 1 check/last.png
```

### 7b. Verifikasi tambahan untuk video > 60 detik

Untuk video panjang, `fps=1/2` menghasilkan terlalu banyak gambar untuk diperiksa satu per satu. Pakai contact sheet, lalu periksa detail di titik kunci:

```bash
# contact sheet: satu thumbnail tiap 5 detik, 30 thumbnail per lembar (5 menit = 2 lembar)
# untuk video > 5 menit pakai fps=1/10 (20 menit = 4 lembar), lalu buat contact sheet per babak bila perlu detail
mkdir -p check && ffmpeg -y -i output.mp4 -vf "fps=1/5,scale=320:-1,tile=6x5" check/sheet_%02d.png

# frame penuh di awal tiap bab (isi BAB dengan waktu mulai bab dari timeline, dalam detik)
for s in $BAB; do ffmpeg -y -loglevel error -ss $s -i output.mp4 -frames:v 1 check/bab_$s.png; done

# frame tepat di sekitar sambungan chunk (setiap 600 frame): pastikan tidak ada lompatan
for f in 599 600 1199 1200; do ffmpeg -y -loglevel error -i output.mp4 -vf "select=eq(n\,$f)" -frames:v 1 check/seam_$f.png; done

# loudness per 30 detik: harus stabil (selisih antar segmen ≤ ±2 LU kecuali disengaja)
for s in $(seq 0 30 $((DUR-1))); do
  L=$(ffmpeg -nostats -ss $s -t 30 -i output.mp4 -vn -af ebur128=framelog=quiet -f null - 2>&1 \
      | awk '/Integrated loudness/{f=1} f&&/I:/{print $2; exit}')
  echo "detik $s-$((s+30)): $L LUFS"
done
```

Cek sinkron di awal, tengah, dan akhir: bandingkan waktu jeda di `silencedetect` file final dengan waktu pergantian scene di timeline. Kalau selisihnya membesar ke arah akhir video, ada pergeseran (biasanya karena offset bab dihitung dari durasi metadata, bukan audio hasil decode); perbaiki timeline lalu render ulang chunk yang terdampak saja (hapus file `.ok`-nya).

Bandingkan contact sheet bab awal dan bab akhir: tipografi, margin, warna aksen, dan kepadatan animasi harus sama rapinya.

### 7c. Verifikasi tambahan untuk video > 5 menit

- **Sambungan chunk**: periksa sambungan di setiap pergantian babak dan sampel acak (misalnya 4–6 sambungan), bukan hanya dua sambungan pertama. Hitung nomor frame sambungan dengan kelipatan 600.
- **Sinkron**: bandingkan jeda `silencedetect` file final dengan timeline di awal setiap babak dan minimal setiap 5 menit (misalnya detik 0, 300, 600, 900, dan akhir). Selisih yang membesar ke arah akhir berarti ada offset yang salah; perbaiki dan render ulang chunk babak yang terdampak saja.
- **Loudness**: perintah per 30 detik di 7b tetap dipakai (20 menit = 40 segmen). Perhatikan juga loudness di pergantian babak, terutama kalau musik berganti track.
- **Contact sheet per babak**: buat satu lembar per babak dan bandingkan berdampingan untuk konsistensi gaya, variasi jenis scene, dan distribusi gambar user.
- **Ukuran file**: video 20 menit 1080p umumnya beberapa ratus MB. Kalau terlalu besar untuk dikirim, sampaikan ke user; kalau perlu diperkecil, naikkan CRF (20–22) lewat encode ulang file final, jangan menurunkan resolusi diam-diam.

## 8. Musik latar buatan sendiri

Hanya kalau user tidak menyediakan musik. Buat pad ambient sederhana dengan numpy atau `aevalsrc`/`sine` dari ffmpeg: beberapa nada akor yang bertumpuk dengan volume pelan, ditambah denyut ringan di tempo yang pas dengan ritme visual (misalnya 100–120 BPM) bila ingin aksen beat. Ekspor sebagai WAV 48 kHz, lalu masukkan ke mix di atas.

Untuk video > 60 detik, satu akor yang diulang selama 3–20 menit akan terasa monoton. Buat musik sintetis per bab: progresi akor bergantian (misalnya 4 akor per 8 bar), intensitas yang naik-turun mengikuti bab (lebih tipis di bab penjelasan berat, sedikit lebih penuh di hook dan ringkasan), dan crossfade 1–2 detik di pergantian bab. Tetap satu tangga nada dan satu tempo untuk seluruh video supaya terasa satu kesatuan.

Katakan terus terang ke user bahwa ini musik sintetis sederhana, bukan komposisi profesional, dan sarankan musik bebas royalti bila ingin hasil lebih kaya.

## 9. Jebakan umum

- **VFR (variable frame rate)**: paksa CFR dengan `-r 30`. Cek `r_frame_rate` dan `avg_frame_rate` sama-sama 30/1.
- **Durasi kurang atau lebih satu frame**: biasanya karena jumlah frame yang dirender tidak sama dengan `DUR × 30`. Hitung ulang sebelum encode.
- **Audio lebih panjang dari video** (atau sebaliknya): pakai `apad=whole_dur=$DUR` dan `atrim=0:$DUR` seperti di contoh, plus `-t $DUR`.
- **Font tidak ditemukan**: cek `fc-list`, atau unduh lewat `npm`, jangan diam-diam jatuh ke font bawaan yang jelek.
- **Teks Bahasa Indonesia terpotong di tepi**: ukur lebar teks dengan fungsi pengukur font, bukan menebak.
- **File sangat besar**: naikkan CRF (misalnya 20–22), jangan menurunkan resolusi.
- **Disk penuh saat render video panjang**: jangan simpan PNG; pakai `render_chunked.py`. Hapus folder sementara (`ref/`, `check/`, frame uji) yang sudah tidak dipakai.
- **Render terhenti karena batas waktu perintah**: jalankan render penuh di background dan pantau per chunk. Kalau tetap terhenti, jalankan ulang perintah yang sama; chunk yang sudah jadi tidak dirender ulang.
- **Parameter chunk berbeda**: concat dengan `-c copy` hanya aman kalau semua chunk punya resolusi, pix_fmt, fps, dan parameter encoder yang sama. Jangan mengubah `--crf`/`--preset` di tengah render; kalau terpaksa diubah, hapus semua chunk dan render ulang.
- **Animasi berbeda antar chunk**: tanda `render(t)` tidak deterministik (state global, angka acak tanpa seed, cache yang bergantung urutan frame). Perbaiki di kode scene, bukan dengan merender satu chunk saja.
- **Sinkron bergeser di bab akhir**: offset bab dihitung dari durasi metadata MP3/AAC. Pakai offset dari `siapkan_voiceover.py` (dihitung dari audio hasil decode).
- **Warna suara berubah di tengah video**: voiceover per bab dibuat dengan pengaturan TTS berbeda. Minta user generate ulang bab tersebut dengan pengaturan yang sama; gain saja tidak bisa memperbaiki perbedaan warna suara.
