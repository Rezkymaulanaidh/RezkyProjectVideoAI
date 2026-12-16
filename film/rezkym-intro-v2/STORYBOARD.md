# STORYBOARD — rezkym-intro-v2 ("One page, two worlds")

30 detik · 1920×1080 · 60 fps · 1800 frame · tanpa VO · SFX + BGM disintesis lokal.
Render: GitHub Actions (`hyperframes render -c compositions/rezkym-intro-v2.html`).

## PAGE (apa yang dijual)
Situs portofolio Rezky Maulana. Satu halaman, dua tema (gelap/terang), isi nyata:
hero, "Selected work" (AEGIS, SMAN2BT, RAS, Starprint, KupuOS), profil GitHub
(81 kontribusi, 47 commit di 5 repo, 4 pinned repo), halaman kontak.

## IDEA — kenapa ini bukan video portofolio biasa
Portofolio biasanya direkam dengan scroll. Di sini **halamannya sendiri yang berputar**:
kursor menekan tombol tema, lalu seluruh lembar halaman berputar 3D dari muka gelap ke
muka terang. Tema terang bukan efek — itu tema kedua situs yang benar-benar ada.
Satu klik = dua dunia. Itulah bukti pertama: situs ini punya sistem, bukan template.

Uji cover: kalau thumbnail diambil di 3.1 s (halaman nyaris tegak lurus, cahaya ungu
menyembur), tidak ada video portofolio lain yang berbentuk begitu.
Uji pesaing: pesaing bisa meniru kartu dan screenshot; mereka tidak bisa meniru
"halaman yang sama berputar sambil kameranya mundur".

## FILM SHAPE (4 babak)
| Babak | Frame | Detik | Peran |
|---|---|---|---|
| 1. Gelap | 0–262 | 0–4.37 | hook + hero moment (flip) |
| 2. Karya | 262–782 | 4.37–13.03 | 5 kartu nyata, kamera masuk tiap kartu |
| 3. Bukti | 782–1530 | 13.03–25.5 | GitHub: grafik kontribusi, seluruh profil, pin |
| 4. Ajakan | 1530–1800 | 25.5–30 | kontak, email diklik, tahan 0.9 s |

## BEAT TABLE
| # | Frame | Picture | Copy di layar | Kamera / gerak | Bunyi |
|---|---|---|---|---|---|
| 1 | 0–44 | slab gelap, nav masuk | "Rezky.M" + Home/About/Projects/Blog/Product/Contact/Login | cam1 s 1.24→1.27 | BGM masuk |
| 2 | 2–90 | kata per kata naik | "Rezky Maulana." (dot ungu) | s→1.30 | — |
| 3 | 28–90 | subjudul, peran, 2 tombol | "17-year-old student building real systems…" / "Product & Systems Architect" / See projects · Get in touch | — | — |
| 4 | 80–166 | kursor masuk dari kanan bawah ke toggle | — | kursor slab (1501,66) | toggle 166 |
| 5 | 170–214 | **HERO MOMENT**: seluruh slab rotateY 0→184→180, kamera mundur ke s 0.70, cahaya ungu menyembur dari balik halaman | — | cam1 1.30→0.70→0.76 | flip 170, land 214 |
| 6 | 214–262 | muka terang mendarat, kamera maju lagi | hero terang | s→1.27 | — |
| 7 | 252–334 | kursor ke "See projects", klik | — | kursor (442,744) | klik 334 |
| 8 | 336–388 | halaman discroll ke "Selected work" | "Selected work" / "All projects →" | scroll 0→−740, cam 1.30→0.94 | scroll 338 |
| 9 | 404–486 | kartu AEGIS penuh layar | AEGIS · Python/Cybersecurity/Vibecode · deskripsi · github.com/Rezkymaulanaidh | s 1.62 | swipe 404, land 432 |
| 10 | 506–560 | kartu SMAN2BT | SMAN2BT · School/SoloDev/Vibecode · "bukan situs resmi" | pan 486 | swipe 486, land 506 |
| 11 | 582–646 | kartu RAS | RAS · agent skill/ai/llm/harness · 4 tier, 100 poin, 10 hard fail | pan + scroll ke baris 2 | swipe 560, land 582 |
| 12 | 666–720 | kartu Starprint | Starprint · IT · pipeline YouTube | pan 646 | swipe 646, land 666 |
| 13 | 742–782 | kartu KupuOS + sudut bawah halaman + studio | KupuOS · OS/Linux · Debian 13 + IceWM + AI Rust | pan + scroll | swipe 720, land 742 |
| 14 | 782–1010 | cut ke GitHub; grafik kontribusi nyata, 13 sel menyala | "81 contributions in the last year" | cam2 s 1.94, center grafik | cut 782, count 800, cells 836 |
| 15 | 1010–1120 | kamera mundur: seluruh profil GitHub | tabs Overview/Repositories 5/…/Stars 10 · RezkyFLura · 3 followers · rezkym.page.gd · 4 pinned | s→0.94 | pullback 1048 |
| 16 | 1120–1288 | masuk ke 4 pinned repo | rezky-agent-skill ★4 · AEGIS ★2 · sman2bt ★2 · KupuOS ★2 | s→1.50 | pins 1172 |
| 17 | 1288–1530 | satu kartu pin memenuhi layar | rezky-agent-skill + deskripsi + Python ★4 | s→3.04 | pin-push 1288 |
| 18 | 1530–1700 | cut ke kontak terang | "Get in Touch." · paragraf · Elsewhere (Telegram, Email, GitHub, GitHub 2, X) · Send a message | cam3 s 1.30→1.41 | contact-land 1530 |
| 19 | 1590–1640 | kursor klik baris Email; email jadi ungu, baris menyala, titik judul berdenyut | rezkymaulanaofc@protonmail.com | kursor (585,627) | klik 1594, chime 1608 |
| 20 | 1746–1800 | tahan akhir tenang | frame kontak utuh | kamera diam | BGM fade out |

## HERO MOMENT
Frame 170–214: `#slab` `rotationY 0 → 184 → 180`, `rotationX` 0→6→0, `y` −22 px,
`#spill` opacity 0→0.95→0.55, kamera `#cam1` 1.30→0.70→0.76 lalu balik 1.27.
Satu-satunya gerak besar di film; semua babak lain tenang.

## SUMBER GAMBAR (jujur)
- Tampilan situs: dibangun ulang sebagai HTML dari tangkapan `assets/images/site/*.png`
  (home-dark, home-light, projects, contact). Bukan screenshot ditempel.
- Tema terang = tema kedua situs yang nyata (tombol matahari/bulan ada di nav).
- Grid "Selected work": judul dari home-light, kartu KupuOS dari halaman projects
  (tangkapan home-light dibuat sebelum KupuOS ada). Dinyatakan di NOTE.md.
- Kontak: dibangun dari tangkapan `/contact` mode gelap; di film ditampilkan mode terang
  sebagai lanjutan flip.
- GitHub: dibangun ulang dari `assets/images/gh/github-profile.png`; matriks kontribusi
  53×7 disalin dari piksel asli (13 hari aktif, skala warna asli), angka 81 / 47 / 5 nyata.

## G1 / G3 / G4 (diverifikasi di `look/sheet.jpg` setelah render CI)
- G1 teks bukti ≥ 43.2 px: kartu s 1.62 → deskripsi 27×1.62 = 43.7 px; email 31×1.41 = 43.7 px;
  heading GitHub 44×1.88 = 82 px. Kartu mengisi ~63% lebar, dipotong tepi frame saat push.
- G3 tahan akhir 0.9 s (1746–1800) di dalam 0.6–1.4 s; shot terakhir 270 frame = 15% < 25%.
- G4 satu hero per frame: flip (5), grafik (14), pin (17), email (19) — tidak pernah bersamaan.
