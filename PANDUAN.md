# PANDUAN — dari nol sampai MP4 terunduh

Panduan operasional repo ini. Aturan yang mengikat tetap di `AGENTS.md`; file ini adalah
versi "kerjakan sekarang" — urut, dengan perintah yang bisa disalin langsung.

Semua perintah dijalankan di root repo: `/home/rfl/RezkyProjectVideoAI`.

---

## 0. Pahami dulu: siapa mengerjakan apa

| Tahap | Dikerjakan oleh | Di mana |
|---|---|---|
| Nulis composition (HTML/GSAP) | agen + kamu | laptop (koding saja) |
| Menyiapkan audio (VO/SFX/BGM) | **kamu, manual** | di luar pipeline |
| Lint & cek ringan | agen | laptop |
| QA audio (Earshot) | agen | CI (berat, 2.2 GB) |
| Render MP4 & encoding | GitHub Actions | cloud |

**Laptop ini tidak merender dan tidak membuat audio.** Kalau kamu melihat agen menjalankan
`hyperframes render` di lokal, itu pelanggaran — hentikan.

Alur besar satu video:

```
audio (kamu)  →  composition HTML  →  lint  →  QA audio  →  push
                                                          ↓
                                           Actions render → artifact MP4 (7 hari)
```

---

## 1. Setup awal (sekali saja per mesin)

```bash
# 1.1 Cek prasyarat
node --version      # harus >= 22.19
git --version
gh --version
gh auth status      # harus sudah login sebagai Rezkymaulanaidh

# 1.2 Ambil repo + dependency
git clone https://github.com/Rezkymaulanaidh/RezkyProjectVideoAI.git
cd RezkyProjectVideoAI
npm ci

# 1.3 (opsional) siapkan Chrome untuk preview lokal
npx hyperframes browser ensure
```

Kalau `npm ci` belum punya `package-lock.json`, pakai `npm install --no-audit --no-fund`.

Skill HyperFrames/Earshot sudah ter-commit di `.agents/skills/` — OpenCode membacanya
otomatis, tidak perlu instal ulang. Kalau perlu menyegarkan:

```bash
npx skills add heygen-com/hyperframes -a opencode -s 'hyperframes*'
npx skills add heygen-com/hyperframes -a opencode -s 'media-use'
npx skills add Leonxlnx/earshot -a opencode -p
```

---

## 2. Langkah 1 — siapkan audio (kamu, manual)

Agen **tidak pernah** membuat audio. Kamu menyiapkannya di web lain, lalu menaruh filenya:

```
assets/audio/vo/     # voiceover
assets/audio/sfx/    # sound effect
assets/audio/bgm/    # musik latar
```

Aturan praktis:

- Nama file: huruf kecil, tanpa spasi. `vo/intro-pembuka.wav`, bukan `VO Intro (final).wav`.
- VO/SFX: WAV 48 kHz. BGM: MP3/AAC.
- Satu VO = satu file. Jangan gabung semua narasi jadi satu kalau mau disinkronkan per adegan.
- Folder ini **tidak** di-`.gitignore` — file audio ikut ter-commit dan terkirim ke CI.

Kalau kamu belum punya audionya, **berhenti di sini** dan tanya agen untuk menandai bagian
mana yang butuh audio, jangan menebak nama file.

---

## 3. Langkah 2 — buat composition baru dari template

```bash
cp compositions/smoke-test.html compositions/nama-video.html
```

Lalu edit tiga hal yang **wajib** konsisten satu sama lain:

1. `data-composition-id="nama-video"`
2. `window.__timelines["nama-video"] = tl`
3. `data-duration="XX"` (detik, angka bulat)

Kalau ketiganya tidak sama, timeline tidak terdaftar dan render gagal.

---

## 4. Langkah 3 — bentuk wajib file composition

File di `compositions/` adalah **dokumen HTML penuh**, berdiri sendiri. Bukan `<template>`,
bukan potongan HTML, tidak di-mount dari `index.html`. CI merender file itu langsung lewat `-c`.

```html
<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="utf-8" />
  <title>nama-video</title>
  <script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
  <style>
    html, body { margin: 0; background: #0b0d12; }
    #root { position: absolute; inset: 0; overflow: hidden; }
  </style>
</head>
<body>
  <div id="root"
       data-composition-id="nama-video"
       data-start="0"
       data-duration="20"
       data-width="1920"
       data-height="1080"
       data-fps="60">

    <h1 id="judul" class="clip"
        data-start="0" data-duration="20" data-track-index="0">Judul</h1>

  </div>

  <script>
    const tl = gsap.timeline({ paused: true });
    tl.fromTo("#judul", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.9 });
    window.__timelines["nama-video"] = tl;
  </script>
</body>
</html>
```

Yang tidak boleh dilanggar:

- `<script src>` GSAP **ada di dalam file itu sendiri**. Tanpa ini render gagal
  `missing_gsap_script`.
- Setiap elemen berwaktu punya `class="clip"` + `data-start` + `data-duration`
  (+ `data-track-index`, hanya untuk editor).
- Animasi pakai `gsap.fromTo(...)`, **bukan** `gsap.from(...)` — `from` melenceng kalau
  frame di-seek ulang.
- Jangan `<template>`. Jangan mount dari `index.html`.
- Path apa pun (`src`, `href`) dihitung **dari root project**, bukan dari file HTML-nya.
  Jadi tulis `assets/images/logo.png`, bukan `../assets/images/logo.png`.

Target produksi: **1920×1080, 60fps, 15–300 detik**. File uji seperti `smoke-test.html`
boleh 10 detik.

---

## 5. Langkah 4 — pasang audio ke dalam video

Pakai tag `<audio>` dengan atribut `clip`. Contoh, VO 8 detik mulai di detik 2:

```html
<audio class="clip"
       src="assets/audio/vo/intro-pembuka.wav"
       data-start="2"
       data-duration="8"
       data-volume="1"
       data-fade-in="0.3"
       data-fade-out="0.3"
       data-media-start="0"></audio>
```

| Atribut | Arti |
|---|---|
| `data-start` | kapan mulai di timeline (detik) |
| `data-duration` | berapa lama diputar |
| `data-media-start` | mulai dari detik berapa di dalam file audio |
| `data-volume` | 0–1 |
| `data-fade-in` / `data-fade-out` | durasi fade (detik) |

Catatan penting:

- Untuk `<audio>`/`<video>`, mixer membaca **`data-media-start`**, bukan `data-playback-start`.
- Total `data-start + data-duration` tidak boleh melewati `data-duration` root, kalau tidak
  lint memberi `clip_ends_past_root_duration`.
- **File yang dirujuk harus benar-benar ada dan sudah di-commit.** Cek sebelum push:

```bash
ls -l assets/audio/vo/ assets/audio/sfx/ assets/audio/bgm/
```

Kalau file tidak ada, jangan mengarang nama — tanya user.

---

## 6. Langkah 5 — lint

```bash
npm run lint        # = hyperframes lint --include-unmounted
```

Arti hasil:

- **0 errors, 0 warnings** → lanjut.
- `missing_gsap_script` → tambahkan `<script src>` GSAP di file itu.
- `root_composition_missing_html_wrapper` → file belum dokumen HTML penuh.
- `missing_timeline_registry` → `window.__timelines["<id>"]` tidak ada / id-nya beda.
- `clip_ends_past_root_duration` → naikkan `data-duration` root.
- `sweep_static` → ada jeda ≥3 detik tanpa perubahan visual; tambahkan gerak.
- `standalone_composition_wrapped_in_template` → hapus `<template>`.

Opsional kalau RAM cukup (di laptop 6 GB ini sering berat):

```bash
npm run check       # hyperframes check — layout, motion, kontras
```

---

## 7. Langkah 6 — preview (opsional, jangan render)

```bash
npm run preview
```

Hanya untuk melihat gerak dan layout di browser. **Jangan** `npm run render` di laptop —
skrip itu memang ada, tapi dipakai di CI, bukan di sini.

---

## 8. Langkah 7 — QA audio (kalau ada audio kustom)

Earshot berat: butuh extra `listen` (torch + transformers + librosa) dan model ~2.2 GB,
20–40 detik per panggilan. Di laptop 6 GB ini sebaiknya **jalankan di CI** atau di mesin lain.

Kalau tetap mau di lokal:

```bash
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install "earshot[listen] @ git+https://github.com/Leonxlnx/earshot"
earshot doctor --fetch
```

Perintah QA yang sah:

```bash
earshot critique assets/audio/vo/intro-pembuka.wav   # scorecard
earshot describe assets/audio/vo/intro-pembuka.wav   # tag + pengukuran
earshot match    assets/audio/sfx/whoosh.wav "whoosh lembut"   # kecocokan
earshot measure  assets/audio/vo/intro-pembuka.wav   # LUFS/true peak, tanpa model
```

Gerbang QA: verdict `critique` hanya `launch-grade` / `needs work` / `not launch-grade` / `n.a.`.
**Verdict `not launch-grade` → jangan push.** Tidak ada verdict bernama `off`.

**Dilarang:** `earshot make`, `make_set`, `build`, `sfx render` — itu generator SFX, dan audio
di pipeline ini selalu dari kamu.

---

## 9. Langkah 8 — commit & push

```bash
git add compositions/nama-video.html assets/audio/
git status                     # pastikan file audio ikut, bukan diabaikan
git commit -m "feat(video): tambah nama-video"
git push origin main
```

Cek audio tidak tidak sengaja diabaikan:

```bash
git check-ignore -v assets/audio/vo/intro-pembuka.wav   # harus kosong (tidak diabaikan)
```

---

## 10. Langkah 9 — pantau render di GitHub Actions

Push ke `main` otomatis memicu workflow `render`, **hanya untuk composition yang berubah**.

Repo ini **publik**, jadi menit GitHub Actions untuk runner standar tidak dipotong dari kuota
(kuota gratis 2.000 menit/bulan hanya berlaku untuk repo privat). Artifact tetap disimpan
7 hari sesuai `retention-days` di workflow.

```bash
gh run list --limit 5
gh run watch            # ikuti run terbaru sampai selesai
gh run view --log-failed   # kalau gagal, lihat error-nya
```

Kapan semua composition dirender ulang:

- salah satu dari `assets/**`, `index.html`, `hyperframes.json`, `package.json`,
  `package-lock.json`, atau `render.yml` berubah.

Render manual (path tertentu, atau semua kalau input dikosongkan):

```bash
gh workflow run render.yml -f composition=compositions/nama-video.html
gh workflow run render.yml
```

Catatan: perubahan `AGENTS.md`, `PANDUAN.md`, atau `.agents/skills/**` **tidak** memicu render.
Itu memang disengaja.

---

## 11. Langkah 10 — unduh & verifikasi MP4

```bash
# lihat artifact dari run terakhir
gh run view --json databaseId,displayTitle -q '.databaseId' | xargs -I{} gh run view {} 

# unduh (ganti RUN_ID)
gh run download RUN_ID -D /tmp/opencode/art -R Rezkymaulanaidh/RezkyProjectVideoAI

# verifikasi hasilnya benar 1080p60
ffprobe -v error -select_streams v:0 \
  -show_entries stream=codec_name,width,height,r_frame_rate \
  -show_entries format=duration \
  -of default=noprint_wrappers=1 /tmp/opencode/art/nama-video/nama-video.mp4
```

Yang harus muncul: `codec_name=h264`, `width=1920`, `height=1080`, `r_frame_rate=60/1`,
`duration` sesuai `data-duration`.

Artifact disimpan **7 hari**. Storage gratis 500 MB, jadi hapus yang lama:
buka repo → tab **Actions** → pilih run → bagian **Artifacts** → hapus, atau pakai
REST API `DELETE /repos/{owner}/{repo}/actions/artifacts/{artifact_id}`.

---

## 12. Checklist selesai (DoD)

- [ ] Composition ada di `compositions/`, `npm run lint` → 0 error
- [ ] Semua audio yang dirujuk benar-benar ada di `assets/audio/` dan sudah ter-commit
- [ ] `earshot critique` tidak berverdict `not launch-grade` (kalau dipakai)
- [ ] Sudah push, run Actions `success`, artifact terunduh
- [ ] `ffprobe` mengonfirmasi 1920×1080 / 60fps / durasi sesuai
- [ ] Tidak ada render atau pembuatan audio di laptop

---

## 13. Troubleshooting (error yang sudah pernah terjadi di repo ini)

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| `missing_gsap_script` | GSAP tidak dimuat di file composition | tambah `<script src="...gsap.min.js">` di `<head>` file itu |
| `root_composition_missing_html_wrapper` | file mulai dari elemen telanjang | bungkus jadi `<!DOCTYPE html>` + `<head>` + `<body>` |
| `missing_timeline_registry` | `window.__timelines["id"]` tidak ada | daftarkan, dan samakan id dengan `data-composition-id` |
| job `detect` gagal `HEAD~1` | commit pertama tidak punya parent | sudah diperbaiki di workflow (fallback ke empty tree) |
| Render skipped | push tidak menyentuh file yang dipantau | memang benar; atau jalankan `gh workflow run render.yml` |
| `clip_ends_past_root_duration` | clip lebih panjang dari durasi root | naikkan `data-duration` root |
| `sweep_static` | ≥3 detik tanpa perubahan visual | tambah animasi/transisi |
| Timeline tidak jalan saat render | timeline pakai `gsap.from` | ganti `gsap.fromTo` |
| Audio tidak muncul di MP4 | path salah / file tidak ter-commit | ingat path relatif **root project**; cek `git ls-files assets/audio` |
| Audio tidak muncul walau file ada | pakai `data-playback-start` | ganti ke `data-media-start` |
| Komposisi tidak terdeteksi CI | file bukan `compositions/*.html` | taruh di `compositions/` dengan ekstensi `.html` |
| `npm ci` gagal | `package-lock.json` tidak ada / basi | `npm install`, commit lock-nya |

---

## 14. Segmen pendek 10–30 detik (OneTake)

Hanya untuk segmen one-take pendek (launch film, concept short), **bukan** video 300 detik.

- Lisensi gratis: **PolyForm Noncommercial 1.0.0** → hanya proyek nonkomersial.
- Proyek komersial/klien: wajib **OneTake Pro ($79 sekali bayar)**.
- Skill `onetake` belum ada di `.agents/skills/`. Kalau dibutuhkan, kerjakan segmen itu di
  Claude Code, lalu taruh hasilnya kembali ke repo ini.

---

## 15. Cheat sheet

```bash
npm run lint                                        # cek struktur
npm run check                                       # cek layout/motion (berat)
npm run preview                                     # lihat di browser
gh workflow run render.yml -f composition=compositions/X.html
gh run list --limit 5
gh run watch
gh run download RUN_ID -D /tmp/opencode/art -R Rezkymaulanaidh/RezkyProjectVideoAI
git check-ignore -v assets/audio/vo/file.wav        # harus kosong
```

Perintah yang **tidak** dijalankan di laptop ini:
`hyperframes render`, `earshot make`, `earshot make_set`, `earshot build`, `earshot sfx render`.
