# Naskah / cue sheet — rezkym-intro-v2 (30 detik, TANPA VO)

Composition: `compositions/rezkym-intro-v2.html` · 1920×1080 · 60 fps · 1800 frame.
Tidak ada voiceover. Suara = SFX + BGM instrumental, disintesis lokal oleh
`scripts/synth-intro-v2-audio.py` (numpy, seed tetap, tanpa sampel pihak ketiga).

## Teks yang tampil di layar
| Waktu | Teks |
|---|---|
| 0.0–4.4 | "Rezky Maulana." · "17-year-old student building real systems through vibecoding and AI-assisted workflows." · "Product & Systems Architect (AI-Assisted Development)" · See projects / Get in touch |
| 4.4–6.5 | "Selected work" · "All projects →" |
| 6.7–13.0 | AEGIS · SMAN2BT · RAS · Starprint · KupuOS (judul, tag, deskripsi, tautan) |
| 13.0–16.8 | "81 contributions in the last year" · "Created 47 commits in 5 repositories" |
| 16.8–25.5 | tabs GitHub, RezkyFLura, 3 followers · 1 following, rezkym.page.gd, 4 pinned repo |
| 25.5–30.0 | "Get in Touch." · paragraf · Elsewhere (Telegram, Email, GitHub, GitHub 2, X) · Send a message |

## Cue SFX (frame / detik)
| Frame | Detik | File | Volume |
|---|---|---|---|
| 166 | 2.77 | `intro2-toggle.wav` | 0.45 |
| 170 | 2.83 | `intro2-flip.wav` | 0.55 |
| 214 | 3.57 | `intro2-flip-land.wav` | 0.50 |
| 334 | 5.57 | `intro2-click-soft.wav` | 0.40 |
| 338 | 5.63 | `intro2-scroll.wav` | 0.45 |
| 404, 486, 560, 646, 720 | 6.73, 8.10, 9.33, 10.77, 12.00 | `intro2-swipe.wav` | 0.30 |
| 432, 506, 582, 666, 742 | 7.20, 8.43, 9.70, 11.10, 12.37 | `intro2-card-land.wav` | 0.35 |
| 782 | 13.03 | `intro2-cut.wav` | 0.45 |
| 800 | 13.33 | `intro2-count.wav` | 0.40 |
| 836 | 13.93 | `intro2-cells.wav` | 0.30 |
| 1048 | 17.47 | `intro2-pullback.wav` | 0.40 |
| 1172 | 19.53 | `intro2-pins.wav` | 0.35 |
| 1288 | 21.47 | `intro2-pin-push.wav` | 0.50 |
| 1530 | 25.50 | `intro2-contact-land.wav` | 0.45 |
| 1594 | 26.57 | `intro2-email-click.wav` | 0.45 |
| 1608 | 26.80 | `intro2-chime.wav` | 0.40 |

## BGM
`assets/audio/bgm/intro-v2-bgm.mp3` — 80 bpm, 10 bar, Am7–Fmaj7–Cmaj7–G6–Am7,
pad + pluck + sub, 30.024 detik, fade in 1.2 s / fade out 2.4 s, volume 0.55.

## Catatan
- Semua durasi audio diukur `ffprobe`, bukan diperkirakan.
- Ganti SFX/BGM cukup dengan menaruh file baru di `assets/audio/` lalu mengubah `src`
  pada tag `<audio class="clip">`; `data-start` = frame / 60.
