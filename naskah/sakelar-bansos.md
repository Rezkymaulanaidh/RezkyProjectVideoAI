# Naskah VO — Sakelar.ai "Bansos 1B Token" (sakelar-bansos)

- Target: **60–65 detik**, **9:16 vertikal 1080×1920**, 60 fps
- Format: **full motion graphics** (berbasis teks + angka, bukan rekaman layar)
- Gaya: **santai meme bansos** — plesetan "bansos turun", bahasa percakapan, hook cepat
- Sumber fakta: screenshot CS Sakelar di `assets/images/Screenshot_2026-12-25_17-25-51.png`
  - Bansos **1B token** (bukan beras)
  - Model: `deepseek-v4.1-flash-1214:free`
  - Gratis di Sakelar **selama kuota masih ada**
  - Ambil API key di **sakelar.ai**, pakai di aplikasi atau agent
- VO: **direkam user** → taruh di `assets/audio/vo/sakelar-bansos.mp3` (atau `.wav`)
- Nama file composition nanti: `compositions/sakelar-bansos.html`
- Link referal: https://app.sakelar.ai/?ref=ACS7TZVH · Kode referal: **ACS7TZVH** · QR: `assets/images/sakelar-qr.png`

## Naskah VO (per adegan, perkiraan ±62 detik)

| # | Perkiraan waktu | Peran | VO (dibaca persis) | Teks di layar (ringkas) |
|---|---|---|---|---|
| 1 | 0.0–7.0 dtk | Hook | Bansos turun! Bukan beras, bukan sembako — tapi satu miliar token AI. Gratis. Beneran, satu miliar. | "BANSOS TURUN!" · "Bukan beras." · "Bukan sembako." · "1.000.000.000 token AI" · chip: GRATIS |
| 2 | 7.0–19.0 dtk | Masalah | Biasanya mau coba model AI baru, dompet kena dulu. Langganan mahal, bayar pakai dolar, kuota habis di tengah kerjaan. Padahal kamu cuma butuh satu model buat satu tugas. | "Mau coba model baru? Dompet kena dulu." · "Langganan mahal" · "Bayar dolar" · "Kuota habis" · "Cukup satu model, satu tugas" |
| 3 | 19.0–32.0 dtk | Reveal | Nah, Sakelar turun tangan. Bansos satu miliar token buat DeepSeek V4.1 Flash 1214 versi gratis. Nama modelnya: deepseek-v4.1-flash-1214:free. Gratis di Sakelar selama kuota masih ada. | "SAKELAR" · "Bansos 1B token" · "DeepSeek V4.1 Flash 1214" · `deepseek-v4.1-flash-1214:free` · "Gratis selama kuota masih ada" |
| 4 | 32.0–47.0 dtk | Cara ambil & pakai | Caranya gampang. Ambil API key di sakelar.ai, salin nama modelnya, tempel ke aplikasi atau agent kamu. Endpoint-nya kompatibel OpenAI — tinggal ganti base URL dan API key. Mau di Claude Code, chatbot, atau proyekmu sendiri? Satu key, langsung jalan. | "1. Ambil API key di sakelar.ai" · "2. Salin nama model" · "3. Tempel di aplikasi / agent" · "OpenAI-compatible" · "Claude Code · chatbot · proyekmu" · "Satu key, langsung jalan" |
| 5 | 47.0–63.0 dtk | Urgensi + CTA | Tapi inget, namanya juga bansos — kuotanya terbatas, dan cuma selama masih ada. Jadi mumpung belum habis, buruan ambil di sakelar.ai lewat link di bio, kode referal ACS7TZVH, atau scan QR di layar. Sakelar — AI-nya banyak, bayarnya rupiah. | "Kuota terbatas" · "Selama masih ada" · "app.sakelar.ai/?ref=ACS7TZVH" · "Kode referal: ACS7TZVH" · QR `sakelar-qr.png` · "AI-nya banyak, bayarnya rupiah." |

Total perkiraan: **±146 kata** (target natural ±2,3–2,5 kata/detik + jeda; durasi final diukur dengan `ffprobe` setelah VO masuk dan timing tiap segmen disesuaikan).

## Catatan baca

- Nada **santai, nyelekit, sedikit jahil** — seperti teman yang baru dapat info gratis dan buru-buru kabari. Jangan terlalu teriak.
- Hook: "Bansos turun!" dibaca cepat lalu **jeda 0,3 dtk**; "Bukan beras, bukan sembako" ada irama lucu; "**satu miliar**" ditekan.
- Angka dibaca natural: "satu miliar", "satu miliar token".
- Nama model: "**deepseek** vee empat titik satu flash seribu dua ratus empat belas, **free**".
- Kode referal dieja jelas: A–C–S–7–T–Z–V–H.
- Jeda kecil sebelum "Sakelar — AI-nya banyak, bayarnya rupiah."

## Alternatif hook (kalau mau ganti saat rekaman)

1. "Stop scroll! Bansos turun — bukan beras, bukan sembako, tapi satu miliar token AI. Dan ini gratis."
2. "Kapan terakhir kali kamu dapat bansos? Nah, hari ini giliran kamu — satu miliar token AI, gratis, tinggal ambil."

## Rencana visual (draft, dikunci setelah VO masuk)

1. **Hook** — latar gelap, judul raksasa "BANSOS TURUN!" masuk dengan hentakan, lalu kata "beras" dan "sembako" dicoret satu per satu; angka `1.000.000.000` menghitung naik jadi chip token.
2. **Masalah** — kartu tagihan dolar, notifikasi "kuota habis", dan ikon dompet menipis bertumpuk; lalu dirapikan jadi satu baris "satu model, satu tugas".
3. **Reveal** — logo Sakelar, kartu "Bansos 1B token", nama model `deepseek-v4.1-flash-1214:free` tampil seperti terminal/typing, badge hijau "GRATIS · selama kuota masih ada".
4. **Cara pakai** — 3 langkah berurutan (API key → model → tempel), blok `base_url` + API key, lalu ikon Claude Code / chatbot / aplikasi tersambung dalam satu jaringan.
5. **CTA** — hitungan kuota menipis (visual urgensi), link referal + kode `ACS7TZVH` + QR, logo Sakelar mengunci; hold singkat.

Audio rencana (setelah VO masuk): BGM instrumental + SFX yang disintesis lokal (numpy, lisensi bersih) dan diselaraskan ke waveform VO.
