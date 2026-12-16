#!/usr/bin/env python3
"""Synthesize SFX + instrumental BGM for rezkym-intro-v2 (numpy, deterministic).

No voiceover, no third-party samples: everything is generated from oscillators
and filtered noise, so the licence is clean. Cue times come from the composition
timeline (frames / 60).
"""
import numpy as np
import wave
import os
import subprocess

SR = 48000
ROOT = "/home/rfl/RezkyProjectVideoAI"
SFX = os.path.join(ROOT, "assets/audio/sfx")
BGM = os.path.join(ROOT, "assets/audio/bgm")
os.makedirs(SFX, exist_ok=True)
os.makedirs(BGM, exist_ok=True)


def t_axis(dur):
    return np.arange(int(round(dur * SR))) / SR


def norm(x, peak=0.9):
    m = np.max(np.abs(x)) if len(x) else 1.0
    return x * (peak / m) if m > 1e-9 else x


def fade_edges(x, ms=6):
    n = max(1, int(SR * ms / 1000))
    if len(x) > 2 * n:
        x[:n] *= np.linspace(0, 1, n)
        x[-n:] *= np.linspace(1, 0, n)
    return x


def bandpass(x, lo, hi, soft=0.25):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    mask = np.ones_like(f)
    mask[f < lo] = np.clip((f[f < lo] / max(lo, 1e-6)) ** 2, 0, 1)
    mask[f > hi] = np.clip((hi / np.maximum(f[f > hi], 1e-6)) ** 2, 0, 1)
    if soft:
        mask = mask ** (1 + soft)
    return np.fft.irfft(X * mask, n=len(x))


def write_wav(name, x, peak=0.9):
    x = norm(fade_edges(x), peak)
    path = os.path.join(SFX, name)
    data = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())
    print(f"  sfx/{name:26s} {len(data)/SR:5.2f}s")


# ---------------------------------------------------------------- primitives
def click(seed=11, bright=2600.0, body=760.0, dur=0.16):
    r = np.random.default_rng(seed)
    t = t_axis(dur)
    tick = np.sin(2 * np.pi * bright * t) * np.exp(-t * 120)
    thock = np.sin(2 * np.pi * body * t) * np.exp(-t * 55) * 0.7
    dust = bandpass(r.standard_normal(len(t)), 1800, 9000) * np.exp(-t * 90) * 0.16
    return tick * 0.55 + thock + dust


def whoosh(dur=0.85, f0=170, f1=560, lo=240, hi=4200, seed=21, amp=0.8):
    r = np.random.default_rng(seed)
    t = t_axis(dur)
    env = np.sin(np.pi * (t / dur) ** 0.82) ** 2.0
    noise = bandpass(r.standard_normal(len(t)), lo, hi)
    sweep = f0 + (f1 - f0) * (t / dur) ** 1.3
    ph = 2 * np.pi * np.cumsum(sweep) / SR
    tone = np.sin(ph) * 0.42 + np.sin(2.005 * ph) * 0.12
    return fade_edges((noise * 0.85 + tone) * env * amp, 10)


def thud(freq=72.0, dur=0.55, seed=31, knock=150.0):
    t = t_axis(dur)
    body = np.sin(2 * np.pi * (freq + 40 * np.exp(-t * 22)) * t) * np.exp(-t * 9)
    knockk = np.sin(2 * np.pi * knock * t) * np.exp(-t * 46) * 0.28
    r = np.random.default_rng(seed)
    air = bandpass(r.standard_normal(len(t)), 180, 2600) * np.exp(-t * 26) * 0.18
    return body + knockk + air


def tick(freq=1500.0, dur=0.05, decay=90.0):
    t = t_axis(dur)
    return np.sin(2 * np.pi * freq * t) * np.exp(-t * decay)


def bell(freq, dur=1.2, decay=4.2, shimmer=2.76):
    t = t_axis(dur)
    x = np.sin(2 * np.pi * freq * t) * np.exp(-t * decay)
    x += np.sin(2 * np.pi * freq * shimmer * t) * np.exp(-t * (decay * 1.9)) * 0.22
    x += np.sin(2 * np.pi * freq * 4.07 * t) * np.exp(-t * (decay * 3.1)) * 0.08
    return x * np.minimum(1, t * 300)


# ---------------------------------------------------------------- SFX cues
print("SFX")
write_wav("intro2-toggle.wav", click(seed=11, bright=2900, body=820, dur=0.18))
write_wav("intro2-flip.wav", whoosh(dur=0.95, f0=150, f1=640, lo=220, hi=5200, seed=22, amp=0.9))
write_wav("intro2-flip-land.wav", thud(freq=64, dur=0.7, seed=32, knock=132))
write_wav("intro2-click-soft.wav", click(seed=13, bright=2100, body=620, dur=0.13), peak=0.72)
write_wav("intro2-scroll.wav", whoosh(dur=0.8, f0=210, f1=430, lo=320, hi=2600, seed=24, amp=0.6))
write_wav("intro2-swipe.wav", whoosh(dur=0.36, f0=320, f1=780, lo=520, hi=3600, seed=25, amp=0.5))
write_wav("intro2-card-land.wav", thud(freq=150, dur=0.22, seed=33, knock=320) * 0.7, peak=0.55)
write_wav("intro2-cut.wav", thud(freq=58, dur=0.65, seed=34, knock=120), peak=0.8)
write_wav("intro2-count.wav", whoosh(dur=0.8, f0=420, f1=900, lo=700, hi=5200, seed=26, amp=0.35))
write_wav("intro2-pullback.wav", whoosh(dur=0.7, f0=520, f1=180, lo=240, hi=3200, seed=27, amp=0.55))
write_wav("intro2-pins.wav", whoosh(dur=0.62, f0=190, f1=470, lo=300, hi=3000, seed=28, amp=0.55))
write_wav("intro2-pin-push.wav", whoosh(dur=0.95, f0=160, f1=520, lo=200, hi=2800, seed=29, amp=0.6))
write_wav("intro2-contact-land.wav", thud(freq=66, dur=0.6, seed=35, knock=126), peak=0.72)
write_wav("intro2-email-click.wav", click(seed=15, bright=2400, body=700, dur=0.16))
_b1 = bell(880, 1.5, 3.4) * 0.6
_b2 = bell(1318.5, 1.3, 3.0) * 0.45
_ch = np.zeros(int(1.5 * SR))
_ch[: len(_b1)] += _b1
_o = int(0.11 * SR)
_ch[_o: _o + len(_b2)] += _b2[: len(_ch) - _o]
write_wav("intro2-chime.wav", _ch, peak=0.62)

# one file for the 13 contribution cells popping in
cell_starts = [(w - 49) * 9 + d * 2 for (w, d, _) in
               [(49, 0, 2), (51, 0, 2), (52, 0, 3), (52, 1, 4), (50, 2, 2), (52, 2, 4),
                (49, 3, 4), (49, 4, 2), (49, 5, 1), (51, 5, 1), (49, 6, 1), (50, 6, 1), (51, 6, 3)]]
cell_starts.sort()
cells = np.zeros(int(1.4 * SR))
rng = np.random.default_rng(41)
for i, st in enumerate(cell_starts):
    p = tick(1180 + 90 * (i % 5) + 40 * (i // 5), 0.09, 70) * 0.5
    p += bandpass(rng.standard_normal(len(p)), 2000, 7000) * np.exp(-t_axis(0.09) * 90) * 0.12
    o = int(st / 60 * SR)
    cells[o:o + len(p)] += p[: len(cells) - o]
write_wav("intro2-cells.wav", cells, peak=0.5)

# ---------------------------------------------------------------- BGM
print("BGM")
DUR = 30.0
N = int(DUR * SR)
t = np.arange(N) / SR
mix = np.zeros(N)

NOTE = {"A2": 110.0, "C3": 130.81, "E3": 164.81, "G3": 196.0, "A3": 220.0,
        "B3": 246.94, "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23,
        "G4": 392.0, "A4": 440.0, "B4": 493.88, "C5": 523.25, "E5": 659.26}


def add_note(buf, start, dur, freq, gain, attack=0.6, release=None, harmonics=(1.0, 0.32, 0.12)):
    n0 = int(start * SR)
    n = int(dur * SR)
    if n0 >= len(buf):
        return
    n = min(n, len(buf) - n0)
    tt = np.arange(n) / SR
    env = np.minimum(1, tt / max(attack, 1e-3))
    if release is None:
        release = min(1.4, dur * 0.5)
    env *= np.clip((dur - tt) / max(release, 1e-3), 0, 1)
    sig = np.zeros(n)
    for i, h in enumerate(harmonics):
        if h:
            sig += h * np.sin(2 * np.pi * freq * (i + 1) * tt + 0.4 * i)
    buf[n0:n0 + n] += sig * env * gain


def add_pluck(buf, start, freq, gain, dur=0.9):
    n0 = int(start * SR)
    n = min(int(dur * SR), len(buf) - n0)
    if n <= 0:
        return
    tt = np.arange(n) / SR
    env = np.exp(-tt * 5.4) * np.minimum(1, tt * 260)
    sig = np.sin(2 * np.pi * freq * tt) + 0.28 * np.sin(2 * np.pi * freq * 2 * tt) \
        + 0.1 * np.sin(2 * np.pi * freq * 3 * tt)
    buf[n0:n0 + n] += sig * env * gain


# 80 bpm -> 0.75 s beat, 3.0 s bar, exactly 10 bars in 30 s
chords = [
    ("Am7", ["A3", "C4", "E4", "G4"], "A2"),
    ("Am7", ["A3", "C4", "E4", "G4"], "A2"),
    ("Fmaj7", ["F4", "A4", "C5", "E5"], "F4"),
    ("Fmaj7", ["F4", "A4", "C5", "E5"], "F4"),
    ("Cmaj7", ["C4", "E4", "G4", "B4"], "C3"),
    ("Cmaj7", ["C4", "E4", "G4", "B4"], "C3"),
    ("G6", ["G3", "B3", "D4", "E4"], "G3"),
    ("G6", ["G3", "B3", "D4", "E4"], "G3"),
    ("Am7", ["A3", "C4", "E4", "G4"], "A2"),
    ("Fmaj7", ["F4", "A4", "C5", "E5"], "F4"),
]

bar = 3.0
for b, (name, notes, bass) in enumerate(chords):
    t0 = b * bar
    # pad: long, quiet, slightly detuned pair
    for k, nm in enumerate(notes):
        f = NOTE[nm]
        add_note(mix, t0, bar * 1.02, f, 0.042, attack=0.85, release=1.3)
        add_note(mix, t0, bar * 1.02, f * 1.003, 0.028, attack=1.0, release=1.3)
    # sub
    add_note(mix, t0, bar * 0.96, NOTE[bass] / 2, 0.075, attack=0.35, release=0.9,
             harmonics=(1.0, 0.12))
    # gentle pulse on beat 1 and 3
    for off in (0.0, 1.5):
        tick_n = int(0.3 * SR)
        tt = np.arange(tick_n) / SR
        n0 = int((t0 + off) * SR)
        if n0 + tick_n < N:
            mix[n0:n0 + tick_n] += np.sin(2 * np.pi * 62 * tt) * np.exp(-tt * 12) * 0.05
    # pluck arpeggio, eighths, soft and airy
    seq = [notes[0], notes[2], notes[1], notes[3], notes[2], notes[0], notes[3], notes[1]]
    for i in range(8):
        st = t0 + i * 0.375 + (0.0625 if i % 2 else 0.0)
        f = NOTE[seq[i]] * (2 if i in (3, 6) else 1)
        add_pluck(mix, st, f, 0.03 if i % 2 == 0 else 0.022, dur=1.1)
    # bar-start shimmer
    add_note(mix, t0, 1.6, NOTE["E5"] * 2, 0.009, attack=0.02, release=1.4, harmonics=(1.0, 0.2))

# stereo: pad centred, plucks widened by a tiny delay on the right channel
left = mix.copy()
right = mix.copy()
d = int(0.012 * SR)
right[d:] = right[:-d] * 0.985
st = np.stack([left, right], axis=1)
st = norm(st, 0.72)
# fade in / out
fi = int(1.0 * SR)
st[:fi] *= np.linspace(0, 1, fi)[:, None]
fo = int(2.2 * SR)
st[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.4

tmp = os.path.join(BGM, "_intro-v2-bgm.wav")
data = (np.clip(st, -1, 1) * 32767).astype(np.int16)
with wave.open(tmp, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(data.tobytes())
out = os.path.join(BGM, "intro-v2-bgm.mp3")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp,
                "-codec:a", "libmp3lame", "-b:a", "160k", out], check=True)
os.remove(tmp)
print(f"  bgm/intro-v2-bgm.mp3       {DUR:.2f}s")

# ---------------------------------------------------------------- cue sheet
cues = [
    ("intro2-toggle.wav", 166), ("intro2-flip.wav", 170), ("intro2-flip-land.wav", 214),
    ("intro2-click-soft.wav", 334), ("intro2-scroll.wav", 338),
    ("intro2-swipe.wav", 404), ("intro2-card-land.wav", 432),
    ("intro2-swipe.wav", 486), ("intro2-card-land.wav", 506),
    ("intro2-swipe.wav", 560), ("intro2-card-land.wav", 582),
    ("intro2-swipe.wav", 646), ("intro2-card-land.wav", 666),
    ("intro2-swipe.wav", 720), ("intro2-card-land.wav", 742),
    ("intro2-cut.wav", 782), ("intro2-count.wav", 800), ("intro2-cells.wav", 836),
    ("intro2-pullback.wav", 1048), ("intro2-pins.wav", 1172), ("intro2-pin-push.wav", 1288),
    ("intro2-contact-land.wav", 1530), ("intro2-email-click.wav", 1594),
    ("intro2-chime.wav", 1608),
]
print("\ncue sheet (data-start seconds):")
for name, fr in cues:
    print(f'  <audio class="clip" src="assets/audio/sfx/{name}" data-start="{fr/60:.3f}" '
          f'data-hf-media-start-basis="local" data-track-index="12" data-volume="0.7"></audio>')
