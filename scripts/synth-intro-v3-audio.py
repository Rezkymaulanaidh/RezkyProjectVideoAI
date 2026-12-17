#!/usr/bin/env python3
"""BGM 50 detik untuk rezkym-intro-v3 (numpy, tanpa sampel pihak ketiga).

SFX memakai file intro2-*.wav yang sudah ada. Script ini hanya membuat BGM
supaya durasinya pas 50 detik.
"""
import os
import subprocess
import wave

import numpy as np

SR = 48000
DUR = 50.0
N = int(SR * DUR)
BGM = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "audio", "bgm")

NOTE = {}
names = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
for octv in range(2, 7):
    for i, nm in enumerate(names):
        NOTE[f"{nm}{octv}"] = 440.0 * 2 ** ((i - 9) / 12 + (octv - 4))


def add_note(buf, start, dur, freq, gain, attack=0.6, release=None, harmonics=(1.0, 0.32, 0.12)):
    n = int(dur * SR)
    i0 = int(start * SR)
    if i0 >= N:
        return
    n = min(n, N - i0)
    if n <= 0:
        return
    t = np.arange(n) / SR
    env = np.ones(n)
    a = max(1, int(attack * SR))
    a = min(a, n)
    env[:a] = np.linspace(0, 1, a)
    rel = release if release is not None else min(0.8, dur * 0.5)
    r = max(1, int(rel * SR))
    r = min(r, n)
    env[-r:] *= np.linspace(1, 0, r) ** 1.2
    sig = np.zeros(n)
    for k, h in enumerate(harmonics):
        sig += np.sin(2 * np.pi * freq * (k + 1) * t) * h
    buf[i0:i0 + n] += sig * env * gain


def add_pluck(buf, start, freq, gain, dur=1.0):
    n = min(int(dur * SR), N - int(start * SR))
    if n <= 0:
        return
    i0 = int(start * SR)
    t = np.arange(n) / SR
    env = np.exp(-t * 3.2)
    sig = np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(2 * np.pi * freq * 2 * t)
    buf[i0:i0 + n] += sig * env * gain


print("BGM 50s")
mix = np.zeros(N)

# 80 bpm -> 3.0 s per bar; 17 bar = 51 s, dipotong 50 s
chords = [
    ("Am7", ["A3", "C4", "E4", "G4"], "A2"),
    ("Fmaj7", ["F4", "A4", "C5", "E5"], "F4"),
    ("Cmaj7", ["C4", "E4", "G4", "B4"], "C3"),
    ("G6", ["G3", "B3", "D4", "E4"], "G3"),
    ("Am7", ["A3", "C4", "E4", "G4"], "A2"),
    ("Fmaj7", ["F4", "A4", "C5", "E5"], "F4"),
    ("Cmaj7", ["C4", "E4", "G4", "B4"], "C3"),
    ("G6", ["G3", "B3", "D4", "E4"], "G3"),
    ("Am7", ["A3", "C4", "E4", "G4"], "A2"),
    ("Fmaj7", ["F4", "A4", "C5", "E5"], "F4"),
    ("Cmaj7", ["C4", "E4", "G4", "B4"], "C3"),
    ("G6", ["G3", "B3", "D4", "E4"], "G3"),
    ("Am7", ["A3", "C4", "E4", "G4"], "A2"),
    ("Fmaj7", ["F4", "A4", "C5", "E5"], "F4"),
    ("Cmaj7", ["C4", "E4", "G4", "B4"], "C3"),
    ("G6", ["G3", "B3", "D4", "E4"], "G3"),
    ("Am7", ["A3", "C4", "E4", "G4"], "A2"),
]
bar = 3.0
for b, (name, notes, bass) in enumerate(chords):
    t0 = b * bar
    if t0 >= DUR:
        break
    for nm in notes:
        f = NOTE[nm]
        add_note(mix, t0, bar * 1.02, f, 0.042, attack=0.85, release=1.3)
        add_note(mix, t0, bar * 1.02, f * 1.003, 0.028, attack=1.0, release=1.3)
    add_note(mix, t0, bar * 0.96, NOTE[bass] / 2, 0.075, attack=0.35, release=0.9,
             harmonics=(1.0, 0.12))
    seq = [notes[0], notes[2], notes[1], notes[3], notes[2], notes[0], notes[3], notes[1]]
    for i in range(8):
        st = t0 + i * 0.375 + (0.0625 if i % 2 else 0.0)
        f = NOTE[seq[i]] * (2 if i in (3, 6) else 1)
        add_pluck(mix, st, f, 0.03 if i % 2 == 0 else 0.022, dur=1.1)
    add_note(mix, t0, 1.6, NOTE["E5"] * 2, 0.009, attack=0.02, release=1.4, harmonics=(1.0, 0.2))

left = mix.copy()
right = mix.copy()
d = int(0.012 * SR)
right[d:] = right[:-d] * 0.985
st = np.stack([left, right], axis=1)
peak = float(np.max(np.abs(st)))
st = st / peak * 0.72

fi = int(1.0 * SR)
st[:fi] *= np.linspace(0, 1, fi)[:, None]
fo = int(0.9 * SR)
st[-fo:] *= np.linspace(1, 0, fo)[:, None] ** 1.15

os.makedirs(BGM, exist_ok=True)
tmp = os.path.join(BGM, "_intro-v3-bgm.wav")
data = (np.clip(st, -1, 1) * 32767).astype(np.int16)
with wave.open(tmp, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(data.tobytes())
out = os.path.join(BGM, "intro-v3-bgm.mp3")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-t", str(DUR),
                "-codec:a", "libmp3lame", "-b:a", "160k", out], check=True)
os.remove(tmp)
print(f"  bgm/intro-v3-bgm.mp3  {DUR:.2f}s")
