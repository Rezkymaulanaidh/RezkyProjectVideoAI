# Naskah VO — Sakelar.ai (sakelar-promo)

- Target: **60 detik**, **9:16 vertikal 1080×1920**, 60 fps
- Format: **full motion graphics** (bukan rekaman layar)
- Gaya: hook–masalah–solusi–bukti–CTA, bahasa santai tapi meyakinkan
- VO: **direkam user** → taruh di `assets/audio/vo/sakelar-promo.mp3` (atau `.wav`)
- Nama file composition nanti: `compositions/sakelar-promo.html`
- Domain: **sakelar.ai** — satu API untuk 52 model AI, bayar rupiah lewat QRIS

> **Sebelum rekam:** ganti `[KODE_REFERAL]` dengan kode referral kamu. `[LINK_REFERAL]` dipakai di visual/CTA akhir. Kirim link + kode ke agen supaya naskah dan visual dikunci.

## Naskah VO (per adegan, perkiraan ±60 detik)

| # | Perkiraan waktu | Peran | VO (dibaca persis) | Teks di layar (ringkas) |
|---|---|---|---|---|
| 1 | 0.0–7.0 dtk | Hook | Setiap bulan kamu bayar langganan AI. Tapi kuotanya habis, kartu kredit ditolak, dan tagihannya datang dalam dolar? | "Bayar langganan AI… kuota habis, kartu ditolak, tagihan dolar?" |
| 2 | 7.0–15.0 dtk | Masalah | Padahal kalau kamu cuma butuh satu model untuk satu tugas, bayar banyak langganan itu boros. Apalagi kalau proyekmu masih kecil. | "Bayar banyak langganan = boros" · "Cukup satu model untuk satu tugas" |
| 3 | 15.0–25.0 dtk | Reveal | Kenalin, Sakelar. Satu API key untuk lima puluh dua model AI — Claude, GPT, Gemini, DeepSeek, sampai Grok — dari satu saldo rupiah. | "SAKELAR" · "1 API key · 52 model AI" · Claude · GPT · Gemini · DeepSeek · Grok |
| 4 | 25.0–36.0 dtk | Cara bayar & hemat | Cukup isi saldo lewat QRIS mulai tiga ribu rupiah, tanpa kartu kredit. Bayar sesuai token yang terpakai, harganya jelas dalam rupiah, dan saldonya nggak kedaluwarsa. | "Top-up QRIS mulai Rp3.000" · "Tanpa kartu kredit" · "Bayar per token · saldo tidak kedaluwarsa" |
| 5 | 36.0–48.0 dtk | Bukti & kompatibilitas | Endpoint-nya kompatibel dengan OpenAI, jadi tinggal ganti base URL dan API key. Mau dipakai di Claude Code, coding agent, chatbot, atau aplikasi buatanmu — satu key, semua beres. | "OpenAI-compatible" · "Ganti base URL + API key" · Claude Code · coding agent · chatbot · aplikasi |
| 6 | 48.0–60.0 dtk | CTA + referal | Yang paling enak, kamu mulai dari nominal kecil dan lihat sendiri biayanya. Daftar sekarang lewat link referal di bio, dan masukkan kode [KODE_REFERAL] waktu mendaftar. Sakelar — AI-nya banyak, bayarnya rupiah. | "Daftar: [LINK_REFERAL]" · "Kode referal: [KODE_REFERAL]" · "Sakelar — AI-nya banyak, bayarnya rupiah." |

Total perkiraan: **±141 kata** (target natural ±2,3–2,5 kata/detik + jeda; durasi final akan diukur dari file VO dengan `ffprobe` dan timing tiap segmen disesuaikan).

## Catatan baca

- Santai, seperti cerita ke teman; bukan gaya iklan teriak.
- Jeda kecil setelah "Kenalin, Sakelar." dan sebelum "Sakelar — AI-nya banyak, bayarnya rupiah."
- Angka dibaca natural: "lima puluh dua", "tiga ribu rupiah".
- Kode referal dieja jelas per huruf/angka.

## Visual yang direncanakan (draft, dikunci setelah VO masuk)

1. **Hook** — layar gelap, kartu tagihan dolar & notifikasi "kuota habis" / "kartu ditolak" bertumpuk, lalu dipecah.
2. **Masalah** — tumpukan langganan vs satu tugas; angka membengkak.
3. **Reveal** — logo/switch Sakelar, satu API key bercahaya, 52 chip model berputar jadi satu gravitasi warna.
4. **QRIS → token** — QRIS muncul, saldo rupiah mengisi, token mengalir per request; kartu kredit dicoret.
5. **Kompatibilitas** — blok `base_url` + API key tersambung ke beberapa app (Claude Code, agent, chatbot, app) dalam satu jaringan.
6. **CTA** — kartu link referal + kode `[KODE_REFERAL]`, tombol daftar, logo Sakelar mengunci; hold singkat.

Audio rencana: BGM instrumental + SFX yang sudah ada di repo (dicek lisensi/kecocokan saat produksi).
