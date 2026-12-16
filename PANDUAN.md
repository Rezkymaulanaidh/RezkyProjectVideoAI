# PANDUAN — cara bikin video di repo ini

Kamu tidak perlu menulis HTML, GSAP, atau mengatur HyperFrames. Cukup jelaskan videonya.
Sisanya agen yang kerjakan: naskah, composition, lint, push, sampai render di GitHub Actions.

Aturan yang mengikat ada di `AGENTS.md`; file ini cara pakainya.

---

## 1. Yang kamu lakukan (pilih salah satu)

| Kamu punya | Kamu bilang ke agen kira-kira begini |
|---|---|
| **File VO** | "VO-nya sudah ada di `assets/audio/vo/profil.wav`, buatkan visualnya" |
| **Naskah/teks** | "Ini naskahnya: ... buatkan video 40 detik" |
| **Topik/tema** | "Bikin video 30 detik promo kafe, hangat, teks minimal" |
| **Cuma ide video** | "Video tentang produk skincare lokal, 20 detik, buat TikTok" |

Itu saja. Kalau deskripsimu kurang satu-dua hal, agen akan **menanyakan pilihan** (kamu tinggal
pilih, tidak perlu mengetik panjang).

---

## 2. Apa yang agen lakukan setelah itu

1. **Menampilkan rencana dulu** — maksimal 10 baris: judul, durasi, urutan adegan, teks di
   layar, status audio. Kamu setujui atau koreksi sebelum HTML ditulis.
2. **Kalau belum ada VO:** menulis naskah di `naskah/<nama>.md` dan minta kamu rekam.
3. **Menulis composition** di `compositions/<nama>.html`.
4. **Lint** sampai 0 error.
5. **QA audio** dengan Earshot kalau ada audio kustom (verdict `not launch-grade` = tidak di-push).
6. **Commit & push** ke GitHub.
7. **Actions merender** hanya composition yang berubah → MP4 muncul di Artifacts (7 hari).
8. **Melaporkan link run** dan perintah unduh artifact.

---

## 3. Bagian yang tetap perlu kamu lakukan sendiri

**Merekam/menyediakan VO.** Ini satu-satunya pekerjaan manual yang wajib dari kamu. Agen
tidak pernah membuat VO (dilarang TTS/voice cloning). SFX dan BGM instrumental **boleh**
disintesis agen secara lokal dengan numpy (lisensi bersih, tanpa sampel pihak ketiga) —
contoh: `scripts/synth-intro-v2-audio.py`.

Taruh file di:

```
assets/audio/vo/     # voiceover (dari kamu)
assets/audio/sfx/    # sound effect (boleh disintesis agen)
assets/audio/bgm/    # musik latar (boleh disintesis agen)
```

Aturan penamaan: huruf kecil, tanpa spasi, satu file per segmen kalau mau presisi —
`vo/intro-pembuka.wav`. Format: WAV 48 kHz untuk VO/SFX, MP3/AAC untuk BGM.
Folder ini ikut ter-commit ke git (tidak di-`.gitignore`).

Kalau kamu belum rekam VO, videonya tetap bisa dibuat **tanpa audio** atau menunggu naskah
diperiksa dulu — agen akan tanya.

---

## 4. Cara pantau dan ambil hasilnya

```bash
gh run list --limit 5          # run terakhir
gh run watch                     # ikuti run sampai selesai
gh run download RUN_ID -D /tmp/opencode/art -R Rezkymaulanaidh/RezkyProjectVideoAI
```

MP4 ada di `/tmp/opencode/art/<nama>/<nama>.mp4`. Cek cepat:

```bash
ffprobe -v error -select_streams v:0 \
  -show_entries stream=codec_name,width,height,r_frame_rate \
  -show_entries format=duration \
  -of default=noprint_wrappers=1 /tmp/opencode/art/<nama>/<nama>.mp4
```

Harus muncul `h264`, `1920x1080`, `60/1 fps`, durasi sesuai rencana.

Artifact disimpan **7 hari**. Hapus yang lama dari tab **Actions → run → Artifacts** (atau REST
API `DELETE /repos/{owner}/{repo}/actions/artifacts/{id}`) supaya tidak menumpuk.

---

## 5. Kalau mau tahu/ubah sendiri (referensi teknis)

### Bentuk file composition

File di `compositions/` = **dokumen HTML penuh yang berdiri sendiri**, bukan `<template>`,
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

Hal yang tidak boleh salah:

- `data-composition-id`, `window.__timelines["<id>"]`, dan nama file harus konsisten.
- `<script src>` GSAP ada **di dalam file itu sendiri** — kalau tidak, render gagal
  `missing_gsap_script`.
- Tiap elemen berwaktu punya `class="clip"` + `data-start` + `data-duration`
  (+ `data-track-index`).
- Animasi pakai `gsap.fromTo(...)`, bukan `gsap.from(...)`.
- Path dihitung **dari root project**: `assets/images/logo.png`, bukan `../assets/...`.
- Target: 1920×1080, 60fps, 15–300 detik.

### Memasang audio di composition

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
| `data-media-start` | mulai dari detik berapa di dalam file audio (bukan `data-playback-start`) |
| `data-volume` | 0–1 |
| `data-fade-in` / `data-fade-out` | durasi fade (detik) |

Durasi audio **diukur**, bukan ditebak:

```bash
ffprobe -v error -show_entries format=duration -of csv=p=0 assets/audio/vo/intro-pembuka.wav
```

### Perintah yang dipakai

```bash
npm run lint        # hyperframes lint --include-unmounted — wajib 0 error
npm run check       # hyperframes check — layout/motion/kontras (berat, opsional)
npm run preview     # lihat di browser (jangan render)
```

Di CI: `hyperframes render -c compositions/<nama>.html --output out/<nama>.mp4 --fps 60 --quality high --workers 1 --strict`.

---

## 6. QA audio (Earshot)

Berat: butuh extra `listen` (torch + transformers + librosa) dan model ~2.2 GB, 20–40 detik per
panggilan. Di laptop 6 GB sebaiknya dijalankan di CI atau mesin lain.

```bash
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install "earshot[listen] @ git+https://github.com/Leonxlnx/earshot"
earshot doctor --fetch
```

Perintah QA yang sah:

```bash
earshot critique assets/audio/vo/intro-pembuka.wav
earshot describe assets/audio/vo/intro-pembuka.wav
earshot match    assets/audio/sfx/whoosh.wav "whoosh lembut"
earshot measure  assets/audio/vo/intro-pembuka.wav   # LUFS/true peak, tanpa model
```

Gerbang QA: verdict `critique` = `launch-grade` / `needs work` / `not launch-grade` / `n.a.`.
**`not launch-grade` → jangan push.** Tidak ada verdict `off`.

**Dilarang:** `earshot make`, `make_set`, `build`, `sfx render` — itu generator SFX.

---

## 7. Troubleshooting

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| `missing_gsap_script` | GSAP tidak dimuat di file composition | tambah `<script src="...gsap.min.js">` di `<head>` |
| `root_composition_missing_html_wrapper` | file bukan dokumen HTML penuh | `<!DOCTYPE html>` + `<head>` + `<body>` |
| `missing_timeline_registry` | `window.__timelines["id"]` tidak ada | daftarkan dan samakan id |
| `clip_ends_past_root_duration` | clip lebih panjang dari root | naikkan `data-duration` root |
| `sweep_static` | ≥3 detik tanpa perubahan visual | tambah animasi/transisi |
| Timeline tidak jalan | pakai `gsap.from` | ganti `gsap.fromTo` |
| Audio tidak muncul | path salah / file belum di-commit | path relatif root; cek `git ls-files assets/audio` |
| Audio tidak muncul walau file ada | pakai `data-playback-start` | ganti `data-media-start` |
| Render skipped | push tidak menyentuh file yang dipantau | benar; atau `gh workflow run render.yml` |
| `HEAD~1` di job detect | commit pertama tanpa parent | sudah diperbaiki di workflow |

---

## 8. Checklist selesai (DoD)

- [ ] Rencana video disetujui kamu
- [ ] Composition ada di `compositions/`, `npm run lint` → 0 error
- [ ] Semua audio yang dirujuk benar-benar ada di `assets/audio/` dan sudah ter-commit
- [ ] `earshot critique` tidak berverdict `not launch-grade` (kalau dipakai)
- [ ] Sudah push, run Actions `success`, artifact terunduh
- [ ] `ffprobe` mengonfirmasi 1920×1080 / 60fps / durasi sesuai
- [ ] Tidak ada render atau pembuatan audio di laptop

---

## 9. Segmen pendek 10–30 detik (OneTake)

Hanya untuk segmen one-take pendek (launch film, concept short), **bukan** video panjang.
Gratis = PolyForm Noncommercial 1.0.0; proyek komersial/klien wajib **OneTake Pro ($79 sekali
bayar)**. Skill `onetake` belum ada di `.agents/skills/`; kalau perlu, kerjakan di Claude Code
lalu taruh hasilnya di repo.

---

## 10. Catatan repo

- Repo **publik** → menit GitHub Actions untuk runner standar tidak memotong kuota.
- Skill aktif di `.agents/skills/`: `hyperframes`, `hyperframes-cli`, `hyperframes-registry`,
  `media-use`, `earshot`, `real-sound`. Bagian audio dari `media-use`/`real-sound`/`earshot`
  **dilarang** dipakai untuk generate audio.
- `media-use` hanya untuk aset visual (gambar, ikon, logo).

Perintah yang **tidak** dijalankan di laptop ini:
`hyperframes render`, `earshot make`, `earshot make_set`, `earshot build`, `earshot sfx render`.
