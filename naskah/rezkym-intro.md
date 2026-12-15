# Naskah VO — rezkym-intro

- Composition: `compositions/rezkym-intro.html`
- Durasi video: **48 detik**, 1920×1080, 60fps
- Gaya VO: bahasa campur Indonesia–Inggris, santai, personal. ±150 kata/menit (±2,5 kata/detik).
- Nama file VO: `assets/audio/vo/rezkym-intro.wav` (satu file penuh 48 dtk; kalau mau per segmen, pakai `rezkym-intro-1.wav` … `-6.wav` lalu kabari saya)

## Segmen & VO

| # | Waktu | Visual | VO (dibaca persis) |
|---|---|---|---|
| 1 | 0:00 – 0:07.4 | **Dark mode.** Brand intro: "Rezky Maulana.", 6 kartu screenshot situs melayang 3D di belakang, chip role, URL kecil. | "Halo, aku Rezky Maulana — tujuh belas tahun, dan aku bangun sistem nyata lewat vibecoding." |
| 2 | 0:07.4 – 0:11.0 | Mock browser 3D menampilkan `rezkym.page.gd` versi gelap, halaman di-scroll. | "Ini rezkym.page.gd — portofolio yang aku bangun sendiri, jalan di shared hosting gratis." |
| 2 | 0:11.0 – 0:17.2 | **Flip ke light mode.** Wipe lingkaran dari tombol tema, halaman & chrome berubah putih, versi terang ter-scroll. | "Dan seperti situsnya, ada dark mode... dan light mode." |
| 3 | 0:17.2 – 0:26.6 | Light mode. Judul "Projects." dan 5 kartu proyek tersusun kipas 3D: AEGIS, SMAN2BT, RAS, Starprint, KupuOS. | "AEGIS, engine enkripsi offline satu file Python. RAS, quality gate untuk AI agent. KupuOS, sistem operasi eksperimental untuk laptop lama." |
| 4 | 0:26.6 – 0:31.0 | Light mode. Judul "Fast & light, everywhere." dengan 4 kartu halaman About / Product / Blog / Contact meluncur 3D. | "Ada about, product, blog, contact — semuanya cepat dan ringan." |
| 5 | 0:31.0 – 0:39.8 | **Flip balik ke dark mode.** Profil GitHub: avatar, nama RezkyFLura, `@Rezkymaulanaidh`, stat 5 repos / 18 stars / 81 contributions, 5 repo masuk satu per satu. | "Dan ya, lihat GitHub-ku di Rezkymaulanaidh. Lima repo: Rust, Python, JavaScript. Total delapan belas bintang." |
| 6 | 0:39.8 – 0:48.0 | Dark finale: lantai grid 3D bergerak, URL `rezkym.page.gd` muncul per huruf, cursor berkedip, chip kontak. | "Butuh sistem yang benar-benar jalan? Kunjungi rezkym.page.gd. Terima kasih sudah mampir." |

## Audio yang perlu kamu siapkan (semua diunggah manual)

| File | Waktu pakai | Keterangan | Status |
|---|---|---|---|
| `assets/audio/vo/rezkym-intro.wav` | 0:00 – 0:48 | VO utama sesuai tabel di atas. WAV 48 kHz. | ⬜ belum ada |
| `assets/audio/sfx/riser-intro.wav` | 0:00 – 0:02.5 | Riser halus untuk intro brand | ⬜ belum ada |
| `assets/audio/sfx/whoosh-scene-1.wav` | 0:05.8 | Whoosh transisi S1 → S2 | ⬜ belum ada |
| `assets/audio/sfx/swoosh-light.wav` | 0:11.0 | Suara "switch + whoosh" untuk flip ke light mode | ⬜ belum ada |
| `assets/audio/sfx/whoosh-cards.wav` | 0:17.2 | Whoosh saat kartu proyek masuk | ⬜ belum ada |
| `assets/audio/sfx/whoosh-pages.wav` | 0:26.2 | Whoosh saat rail halaman masuk | ⬜ belum ada |
| `assets/audio/sfx/switch-dark.wav` | 0:30.9 | Suara switch untuk flip balik ke dark mode | ⬜ belum ada |
| `assets/audio/sfx/impact-url.wav` | 0:40.1 | Impact/boom pendek saat URL finale muncul | ⬜ belum ada |
| `assets/audio/sfx/sparkle-end.wav` | 0:41.2 | Sparkle halus penutup | ⬜ belum ada |
| `assets/audio/bgm/rezkym-theme.mp3` | 0:00 – 0:48 | Musik latar, volume ± 0,12 | ⬜ belum ada |

Selama file di atas belum ada, composition **tidak merujuk audio apa pun** — MP4 hasil render masih bisu dan itu disengaja.

Setelah kamu taruh file audionya, saya akan `ffprobe` durasinya, pasang `<audio>` dengan cue di atas, lalu push ulang untuk render final bersuara.
