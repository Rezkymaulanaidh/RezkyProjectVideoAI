# naskah/

Naskah VO (teks) untuk kamu rekam sendiri. Agen yang menulis file di sini; kamu yang
merekam suaranya, lalu taruh hasilnya di `assets/audio/vo/`.

## Format file

Nama file = nama video, sama dengan file composition dan nama MP4:

```
naskah/promo-kafe.md   →   compositions/promo-kafe.html   →   promo-kafe.mp4
assets/audio/vo/promo-kafe.wav
```

## Isi file

Satu baris = satu kalimat yang dibaca. Perkiraan durasi memakai ±2,5 kata per detik
(bahasa Indonesia ±150 kata/menit), jadi kalimat 15 kata ≈ 6 detik.

```markdown
# promo-kafe — naskah VO

Total perkiraan: 28 detik

## Segmen 1 — 0:00–0:07 (7 dtk, ±17 kata)
Setiap pagi dimulai dari satu cangkir yang benar.

## Segmen 2 — 0:07–0:15 (8 dtk, ±20 kata)
Biji pilihan, disangrai mingguan, digiling tepat sebelum kamu datang.

## Segmen 3 — 0:15–0:28 (13 dtk, ±32 kata)
Tempatnya tenang, colokannya ada, dan baristanya hafal pesananmu.
```

## Setelah kamu rekam

1. Simpan VO sebagai WAV 48 kHz di `assets/audio/vo/<nama>.wav`.
2. Beri tahu agen. Agen mengukur durasi asli dengan `ffprobe` dan menyesuaikan timing video —
   perkiraan di naskah hanya ancar-ancar, durasi VO yang asli yang dipakai.
