#!/usr/bin/env node
/**
 * lyric-sync.mjs — menyelaraskan teks lirik ke word-timestamps Whisper,
 * lalu menulis composition HyperFrames yang sudah "dibakar" waktunya.
 *
 * Sumber kebenaran:
 *   naskah/<slug>-lirik.md          teks lirik (satu baris = satu baris layar)
 *   assets/lyrics/<slug>.words.json hasil `hyperframes transcribe --json`
 *
 * Keluaran:
 *   assets/lyrics/<slug>.lines.json ringkasan waktu per baris/kata
 *   compositions/<slug>-lyric.html  composition siap render
 *
 * Contoh:
 *   node scripts/lyric-sync.mjs --slug those-eyes
 *   node scripts/lyric-sync.mjs --slug those-eyes --chorus-at 62.4 --duration 30
 *
 * Tanpa words.json (mp3 belum ada) skrip tetap jalan: waktu dibagi rata
 * menurut bobot suku kata, supaya alur kerja bisa diuji lebih dulu.
 */

import fs from "node:fs";
import path from "node:path";

const ROOT = process.cwd();

// ---------------------------------------------------------------- argumen

function arg(name, fallback = "") {
  const i = process.argv.indexOf(`--${name}`);
  return i === -1 ? fallback : (process.argv[i + 1] ?? fallback);
}

const SLUG = arg("slug", "those-eyes");
const DURATION = Number(arg("duration", "30"));
const FPS = 60;

const LYRICS_PATH = arg("lyrics", `naskah/${SLUG}-lirik.md`);
const WORDS_PATH = arg("words", `assets/lyrics/${SLUG}.words.json`);
const OUT_HTML = arg("out", `compositions/${SLUG}-lyric.html`);
const OUT_LINES = arg("lines", `assets/lyrics/${SLUG}.lines.json`);
const WATERMARK = arg("watermark", "@sipalingmusik");

const read = (p) => (fs.existsSync(p) ? fs.readFileSync(p, "utf8") : null);
const readJson = (p) => {
  const raw = read(p);
  if (!raw) return null;
  try {
    return JSON.parse(raw);
  } catch {
    return null;
  }
};

// ---------------------------------------------------------------- lirik

const lyricsRaw = read(LYRICS_PATH);
if (!lyricsRaw) {
  console.error(`lirik tidak ditemukan: ${LYRICS_PATH}`);
  process.exit(1);
}

const meta = {};
const lyricLines = [];
for (const raw of lyricsRaw.split(/\r?\n/)) {
  const line = raw.trim();
  if (!line) continue;
  if (line.startsWith("#")) continue;
  const m = line.match(/^([a-z_]+)\s*:\s*(.+)$/i);
  if (m && /^(chorus_at|duration|slug|title|artist)$/i.test(m[1])) {
    meta[m[1].toLowerCase()] = m[2].trim();
    continue;
  }
  lyricLines.push(line);
}

if (!lyricLines.length) {
  console.error(`tidak ada baris lirik di ${LYRICS_PATH}`);
  process.exit(1);
}

const CHORUS_AT = Number(arg("chorus-at", meta.chorus_at ?? "0")) || 0;

// ---------------------------------------------------------------- whisper

/** Terima beberapa bentuk keluaran transcribe, keluarkan daftar kata datar. */
function flattenWords(json) {
  if (!json) return [];
  const out = [];
  const push = (w) => {
    const text = String(w.text ?? w.word ?? "").trim();
    const start = Number(w.start ?? w.start_s ?? w.begin);
    const end = Number(w.end ?? w.end_s ?? w.finish);
    if (!text || !Number.isFinite(start) || !Number.isFinite(end)) return;
    if (/[♪�]/.test(text)) return;
    if (!/\p{L}|\p{N}/u.test(text)) return;
    out.push({ text, start, end });
  };

  if (Array.isArray(json)) {
    for (const w of json) push(w);
  } else if (Array.isArray(json.words)) {
    for (const w of json.words) push(w);
  } else if (Array.isArray(json.segments)) {
    for (const s of json.segments) {
      if (Array.isArray(s.words)) for (const w of s.words) push(w);
    }
  }
  return out.sort((a, b) => a.start - b.start);
}

const words = flattenWords(readJson(WORDS_PATH));

// ---------------------------------------------------------------- cocokkan

const norm = (s) =>
  s
    .toLowerCase()
    .normalize("NFKD")
    .replace(/[^\p{L}\p{N}']/gu, "")
    .trim();

const wNorm = words.map((w) => norm(w.text));

/** Jarak edit antar dua deret token. */
function editDistance(a, b) {
  const prev = new Array(b.length + 1);
  for (let j = 0; j <= b.length; j++) prev[j] = j;
  for (let i = 1; i <= a.length; i++) {
    let diag = prev[0];
    prev[0] = i;
    for (let j = 1; j <= b.length; j++) {
      const tmp = prev[j];
      prev[j] = Math.min(
        prev[j] + 1,
        prev[j - 1] + 1,
        diag + (a[i - 1] === b[j - 1] ? 0 : 1),
      );
      diag = tmp;
    }
  }
  return prev[b.length];
}

/**
 * Cari jendela kata Whisper terbaik untuk satu baris lirik.
 * Mengembalikan { from, to } indeks kata, atau null.
 */
function bestWindow(tokens, cursor) {
  if (!tokens.length || !words.length) return null;
  let best = null;
  const lookAhead = Math.min(words.length, cursor + 60);
  for (let start = cursor; start < lookAhead; start++) {
    for (let len = Math.max(1, tokens.length - 3); len <= tokens.length + 3; len++) {
      const end = start + len;
      if (end > words.length) continue;
      const slice = wNorm.slice(start, end);
      const d = editDistance(tokens, slice);
      const score = d / Math.max(tokens.length, slice.length);
      if (!best || score < best.score) best = { start, end, score };
    }
  }
  return best && best.score <= 0.5 ? best : null;
}

const SYLL = (s) => (s.toLowerCase().match(/[aeiouy]+/g) || []).length || 1;

function splitTimes(text, start, end) {
  const parts = text.split(/\s+/).filter(Boolean);
  const weights = parts.map(SYLL);
  const total = weights.reduce((a, b) => a + b, 0);
  let t = start;
  return parts.map((p, i) => {
    const span = ((end - start) * weights[i]) / total;
    const w = { text: p, start: t, end: t + span };
    t += span;
    return w;
  });
}

/** Selaraskan semua baris; hasil dalam detik file (belum dipotong chorus). */
function align() {
  const result = [];
  let cursor = 0;
  let matched = 0;

  for (let li = 0; li < lyricLines.length; li++) {
    const text = lyricLines[li];
    const tokens = text.split(/\s+/).filter(Boolean).map(norm).filter(Boolean);
    const win = words.length ? bestWindow(tokens, cursor) : null;

    if (win) {
      const start = words[win.start].start;
      const end = words[win.end - 1].end;
      const slice = words.slice(win.start, win.end);
      // sebar kata lirik ke jendela waktu; kalau jumlahnya sama, pakai waktu asli
      let ws;
      if (slice.length === tokens.length) {
        ws = text
          .split(/\s+/)
          .filter(Boolean)
          .map((t, i) => ({ text: t, start: slice[i].start, end: slice[i].end }));
      } else {
        ws = splitTimes(text, start, end);
      }
      result.push({ text, start, end, words: ws, source: "whisper" });
      cursor = win.end;
      matched++;
    } else {
      result.push({ text, start: null, end: null, words: null, source: "pending" });
    }
  }

  // baris yang gagal: isi di antara tetangga yang sudah punya waktu
  for (let i = 0; i < result.length; i++) {
    if (result[i].start !== null) continue;
    let prev = null;
    let next = null;
    for (let j = i - 1; j >= 0; j--) if (result[j].end !== null) { prev = result[j]; break; }
    for (let j = i + 1; j < result.length; j++) if (result[j].start !== null) { next = result[j]; break; }
    const a = prev ? prev.end + 0.08 : 0.4;
    const b = next ? next.start - 0.08 : a + 3.2;
    result[i].start = a;
    result[i].end = Math.max(a + 1.2, b);
    result[i].words = splitTimes(result[i].text, result[i].start, result[i].end);
  }

  // tanpa whisper sama sekali: bagi rata 30 detik menurut bobot suku kata
  if (!matched) {
    const total = result.reduce((a, r) => a + SYLL(r.text), 0);
    let t = 1.0;
    for (const r of result) {
      const span = ((DURATION - 3.0) * SYLL(r.text)) / total;
      r.start = t;
      r.end = t + span;
      r.words = splitTimes(r.text, r.start, r.end);
      t += span;
    }
  }

  return { lines: result, matched, total: result.length };
}

const { lines, matched, total } = align();

// ---------------------------------------------------------------- potong 30 dtk

const EPS = 0.02;
const shifted = lines
  .map((l) => ({
    ...l,
    start: l.start - CHORUS_AT,
    end: l.end - CHORUS_AT,
    words: l.words.map((w) => ({ ...w, start: w.start - CHORUS_AT, end: w.end - CHORUS_AT })),
  }))
  .filter((l) => l.end > 0 && l.start < DURATION)
  .map((l) => {
    const s = Math.max(0.35, l.start);
    const e = Math.min(DURATION - 0.45, Math.max(s + 1.0, l.end));
    // jaga rasio kata di dalam jendela yang sudah di-clamp
    const scale = (e - s) / Math.max(0.001, l.end - l.start);
    return {
      ...l,
      start: s,
      end: e,
      words: l.words
        .map((w) => ({
          ...w,
          start: s + (w.start - l.start) * scale,
          end: s + (w.end - l.start) * scale,
        }))
        .filter((w) => w.end > s + EPS),
    };
  })
  .sort((a, b) => a.start - b.start);

// hindari dua baris tampil bersamaan
for (let i = 1; i < shifted.length; i++) {
  if (shifted[i].start < shifted[i - 1].end) {
    const mid = (shifted[i].start + shifted[i - 1].end) / 2;
    shifted[i - 1].end = Math.max(shifted[i - 1].start + 0.6, mid - 0.05);
    shifted[i].start = Math.min(shifted[i].end - 0.6, mid + 0.05);
  }
}

// ---------------------------------------------------------------- aset

const imgDir = path.join(ROOT, "assets/images", SLUG);
const plates = fs.existsSync(imgDir)
  ? fs
      .readdirSync(imgDir)
      .filter((f) => /\.(jpe?g|png|webp|avif)$/i.test(f))
      .sort()
      .map((f) => `assets/images/${SLUG}/${f}`)
  : [];

const audioPath = `assets/audio/song/${SLUG}.mp3`;
const hasAudio = fs.existsSync(path.join(ROOT, audioPath));

// ---------------------------------------------------------------- HTML

const esc = (s) =>
  s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

const plateHtml = plates.length
  ? plates
      .map((src, i) => {
        const start = Math.max(0, i * 5.9);
        const dur = Math.min(7.4, DURATION - start);
        return `      <div class="plate clip" id="plate-${i}" data-start="${start.toFixed(2)}" data-duration="${dur.toFixed(2)}" data-track-index="0">
        <img src="${esc(src)}" alt="" />
      </div>`;
      })
      .join("\n")
  : "";

// bokeh prosedural deterministik (tanpa Math.random) — bulatan cahaya yang melayang pelan
const seeded = (seed) => {
  let s = seed >>> 0;
  return () => {
    s = (Math.imul(s, 1664525) + 1013904223) >>> 0;
    return s / 4294967296;
  };
};
const rnd = seeded(20241222);
const bokehHtml = Array.from({ length: 18 }, (_, i) => {
  const size = 70 + Math.round(rnd() * 280);
  const left = Math.round(rnd() * 96);
  const top = Math.round(rnd() * 94);
  const warm = rnd() < 0.58;
  const rgb = warm ? "238,240,244" : "142,145,150";
  const op = (0.06 + rnd() * 0.17).toFixed(2);
  const blur = Math.round(size / 7);
  return `      <div class="bk" id="bk-${i}" style="left:${left}%;top:${top}%;width:${size}px;height:${size}px;background:radial-gradient(circle, rgba(${rgb},0.55) 0%, rgba(${rgb},0) 68%);opacity:${op};filter:blur(${blur}px)"></div>`;
}).join("\n");

const lineHtml = shifted
  .map((l, i) => {
    const wordsHtml = l.words
      .map((w, j) => `<span class="w" id="w-${i}-${j}">${esc(w.text)}</span>`)
      .join(" ");
    return `      <div class="line clip" id="line-${i}" data-start="${l.start.toFixed(2)}" data-duration="${(l.end - l.start).toFixed(2)}" data-track-index="2">
        <div class="inner" id="inner-${i}">${wordsHtml}</div>
      </div>`;
  })
  .join("\n");

const audioHtml = hasAudio
  ? `    <audio id="song" class="clip"
           src="${audioPath}"
           data-start="0"
           data-duration="${DURATION}"
           data-media-start="${CHORUS_AT}"
           data-volume="1"
           data-fade-in="0.5"
           data-fade-out="1.5"></audio>`
  : "";

const timelineData = JSON.stringify(
  shifted.map((l, i) => ({
    i,
    s: Number(l.start.toFixed(3)),
    e: Number(l.end.toFixed(3)),
    w: l.words.map((w, j) => ({
      id: `w-${i}-${j}`,
      s: Number(w.start.toFixed(3)),
      e: Number(w.end.toFixed(3)),
    })),
  })),
);

const html = `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>${SLUG}-lyric</title>
  <script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
  <style>
    html, body { margin: 0; background: #0a0a0b; }
    * { box-sizing: border-box; }

    #root {
      position: absolute; inset: 0; overflow: hidden;
      background: radial-gradient(120% 80% at 50% 18%, #2a2b2e 0%, #121214 55%, #08080a 100%);
      font-family: "Playfair Display", "EB Garamond", serif;
      color: #ecedef;
    }

    #bg { position: absolute; inset: 0; z-index: 1; }
    .plate { position: absolute; inset: 0; }
    .plate img {
      position: absolute; left: 0; top: 0;
      width: 100%; height: 100%;
      object-fit: cover;
      filter: grayscale(0.88) contrast(1.1) brightness(0.52);
      transform-origin: 50% 45%;
    }

    #wash {
      position: absolute; inset: 0; z-index: 2; pointer-events: none;
      background:
        linear-gradient(180deg, rgba(6,6,10,0.82) 0%, rgba(6,6,10,0.18) 32%, rgba(6,6,10,0.30) 62%, rgba(4,4,7,0.90) 100%),
        radial-gradient(60% 42% at 50% 52%, rgba(236,238,242,0.09) 0%, rgba(236,238,242,0) 70%);
    }

    #bokeh {
      position: absolute; inset: -12%; z-index: 3; pointer-events: none;
      mix-blend-mode: screen;
    }
    .bk { position: absolute; border-radius: 50%; }

    #vignette {
      position: absolute; inset: 0; z-index: 4; pointer-events: none;
      background: radial-gradient(78% 62% at 50% 48%, rgba(0,0,0,0) 42%, rgba(0,0,0,0.62) 100%);
    }

    #grain {
      position: absolute; inset: -8%; z-index: 5; pointer-events: none;
      opacity: 0.10; mix-blend-mode: overlay;
      background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='3' stitchTiles='stitch'/></filter><rect width='180' height='180' filter='url(%23n)' opacity='0.55'/></svg>");
      background-size: 180px 180px;
    }

    #stage {
      position: absolute; inset: 0; z-index: 10;
      perspective: 1100px;
      perspective-origin: 50% 46%;
    }

    .line {
      position: absolute;
      left: 0; right: 0; top: 50%;
      padding: 0 96px;
      transform: translateY(-50%);
      text-align: center;
    }
    .line .inner {
      transform-origin: 50% 50%;
      transform-style: preserve-3d;
      font-size: 96px;
      line-height: 1.06;
      font-weight: 700;
      letter-spacing: -0.012em;
      text-wrap: balance;
      text-shadow:
        0 0 20px rgba(255,255,255,0.30),
        0 0 54px rgba(255,255,255,0.14),
        0 10px 28px rgba(0,0,0,0.55),
        0 26px 60px rgba(0,0,0,0.45);
    }

    .w { display: inline-block; will-change: transform, color; color: #cfd2d6; }
    .w.lit {
      color: #ffffff;
      text-shadow:
        0 0 10px rgba(255,255,255,0.95),
        0 0 28px rgba(255,255,255,0.75),
        0 0 64px rgba(255,255,255,0.5),
        0 0 120px rgba(255,255,255,0.28),
        0 18px 44px rgba(0,0,0,0.5);
    }

    #title, #outro {
      position: absolute; left: 0; right: 0; z-index: 20;
      text-align: center; padding: 0 96px;
      perspective: 900px;
    }
    #title { top: 15%; transform: translateY(-50%); }
    #outro { top: 50%; transform: translateY(-50%); }
    #title .inner, #outro .inner { transform-origin: 50% 50%; }

    .t1 {
      font-size: 118px; font-weight: 900; letter-spacing: -0.02em;
      line-height: 0.98; color: #f7f8f9;
      text-shadow: 0 18px 50px rgba(0,0,0,0.65);
    }
    .t2 {
      margin-top: 26px;
      font-family: Inter, sans-serif;
      font-size: 25px; font-weight: 500;
      letter-spacing: 0.42em; text-transform: uppercase;
      color: rgba(236,237,239,0.52);
    }
    .o1 {
      font-size: 64px; font-weight: 700; font-style: italic;
      letter-spacing: 0.01em; color: rgba(247,248,249,0.95);
      text-shadow: 0 0 18px rgba(255,255,255,0.35), 0 0 50px rgba(255,255,255,0.16), 0 12px 34px rgba(0,0,0,0.6);
    }
    .o2 {
      margin-top: 22px;
      font-family: Inter, sans-serif;
      font-size: 22px; font-weight: 500;
      letter-spacing: 0.34em; text-transform: uppercase;
      color: rgba(236,237,239,0.42);
    }

    #watermark {
      position: absolute; right: 96px; bottom: 148px; z-index: 30;
      font-family: Inter, sans-serif;
      font-size: 22px; font-weight: 500;
      letter-spacing: 0.26em; text-transform: uppercase; white-space: nowrap;
      color: rgba(236,237,239,0.9);
      text-shadow: 0 2px 14px rgba(0,0,0,0.65);
      opacity: 0.38;
      pointer-events: none;
    }
  </style>
</head>
<body>
  <!-- keep-active: true — composition ini tidak dipindah ke history/ oleh CI -->
  <div id="root"
       data-composition-id="${SLUG}-lyric"
       data-start="0"
       data-duration="${DURATION}"
       data-width="1080"
       data-height="1920"
       data-fps="${FPS}">

    <div id="bg">
${plateHtml}
    </div>
    <div id="wash"></div>
    <div id="bokeh" data-layout-allow-overflow>
${bokehHtml}
    </div>
    <div id="vignette"></div>
    <div id="grain"></div>

    <div id="stage" data-layout-allow-overflow>
${lineHtml}
    </div>

    <div id="title" class="clip" data-start="0" data-duration="3.4" data-track-index="3">
      <div class="inner">
        <div class="t1">Those Eyes</div>
        <div class="t2">New West</div>
      </div>
    </div>

    <div id="outro" class="clip" data-start="${(DURATION - 2.6).toFixed(2)}" data-duration="2.6" data-track-index="4">
      <div class="inner">
        <div class="o1">Those Eyes</div>
        <div class="o2">New West</div>
      </div>
    </div>

    <div id="watermark">${esc(WATERMARK)}</div>

${audioHtml}
  </div>

  <script>
    const LINES = ${timelineData};
    const tl = gsap.timeline({ paused: true });

    // ---- latar: dorongan pelan + crossfade antar plate
    const plates = gsap.utils.toArray(".plate");
    plates.forEach((plate, i) => {
      const img = plate.querySelector("img");
      const start = Number(plate.dataset.start);
      const dur = Number(plate.dataset.duration);
      tl.fromTo(plate, { opacity: i === 0 ? 1 : 0 }, { opacity: 1, duration: 0.9, ease: "power2.inOut" }, Math.max(0, start - 0.45));
      if (img) {
        tl.fromTo(img, { scale: 1.05, xPercent: i % 2 ? 1.5 : -1.5 }, { scale: 1.16, xPercent: i % 2 ? -1.5 : 1.5, duration: dur + 0.6, ease: "none" }, start);
      }
      if (i < plates.length - 1) {
        tl.to(plate, { opacity: 0, duration: 0.9, ease: "power2.inOut" }, start + dur - 0.45);
      }
    });

    // ---- napas cahaya + grain bergerak (biar tidak pernah statis)
    tl.fromTo("#wash", { opacity: 0.75 }, { opacity: 1, duration: ${(DURATION / 2).toFixed(2)}, ease: "sine.inOut", yoyo: true, repeat: 1 }, 0);
    tl.fromTo("#grain", { backgroundPosition: "0px 0px" }, { backgroundPosition: "180px 140px", duration: ${DURATION.toFixed(2)}, ease: "none" }, 0);

    // ---- bokeh melayang: lapisan kedalaman (besar + buram = dekat, kecil = jauh)
    gsap.utils.toArray(".bk").forEach((el, i) => {
      const dir = i % 2 ? 1 : -1;
      const dx = (34 + (i % 5) * 22) * dir;
      const dy = (48 + (i % 4) * 30) * -dir;
      const baseOp = parseFloat(el.style.opacity) || 0.1;
      tl.fromTo(el, { x: -dx * 0.45, y: dy * 0.45, scale: 0.92 }, { x: dx, y: -dy, scale: 1.1, duration: ${DURATION.toFixed(2)}, ease: "sine.inOut" }, 0);
      tl.fromTo(el, { opacity: baseOp }, { opacity: Math.min(0.34, baseOp * 1.7), duration: ${(DURATION / 3).toFixed(2)}, ease: "sine.inOut", yoyo: true, repeat: 2 }, 0);
    });

    // ---- judul pembuka
    tl.fromTo("#title .t1", { opacity: 0, y: 54, rotateX: -38, filter: "blur(14px)" }, { opacity: 1, y: 0, rotateX: 0, filter: "blur(0px)", duration: 1.05, ease: "power3.out" }, 0.25);
    tl.fromTo("#title .t2", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.9, ease: "power2.out" }, 0.85);
    tl.to("#title .inner", { opacity: 0, y: -34, filter: "blur(10px)", duration: 0.55, ease: "power2.in" }, 2.85);

    // ---- baris lirik
    LINES.forEach((L) => {
      const line = document.getElementById("line-" + L.i);
      const inner = document.getElementById("inner-" + L.i);
      if (!line) return;
      const enter = Math.max(0.2, L.s - 0.18);
      tl.fromTo(line, { opacity: 0 }, { opacity: 1, duration: 0.16, ease: "none" }, enter);
      tl.fromTo(inner,
        { y: 64, rotateX: -34, rotateY: 7, scale: 0.94, filter: "blur(12px)" },
        { y: 0, rotateX: 0, rotateY: 0, scale: 1, filter: "blur(0px)", duration: 0.78, ease: "power3.out" },
        enter);
      tl.to(inner, { y: -46, rotateX: 16, scale: 0.97, filter: "blur(10px)", duration: 0.5, ease: "power2.in" }, Math.max(enter + 0.3, L.e - 0.46));
      tl.to(line, { opacity: 0, duration: 0.14, ease: "none" }, Math.max(enter + 0.3, L.e - 0.16));

      L.w.forEach((w) => {
        const el = document.getElementById(w.id);
        if (!el) return;
        tl.to(el, { color: "#ffffff", scale: 1.06, duration: 0.12, ease: "power2.out" }, Math.max(0, w.s - 0.02));
        tl.to(el, { color: "#cfd2d6", scale: 1, duration: 0.18, ease: "power2.inOut" }, Math.max(0.02, w.e - 0.04));
      });
    });

    // ---- penutup
    tl.fromTo("#outro .inner", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.8, ease: "power2.out" }, ${(DURATION - 2.2).toFixed(2)});
    tl.to("#outro .inner", { opacity: 0, duration: 0.5, ease: "power2.in" }, ${(DURATION - 0.55).toFixed(2)});

    // ---- watermark akun (kecil, transparan, di pojok kanan bawah)
    tl.fromTo("#watermark", { opacity: 0 }, { opacity: 0.38, duration: 0.9, ease: "power2.out" }, 0.6);
    tl.to("#watermark", { opacity: 0, duration: 0.45, ease: "power2.in" }, ${(DURATION - 0.5).toFixed(2)});

    window.__timelines["${SLUG}-lyric"] = tl;
  </script>
</body>
</html>
`;

fs.mkdirSync(path.dirname(OUT_HTML), { recursive: true });
fs.mkdirSync(path.dirname(OUT_LINES), { recursive: true });
fs.writeFileSync(OUT_HTML, html);

fs.writeFileSync(
  OUT_LINES,
  JSON.stringify(
    {
      slug: SLUG,
      duration: DURATION,
      chorusAt: CHORUS_AT,
      matchRate: Number((matched / Math.max(1, total)).toFixed(3)),
      lines: shifted.map((l) => ({
        start: Number(l.start.toFixed(3)),
        end: Number(l.end.toFixed(3)),
        text: l.text,
        words: l.words.map((w) => ({
          text: w.text,
          start: Number(w.start.toFixed(3)),
          end: Number(w.end.toFixed(3)),
        })),
      })),
    },
    null,
    2,
  ) + "\n",
);

console.log(
  `lyric-sync: ${shifted.length} baris, match ${matched}/${total} (${Math.round((matched / Math.max(1, total)) * 100)}%), chorus@${CHORUS_AT}s`,
);
console.log(`  -> ${OUT_HTML}`);
console.log(`  -> ${OUT_LINES}`);
if (!hasAudio) console.log(`  catatan: ${audioPath} belum ada, audio belum dipasang`);
if (!plates.length) console.log(`  catatan: ${imgDir}/ kosong, latar memakai gradient`);
