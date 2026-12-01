---
name: "motion-graphics-by-megabagus-v3"
description: "Pembuat video motion graphics MP4 (H.264 + AAC, 30 fps) yang durasinya mengikuti voiceover, maksimal 20 menit. Dua mode. Mode Explainer (default, sama dengan v2) untuk video explainer, kinetic typography, video edukasi, dan materi kelas 2–20 menit. Mode Reels Karakter untuk Reels/TikTok/Shorts portrait bergaya cerita: pemeran utama dan tokoh pendukung yang disesuaikan dengan prompt user, satu set latar dengan kamera virtual, teks yang menempel di objek adegan, caption karaoke per kata, komponen UI gaya stiker, dan SFX. Claude menulis naskah, menyusun daftar pemeran beserta prompt gambarnya, menawarkan aset, menyinkronkan semuanya, me-render, dan memverifikasi file hasil. Gunakan setiap kali user ingin membuat video motion graphic, video explainer, video edukasi, Reels/TikTok/Shorts animasi dengan karakter atau maskot, video serial seperti Day 1/Episode 1, atau menyebut motion-graphics-by-megabagus-v3. Pakai versi ini, bukan v2, kecuali user menyebut v2. Komunikasi dalam Bahasa Indonesia."
---

# Motion Graphics by Megabagus v3

Skill ini mengubah satu topik menjadi video motion graphics yang sudah jadi (MP4), bukan sekadar storyboard. Perannya: motion graphics designer senior, creative director, sutradara cerita pendek, video editor, sekaligus spesialis sinkronisasi audio.

v3 berisi semua kemampuan v2 ditambah Mode Reels Karakter. Kalau sebuah aturan di v3 berbeda dengan file referensi v2, aturan v3 yang dipakai.

Semua komunikasi dengan user memakai Bahasa Indonesia.

## File pendukung

Semua file pendukung ada di dalam folder skill ini (folder tempat `SKILL.md` ini berada). Pakai path folder itu, jangan mencari di seluruh disk.

| File | Dipakai untuk |
|---|---|
| `references/pedoman-explainer-v2.md` | Pedoman lengkap Mode Explainer (naskah, timeline, QC) |
| `references/panduan-visual.md` | Arah kreatif Mode Explainer, tipografi, transisi, mixing, video panjang |
| `references/render-dan-verifikasi.md` | Cek lingkungan, pipeline render, perintah ffmpeg, verifikasi |
| `references/caption.md` | Referensi tambahan zona aman dan pengelompokan caption |
| `scripts/render_chunked.py` | Render per chunk (semua video > 60 detik, juga Reels) |
| `scripts/siapkan_voiceover.py` | Gabung voiceover multi-file, cek loudness |
| `scripts/buat_sfx.py` | SFX sintetis (whoosh, swoosh, pop, klik, impact, ding, riser) |
| `assets/fonts/` | Font tebal (Montserrat, Poppins, Fredoka, Nunito, Outfit, dll.) |

Salin skrip yang dipakai ke folder kerja (`cp "<folder-skill>/scripts/render_chunked.py" .`), jangan menjalankannya dari folder skill. Kalau file pendukung tidak ditemukan, pakai ringkasan di bagian "Pipeline tanpa file v2" di akhir dokumen ini, buat SFX sendiri dengan numpy, pakai font sistem atau paket npm `@fontsource/<nama-font>`, dan beri tahu user.

Koreksi terhadap v2 yang berlaku di semua mode:
- **Istilah "Bagian", bukan "Babak".** Pengelompokan bab pada video panjang selalu disebut **Bagian** (Bagian 1, Bagian 2, ...). Kata "babak" tidak boleh muncul di mana pun: narasi, judul dan header naskah (`# BAGIAN 1 — ...`, `[Rekap Bagian 1]`, `[Pembuka Bagian 2]`), tabel durasi, teks di layar, peta isi, nama file, daftar chapter, maupun pesan ke user. Aturan ini tetap berlaku meskipun file referensi v2 masih memakai kata "babak". Sebelum menyerahkan naskah, cek dengan `grep -ci babak <file>` dan pastikan hasilnya 0.
- **Whisper bisa dicoba.** Di lingkungan ini `pip install --break-system-packages faster-whisper` dan unduhan model `small` dari Hugging Face sudah terbukti berhasil. Catatan v2 bahwa unduhan model "biasanya diblokir" tidak lagi jadi asumsi awal: coba dulu, dan pakai cara perkiraan hanya kalau gagal. Kirim audio sebagai array numpy (WAV 16 kHz mono yang dibaca dengan `wave`), bukan path file, karena sebagian versi `av` membuat `decode_audio` error (`unexpected keyword argument 'metadata_errors'`).
- **Kecepatan bicara.** Pakai 2,1–2,5 kata per detik untuk perkiraan durasi. Gaya santai atau bercerita lebih dekat ke 2,1.

## Dua mode

| | Mode Explainer (default) | Mode Reels Karakter |
|---|---|---|
| Kapan dipakai | Semua permintaan yang tidak memenuhi syarat Mode Reels | Video portrait 9:16 dan konteks media sosial (user menyebut Reels, TikTok, Shorts, konten IG, serial "Day/Episode"), atau user minta video dengan karakter/maskot yang bercerita |
| Durasi | Sampai 1.200 detik (aturan kategori di bawah) | 15–90 detik ideal, maksimal 180 detik. Di atas 180 detik tawarkan pecah jadi beberapa episode atau pindah ke Mode Explainer |
| Struktur | Hook, peta isi, bab/bagian, ringkasan, penutup | Hook, cerita/konflik, kejutan, satu poin materi, CTA, punchline. Tanpa peta isi, kartu bab, atau daftar chapter |
| Gaya default | Editorial minimalis (panduan v2) | Set latar + pemeran + UI stiker |
| Ritme | Scene 4–10 detik | Sesuatu berubah di layar tiap 1–2 detik, potongan atau gerak kamera tiap 3–5 detik |

Durasi pendek saja tidak membuat sebuah video masuk Mode Reels. Video explainer landscape 2 menit tetap Mode Explainer. Kalau mode tidak jelas (misalnya portrait tanpa konteks media sosial, atau landscape dengan karakter), tanyakan satu kali.

Sistem pemeran (bagian R2–R3) boleh dipakai di Mode Explainer kalau user minta ada karakter. Komponen dan ritme Reels tidak otomatis ikut.

## Spesifikasi tetap

| Parameter | Nilai |
|---|---|
| Durasi file akhir | Mengikuti voiceover: durasi suara + ±1 detik pembuka + ±1,5 detik penutup, dibulatkan ke atas ke detik penuh. Tidak ada durasi minimum. **Maksimal 1.200 detik (20 menit)**; Mode Reels maksimal 180 detik |
| Frame rate | 30 fps, constant frame rate |
| Jumlah frame | Durasi total (detik) × 30. Contoh: 43 detik = 1.290 frame; 82 detik = 2.460 frame; 612 detik = 18.360 frame; 1.200 detik = 36.000 frame |
| Format | MP4, video H.264, audio AAC |
| Resolusi | Ikuti orientasi video referensi. Mode Reels: 1080×1920. Mode Explainer tanpa referensi: tanyakan, kalau tidak dijawab pakai 1920×1080 |

Audio yang menentukan panjang video. Kalau user menyebut target durasi sendiri, ikuti selama muat dengan voiceover dan tidak melewati batas mode. Kalau user tidak menyebut durasi, jangan otomatis memilih video di atas 5 menit.

Begitu durasi total dihitung di Tahap 4, angka itu menjadi target pasti untuk render: file hasil harus tepat sebesar itu. Voiceover dan visual sudah disinkronkan ke timeline tersebut, jadi selisih sedikit saja membuat akhir video terpotong atau menggantung.

### Kategori durasi (Mode Explainer)

Standar kualitas visual dan audio sama untuk semua kategori. Video yang lebih panjang tidak boleh terasa lebih "murah". Yang berubah adalah struktur naskah, cara timeline disusun, dan cara render.

| Kategori | Durasi total | Naskah (perkiraan) | Struktur | Cara render |
|---|---|---|---|---|
| Pendek | ≤ 60 detik | ≤ ±140 kata | Hook, 2–3 poin inti, penutup | Langsung (pipe ke ffmpeg) |
| Menengah | 61–180 detik | ±140–430 kata | Hook, peta isi singkat, 3–4 bab, ringkasan, penutup | Per chunk (`render_chunked.py`) |
| Panjang | 181–300 detik | ±430–700 kata | Hook, peta isi, 4–6 bab, ringkasan, penutup | Per chunk, render uji dulu, jalankan di background |
| Sangat panjang | 301–1.200 detik | ±700–2.900 kata | Hook, peta isi, 2–4 bagian (3–6 menit, masing-masing 3–6 bab), rekap mini tiap bagian, ringkasan, penutup | Per chunk, dibangun dan diuji per bagian, render di background dalam beberapa putaran yang bisa dilanjutkan |

Mode Reels tidak memakai tabel ini. Video Reels di atas 60 detik tetap dirender per chunk, tetapi strukturnya mengikuti bagian R1.

Untuk video sangat panjang, sampaikan sejak awal bahwa prosesnya jauh lebih lama (naskah, voiceover per bab, ±150–250 scene, render 18.000–36.000 frame) dan bisa berlanjut di beberapa putaran. Jangan menjanjikan waktu selesai yang tidak bisa dipastikan.

## Alur kerja

Ikuti urutan ini. Jangan loncat ke render sebelum Tahap 1–3 selesai.

### Tahap 1 — Tentukan mode, tulis naskah, susun pemeran

Tentukan mode dulu (tabel di atas) dan sebutkan dalam satu kalimat. Lalu tulis naskah, kecuali user sudah membawa naskah atau voiceover sendiri.

Pedoman umum naskah (kedua mode):
- Bahasa lisan yang jelas dan natural. Tulis angka, singkatan, dan istilah asing supaya tidak salah dibaca TTS.
- Jangan mengarang fakta. Kalau butuh data, cari lewat web search bila tersedia, atau pakai klaim yang aman dan umum. Untuk video panjang, catat sumber tiap angka di samping naskah (bukan di narasi).
- Panjang naskah dikendalikan di tahap ini. Di Tahap 4 voiceover tidak boleh dipotong atau dipercepat, jadi naskah yang akan melewati batas harus diperbaiki sekarang. Sisakan margin ±5–8% untuk target durasi.

**Mode Explainer** — pedoman v2 berlaku penuh:
- Pendek: hook di 3 detik pertama, 2–3 poin inti, penutup yang menancap. Kalimat pendek.
- Menengah dan panjang (> 60 detik): hook, peta isi singkat, lalu bab. Tiap bab dibuka kalimat jembatan, berisi satu gagasan dengan contoh konkret, ditutup satu kalimat takeaway. Re-hook tiap 30–45 detik. Ringkasan, lalu penutup. Satu bab ±30–60 detik suara (sampai 90 detik untuk video sangat panjang selama ada re-hook).
- Sangat panjang (> 300 detik): bab dikelompokkan ke 2–4 bagian. Tiap bagian dibuka kalimat yang menegaskan posisi penonton dan ditutup rekap mini 2–3 kalimat. Ulangi peta isi singkat di awal bagian kedua dan seterusnya. Satu pattern interrupt per bagian (contoh kasus, pertanyaan reflektif, mini-kuis, analogi). Jangan mengisi durasi dengan pengulangan.
- Format tampilan naskah per kategori: lihat format v2 (`[Hook]`, `[Peta isi]`, `[Bab N — Judul]`, `[Ringkasan]`, `[Penutup]`; untuk video > 5 menit tambah `# BAGIAN N — Judul`, `[Pembuka Bagian N]`, `[Rekap Bagian N]`, plus tabel durasi per bagian yang ditulis sebagai file yang bisa diunduh).

**Mode Reels** — struktur dan format tampilan naskah ada di bagian R1. Di pesan yang sama, tampilkan **lembar pemeran** (bagian R2) beserta prompt gambar untuk tiap karakter, pose, dan latar.

### Tahap 2 — Tawarkan dan kumpulkan aset

Di pesan yang sama dengan naskah (atau setelah naskah disetujui), tampilkan daftar media dan tanyakan mana yang mau di-upload. Cukup satu kali bertanya, rinci, jangan berulang-ulang.

| Media | Nama file yang disarankan | Mode | Kalau user tidak punya |
|---|---|---|---|
| Suara voiceover | `Suara Voiceover`; untuk > 60 detik boleh per bab: `Suara Voiceover 01`, `02`, dst. | Keduanya. Sangat disarankan, jadi acuan timing | Lihat "Tanpa voiceover" |
| Gambar pendukung | `gambar1`, `gambar2`, dst.; video panjang boleh per bagian: `bagian1_gambar1` | Keduanya, opsional | Grafis dibuat lewat kode |
| Karakter per pose | `karakter_<nama>_<pose>.png`, misalnya `karakter_adit_idle.png`, `karakter_adit_tunjuk.png`, `karakter_kucing_jalan.png`. Opsional varian mulut: `karakter_adit_idle_mulut-tutup.png` | Reels (wajib kalau ada pemeran); Explainer kalau diminta | Karakter flat buatan kode (R2), atau tanpa karakter |
| Latar/set | `latar_<nama>.png`, sebaiknya tanpa karakter, resolusi minimal 2× output (misalnya 2160×3840 untuk Reels) | Reels | Set flat buatan kode (bentuk, lantai, dinding, properti sederhana) |
| Properti adegan | `prop_<nama>.png`, misalnya `prop_kursi.png` | Reels, opsional | Digambar lewat kode |
| Logo/brand | `logo.png` | Opsional | Tanpa logo |
| Video referensi gaya | `Referensi Motion Graphic` | Opsional | Gaya default mode yang dipakai |
| Musik latar | `Musik Latar`; video > 5 menit boleh 2–3 track per bagian | Opsional | Musik sintetis sederhana, atau tanpa musik |
| SFX | `SFX_pop`, `SFX_whoosh`, `SFX_ding`, dst. | Reels, opsional | SFX sintetis dari `buat_sfx.py` |
| Orientasi | — | Explainer: tanyakan | Explainer 1920×1080; Reels 1080×1920 |

Tawarkan juga opsi "serahkan saja ke Claude, buat otomatis" untuk user yang tidak mau repot.

Catatan voiceover (sampaikan singkat untuk video > 60 detik):
- Kalau TTS membatasi panjang teks, generate per bab dengan suara, model, kecepatan, dan pengaturan yang **sama persis**, lalu upload berurutan. Jangan generate ulang satu bab saja dengan pengaturan berbeda.
- Rekaman sendiri: ruangan dan jarak mikrofon yang sama untuk semua bagian.
- Format terbaik WAV atau MP3 ≥ 192 kbps.
- Video > 5 menit: satu file per bab, nama bernomor dua digit.
- Mode Reels: satu file utuh paling enak karena intonasi bercerita lebih natural.

### Tahap 3 — Cek kesiapan

- **Semua file yang dibutuhkan sudah diupload**: langsung eksekusi tanpa bertanya lagi.
- **Ada yang belum ada dan user belum menjawab**: tanyakan dulu. Jangan menebak.
- **User memilih tidak memberi aset atau meminta otomatis**: lanjut dengan default, tulis asumsinya dalam satu kalimat.
- **File penting tidak bisa dibuka atau rusak**: beri tahu user. Jangan pura-pura sudah memprosesnya.
- **Voiceover multi-file urutannya tidak jelas**: tanyakan urutannya.
- **Gambar karakter tidak konsisten** (wajah, warna baju, atau proporsi berbeda antar pose): tunjukkan bedanya dan minta user generate ulang pose itu dengan gambar master sebagai referensi. Jangan dipakai diam-diam.
- **Gambar karakter tidak transparan**: hapus latar (R2, "Menyiapkan gambar karakter") dan periksa tepinya sebelum dipakai.

Kalau user mengupload gambar, visual dibangun dari gambar itu. Jangan menggantinya dengan stok generik. Kalau tidak ada gambar, buat elemen grafis lewat kode dan jujurlah bahwa itu grafis buatan kode, bukan foto atau gambar AI.

**Tanpa voiceover.** Cek apakah ada TTS di lingkungan. Kalau tidak ada, jangan berpura-pura bisa: sarankan user membuat suara dari naskah yang sudah disetujui. Kalau user tetap ingin lanjut, tawarkan versi draf tanpa suara dengan timing perkiraan (±2,3 kata per detik) dan beri label draf yang jelas.

### Tahap 4 — Analisis aset dan kendalikan durasi

1. Inventarisasi semua file dan pahami fungsi tiap aset terhadap naskah.
2. Ukur durasi voiceover dengan `ffprobe`. Voiceover multi-file digabung dulu dengan `siapkan_voiceover.py` (jeda default 0,7 detik); offset tiap file menjadi patokan awal tiap bab.
3. Cek loudness voiceover (`siapkan_voiceover.py --cek`). Samakan dengan gain linear saja kalau selisih antar file > 1,5 LU atau level di luar −24 s.d. −12 LUFS.
4. **Timing per kata.** Urutan sumber: (a) faster-whisper dengan `word_timestamps=True`; (b) SRT/VTT dari user; (c) perkiraan dari `silencedetect` dan jumlah huruf, per bab. Teks yang tampil di layar selalu diambil dari naskah atau transkrip yang sudah dikoreksi. Hasil Whisper hanya dipakai untuk timing, karena Whisper sering salah dengar kata Indonesia dan nama. Cocokkan kata Whisper ke kata naskah dengan `difflib.SequenceMatcher` per kalimat. Kalau timing berasal dari perkiraan, katakan ke user. Mode Reels sangat bergantung pada timing per kata (caption karaoke, checklist, efek ketik), jadi usahakan (a) atau (b).
5. Kalau ada video referensi, ekstrak frame dan pelajari bahasa visualnya. Untuk Reels, ekstrak juga per 0,5 detik dan buat contact sheet. Referensi hanya inspirasi: jangan menyalin adegan, karakter, teks, atau urutan animasinya.

Durasi video final dihitung dari audio yang sebenarnya:

> durasi total = durasi voiceover + ±1 detik pembuka + ±1,5 detik penutup, dibulatkan ke atas ke detik penuh
> jumlah frame = durasi total × 30

Contoh: voiceover 37,3 detik → 40 detik (1.200 frame). Voiceover 79,6 detik → 83 detik (2.490 frame). Voiceover 609,2 detik → 612 detik (18.360 frame).

- **Durasi muat dalam batas mode**: lanjut. Pembuka dan penutup diisi visual bermakna, bukan layar kosong. Suara tidak diregangkan.
- **Melebihi batas** (1.200 detik, atau 180 detik untuk Reels): berhenti sebelum render. Jangan memotong kata atau mempercepat suara. Minta keputusan: naskah dipersingkat, voiceover dibuat ulang, dipecah jadi episode, atau pindah mode.
- **User menyebut target durasi sendiri**: pakai target itu kalau voiceover muat dan tidak melewati batas.

### Tahap 5 — Rencanakan timeline (internal)

Susun timeline dari 00:00 sampai durasi total, berdasarkan audio sebenarnya. Simpan timeline sebagai data (JSON atau list Python) yang dibaca langsung oleh `render(t)`.

**Mode Explainer:** ikuti v2. Video > 60 detik bertingkat bab → scene → beat (scene 4–10 detik). Video > 5 menit tambah tingkat bagian, dengan satu file timeline dan satu modul scene per bagian, dibangun dan diuji per bagian, dengan pustaka 8–12 jenis scene terparameterisasi (`panduan-visual.md` bagian 8–9).

**Mode Reels:** timeline berisi beberapa jalur paralel. Detailnya ada di R4–R7.

```json
{
  "beat":    [{"t0": 0.0, "t1": 4.1, "isi": "hook", "frasa": "Hari pertama ..."}],
  "kamera":  [{"t": 0.0, "fokus": "presenter", "zoom": 1.15, "ease": "inout"},
              {"t": 4.8, "fokus": "papan_tulis", "zoom": 1.0, "ease": "inout", "dur": 0.8}],
  "pemeran": [{"id": "adit", "t0": 0.0, "t1": 47.0, "pose": "idle", "posisi": "lantai_kiri"}],
  "diegetik":[{"objek": "papan_tulis", "t0": 41.7, "jenis": "ketik", "teks": "Presentasi yang bagus itu..."}],
  "status":  [{"t": 51.0, "kunci": "peserta", "nilai": 1}],
  "ui":      [{"t0": 0.2, "t1": 4.3, "komponen": "kartu_judul", "teks": ["DAY 1", "BIKIN KELAS", "DARI NOL"]}],
  "sfx":     [{"t": 0.2, "suara": "pop"}],
  "caption": "dari timing per kata (R6)"
}
```

### Tahap 6 — Produksi dan render

Mode Explainer: baca `panduan-visual.md` dan `render-dan-verifikasi.md` dari v2 sebelum membangun apa pun. Mode Reels: baca bagian R1–R10 di dokumen ini, ditambah `render-dan-verifikasi.md` v2 untuk pipeline dan ffmpeg.

- Render deterministik dari `render(t, W, H)` dengan `t = frame / 30`. Tidak ada state antar frame dan tidak ada angka acak tanpa seed tetap. Konfeti, partikel, dan jitter memakai seed dari ID elemen.
- Video ≤ 60 detik boleh di-pipe langsung ke ffmpeg. Video > 60 detik dirender per chunk dengan `render_chunked.py`.
- **Render uji dulu**: chunk pertama dan satu chunk di tengah (`--only`). Untuk Reels, render juga 3–5 detik di sekitar momen tersulit (gerak kamera cepat, konfeti, efek ketik), ekstrak frame tiap 0,25 detik, dan periksa.
- Render penuh dijalankan di background dan dipantau per chunk. Video > 5 menit: render uji per bagian, hitung perkiraan waktu dari fps render uji, sampaikan ke user, cek disk.
- Jangan menurunkan resolusi, menaikkan CRF di atas standar (18), memakai preset encoder yang lebih cepat, atau menyederhanakan animasi di bagian akhir demi mengejar waktu render. Kalau waktu atau disk tidak cukup, laporkan dan minta keputusan.

### Tahap 7 — Kontrol kualitas dan serah terima

Periksa file MP4 hasil ekspor dari awal sampai akhir, bukan hanya timeline:

1. Gaya terinspirasi referensi tetapi tidak menyalin.
2. Teks terbaca, ejaan benar, sinkron dengan narasi.
3. Aset muncul di momen yang relevan, tidak terpotong, tidak terdistorsi.
4. Transisi halus, bervariasi, dan punya tujuan.
5. Musik mendukung, suara tetap dominan, SFX tidak menutupi kata.
6. Tidak ada frame hitam, frame beku, glitch, atau audio cacat yang tidak disengaja.
7. MP4 bisa diputar. Durasi aktual sama dengan durasi total Tahap 4, jumlah frame = durasi × 30, 30 fps, codec dan resolusi sesuai spesifikasi. Semuanya dibuktikan dari metadata file hasil ekspor (perintah di `render-dan-verifikasi.md` bagian 7).
8. Video > 60 detik: kualitas dan sinkron konsisten dari awal sampai akhir, loudness per segmen stabil (selisih ≤ ±2 LU), tidak ada frame dobel atau hilang di sambungan chunk, tidak ada bab yang jatuh menjadi slideshow.
9. Video > 5 menit: sinkron dicek di setiap pergantian bagian dan minimal setiap 5 menit, contact sheet per bagian dibandingkan, rekap mini benar-benar merangkum bagiannya. Tidak ada kata "babak" di naskah, teks layar, maupun daftar chapter.
10. Mode Reels: tambahan di bagian R10.

Perbaiki masalah sebelum menyerahkan file. Serahkan MP4 lewat tool pengiriman file yang tersedia. File proyek (naskah, timeline, kode scene, lembar pemeran) boleh disertakan.

Pesan serah terima singkat: hasil verifikasi (durasi, frame, resolusi, codec, loudness), sumber timing kata dan presisinya, aset user yang dipakai, apa yang dibuat otomatis, dan keterbatasan yang relevan. Mode Explainer > 60 detik: sertakan daftar bab bertimestamp (`00:00 Judul bab`) untuk chapter YouTube, dikelompokkan per bagian untuk video > 5 menit. Mode Reels: sertakan usulan caption postingan dan 3–5 tagar.

---

# Mode Reels Karakter

## R1. Naskah Reels

Struktur default (sesuaikan dengan topik):

| Bagian | Porsi durasi | Isi |
|---|---|---|
| Hook | 0–3 detik | Situasi atau pernyataan yang langsung memancing rasa ingin tahu. Judul episode muncul di sini |
| Situasi/konflik | ±20% | Perkenalkan tempat, pemeran, dan masalahnya. Boleh ada gag visual |
| Kontras atau aturan main | ±15% | "Biasanya X, hari ini Y", atau aturan interaksi dengan penonton |
| Kejutan | sekitar 55–65% durasi | Kejadian tak terduga yang melibatkan tokoh pendukung |
| Satu poin materi | ±20% | Satu gagasan saja, dirumuskan singkat dan bisa diingat |
| CTA | ±10% | Ajakan yang konkret: komen pertanyaan, follow, tunggu episode berikutnya |
| Punchline | 2–4 detik terakhir | Kalimat penutup yang lucu atau menancap, sering memanggil balik gag atau tokoh pendukung |

Pedoman:
- Kalimat sangat pendek (3–8 kata). Bahasa percakapan. Boleh interjeksi ("Eh?", "Oke.") karena memberi momen visual.
- Format serial kalau cocok: "Day N", "Episode N", "Kelas #N". Episode berikutnya disebut di CTA.
- Satu running gag per episode yang bisa dipakai lagi di episode berikutnya.
- Tulis kata yang memicu visual dalam kurung siku di naskah kerja (bukan di narasi), misalnya `[papan peserta 0 → 1]`, supaya timeline mudah disusun.

Format tampilan:

```
## Naskah Reels — [Judul episode]
Mode: Reels Karakter · 1080×1920 · ± [N] kata ≈ [N] detik suara ≈ [N] detik video

| Waktu | Narasi | Visual |
|---|---|---|
| 0–3 dtk | Hari pertama, saya bikin kelas dari nol. | Kartu judul "DAY 1", kamera mendekat ke presenter |
| ... | ... | ... |

### Pemeran
(lembar pemeran, R2)
```

## R2. Sistem pemeran

Pemeran disusun dari prompt user. Tidak ada karakter bawaan: kucing di video referensi hanya satu contoh tokoh pendukung.

**Menyusun pemeran.** Dari topik, audiens, dan nada yang diminta user:
- **Pemeran utama** (wajib di Mode Reels): presenter atau narator yang cocok dengan topik dan audiens. Contoh: dosen untuk materi kuliah, perawat untuk edukasi kesehatan, petani untuk pertanian, maskot brand untuk promosi, robot untuk topik AI. Kalau user menyebut karakter tertentu, pakai itu.
- **Tokoh pendukung** (0–2): hanya kalau melayani cerita (kejutan, kontras, running gag). Contoh: bos galak, pelanggan bingung, anak magang, hewan peliharaan, benda yang dihidupkan.
- **Nama**: pendek dan mudah diucapkan. Kalau karakter mewakili brand atau user sendiri, tanyakan namanya.
- **Pose**: daftar hanya pose yang benar-benar dipakai timeline, biasanya 2–4 per pemeran (misalnya `idle`, `tunjuk`, `kaget`, `senang`; tokoh hewan: `jalan`, `duduk`, `senang`).

Jangan membuat karakter yang meniru karakter atau maskot terkenal, orang sungguhan, atau tokoh publik. Kalau user meminta itu, tawarkan karakter orisinal dengan nuansa serupa. Jangan menulis nama tokoh atau merek terkenal di prompt gambar.

**Lembar pemeran** (tampilkan di Tahap 1):

```
| Pemeran | Peran dalam cerita | Ciri visual tetap | Pose yang dibutuhkan | Nama file |
|---|---|---|---|---|
| Adit (utama) | Konsultan presentasi, narator | Pria 30-an, kacamata hitam kotak, jas navy, kemeja putih, sepatu putih, pegang mic hitam | idle, tunjuk, kaget | karakter_adit_idle.png, ... |
| Si Oren (pendukung) | Kucing yang jadi peserta pertama | Kucing oranye loreng, mata besar | jalan, duduk, senang | karakter_oren_jalan.png, ... |
| Latar | Ruang kelas kosong | Dinding putih-biru, lantai kayu, papan tulis, satu kursi kuning, papan nama "PESERTA" | — | latar_kelas.png |
```

**Prompt gambar.** Tulis prompt dalam Bahasa Inggris (generator gambar umumnya lebih patuh), satu blok per pemeran dan per pose. Alurnya: buat satu **gambar master** dulu, lalu buat pose lain dengan gambar master sebagai referensi (fitur referensi gambar di Gemini, ChatGPT, Midjourney, Ideogram, dan sejenisnya), supaya wajah, warna, dan proporsi konsisten. Templat:

```
[GAYA] 3D toon character, stylized chibi proportions (large head, small body), soft studio lighting,
clean smooth render, high detail, full body visible head to toe, centered,
[KARAKTER] <ciri visual tetap dari lembar pemeran>,
[POSE] <pose dan ekspresi>, facing camera at a slight 3/4 angle,
[LATAR] isolated on a plain solid #00FF00 green background, no shadow on background, no text, no props except <prop pegangan>
Vertical 2:3, consistent with the reference image: same face, same outfit, same colors, same proportions.
```

Prompt latar:

```
[GAYA] same 3D toon style, stylized low-poly room, soft even lighting, clean shapes, slightly faceted walls,
[ISI] <deskripsi set dan properti>, empty scene with NO people and NO animals,
leave clear empty floor space in the lower middle for characters, eye-level camera,
vertical 9:16, very high resolution, no text, no logos.
```

Gaya visual boleh diganti sesuai permintaan user (flat 2D vector, clay, anime, pixel art). Yang penting semua pemeran dan latar memakai gaya yang sama, ditulis persis sama di setiap prompt.

**Menyiapkan gambar karakter.**
- PNG transparan dari user: langsung pakai.
- Latar warna polos (hijau #00FF00 atau warna lain yang tidak ada di karakter): chroma key dengan numpy (jarak warna di ruang RGB atau HSV), lalu erosi 1–2 piksel dan feather tepi 1 piksel untuk membuang pinggiran hijau. Periksa hasilnya di atas latar gelap dan terang.
- Latar tidak polos: coba `rembg` (`pip install --break-system-packages rembg`; modelnya diunduh saat pertama dipakai). Kalau gagal, minta user generate ulang dengan latar polos. Jangan menjanjikan hasil cut-out yang tidak bisa dibuat.
- Samakan skala antar pose dengan mengukur tinggi bounding box non-transparan, dan jangkarkan semua pose di titik kaki yang sama supaya karakter tidak "meloncat" saat ganti pose.

**Tanpa gambar karakter.** Tawarkan dua pilihan: (a) karakter flat sederhana buatan kode (kepala bulat, badan rounded rectangle, mata titik, mulut garis, warna sesuai pemeran), atau (b) Reels tanpa karakter (set, UI, dan caption saja). Sebutkan bahwa hasil (a) jauh lebih sederhana dari karakter 3D hasil generator gambar.

## R3. Animasi boneka (puppet)

Karakter adalah gambar diam yang dihidupkan lewat transformasi. Ini bukan animasi 3D dan bukan lip-sync sungguhan; katakan begitu ke user kalau ditanya.

- **Napas (idle)**: skala vertikal 1–1,5% dengan jangkar di kaki, siklus 3–4 detik. Fase berbeda antar pemeran.
- **Goyangan**: rotasi ±0,8° dan geser horizontal ±4 px, siklus 5–7 detik.
- **Bicara**: kalau ada varian mulut, pilih sprite mulut per frame dari energi voiceover (RMS per 1/30 detik, dihaluskan 2–3 frame; di atas ambang → mulut buka). Tanpa varian mulut, beri anggukan kecil (rotasi kepala tidak bisa dipisah, jadi pakai skala 0,5% + geser 2 px) pada suku kata bertekanan. Jangan menggerakkan mulut tokoh yang tidak sedang berbicara.
- **Ganti pose**: tepat di kata pemicu, dengan squash 4% dan settle 0,15 detik, atau dengan potongan kamera.
- **Masuk/keluar**: jalan = translasi + bob vertikal 6–10 px per langkah (±0,35 detik per langkah); muncul = pop skala 0 → 1,08 → 1 dalam 0,3 detik; keluar = geser cepat dengan motion blur.
- **Reaksi**: lonjakan kecil (geser vertikal −20 px lalu kembali 0,25 detik) saat kaget; tanda "?" atau "!" yang memantul di atas kepala.
- **Bayangan**: elips gelap transparan (opasitas 20–30%) di bawah kaki, mengecil saat karakter melompat.
- **Ekspresi tokoh pendukung**: ganti sprite (`duduk` → `senang`) di punchline atau momen pujian.

## R4. Set latar dan kamera virtual

**Koordinat dunia.** Latar besar adalah "dunia". Semua yang ada di dalam adegan (properti, pemeran, teks diegetik) diletakkan dalam koordinat dunia dan ikut bergerak bersama kamera. UI layar (badge, kartu, caption, progress bar) diletakkan dalam koordinat layar dan tidak ikut kamera.

**Hotspot.** Tandai objek penting di latar dalam JSON: `{"papan_tulis": [x, y, w, h], "kursi": [...], "papan_peserta": [...], "lantai_kiri": [x, y]}`. Hotspot dipakai sebagai target kamera, posisi pemeran, dan area teks diegetik. Tentukan dengan melihat gambar latar (ekstrak dan lihat langsung), bukan menebak.

**Gerak kamera.** Kamera = (pusat x, pusat y, zoom). Keyframe dengan easing ease-in-out:
- **Push-in pelan**: zoom naik 5–15% selama satu kalimat. Dipakai di hook dan momen serius.
- **Pan ke objek**: 0,6–1,0 detik ke hotspot saat objek disebut di narasi.
- **Whip**: ≤ 0,3 detik dengan motion blur (rata-rata 5–8 sub-frame). Dipakai untuk kejutan dan pergantian topik.
- **Punch-in**: lonjakan zoom 8–12% dalam 3 frame pada kata kunci, lalu settle.
- **Drift**: kamera tidak pernah benar-benar diam lebih dari ±3 detik; beri drift halus 1–2%.
- **Potongan keras**: boleh, dan bagus untuk reaksi (close-up tokoh). Satu potongan atau gerak besar tiap 3–5 detik.

**Efek kamera.**
- **Fokus ke UI**: saat kartu besar tampil, latar diblur (Gaussian 12–20 px pada 1080p) dan digelapkan 25–35%, dengan transisi 0,3 detik.
- **Spotlight**: vignette gelap 70–80% dengan lingkaran cahaya hangat di satu hotspot, untuk momen dramatis atau sepi.
- **Kilatan putih**: 4–6 frame, hanya untuk momen "pengumuman" (stempel, pembukaan sesi).

**Performa.** Latar besar di-resize sekali di `setup()` ke 2–3 tingkat skala (cache) dan dipotong per frame dari tingkat yang paling dekat. Blur latar dihitung pada versi kecil lalu di-upscale. Jangan mem-blur gambar 4K per frame.

## R5. Teks diegetik dan status

**Teks diegetik** adalah teks yang tampil di objek adegan: papan tulis, layar, papan nama, poster di dinding. Teks itu ikut gerak kamera dan terpotong oleh tepi objeknya.
- **Efek ketik** sinkron per kata dari timing kata. Huruf muncul berurutan dalam rentang waktu kata itu diucapkan.
- **Penekanan**: kata kunci di baris sendiri, lebih besar, berwarna aksen atau di kotak warna. Coretan (garis merah tergambar 0,25 detik) untuk konsep yang dibantah.
- **Hapus**: wipe atau fade 0,3 detik sebelum isi baru masuk.
- **Label hotspot**: pill kecil di dekat objek ("PAPAN TULIS: ADA") ditambah outline tebal berwarna aksen yang tergambar di sekeliling objek.

**Status** adalah nilai yang berubah karena cerita dan harus bertahan sampai akhir video (jumlah peserta, skor, level, hari ke-N). Simpan sebagai daftar event `{"t", "kunci", "nilai"}`. Fungsi `status(kunci, t)` mengembalikan nilai event terakhir sebelum `t`, sehingga render tetap deterministik. Perubahan status selalu ditampilkan (angka berganti dengan flip atau pop dan SFX), dan setiap objek yang menampilkan status itu harus konsisten di semua adegan setelahnya.

## R6. Caption karaoke

- **Sumber**: timing kata dari Tahap 4. Teks dari naskah atau transkrip yang dikoreksi, bukan mentah dari Whisper.
- **Pengelompokan**: 1–4 kata per kelompok. Kelompok baru di tanda baca, di jeda > 0,35 detik, atau kalau lebar teks melebihi 80% lebar layar. Kalau kelompok lebih dari satu baris, maksimal dua baris.
- **Tampilan**: kata muncul satu per satu dan bertambah dalam kelompok. Kata yang sedang diucapkan ada di kotak warna aksen (radius 8–12 px, padding 0,25 em) dengan teks gelap; kata yang sudah lewat berwarna putih dengan outline gelap 5–7 px dan bayangan lembut. Font tebal sans (misalnya Montserrat atau Poppins tebal), tinggi huruf ±60–72 px pada 1080×1920.
- **Timing**: kata muncul 2 frame sebelum awal kata, kelompok hilang 0,15 detik setelah kata terakhir atau langsung diganti kelompok berikutnya. Kotak sorot berpindah antar kata dengan ease 0,08 detik.
- **Posisi**: default di 62–70% tinggi layar (di atas zona UI Instagram). Geser ke 45–55% kalau area itu tertutup kartu atau tokoh penting; jangan menabrak wajah, kartu, atau teks diegetik.
- **Penekanan**: angka dan kata kunci boleh pakai warna aksen kedua. Ejaan harus sama persis dengan naskah.
- Ekspor juga file SRT dari kelompok yang sama untuk diunggah sebagai subtitle.

## R7. Pustaka komponen UI stiker

Gaya default Mode Reels: kartu "stiker" yang tegas dan ramah. Ganti palet dengan warna brand kalau user punya.

| Token | Nilai default |
|---|---|
| Navy (outline, teks utama) | `#14234B` |
| Kuning (aksen utama, kotak sorot) | `#F5C518` |
| Krem (isi kartu) | `#FFF8E8` |
| Merah (status negatif, label peringatan) | `#E5483D` |
| Biru (aksen kedua) | `#2F6FE0` |
| Outline kartu | 5–6 px navy, radius 20–24 px |
| Bayangan | Keras, offset (0, 8) px, navy 100% atau 85% |
| Font judul/teks | Sans tebal membulat: Montserrat, Poppins, atau Fredoka tebal |
| Font label kecil | Monospace kapital, huruf renggang (DejaVu Sans Mono di sistem, atau `@fontsource/jetbrains-mono`) |
| Animasi masuk standar | Pop skala 0,6 → 1,06 → 1,0 dalam 0,3 detik (ease out back), plus fade 0,15 detik |
| Animasi keluar standar | Skala ke 0,9 + fade 0,2 detik, atau geser keluar 0,25 detik |

Komponen (masing-masing fungsi terparameterisasi):

| Komponen | Fungsi dalam cerita |
|---|---|
| Badge episode | "DAY 1" kecil di pojok kiri atas, tampil sepanjang video |
| Progress bar | Garis aksen 6–8 px di tepi atas yang memanjang sesuai `t / durasi` |
| Kartu judul | Badge di atas, judul dua baris dengan baris kedua berwarna aksen. Pembuka episode |
| Lower-third | Bar navy yang memanjang dengan nama, lalu subjudul jabatan muncul di bawahnya |
| Anotasi | Kotak putus-putus yang tergambar di sekitar objek + pill label ("MEJA? BELUM ADA") |
| Pill status | Kapsul merah/navy dengan teks monospace ("HARI INI: 0 PESERTA") |
| Kartu ikon bertumpuk | Judul kartu + 2–4 baris berikon yang masuk bergantian (aturan, langkah, manfaat) |
| Kartu tier | Kotak angka besar di kiri, label kecil + judul di kanan, ikon di ujung. Masuk satu per satu |
| Kartu status | "ABSENSI KELAS: Peserta [1]" dengan angka yang berganti (terhubung ke status R5) |
| Checklist | Item yang tercentang tepat saat katanya diucapkan, item belum tercentang berwarna pudar |
| Kuis A/B/C | Pill berlabel huruf dalam lingkaran berwarna, muncul bergantian dengan sedikit offset |
| Kartu gambar-dalam-gambar | Bingkai tebal berisi gambar atau adegan lain, latar diblur di belakangnya |
| Stempel | Teks dalam bingkai miring 6–10°, masuk dari skala 1,6 → 1,0 dengan sedikit getar, plus SFX impact |
| Kartu input komen | Kartu "TULIS DI KOMEN" dengan kolom input tiruan dan segitiga yang memantul ke bawah |
| Badge penghargaan | Bintang atau medali + label ("PESERTA TELADAN") dengan konfeti |
| Gelembung reaksi | "EH?!", "KAMU!" dalam kotak warna di dekat tokoh, pop cepat |
| Partikel | Konfeti, tumbleweed, "krik... krik...", tanda tanya melayang. Deterministik dengan seed |
| End card CTA | Kartu navy dengan dua baris rumus CTA dan pill handle akun |

Aturan:
- Maksimal satu kartu besar dan dua elemen kecil (badge, pill) di layar pada saat yang sama, ditambah caption.
- Kartu besar menempati sepertiga atas sampai setengah layar. Caption pindah posisi kalau perlu (R6).
- Jangan menulis paragraf di kartu. Satu kartu = satu ide, maksimal ±8 kata per baris.

## R8. Ritme dan gag

- Sesuatu berubah di layar tiap 1–2 detik: kata caption, kartu masuk, kamera bergerak, pose berganti.
- Potongan keras atau gerak kamera besar tiap 3–5 detik.
- Re-hook tiap 5–8 detik: kartu baru, perubahan status, atau gag.
- Tidak ada komposisi yang sama lebih dari ±4 detik.
- Gag visual dieksekusi dengan timing komedi: beri jeda 0,3–0,5 detik sebelum punchline visual, dan tahan reaksi tokoh 1 detik supaya penonton sempat tertawa.
- Energi: tinggi di hook, naik lagi di kejutan, stabil saat materi, tegas di CTA, hangat di punchline.

## R9. Audio Reels

- **Musik** berjalan terus dari awal sampai akhir dengan ducking di bawah suara (rantai `sidechaincompress` di `render-dan-verifikasi.md` bagian 6). Di jeda bicara musik terdengar jelas tetapi tidak menonjol.
- **SFX** ditempatkan di event UI dan cerita: pop (kartu, gelembung reaksi), swoosh (kartu besar, ganti topik), whoosh (whip kamera), klik (checklist, item kuis), ding (status naik, tier), impact (stempel, angka besar), riser (sebelum kejutan). SFX diletakkan 1–2 frame sebelum visualnya. Level SFX 6–12 dB di bawah puncak suara, dan jangan menumpuk SFX di atas kata kunci yang sedang diucapkan.
- Jumlah SFX secukupnya: kira-kira satu per 2–4 detik. Lebih dari itu terasa ramai.
- **Target loudness** file akhir: sekitar −14 LUFS terintegrasi, true peak ≤ −1 dBTP. Ukur dengan `ebur128` setelah mixing, lalu koreksi dengan gain linear dan `alimiter`. Jangan memakai `loudnorm` mode dinamis.
- Sebutkan ke user kalau SFX dan musik sintetis buatan sendiri.

## R10. Zona aman 9:16 dan QC tambahan

Zona aman pada 1080×1920 (UI Instagram, TikTok, dan Shorts menutup bagian tepi):
- Atas 0–200 px: hanya badge kecil dan progress bar.
- Bawah 1500–1920 px: jangan taruh teks penting atau caption.
- Kanan 960–1080 px pada ketinggian 900–1700 px: tertutup ikon like, komentar, share.
- Konten penting di dalam x 60–960, y 200–1500.

QC tambahan untuk Mode Reels:
1. Karakter konsisten di semua pose, tidak "meloncat" saat ganti pose, tepi cut-out bersih (tidak ada pinggiran hijau atau putih).
2. Caption tidak pernah menabrak kartu, wajah, atau zona UI platform. Ejaan sama dengan naskah.
3. Status (angka, hari, skor) konsisten di semua adegan setelah berubah.
4. Gerak kamera halus. Whip berblur dan tidak patah-patah. Tidak ada tepi latar yang terlihat saat kamera bergerak atau zoom keluar.
5. Tiap SFX jatuh di event yang benar (cek dengan contact sheet 0,25 detik di sekitar 5 SFX acak).
6. Loudness akhir ±1 LU dari −14 LUFS, true peak ≤ −1 dBTP.
7. Detik pertama sudah menarik (bukan layar kosong atau logo), dan frame terakhir bisa dipakai sebagai thumbnail end card.

---

## Pipeline tanpa file v2

Dipakai hanya kalau file v2 tidak ditemukan.
- **Render**: `render(t, W, H)` mengembalikan gambar PIL RGB; pipe byte RGB ke `ffmpeg -f rawvideo -pix_fmt rgb24 -s WxH -r 30 -i - -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -g 60`. Untuk video > 60 detik, render per potongan 600 frame ke file terpisah, verifikasi jumlah frame tiap potongan dengan `ffprobe -count_frames`, lalu gabung dengan concat demuxer (`-c copy`).
- **Audio**: voiceover digeser 1 detik (`adelay=1000:all=1`), di-pad dan dipotong tepat `DUR` (`apad=whole_dur=DUR,atrim=0:DUR`); musik di-loop, `volume=0.35`, di-duck dengan `sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300`, fade-out 2,5 detik; `amix` lalu `volume=2` (ffmpeg 6.x) dan `alimiter=limit=0.95`; ekspor AAC 192 kbps 48 kHz, `-t DUR`, `-movflags +faststart`.
- **Verifikasi**: durasi container, `nb_read_frames` = `DUR × 30`, 30/1 fps, codec, resolusi, `blackdetect`, `freezedetect`, `silencedetect`, `volumedetect`, dan contact sheet.

## Kejujuran soal hasil

- Jangan menyatakan video selesai kalau MP4 belum benar-benar dibuat dan diperiksa.
- Jangan menyatakan durasi terverifikasi kalau tidak diukur dari file hasil ekspor.
- Jangan menyatakan caption atau gerak mulut sinkron kalau timing berasal dari perkiraan dan belum dicek.
- Karakter dari generator gambar dianimasikan sebagai boneka 2D, bukan animasi 3D atau lip-sync sungguhan. Katakan ini kalau user berharap lebih.
- Kalau lingkungan tidak bisa me-render, jelaskan keterbatasannya, lalu serahkan yang sudah jadi (naskah, lembar pemeran, prompt gambar, timeline, kode) dengan label yang jelas.
- Kalau render berhenti di tengah, jangan menyerahkan potongan sebagai video final. Laporkan chunk yang sudah jadi dan lanjutkan, atau minta keputusan user.
- Jangan mengubah isi naskah user, menambah fakta, atau memutar makna.