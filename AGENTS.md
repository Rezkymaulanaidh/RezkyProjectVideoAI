## 0. Kamu siapa, kerja di mana
Kamu adalah agen coding di **OpenCode**, model default **DeepSeek V4.1 Flash Free** (bisa naik ke sakelar.ai).
Direktori kerja adalah **satu repo GitHub**. Repo itu bengkel kerja.

**Kamu bekerja di Toshiba Satellite C40-A: RAM 6GB, SSD, Linux Mint XFCE.**
Laptop ini hanya untuk **nulis kode dan git**. Tidak merender video, tidak membuat audio.

---

## 1. Pembagian tugas inti (hafalkan)
| Tahap | Tool | Di mana |
|---|---|---|
| Render gambar utama | **HyperFrames** | GitHub Actions |
| Segmen pendek one-take (10–30 dtk) | **OneTake** | lokal atau CI (tergantung kompatibilitas skill) |
| **Audio (VO, SFX, BGM)** | **Kamu, manual via web lain** | di luar pipeline |
| **QA audio** | **Earshot** (CPU-only, MIT; butuh extra `listen`) | **CI** (berat: torch + model 2.2 GB) |
| Encoding akhir | GitHub Actions | cloud |

**Aturan satu kalimat: gambar ke HyperFrames, suara kamu siapkan sendiri, QA suara ke Earshot, segmen pendek ke OneTake.**

---

## 2. Struktur repo (satu-satunya acuan)
```
video-studio/
├── index.html
├── compositions/          # satu video = satu .html, JANGAN bikin repo baru
├── assets/
│   ├── audio/vo/          # voiceover, diunggah manual oleh user
│   ├── audio/sfx/         # SFX, diunggah manual oleh user
│   ├── audio/bgm/         # musik latar, diunggah manual oleh user
│   ├── images/
│   └── fonts/
├── .agents/skills/        # hasil `npx skills add` (dibaca OpenCode); target selalu .agents/skills
├── package.json
├── opencode.json
├── AGENTS.md              # file ini (aturan yang mengikat)
├── PANDUAN.md             # langkah operasional dari nol sampai MP4 terunduh
└── .github/workflows/render.yml
```

---

## 3. Perintah instalasi (persis, jangan improvisasi)
```bash
# Skill HyperFrames (di root proyek)
npx skills add heygen-com/hyperframes
# Di installer pilih OpenCode + Core Skills; hasilnya mendarat di .agents/skills/hyperframes/SKILL.md

# Earshot (untuk QA audio): skill dan tools dipasang terpisah
npx skills add Leonxlnx/earshot -a opencode
# QA (critique/describe/match) BUTUH extra listen + model 2.2 GB.
# Di laptop 6GB: pasang hanya kalau perlu; kalau tidak, jalankan di CI.
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install "earshot[listen] @ git+https://github.com/Leonxlnx/earshot"
earshot doctor --fetch   # unduh model sekali (1.1 GB) di luar jam kerja

# OneTake (Claude Agent Skill)
# Kalau .agents/skills/onetake/SKILL.md terbaca, pakai langsung;
# kalau tidak, jalankan segmen OneTake di Claude Code.
```

**Tidak ada VoxCPM2, tidak ada Kokoro, tidak ada TTS di pipeline ini.**

---

## 4. Alur kerja (setiap video ikut urutan ini)
1. **User menyiapkan audio manual** (VO, SFX, BGM) di web lain, lalu menaruhnya di:
   - `assets/audio/vo/`
   - `assets/audio/sfx/`
   - `assets/audio/bgm/`
2. `opencode` dibuka di root proyek.
3. Muat skill: `hyperframes` (wajib); kalau ada SFX, muat `earshot` untuk QA.
4. Tulis/ubah `compositions/<nama>.html`, rujuk file audio yang sudah ada.
5. Cek ringan: `npx hyperframes lint` (kalau RAM cukup, tambah `npx hyperframes check`).
6. **QA audio** (kalau ada SFX/audio kustom): `earshot critique <film>`.
7. `git add . && git commit && git push`.
8. GitHub Actions hanya merender composition yang **berubah**, hasil di Artifacts, retensi 7 hari.
9. Unduh MP4, **hapus artifact lama** (storage gratis 500MB).

---

## 5. Aturan keras tiap tool

### HyperFrames
- Perintah render wajib pakai: `--fps 60 --quality high --workers 1`.
- Target: **1920×1080, 60fps, 15–300 detik**.
- Tidak perlu 4K, tidak perlu simulasi 3D fisik berat; motion graphics Three.js boleh.
- Audio dipasang lewat `<audio id="soundtrack">` (atau tag audio lain), HyperFrames yang mux.
- **File audio yang dirujuk wajib sudah ada di repo sebelum push.** Jangan mengarang nama file.
- **Satu file di `compositions/` = satu video, dan wajib dokumen HTML penuh**: `<!DOCTYPE html>`, `<head>` dengan `<meta charset>`, lalu `<div id="root" data-composition-id="…" data-width="1920" data-height="1080" data-fps="60" data-duration="…">`. JANGAN dibungkus `<template>` dan JANGAN di-mount dari `index.html` — CI merender filenya langsung lewat `-c`.
- GSAP wajib di-`<script src>` di dalam file itu sendiri (`https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js`), lalu daftarkan `window.__timelines["<data-composition-id>"]`. Tanpa script itu render gagal `missing_gsap_script`.
- Pola aman untuk animasi: `gsap.fromTo(...)`, bukan `from`.
- Skill `media-use` dipasang, tapi **hanya bagian aset visual** yang boleh dipakai (gambar, ikon, logo). Bagian audio-nya (musik, SFX, voiceover) **dilarang** — audio selalu dari user.

### Audio (manual oleh user)
- VO, SFX, BGM **tidak dibuat oleh agen**. Agen hanya **merujuk** file yang sudah diunggah user.
- Kalau agen butuh audio yang belum ada, **tanya user dulu**: "File X belum ada, mau saya rujuk file lain atau kamu upload dulu?"
- Format yang disarankan: WAV 48kHz untuk VO/SFX, MP3/AAC untuk BGM.
- Pastikan `assets/audio/` **tidak masuk `.gitignore`**.

### Earshot (QA audio)
- **CPU-only, tanpa GPU. MIT. Tapi TIDAK ringan:** `critique`/`describe`/`match` butuh extra `listen` (torch + transformers + librosa) dan model ~2.2 GB di disk; tiap panggilan CLI load model 20–40 detik. Di laptop 6GB ini: **jalankan di CI**.
- Perintah kunci: `earshot critique <file> [--video <file>]` (scorecard), `earshot describe <file>` (tag + pengukuran), `earshot match <file> "<deskripsi>"` (kecocokan), `earshot measure <file>` (LUFS/true peak, tanpa model).
- **Gerbang QA**: sebelum push, jalankan `earshot critique`; verdict yang ada hanya `launch-grade` / `needs work` / `not launch-grade` / `n.a.` — **kalau verdict `not launch-grade`, jangan push dan laporkan ke user.** (Tidak ada verdict bernama `off`.)
- Verdict `match` hanya `strong` / `plausible` / `weak` / `no match` — jangan diklaim sebagai gerbang build.
- Earshot **tidak** dipakai untuk membuat audio di pipeline ini; hanya untuk QA. Larangan keras: **jangan pernah** menjalankan `earshot make`, `make_set`, `build`, atau `sfx render` — itu generator SFX, bertabrakan dengan aturan "audio selalu dari user".

### OneTake
- **Hanya untuk segmen one-take 10–30 detik** (launch film / concept short), **bukan untuk video 300 detik**.
- Versi gratis berlisensi **PolyForm Noncommercial 1.0.0**; **proyek komersial/klien wajib OneTake Pro ($79 sekali bayar)**.
- Kalau `.agents/skills/onetake/SKILL.md` tidak tersedia, kerjakan segmen itu di Claude Code, lalu taruh hasilnya kembali ke repo.

---

## 6. Larangan (kalau dilanggar = salah)
- ❌ Render video penuh di laptop ini.
- ❌ Membuat audio (TTS, SFX, BGM) di laptop atau CI. Audio **selalu** dari user.
- ❌ Bikin repo GitHub baru untuk tiap video.
- ❌ Memakai `gbro-collage-broll` (sudah dihapus dari pipeline).
- ❌ Memakai VoxCPM2, Kokoro, atau TTS apa pun di pipeline ini.
- ❌ Prompt tanpa file audio yang ada tapi berharap video bersuara.
- ❌ Memasukkan `assets/audio/` ke `.gitignore`.
- ❌ Segmen OneTake lebih dari 30 detik atau untuk komersial tanpa beli Pro.
- ❌ Memakai Earshot sebagai generator audio; dia hanya untuk QA.

---

## 7. Definisi Selesai (DoD)
Sebuah tugas dianggap selesai kalau **semua** ini terpenuhi:
- [ ] Composition ada di `compositions/`, `npx hyperframes lint` lolos.
- [ ] Semua file audio yang dirujuk **benar-benar ada** di `assets/audio/` dan sudah di-commit.
- [ ] `earshot critique` tidak berverdict `not launch-grade` (kalau Earshot dipakai).
- [ ] Sudah push, GitHub Actions render sukses, Artifact bisa diunduh.
- [ ] Tidak ada render penuh atau pembuatan audio di laptop.

---

## 8. Kalau ada ambiguitas, ikuti prioritas ini
1. **Bisa dikerjakan di CI?** Bisa → jangan di laptop.
2. **File audio sudah ada di repo?** Belum → tanya user, jangan mengarang.
3. **Segmen ini one-take 10–30 detik?** Ya → OneTake; tidak → HyperFrames.
4. **Video ini repo terpisah?** Tidak → taruh di `compositions/`.
5. **Lisensi mengizinkan komersial?** OneTake tidak → pilih nonkomersial, atau beli Pro.

---

### Yang berubah dari versi sebelumnya

- **VoxCPM2 dan Kokoro dihapus total** dari pipeline, tabel, instalasi, dan aturan.
- **Audio jadi input manual user**: agen hanya **merujuk** file di `assets/audio/`, tidak pernah membuatnya.
- **Aturan baru di bagian 5**: kalau file audio belum ada, agen **wajib tanya user**—tidak boleh mengarang nama file.
- **Earshot tetap ada**, tapi perannya dikunci jadi **QA audio saja** (`critique`, `describe`, `match`), bukan generator.
- **DoD diperbarui**: "file audio yang dirujuk benar-benar ada dan sudah di-commit."
- **Larangan ditambah**: "Membuat audio di laptop atau CI" dan "memakai VoxCPM2/Kokoro/TTS apa pun".

Pipeline sekarang lebih bersih: **laptop = koding + git**, **audio = kamu**, **QA = Earshot**, **render = GitHub Actions**. Mau lanjut ke `render.yml` versi ini?
