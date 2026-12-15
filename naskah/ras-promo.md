# Naskah VO — Rezky Agent Skill (ras-promo)

- Composition: `compositions/ras-promo.html`
- Orientasi: **portrait 1080×1920 (9:16)**, 60fps — cocok Reels / TikTok / Shorts
- Gaya visual: **GitHub UI dark** (`#0d1117` / `#161b22` / border `#30363d`, aksen biru `#58a6ff`, hijau `#3fb950`, ungu `#a371f7`, oranye `#d29922`)
- Gaya VO: santai, campur Indonesia–Inggris, ritme ±2,8 kata/detik
- **Durasi final ditentukan setelah VO dikirim.** Perkiraan sekarang: **±60 detik**, 169 kata, 8 adegan.
- Nama file yang disiapkan: `assets/audio/vo/ras-promo.wav` (satu file ±60 dtk) atau per segmen `ras-promo-1.wav` … `-8.wav`.

## Naskah VO + teks caption (per adegan)

| # | Waktu (perkiraan) | Visual | VO (dibaca persis) | Caption di layar |
|---|---|---|---|---|
| 1 | 0:00 – 0:04.0 | **Hook** — gelap GitHub. 4 kartu dokumen melayang 3D (paper, deck, spreadsheet, code). Lalu "TAPI LAYAK DIKIRIM?" merah dengan tanda tanya raksasa. | AI bisa bikin dokumen dalam tiga menit. Tapi layak dikirim? | `AI bisa bikin dokumen dalam 3 menit.` → `Tapi… layak dikirim?` |
| 2 | 0:04.0 – 0:11.6 | **4 cara AI gagal** — grid 2×2 kartu error merah: sitasi kebalik, kolom salah, file rusak, sumber lemah. | Sitasi ada, isinya kebalik. Angka nyambung ke kolom salah. File nggak bisa dibuka. Dan paragraf paling pede cuma punya satu sumber lemah. | `Sitasi ada, isinya kebalik.` → `Angka nyambung ke kolom salah.` → `File nggak bisa dibuka.` → `Paragraf pede, satu sumber lemah.` |
| 3 | 0:11.6 – 0:19.1 | **Reveal** — logo octocat GitHub, judul "Rezky Agent Skill", kartu repo GitHub (bintang, badge 4 tiers · 13 domains · 35 evals · 10 hard fails · 100-point rubric), strip 4 runtime, 2 thumbnail screenshot repo 3D. | Kenalin, Rezky Agent Skill — quality gate buat kerjaan yang bakal dinilai orang lain. Jalan di Claude Code, OpenCode, Codex, dan Cursor. | `Kenalin — Rezky Agent Skill.` → `Quality gate buat kerjaan yang dinilai orang lain.` → `Claude Code · OpenCode · Codex · Cursor` |
| 4 | 0:19.1 – 0:25.2 | **4 tier** — 4 baris tier: Skip, Light, Standard, Deep; baris menyala saat disebut. | Empat tier: typo? Skip. Catatan pendek? Light. Laporan, deck, budget? Standard. Thesis atau security review? Deep. | `Empat tier.` → `Typo? Skip. Catatan pendek? Light.` → `Laporan, deck, budget? Standard.` → `Thesis, security review? Deep.` |
| 5 | 0:25.2 – 0:33.9 | **5 fase** — timeline vertikal: Scope, Research, Verify (label V/S/A/U), Build, Audit. | Lima fase: scope, riset satu baris per klaim dan sumber, verify dengan label V, S, A, U, build ikut modul domain, lalu audit pakai rubrik. | `Lima fase.` → `Scope → riset satu baris per klaim` → `Verify: label V · S · A · U` → `Build → modul domain` → `Audit → skor pakai rubrik` |
| 6 | 0:33.9 – 0:44.4 | **Rubrik** — panel scorecard: 5 bar (30/25/20/15/10), ring 75/100, kartu "1 hard fail" merah. | Rubrik seratus poin: accuracy tiga puluh, traceability dua puluh lima, completeness dua puluh, craft lima belas, structure sepuluh. Gate tujuh puluh lima — satu hard fail aja udah ngeblok. | `Rubrik 100 poin.` → `Accuracy 30 · Traceability 25` → `Completeness 20 · Craft 15 · Structure 10` → `Gate 75/100.` → `Satu hard fail = terblokir.` |
| 7 | 0:44.4 – 0:53.8 | **Coverage** — grid 13 modul domain (3D wave), 7 chip artifact, banner hijau "35 eval cases", 5 badge statistik. | Tiga belas modul domain, dari academic dan slides sampai finance dan security. Artifact check untuk DOCX, PDF, PPTX, XLSX, HTML, LaTeX, Markdown. Plus tiga puluh lima eval case. | `13 modul domain.` → `Academic, slides, spreadsheet… finance, security` → `Artifact check: DOCX · PDF · PPTX · XLSX · HTML · LaTeX · MD` → `35 eval cases — jalan di CI.` |
| 8 | 0:53.8 – 1:00.0 | **Output contract + CTA** — 4 blok (Assumptions, Verification, Limitations, Next check), terminal install command mengetik sendiri, chip MIT · v2.0.1 · Python, CTA "rezky-agent-skill · link di bio". | Ditutup empat blok: asumsi, verifikasi, limitasi, next check. MIT license, gratis. Install: npx skills add Rezkymaulanaidh slash rezky-agent-skill. Link di bio. | `Ditutup 4 blok:` → `Asumsi · Verifikasi · Limitasi · Next check` → `MIT license — gratis.` → `npx skills add Rezkymaulanaidh/rezky-agent-skill` → `Link di bio.` |

Jumlah kata VO: 10 + 21 + 21 + 16 + 24 + 29 + 26 + 22 = **169 kata** → perkiraan 60,4 dtk pada 2,8 kata/detik.

## Audio yang perlu kamu siapkan (diunggah manual)

| File | Waktu pakai | Keterangan | Status |
|---|---|---|---|
| `assets/audio/vo/ras-promo.wav` | 0:00 – 1:00 | VO utama sesuai naskah di atas. WAV 48 kHz mono. | ⬜ belum ada |
| `assets/audio/sfx/ras-intro-type.wav` | 0:00 – 0:02.0 | Ketikan cepat / digital blip di hook | ⬜ belum ada |
| `assets/audio/sfx/ras-whoosh-1.wav` | 0:03.7 | Whoosh transisi hook → problem | ⬜ belum ada |
| `assets/audio/sfx/ras-error-pop.wav` | 0:04.4, 0:05.4, 0:06.4, 0:07.4 | Pop error saat 4 kartu masuk (boleh 1 file diulang) | ⬜ belum ada |
| `assets/audio/sfx/ras-whoosh-2.wav` | 0:11.3 | Whoosh transisi → reveal | ⬜ belum ada |
| `assets/audio/sfx/ras-badge-pop.wav` | 0:12.4 – 0:13.4 | Pop badge / chip GitHub | ⬜ belum ada |
| `assets/audio/sfx/ras-tick-tiers.wav` | 0:19.7, 0:20.7, 0:21.6, 0:22.8 | Tick saat tier aktif menyala | ⬜ belum ada |
| `assets/audio/sfx/ras-node-step.wav` | 0:25.2, 0:26.2, 0:28.2, 0:30.3, 0:31.8 | Step saat tiap fase muncul | ⬜ belum ada |
| `assets/audio/sfx/ras-bar-rise.wav` | 0:34.4 – 0:38.0 | Rising tone saat bar skor terisi | ⬜ belum ada |
| `assets/audio/sfx/ras-ring-gate.wav` | 0:38.9 | Chime saat ring 75/100 selesai | ⬜ belum ada |
| `assets/audio/sfx/ras-hard-fail.wav` | 0:40.2 | Impact / buzz saat "1 hard fail" masuk | ⬜ belum ada |
| `assets/audio/sfx/ras-whoosh-3.wav` | 0:44.2 | Whoosh transisi → coverage | ⬜ belum ada |
| `assets/audio/sfx/ras-eval-ding.wav` | 0:51.2 | Ding saat banner 35 eval cases muncul | ⬜ belum ada |
| `assets/audio/sfx/ras-typing-loop.wav` | 0:58.4 – 0:59.7 | Ketikan terminal saat command muncul | ⬜ belum ada |
| `assets/audio/sfx/ras-logo-sting.wav` | 0:59.7 – 1:00.5 | Sting penutup saat CTA muncul | ⬜ belum ada |
| `assets/audio/bgm/ras-bgm.mp3` | 0:00 – 1:00 | Musik latar tech/ambient, volume ± 0,12 | ⬜ belum ada |

Selama audio belum ada, `compositions/ras-promo.html` **tidak merujuk audio apa pun** — MP4 hasil render masih bisu dan itu disengaja.

## Setelah VO kamu kirim

1. Saya `ffprobe` durasi VO dan durasi tiap segmen.
2. Saya geser boundary tiap `<section class="seg">` + timing caption, animasi, dan tabel cue audio di atas agar cocok dengan VO.
3. Saya pasang `<audio>` untuk VO/SFX/BGM yang sudah ada.
4. `npm run lint` → `git push` → Actions render → saya verifikasi frame + durasi artifact.
