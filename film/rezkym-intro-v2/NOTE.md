# NOTE — rezkym-intro-v2

## Ide
Satu halaman portofolio, dua tema. Kursor menekan tombol tema, seluruh lembar halaman
berputar 3D dari muka gelap ke muka terang, kamera ikut mundur lalu maju lagi. Setelah itu
kamera menyusuri 5 kartu karya nyata, membuktikan angka di GitHub, dan berhenti di kontak
dengan alamat email yang berubah ungu karena diklik.

Kenapa ini menang: bukti pertama bukan tulisan "saya bisa bikin web", tapi perilaku
halaman itu sendiri. Efek flip tidak bisa ditempel sebagai screenshot.

## Apa yang dibeli tiap babak
- **0–4.4 s (gelap → flip → terang):** identitas + kemampuan. Dua tema dalam satu gerak.
- **4.4–13.0 s (5 kartu):** bukti karya. Tiap kartu dapat 50–64 frame (0.8–1.1 s), cukup
  dibaca judul + satu baris deskripsi, tidak cukup untuk bosan.
- **13.0–25.5 s (GitHub):** bukti pihak ketiga. 81 kontribusi, 47 commit di 5 repo,
  4 pinned repo — angka yang tidak bisa dikarang.
- **25.5–30 s (kontak):** ajakan. Email diklik, bukan sekadar ditulis; tahan 0.9 s supaya
  penonton sempat membaca alamatnya.

## Asli vs dibangun ulang (jujur)
| Bagian | Status |
|---|---|
| Hero, nav, 5 kartu karya, halaman kontak | **dibangun ulang sebagai HTML** dari tangkapan `assets/images/site/*.png` |
| Tema terang | tema kedua situs yang nyata (toggle matahari/bulan di nav) |
| Kartu KupuOS di "Selected work" | dari halaman `/projects`; tangkapan home-light dibuat sebelum KupuOS ada, jadi grid film = judul home + 5 kartu projects. Dinyatakan, bukan disembunyikan |
| Halaman kontak | tangkapan asli mode **gelap**; di film ditampilkan mode terang sebagai lanjutan flip |
| Profil GitHub | dibangun ulang dari `assets/images/gh/github-profile.png`; matriks kontribusi 53×7 disalin dari piksel asli (13 hari aktif, 4 tingkat warna asli), angka 81 / 47 / 5 / 4 pin nyata |
| Avatar | `assets/images/gh/avatar.png` (tangkapan asli) |
| Angka & teks | disalin dari tangkapan, termasuk typo asli `@rezkyflura` dan URL huruf kecil `github.com/rezkymaulanaidh` di baris "GitHub 2" |

Tidak ada VO. SFX + BGM disintesis lokal (`scripts/synth-intro-v2-audio.py`, numpy,
seed tetap), lisensi bersih, tanpa sampel pihak ketiga.

## Gerbang (angka dari alat, bukan klaim)
- **G0 look.py:** diisi setelah render CI (durasi, audio tidak senyap, frame bergerak).
- **G1 teks bukti:** deskripsi kartu 27 px × skala 1.62 = **43.7 px**; email 31 px × 1.41 =
  **43.7 px**; heading GitHub 44 px × 1.88 = **82 px**. Ambang 43.2 px pada 1080.
- **G2 bukan frame datar:** gerak kamera kontinu; tidak ada >3 frame identik.
- **G3 tahan akhir:** 1746–1800 = **0.9 s** (batas 0.6–1.4 s). Shot terakhir 270 frame =
  **15%** dari film (batas 25%).
- **G4 satu hero per frame:** flip, grafik, pin, email — berurutan, tidak pernah bersamaan.
- **G5 lint page-chrome:** `lint.mjs` **gate PASS, failed []**; hanya WARN V3 (status dot
  di nav) dan V4 (teks zinc di nav/body) yang keduanya bagian dari desain situs asli.
  `hyperframes lint --include-unmounted`: **0 error, 9 warning** (ukuran file, kepadatan
  timeline, media duplikat di composition lama yang sudah diarsipkan).

## Satu kalimat per frame kunci
- 0.8 s: nav dan nama besar di halaman gelap, ungu di titik akhir nama.
- 3.1 s: halaman nyaris tegak lurus, hanya seberkas lembar dan cahaya ungu.
- 3.4 s: muka terang mendarat, seluruh halaman muat di layar.
- 7.4 s: kartu AEGIS memenuhi layar, deskripsi terbaca.
- 12.9 s: kartu KupuOS dengan sudut bawah halaman dan studio gelap di bawahnya.
- 13.6 s: grafik kontribusi GitHub, angka naik ke 81.
- 17.8 s: seluruh profil GitHub: avatar, 4 pin, grafik, aktivitas.
- 20.5 s: empat kartu pinned membesar.
- 25.5 s: satu kartu pin memenuhi layar.
- 26.9 s: halaman kontak terang, email sudah ungu.
- 29.6 s: frame akhir tenang, email tetap terbaca.

## Yang masih bisa lebih baik
- Grid "Selected work" idealnya 5 kartu dari satu tangkapan halaman yang sama.
- Kartu KupuOS punya ruang kosong di tengah (deskripsi pendek) — bisa diisi screenshot OS.
- Halaman kontak dipotong di tepi kanan/bawah pada skala 1.41; disengaja agar teks cukup besar,
  tapi versi berikutnya bisa memakai komposisi dua kolom yang lebih rapat.
