# Sakelar Bansos — Paket AI Studio (Gemini TTS)

Paket siap tempel untuk https://aistudio.google.com/generate-speech

- **Model**: `gemini-3.8-flash-tts` (atau Flash-Lite TTS; kalau di UI pilih model TTS terbaru yang tersedia)
- **Voice rekomendasi**: **Puck** (Upbeat) untuk energi; **Zubenelgenubi** (Casual) kalau mau lebih santai; **Fenrir** (Excitable) kalau mau lebih heboh
- **Format output**: WAV 24 kHz mono (default) — nanti di pipeline di-transcode ke 48 kHz
- **Catatan tag**: tag `<...>` ditulis dalam bahasa Inggris (sesuai anjuran Google), teks VO tetap bahasa Indonesia.

## 1. Style instructions (taruh di kolom style / prompt, JANGAN di kotak teks)

```text
Casual, cheeky, high-energy Indonesian promo voice, like a friend excitedly sharing a hot tip. Young adult, conversational, light smirk. Fast and punchy in the hook, slightly deadpan complaint in the problem, confident reveal, clear and helpful in the steps, urgent and excited in the close. Natural Indonesian pronunciation, with standard English pronunciation for tech terms.
```

## 2. Teks VO dengan ekspresi (salin tempel ke kotak teks)

```text
Bansos turun! <short pause> Bukan beras, bukan sembako — tapi SATU MILIAR token AI. <short pause> Gratis. <short pause> Beneran, satu miliar.

Biasanya mau coba model AI baru, dompet kena dulu. <short pause> Langganan mahal, bayar pakai dolar, kuota habis di tengah kerjaan. <sigh> Padahal kamu cuma butuh satu model buat satu tugas.

Nah, Sakelar turun tangan. <short pause> Bansos satu miliar token buat DeepSeek V empat titik satu, Flash seribu dua ratus empat belas, versi gratis. Nama modelnya: <short pause> deepseek V empat titik satu, flash seribu dua ratus empat belas, free. <short pause> Gratis di Sakelar selama kuota masih ada.

Caranya gampang. <short pause> Ambil API key di sakelar dot ai, salin nama modelnya, tempel ke aplikasi atau agent kamu. Endpoint-nya kompatibel OpenAI — tinggal ganti base URL dan API key. <short pause> Mau di Claude Code, chatbot, atau proyekmu sendiri? <short pause> Satu key, langsung jalan.

Tapi inget, namanya juga bansos — kuotanya terbatas, dan cuma selama masih ada. <short pause> Jadi mumpung belum habis, buruan ambil di sakelar dot ai lewat link di bio, kode referal A, C, S, tujuh, T, Z, V, H, atau scan QR di layar. <short pause> Sakelar — AI-nya banyak, bayarnya rupiah.
```

## Kalau tag `<...>` terbaca literal

Itu tanda model yang dipakai di AI Studio masih seri lama (mis. 2.5 / 3.1 preview). Ganti ke model TTS terbaru, atau pakai `naskah/sakelar-bansos-vo.txt` (tanpa tag) + style instructions di atas; CAPS dan tanda baca tetap memberi penekanan.
