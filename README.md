# Motion Graphics by Megabagus

**Dari topik dan voiceover menjadi video motion graphics yang sudah jadi.** Claude menulis naskah, menawarkan aset, menyinkronkan semuanya, me-render MP4 lewat kode, lalu memeriksa file hasilnya.

Durasi mengikuti voiceover, sampai 20 menit, 30 fps, H.264 + AAC.

## Dua mode

| | Explainer (default) | Reels Karakter |
|---|---|---|
| Untuk | Video explainer, kinetic typography, materi kelas | Reels, TikTok, Shorts bergaya cerita |
| Ukuran | 1920×1080 atau mengikuti permintaan | 1080×1920 |
| Durasi | Sampai 20 menit | 15–90 detik ideal, maksimal 3 menit |
| Isi | Hook, peta isi, bab, ringkasan, penutup | Pemeran, set latar dengan kamera virtual, caption karaoke, UI stiker, SFX |

## Cara kerjanya

1. **Sebut topiknya**, durasi, dan gaya yang diinginkan.
2. **Setujui naskah**, lalu unggah voiceover, gambar, atau musik kalau ada.
3. **Terima MP4** beserta hasil verifikasinya.

```text
Buat video motion graphics 2 menit tentang apa itu Machine Learning untuk peserta pelatihan pemula.
```

> Buat Reels 45 detik, serial "Day 1", tentang membuat kelas dari nol. Pemeran utamanya seorang trainer.

Karakter dari generator gambar dianimasikan sebagai boneka 2D, bukan animasi 3D atau lip-sync sungguhan.

## Install

Di terminal:

```sh
claude plugin marketplace add pendekarAI/motion-graphics
claude plugin install motion-graphics-by-megabagus-v3@megabagus-motion-graphics
```

Repo ini publik, jadi siapa pun bisa langsung memasangnya tanpa perlu diberi akses GitHub terlebih dulu.

### Update atau uninstall

```sh
claude plugin marketplace update megabagus-motion-graphics && claude plugin update motion-graphics-by-megabagus-v3@megabagus-motion-graphics
```

```sh
claude plugin uninstall motion-graphics-by-megabagus-v3@megabagus-motion-graphics
```

## Sebelum mulai

- Dibutuhkan **Python 3** (dengan Pillow dan numpy) serta **ffmpeg**.
- **faster-whisper** disarankan untuk timing per kata; tanpanya timing hanya perkiraan.
- Voiceover disediakan sendiri (rekaman atau suara AI) kalau di lingkungan Anda tidak ada text-to-speech.
- Video panjang butuh waktu render lama dan banyak token.

## Isi repo

| Lokasi | Isi |
|---|---|
| [`SKILL.md`](plugin/skills/motion-graphics-by-megabagus-v3/SKILL.md) | Alur kerja utama dan Mode Reels |
| [`references/`](plugin/skills/motion-graphics-by-megabagus-v3/references) | Pedoman Explainer, panduan visual, render dan verifikasi, caption |
| [`scripts/`](plugin/skills/motion-graphics-by-megabagus-v3/scripts) | Render per chunk, penyiapan voiceover, pembuat SFX |
| [`assets/fonts/`](plugin/skills/motion-graphics-by-megabagus-v3/assets/fonts) | Font OFL untuk teks di video |

---

Dikembangkan oleh **Mega Bagus Herlambang** · [megabagus.id](https://megabagus.id) · [github.com/pendekarAI](https://github.com/pendekarAI)

<sub>**Lisensi.** Hanya untuk pemakaian non-komersial, termasuk video yang dibuat dengannya. Kode: PolyForm Noncommercial 1.0.0. Panduan: CC BY-NC 4.0. Font: SIL OFL 1.1. Pemakaian komersial perlu izin tertulis. Detail di [LICENSE](LICENSE).</sub>
