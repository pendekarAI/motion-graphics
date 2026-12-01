# Panduan Visual dan Kreatif

Baca file ini sebelum membangun scene. Isinya adalah arah kreatif default. Sesuaikan dengan aset user dan topik; jangan memaksakan warna atau layout yang sama di setiap scene.

## Daftar isi
1. Membaca video referensi
2. Gaya default
3. Tipografi kinetik
4. Menganimasikan aset
5. Transisi
6. Sinkronisasi dengan voiceover
7. Musik dan mixing audio
8. Video panjang (lebih dari 60 detik)
9. Video sangat panjang (lebih dari 5 menit, sampai 20 menit)

## 1. Membaca video referensi

Referensi adalah tolok ukur kualitas, bukan cetakan. Yang diambil adalah prinsipnya: kenapa video itu enak dilihat, bukan urutan efeknya.

Perhatikan: palet warna, hierarki tipografi, cara teks dan gambar saling bertumpuk, ritme potongan, jenis transisi, penggunaan bayangan dan kedalaman, serta hubungan gerak dengan suara.

Yang dilarang: menyalin adegan satu per satu, memakai komposisi yang sama persis, menempatkan teks di posisi yang sama, atau meniru urutan animasi dan transisi frame demi frame. Tujuannya video yang orisinal dan terasa lebih rapi dari referensinya.

## 2. Gaya default (kalau tidak ada referensi)

Editorial modern, minimalis, premium, dengan eksekusi yang berani:

- Latar putih, abu muda, atau warna lain yang kontras dengan aset.
- Tipografi hitam tebal dengan hierarki yang tegas.
- Satu warna aksen terang (misalnya kuning) yang cocok dengan aset. Boleh berganti antar scene selama tetap satu keluarga warna.
- Teks besar dan ekspresif, komposisi asimetris, ruang kosong yang disengaja, lapisan yang saling menimpa.
- Gambar cut-out, ilustrasi, dan ikon menyatu dengan tata letak.
- Bayangan, kedalaman, masking, motion blur, dan skala dipakai secara terkontrol.

Hindari tampilan "slideshow": gambar statis di samping teks dengan fade-in atau slide-in yang diulang-ulang. Setiap scene punya satu ide visual sendiri, tetapi seluruh video tetap terasa satu kesatuan.

Kalau tidak ada gambar dari user, bangun visual dari bentuk geometris, ikon vektor, diagram, angka besar, garis, dan tipografi. Ini grafis buatan kode, jadi desainnya harus kuat di komposisi dan gerak.

## 3. Tipografi kinetik

Tipografi adalah elemen bercerita, bukan sekadar subtitle.

Teknik yang bisa dipakai sesuai konteks: teks muncul bersamaan dengan kata yang diucapkan, reveal dengan mask, animasi kata atau huruf bertahap, skala dengan overshoot terkontrol, animasi spasi antar huruf, teks masuk dari balik objek, clipping dan layering kreatif, penekanan lewat ketebalan, warna, atau ukuran.

Aturan:
- Pilih font modern, tebal, dan sangat terbaca. Pakai font asli lewat kode (bukan teks hasil generate gambar), sehingga huruf tidak pernah rusak atau jadi kata palsu.
- Pertahankan ejaan dan makna teks persis seperti naskah.
- Pecah teks jadi frasa pendek. Jangan menampilkan satu paragraf utuh sekaligus. Sorot hanya kata kunci.
- Pisahkan jelas tingkatan: judul, kata kunci, teks pendukung, label kecil.
- Hindari huruf besar acak, font yang sulit dibaca, dan dekorasi berlebihan.

## 4. Menganimasikan aset

Aset penting jangan dibiarkan diam kecuali memang ada momen jeda yang disengaja.

Teknik: scale in/out, gerak terarah dan rotasi halus, parallax dan lapisan kedalaman, reveal dengan mask, zoom kamera terkontrol, cropping kreatif, gerak melayang dan gerak sekunder, motion blur dan bayangan lembut, serta hubungan visual antara aset dan teks.

Variasikan teknik sesuai isi. Gunakan easing profesional (percepatan, perlambatan, overshoot, antisipasi, settling), bukan kecepatan konstan.

Boleh memotong, mengubah ukuran, memposisikan, memasking, dan menumpuk aset user selama makna dan detail pentingnya tidak hilang. Jangan memotong objek penting, jangan meregangkan gambar, jangan biarkan elemen bertabrakan canggung.

Pemotongan latar (cut-out): kalau tool pemotong latar tidak tersedia, pakai masking manual atau framing yang membuat gambar tetap menarik tanpa cut-out, dan jangan menjanjikan hasil cut-out yang tidak bisa dibuat.

## 5. Transisi

Pilihan: match cut, whip, wipe terarah, reveal dengan mask, transisi bentuk, transisi skala, transisi yang digerakkan tipografi, transisi parallax berlapis, transisi motion blur, dan elemen grafis yang berpindah antar scene.

Ini pilihan, bukan daftar centang. Pilih yang cocok dengan isi dan jaga kesatuan gaya. Sebisa mungkin hubungkan elemen visual antar scene supaya tidak terasa terputus.

Hindari glitch berlebihan, putaran acak, kilatan tanpa alasan, dan transisi yang menutupi penjelasan. Semua transisi harus muat di dalam durasi total yang sudah dihitung. Durasi video tidak boleh melar karena transisi.

## 6. Sinkronisasi dengan voiceover

Voiceover adalah acuan timing utama, sedangkan durasi total video ditetapkan di Tahap 4 SKILL.md (durasi suara + pembuka dan penutup, maksimal 1.200 detik / 20 menit).

Untuk setiap frasa penting: tampilkan teks saat kata itu diucapkan, munculkan aset saat relevan, tekankan kata kunci lewat skala/warna/bobot/posisi/gerak, berikan jeda visual singkat ketika penonton butuh waktu mencerna, dan sesuaikan kecepatan animasi dengan ritme pembicara.

Gerak harus terasa merespons suara, bukan berputar acak. Efek visual tidak boleh mengalihkan perhatian dari informasi yang dijelaskan.

## 7. Musik dan mixing audio

- Voiceover harus tetap jelas dan dominan. Turunkan musik di bawah suara (ducking) terutama saat informasi penting.
- Selaraskan beberapa transisi atau aksen animasi dengan beat bila memang pas dengan narasi.
- Efek suara dipakai hemat dan tidak bersaing dengan suara narator.
- Jangan mempercepat suara atau memotong kata demi mengejar durasi. Pertahankan ritme dan jeda asli.
- Musik fade-out halus di akhir, dan audio berakhir tepat di detik terakhir video tanpa ekor suara atau terpotong mendadak.
- Cegah clipping, distorsi, perubahan volume mendadak, dan keheningan yang tidak disengaja.

Kalau user tidak punya musik: buat musik latar sederhana yang cocok dengan gaya visual (lihat `render-dan-verifikasi.md`), dan katakan terus terang bahwa itu musik sintetis sederhana. Alternatifnya render tanpa musik dan sarankan user menambahkan musik bebas royalti.

## 8. Video panjang (lebih dari 60 detik)

Semua aturan di bagian 1–7 tetap berlaku, dan bagian ini berlaku untuk semua video di atas 60 detik, termasuk yang sampai 20 menit. Tantangan video panjang bukan membuat satu scene bagus, tetapi menjaga menit demi menit tetap menarik, konsisten, dan sama rapinya dari detik pertama sampai terakhir.

### 8.1 Sistem visual dulu, scene kemudian

Sebelum membangun scene, tetapkan sistem visual yang dipakai di seluruh video dan tulis sebagai konstanta di kode:
- Palet: warna latar, warna teks, satu warna aksen utama, dan (opsional) satu warna aksen per bab dari keluarga warna yang sama.
- Skala tipografi: ukuran judul, kata kunci, teks pendukung, label; jangan menebak ukuran per scene.
- Grid dan margin aman: posisi teks dan aset selalu mengacu ke grid yang sama.
- Bahasa gerak: kurva easing utama, durasi masuk/keluar standar (misalnya 0,4–0,6 detik), dan satu "signature move" (misalnya garis aksen yang menyapu atau bentuk yang memantul) yang muncul berulang sebagai benang merah.

Dengan sistem ini, bab ke-5 akan terlihat sama rapinya dengan bab pertama walaupun isinya berbeda.

### 8.2 Struktur bab yang terlihat

- **Hook (0–±10 detik)**: visual terkuat di seluruh video. Jangan dibuka dengan judul statis.
- **Peta isi**: tampilkan secara visual apa yang akan dibahas (misalnya 3–5 ikon atau angka yang nanti menjadi bab). Ini membuat penonton tahu video punya arah.
- **Kartu judul bab**: 1,5–2,5 detik di awal tiap bab, dengan nomor bab, judul pendek, dan warna aksen bab. Kartu ini sekaligus menjadi "napas" visual antar bab. Durasinya diambil dari jeda antar file voiceover atau dari kalimat jembatan, bukan menambah durasi video.
- **Indikator progres** (opsional tapi disarankan untuk > 2 menit): penanda kecil dan halus (misalnya titik bab di pojok, atau garis progres tipis) yang menunjukkan posisi penonton. Jangan sampai mengganggu konten.
- **Ringkasan**: kumpulkan kembali elemen visual kunci dari setiap bab (ikon, angka, kata kunci) dalam satu komposisi. Ini memberi rasa "tuntas".
- **Penutup**: visual penutup yang jelas dan tidak beku sampai frame terakhir.

### 8.3 Ritme dan variasi

- Satu scene 4–10 detik. Tidak ada visual yang benar-benar diam lebih dari ±6 detik kecuali jeda yang disengaja.
- Selingi kepadatan: scene padat informasi (diagram, angka) diikuti scene yang lebih lega (satu kata kunci besar, satu gambar dengan gerak kamera pelan).
- Variasikan jenis scene dalam tiap bab. Contoh pilihan: tipografi kinetik penuh layar, angka besar dengan counter, diagram yang terbangun bertahap, perbandingan kiri-kanan, timeline/proses, gambar user dengan parallax, daftar poin yang muncul satu per satu, kutipan atau pertanyaan besar.
- Jangan memakai jenis scene yang sama lebih dari dua kali berturut-turut. Jangan memakai transisi yang sama lebih dari dua kali berturut-turut.
- Re-hook visual kira-kira setiap 30–45 detik (sejalan dengan re-hook di naskah): perubahan skala yang tegas, pergantian warna latar, atau reveal yang mengejutkan.
- Energi berbentuk gelombang: naik di hook, stabil dan terbaca di penjelasan, naik lagi di re-hook, menenang di ringkasan, lalu penutup yang mantap.

### 8.4 Memakai aset user di video panjang

- Petakan setiap gambar user ke bab dan kalimat yang paling relevan. Kalau jumlah gambar sedikit, satu gambar boleh muncul lebih dari sekali, tetapi dengan framing, crop, atau perlakuan yang berbeda, dan hanya ketika narasi memang kembali ke topik itu.
- Bagian yang tidak punya gambar diisi grafis buatan kode yang mengikuti sistem visual yang sama, sehingga perpindahan dari gambar user ke grafis kode tidak terasa seperti dua video berbeda.

### 8.5 Musik di video panjang

- Musik yang di-loop harus disambung dengan crossfade (lihat `render-dan-verifikasi.md` bagian 6c). Sambungan yang terdengar patah sangat mengganggu di video panjang.
- Kalau memungkinkan, selaraskan pergantian bab dengan frase musik (awal bar) supaya transisi bab terasa alami.
- Ducking tetap sama ketatnya dari awal sampai akhir. Jangan biarkan musik naik di bab akhir.

### 8.6 Kesalahan khas video panjang

- Bab awal sangat rapi, bab akhir disederhanakan. Semua bab mendapat standar yang sama.
- Terlalu banyak teks di layar karena naskahnya panjang. Tetap tampilkan frasa pendek dan kata kunci, bukan transkrip.
- Setiap bab memakai template yang identik sehingga terasa berulang. Sistemnya sama, isi dan komposisinya berbeda.
- Warna aksen per bab terlalu berbeda sehingga video terasa terpecah. Tetap satu keluarga warna.

## 9. Video sangat panjang (lebih dari 5 menit, sampai 20 menit)

Semua aturan di bagian 1–8 tetap berlaku. Di durasi ini masalahnya berubah: bukan lagi "apakah scene ini bagus", tetapi "apakah penonton masih bertahan di menit ke-12" dan "apakah menit ke-18 masih sama rapinya dengan menit pertama". Video 20 menit berisi kira-kira 150–250 scene, jadi kualitas lahir dari sistem, bukan dari mendesain tiap scene dari nol.

### 9.1 Babak sebagai unit desain

- Bagi video menjadi 2–4 babak (3–6 menit per babak), sejalan dengan struktur naskah.
- Setiap babak punya identitas ringan di dalam sistem visual yang sama: misalnya warna aksen babak (tetap satu keluarga warna), motif latar yang sedikit berbeda, atau satu jenis scene "andalan" babak itu. Penonton harus merasa masuk ke bagian baru, bukan menonton video lain.
- **Kartu babak** (3–4 detik) lebih tegas dari kartu bab: nomor babak, judul, dan peta isi mini yang menyorot posisi saat ini. Durasinya diambil dari jeda atau kalimat pembuka babak di voiceover.
- **Rekap mini** di akhir tiap babak: kumpulkan 2–4 elemen visual kunci babak itu dalam satu komposisi. Ini memberi penonton titik istirahat dan rasa kemajuan.
- **Indikator progres wajib** untuk video > 5 menit: penanda halus di pojok yang menunjukkan babak dan bab saat ini.

### 9.2 Pustaka scene, bukan scene satu per satu

- Bangun 8–12 jenis scene sebagai fungsi terparameterisasi (teks, warna, gambar, durasi, arah gerak) yang semuanya memakai sistem visual yang sama. Contoh: tipografi kinetik penuh layar, angka besar dengan counter, diagram yang terbangun bertahap, perbandingan kiri-kanan, timeline/proses, gambar user dengan parallax, daftar poin, kutipan/pertanyaan besar, studi kasus (kartu dengan beberapa data), mini-kuis (pertanyaan, jeda, jawaban).
- Setiap jenis scene punya 2–3 varian komposisi (misalnya teks kiri/kanan/tengah, diagram horizontal/vertikal) supaya pemakaian berulang tidak terlihat identik.
- Atur rotasi: dalam satu babak, satu jenis scene tidak dipakai lebih dari ±25% dari total scene babak itu, tidak lebih dari dua kali berturut-turut, dan varian komposisinya berganti.
- Pertahankan 2–3 momen "hero" per babak, yaitu scene yang dikerjakan lebih khusus (animasi lebih kaya, komposisi unik), biasanya di hook babak, re-hook utama, dan rekap. Momen ini yang membuat video terasa digarap, bukan hasil template.

### 9.3 Menjaga perhatian 10–20 menit

- Re-hook tetap setiap 30–45 detik. Selain itu, satu "pattern interrupt" per babak (sejalan dengan naskah): pergantian latar yang tegas, scene mini-kuis, studi kasus, atau perubahan tempo musik.
- Variasikan kepadatan dalam skala babak: babak yang berat secara konsep diberi lebih banyak scene lega dan diagram bertahap; babak yang ringan boleh lebih cepat dan padat.
- Energi tidak boleh terus menurun. Pola yang baik: tinggi di hook, stabil di babak 1, naik di awal babak 2 (pattern interrupt), stabil, naik lagi di babak terakhir, menenang di ringkasan, mantap di penutup.

### 9.4 Konsistensi di menit akhir

- Tulis semua konstanta sistem visual (palet, skala tipografi, grid, easing, durasi masuk/keluar) di satu modul bersama yang dipakai semua babak. Jangan menyalin angka ke tiap file babak.
- Sebelum render penuh, buat contact sheet dari render uji setiap babak dan letakkan berdampingan. Kalau babak terakhir terlihat lebih sederhana atau lebih padat teks, perbaiki dulu.
- Kalau gambar user habis di babak awal, jangan biarkan babak akhir menjadi teks semua. Rencanakan distribusi gambar ke seluruh babak sejak Tahap 5.

### 9.5 Musik di video sangat panjang

- Satu track yang diulang 8–15 kali akan terasa melelahkan walaupun disambung dengan crossfade. Kalau user memberi 2–3 track, pakai satu track per babak dengan crossfade 3–4 detik di pergantian babak, tepat di kartu babak.
- Kalau hanya ada satu track, variasikan dengan bagian musik yang berbeda (mulai dari offset berbeda per babak) atau turunkan volumenya sedikit lebih rendah di babak penjelasan berat.
- Musik sintetis buatan sendiri: variasikan progresi akor dan intensitas per babak, tetap satu tangga nada dan satu tempo.

