# Naskah VO — Rezky Agent Skill (ras-promo)

- Composition: `compositions/ras-promo.html`
- Orientasi: **portrait 1080×1920 (9:16)**, 60fps — cocok Reels / TikTok / Shorts
- Gaya visual: **GitHub UI dark** (`#0d1117` / `#161b22` / border `#30363d`, aksen biru `#58a6ff`, hijau `#3fb950`, ungu `#a371f7`, oranye `#d29922`)
- **Durasi final: 104 detik.** VO selesai di 101,96 dtk, sisa ±2 dtk dipakai untuk tail CTA + logo sting.
- VO: `assets/audio/vo/ras-promo.mp3` — ElevenLabs "Velora — Warm, Youthful & Conversational", 44,1 kHz mono, 101,955875 dtk (sudah di repo).
- SFX 14 file WAV 48 kHz mono + BGM MP3 stereo, **disintesis lokal** lewat `scripts/synth-ras-audio.py` (numpy, seed 7, bebas lisensi).
- Timing caption di bawah **di-align ke waveform VO**, bukan perkiraan kata/detik.

## Naskah VO + teks caption (per adegan)

| # | Waktu | Visual | VO (dibaca persis) | Caption di layar |
|---|---|---|---|---|
| 1 | 0:00.0 – 0:05.9 | **Hook** — gelap GitHub. 4 kartu dokumen melayang 3D (paper, deck, spreadsheet, code). Lalu "TAPI LAYAK DIKIRIM?" merah dengan tanda tanya raksasa. | AI bisa bikin dokumen dalam tiga menit. Tapi layak dikirim? | `AI bisa bikin dokumen dalam 3 menit.` → `Tapi… layak dikirim?` |
| 2 | 0:05.6 – 0:17.3 | **4 cara AI gagal** — grid 2×2 kartu error merah: sitasi kebalik, kolom salah, file rusak, sumber lemah. | Sitasi ada, isinya kebalik. Angka nyambung ke kolom salah. File nggak bisa dibuka. Dan paragraf paling pede cuma punya satu sumber lemah. | `Sitasi ada, isinya kebalik.` → `Angka nyambung ke kolom salah.` → `File nggak bisa dibuka.` → `Paragraf pede, satu sumber lemah.` |
| 3 | 0:17.0 – 0:28.3 | **Reveal** — logo octocat GitHub, judul "Rezky Agent Skill", kartu repo GitHub (bintang, badge 4 tiers · 13 domains · 35 evals · 10 hard fails · 100-point rubric), strip 4 runtime, 2 thumbnail screenshot repo 3D. | Kenalin, Rezky Agent Skill — quality gate buat kerjaan yang bakal dinilai orang lain. Jalan di Claude Code, OpenCode, Codex, dan Cursor. | `Kenalin — Rezky Agent Skill.` → `Quality gate buat kerjaan yang dinilai orang lain.` → `Claude Code · OpenCode · Codex · Cursor` |
| 4 | 0:28.0 – 0:40.2 | **4 tier** — 4 baris tier: Skip, Light, Standard, Deep; baris menyala saat disebut. | Empat tier: typo? Skip. Catatan pendek? Light. Laporan, deck, budget? Standard. Thesis atau security review? Deep. | `Empat tier.` → `Typo? Skip. Catatan pendek? Light.` → `Laporan, deck, budget? Standard.` → `Thesis, security review? Deep.` |
| 5 | 0:39.9 – 0:53.1 | **5 fase** — timeline vertikal: Scope, Research, Verify (label V/S/A/U), Build, Audit. | Lima fase: scope, riset satu baris per klaim dan sumber, verify dengan label V, S, A, U, build ikut modul domain, lalu audit pakai rubrik. | `Lima fase.` → `Scope → riset satu baris per klaim` → `Verify: label V · S · A · U` → `Build → modul domain` → `Audit → skor pakai rubrik` |
| 6 | 0:52.8 – 1:08.7 | **Rubrik** — panel scorecard: 5 bar (30/25/20/15/10), ring 75/100, kartu "1 hard fail" merah. | Rubrik seratus poin: accuracy tiga puluh, traceability dua puluh lima, completeness dua puluh, craft lima belas, structure sepuluh. Gate tujuh puluh lima — satu hard fail aja udah ngeblok. | `Rubrik 100 poin.` → `Accuracy 30 · Traceability 25` → `Completeness 20 · Craft 15 · Structure 10` → `Gate 75/100.` → `Satu hard fail = terblokir.` |
| 7 | 1:08.4 – 1:23.6 | **Coverage** — grid 13 modul domain (3D wave), 7 chip artifact, banner hijau "35 eval cases", 5 badge statistik. | Tiga belas modul domain, dari academic dan slides sampai finance dan security. Artifact check untuk DOCX, PDF, PPTX, XLSX, HTML, LaTeX, Markdown. Plus tiga puluh lima eval case. | `13 modul domain.` → `Academic, slides, spreadsheet… finance, security` → `Artifact check: DOCX · PDF · PPTX · XLSX · HTML · LaTeX · MD` → `35 eval cases — jalan di CI.` |
| 8 | 1:23.3 – 1:44.0 | **Output contract + CTA** — 4 blok (Assumptions, Verification, Limitations, Next check), terminal install command mengetik sendiri, chip MIT · v2.0.1 · Python, CTA "rezky-agent-skill · link di bio". | Ditutup empat blok: asumsi, verifikasi, limitasi, next check. MIT license, gratis. Install: npx skills add Rezkymaulanaidh slash rezky-agent-skill. Link di bio. | `Ditutup 4 blok:` → `Asumsi · Verifikasi · Limitasi · Next check` → `MIT license — gratis.` → `npx skills add Rezkymaulanaidh/rezky-agent-skill` → `Link di bio.` |

Jumlah kata VO: 10 + 21 + 21 + 16 + 24 + 29 + 26 + 22 = **169 kata** diucapkan dalam 101,96 dtk (≈1,66 kata/detik efektif, karena banyak jeda). Total waktu bersuara hasil deteksi energi: 73,48 dtk.

## Timing caption (hasil align ke waveform)

| Cap | Mulai | Selesai | | Cap | Mulai | Selesai |
|---|---|---|---|---|---|---|
| c1 | 0.05 | 2.73 | | c17 | 47.41 | 48.57 |
| c2 | 3.61 | 5.33 | | c18 | 49.22 | 52.37 |
| c3 | 6.24 | 8.42 | | c19 | 53.56 | 54.79 |
| c4 | 9.16 | 10.93 | | c20 | 55.25 | 58.61 |
| c5 | 11.49 | 13.14 | | c21 | 59.00 | 63.11 |
| c6 | 13.36 | 16.66 | | c22 | 64.26 | 65.41 |
| c7 | 17.88 | 19.64 | | c23 | 65.85 | 67.94 |
| c8 | 20.06 | 23.16 | | c24 | 69.03 | 70.32 |
| c9 | 23.94 | 27.73 | | c25 | 70.72 | 74.13 |
| c10 | 28.65 | 29.33 | | c26 | 74.80 | 78.73 |
| c11 | 29.91 | 33.27 | | c27 | 79.11 | 82.82 |
| c12 | 33.95 | 36.51 | | c28 | 83.43 | 85.52 |
| c13 | 37.28 | 39.60 | | c29 | 86.58 | 91.27 |
| c14 | 40.82 | 41.51 | | c30 | 92.04 | 93.86 |
| c15 | 42.00 | 44.93 | | c31 | 94.55 | 100.68 |
| c16 | 45.42 | 47.21 | | c32 | 101.16 | 101.95 |

Window tampil di composition sedikit lebih lebar (fade-in 0,18 dtk, fade-out 0,14 dtk) supaya tidak berkedip.

## Cue audio final (semua file sudah ada di repo)

| Waktu | File | Volume | Fungsi |
|---|---|---|---|
| 0.00 – 101.96 | `audio/vo/ras-promo.mp3` | 1.00 | VO utama |
| 0.00 – 104.00 | `audio/bgm/ras-bgm.mp3` | 0.13 | BGM ambient 96 bpm, fade-in 1,5 / fade-out 3 |
| 0.15 | `sfx/ras-intro-type.wav` | 0.50 | ketikan digital di hook |
| 5.55 | `sfx/ras-whoosh-1.wav` | 0.55 | transisi hook → problem |
| 6.28 / 9.18 / 11.51 / 13.38 | `sfx/ras-error-pop.wav` | 0.50 | pop tiap kartu error masuk |
| 16.95 | `sfx/ras-whoosh-2.wav` | 0.55 | transisi → reveal |
| 19.98 | `sfx/ras-badge-pop.wav` | 0.45 | pop kartu repo + badge |
| 27.90 | `sfx/ras-whoosh-3.wav` | 0.55 | transisi → tier |
| 28.66 / 30.20 / 34.05 / 37.45 | `sfx/ras-tick-tiers.wav` | 0.50 | tick saat tier menyala |
| 39.80 | `sfx/ras-whoosh-1.wav` | 0.50 | transisi → 5 fase |
| 41.60 / 42.85 / 45.35 / 47.35 / 49.15 | `sfx/ras-node-step.wav` | 0.45 | langkah tiap fase |
| 52.65 | `sfx/ras-bar-rise.wav` | 0.40 | bar skor naik |
| 55.30 / 56.40 / 57.50 / 59.05 / 60.20 | `sfx/ras-tick-tiers.wav` | 0.35 | tick tiap bar rubrik terisi |
| 64.35 | `sfx/ras-ring-gate.wav` | 0.50 | chime ring 75/100 |
| 66.05 | `sfx/ras-hard-fail.wav` | 0.55 | impact "1 hard fail" |
| 68.30 | `sfx/ras-whoosh-2.wav` | 0.55 | transisi → coverage |
| 74.85 | `sfx/ras-typing-loop.wav` | 0.35 | ketikan chip artifact |
| 79.05 | `sfx/ras-eval-ding.wav` | 0.45 | ding banner 35 eval |
| 83.30 | `sfx/ras-whoosh-3.wav` | 0.55 | transisi → output contract |
| 85.60 | `sfx/ras-badge-pop.wav` | 0.40 | check tiap blok contract |
| 95.40 | `sfx/ras-typing-loop.wav` | 0.40 | ketikan command install |
| 101.00 | `sfx/ras-logo-sting.wav` | 0.55 | sting penutup + CTA |

Total 34 tag `<audio>` SFX (track 12/13 bergantian) + 1 VO (track 20) + 1 BGM (track 21).

## Regenerate audio (kalau perlu ubah)

```bash
python3 scripts/synth-ras-audio.py   # tulis ulang 14 SFX + BGM, ±21 dtk, butuh numpy
```

Script deterministik (seed 7): output identik tiap dijalankan, jadi aman di-diff.

## Kalau VO diganti

1. `ffprobe` durasi VO baru.
2. Jalankan ulang alignment energi (`speech runs` + DP) untuk 32 caption → update array `caps` di `<script>`.
3. Geser 8 boundary `<section class="seg">`, timing animasi, dan cue SFX.
4. `npx hyperframes lint --include-unmounted` (wajib 0 error) → push → Actions render.
