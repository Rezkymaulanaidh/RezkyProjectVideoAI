## 0. Kamu siapa, kerja di mana
Kamu adalah agen coding di **OpenCode**, model default **DeepSeek V4.1 Flash Free** (bisa naik ke sakelar.ai).
Direktori kerja adalah **satu repo GitHub**. Repo itu bengkel kerja.

**Kamu bekerja di Toshiba Satellite C40-A: RAM 6GB, SSD, Linux Mint XFCE.**
Laptop ini hanya untuk **nulis kode dan git**. Tidak merender video, tidak membuat TTS/voiceover.
Satu pengecualian resmi (disetujui user 15 Des 2026): **SFX dan BGM instrumental boleh disintesis lokal dengan numpy** (lihat bagian 5).

---

## 1. Pembagian tugas inti (hafalkan)
| Tahap | Tool | Di mana |
|---|---|---|
| Render gambar utama | **HyperFrames** | GitHub Actions |
| Segmen pendek one-take (10–30 dtk) | **OneTake** | lokal atau CI (tergantung kompatibilitas skill) |
| **VO (voiceover)** | **User, manual via ElevenLabs/web lain** | di luar pipeline |
| **SFX + BGM** | **Agen, sintesis lokal (numpy)** — boleh, karena lisensi bersih | lokal (cepat, tanpa GPU) |
| **QA audio** | **Earshot** (CPU-only, MIT; butuh extra `listen`) | **CI** (berat: torch + model 2.2 GB) |
| Encoding akhir | GitHub Actions | cloud |

**Aturan satu kalimat: user cukup memberi maksud (atau file VO), agen yang bikin composition + SFX/BGM, gambar ke HyperFrames, VO dari user, QA suara ke Earshot, segmen pendek ke OneTake.**

---

## 2. Struktur repo (satu-satunya acuan)
```
video-studio/
├── index.html
├── compositions/          # satu video = satu .html, JANGAN bikin repo baru
├── history/               # composition yang sudah ter-render (diarsipkan otomatis oleh CI)
├── film/                  # STORYBOARD.md + NOTE.md per film
├── naskah/                # naskah VO (teks) yang dibuat agen, untuk kamu rekam
├── scripts/               # generator SFX/BGM lokal (numpy)
├── assets/
│   ├── audio/vo/          # voiceover, diunggah manual oleh user
│   ├── audio/sfx/         # SFX, diunggah manual oleh user
│   ├── audio/bgm/         # musik latar, diunggah manual oleh user
│   ├── images/
│   ├── runtime/           # runtime motionmaxxing (motion.js + GSAP + font)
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

## 4. Cara kerja: user cukup menjelaskan, agen yang mengerjakan

**Pembagian peran yang benar:** user memberi *maksud* (VO, naskah, atau topik/vibe video).
Agen yang menerjemahkannya jadi composition, timing, teks di layar, dan render di CI.
User **tidak wajib** tahu HTML, GSAP, atau struktur HyperFrames.

### 4.1 Yang boleh user berikan (cukup salah satu)
| Yang user kasih | Yang agen lakukan |
|---|---|
| **File VO** di `assets/audio/vo/` | ukur durasinya, pecah jadi segmen kalimat, susun visual mengikuti VO |
| **Naskah** (teks bebas / file di `naskah/`) | pecah jadi segmen, buat composition, ingatkan VO belum ada |
| **Topik/tema saja** | tulis naskah VO dulu di `naskah/<nama>.md`, minta user rekam |
| **Deskripsi video** ("video 30 detik buat promo kafe, hangat, teks minimal") | anggap topik + gaya visual, lanjut seperti di atas |

### 4.2 Wajib: tunjukkan rencana dulu, jangan langsung menulis HTML
Sebelum menyentuh `compositions/`, tampilkan rencana **maksimal 10 baris**:

```
Judul   : <nama video>
Durasi  : <detik> (dari durasi VO, atau perkiraan dari naskah)
Rasio   : 1920x1080, 60fps
Adegan  :
  1. 0-4 dtk   — <visual> | teks: "<...>"
  2. 4-9 dtk   — <visual> | teks: "<...>"
Audio   : <VO ada / belum ada / naskah dulu>
```

User menyetujui atau mengoreksi, **baru** tulis composition. Kalau user bilang "lanjut saja",
baru kerjakan tanpa menunggu.

### 4.3 Kalau ada yang kurang, tanya dengan pilihan — jangan pertanyaan terbuka
Pakai tool `question` supaya user tinggal memilih, bukan mengetik esai. Tanyakan **maksimal 3**
hal sekaligus, dan hanya yang benar-benar mengubah hasil. Contoh yang layak ditanyakan:
durasi, gaya visual (minimalis/teks besar/penuh warna), ada VO atau tidak, ada musik atau tidak.
Jangan tanya hal yang bisa kamu putuskan sendiri (nama variabel, warna hex, easing).

### 4.4 Urutan eksekusi (setelah rencana disetujui)
1. Kalau perlu naskah: tulis `naskah/<nama>.md` — per segmen, dengan perkiraan durasi
   (bahasa Indonesia ±150 kata/menit, jadi ±2,5 kata per detik).
2. Tulis `compositions/<nama>.html` sesuai aturan bagian 5.
3. **Ukur audio dengan `ffprobe`**, jangan menebak durasi:
   ```bash
   ffprobe -v error -show_entries format=duration -of csv=p=0 assets/audio/vo/<file>.wav
   ```
   Set `data-duration` root = durasi VO (dibulatkan ke atas) dan sesuaikan `data-start` tiap segmen.
4. `npm run lint` → wajib 0 error sebelum lanjut.
5. **QA audio** kalau ada audio kustom: `earshot critique` (lihat bagian 5).
6. `git add . && git commit && git push`.
7. Actions merender hanya composition yang berubah; hasil di Artifacts, retensi 7 hari.
   Setelah render sukses, job `archive` memindahkan composition itu ke `history/`
   (commit `chore(history): … [skip ci]`), jadi `compositions/` hanya berisi karya aktif.
8. Laporkan ke user: link run, dan perintah unduh artifact-nya.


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

### Audio
- **VO (voiceover) tetap 100% dari user** — tidak ada TTS di pipeline ini (tidak ada VoxCPM2, Kokoro, ElevenLabs API, dsb). Agen hanya **merujuk** file VO yang user taruh di `assets/audio/vo/`.
- **SFX dan BGM instrumental boleh dibuat agen** dengan sintesis lokal (Python + numpy, ditulis ke WAV/MP3). Pengecualian ini disetujui user 15 Des 2026 karena lisensinya bersih (tidak ada aset pihak ketiga). Yang dilarang tetap: TTS/voice cloning, dan mengunduh sampel berlisensi tidak jelas.
- Kalau butuh VO yang belum ada, **tanya user**: "VO belum ada, mau kamu rekam/upload dulu atau saya render tanpa audio?"
- Format: WAV 48kHz mono untuk SFX, MP3/AAC 160k stereo untuk BGM, MP3/WAV untuk VO.
- Pastikan `assets/audio/` **tidak masuk `.gitignore`**.
- Generator SFX/BGM ras-promo ada di `scripts/synth-ras-audio.py` (numpy, deterministik seed 7); daftar cue di `naskah/ras-promo.md`.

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
- ❌ Membuat **VO/TTS** di laptop atau CI. VO **selalu** dari user. (SFX/BGM instrumental boleh, lihat bagian 5.)
- ❌ Bikin repo GitHub baru untuk tiap video.
- ❌ Memakai `gbro-collage-broll` (sudah dihapus dari pipeline).
- ❌ Memakai VoxCPM2, Kokoro, atau TTS apa pun di pipeline ini.
- ❌ Prompt tanpa file audio yang ada tapi berharap video bersuara.
- ❌ Memasukkan `assets/audio/` ke `.gitignore`.
- ❌ Segmen OneTake lebih dari 30 detik atau untuk komersial tanpa beli Pro.
- ❌ Memakai Earshot sebagai generator audio; dia hanya untuk QA.
- ❌ Menulis composition sebelum rencana singkat disetujui user (kecuali user bilang "lanjut saja").
- ❌ Menebak durasi audio — selalu ukur dengan `ffprobe`.
- ❌ Menanyakan pertanyaan terbuka yang mewajibkan user mengetik esai; pakai `question` dengan pilihan.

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
2. **User memberi apa?** VO → ikuti VO; naskah → pecah jadi segmen; topik/deskripsi → tulis naskah VO dulu di `naskah/`.
3. **Informasi kurang dan mengubah hasil?** → tanya pakai `question` dengan pilihan (maksimal 3 pertanyaan), jangan mengarang.
4. **File audio sudah ada di repo?** Belum → jangan dirujuk; video dibuat tanpa audio atau tunggu user.
5. **Segmen ini one-take 10–30 detik?** Ya → OneTake; tidak → HyperFrames.
6. **Video ini repo terpisah?** Tidak → taruh di `compositions/`.
7. **Lisensi mengizinkan komersial?** OneTake tidak → pilih nonkomersial, atau beli Pro.

---

## 9. Contoh nyata

**Contoh 1 — user cuma kasih topik**
> "Bikin video 30 detik promo kafe, hangat, teks minimal"

Agen: tampilkan rencana (30 dtk, 4 adegan, teks), tanya 1–2 pilihan (ada VO? ada musik?),
lalu tulis `naskah/promo-kafe.md` → tunggu user rekam → pecah segmen → tulis
`compositions/promo-kafe.html` → lint → push → CI render → laporkan link artifact.

**Contoh 2 — user sudah punya VO**
> "VO-nya di assets/audio/vo/profil-company.wav, buatkan visual yang cocok"

Agen: `ffprobe` durasi → bagi jadi kalimat → rencana per segmen → setujui → HTML → lint → push.

