#!/usr/bin/env python3
"""Sintesis BGM instrumental 90 detik untuk sakelar-promo (numpy + ffmpeg, lisensi bersih)."""
import numpy as np
import subprocess, os, wave, tempfile

SR = 44100
DUR = 90.0
N = int(SR * DUR)
rng = np.random.default_rng(7)
t = np.arange(N) / SR
L = np.zeros(N)
R = np.zeros(N)

def env_ad(n, a, d):
    x = np.arange(n) / SR
    return np.minimum(x / max(a, 1e-4), 1.0) * np.exp(-x / max(d, 1e-4))

def add(sig, at, pan=0.0):
    i = int(at * SR)
    if i >= N: return
    n = min(len(sig), N - i)
    s = sig[:n]
    L[i:i+n] += s * np.sqrt((1 - pan) * 0.5) * 1.2
    R[i:i+n] += s * np.sqrt((1 + pan) * 0.5) * 1.2

# ---------- harmony ----------
BPM = 116.0
BEAT = 60.0 / BPM
BAR = BEAT * 4
# chord tones (root midi): Am9, Fmaj7, Cmaj7, G6 -- airy, optimistic minor
CHORDS = [
    [57, 60, 64, 67, 71],   # A C E G B
    [53, 57, 60, 64, 67],   # F A C E G
    [48, 52, 55, 59, 62],   # C E G B D
    [55, 59, 62, 64, 71],   # G B D E B
]
ROOTS = [45, 41, 48, 43]    # A2 F2 C3 G2

def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)

def pad_note(f, dur):
    n = int(dur * SR)
    x = np.arange(n) / SR
    e = np.minimum(x / 0.35, 1.0) * np.minimum((dur - x) / 0.45, 1.0)
    e = np.clip(e, 0, 1)
    s = (np.sin(2*np.pi*f*x) + 0.35*np.sin(2*np.pi*f*2.006*x) + 0.12*np.sin(2*np.pi*f*3.01*x))
    return s * e * 0.085

def pluck(f, dur=0.42, bright=1.0):
    n = int(dur * SR)
    x = np.arange(n) / SR
    e = env_ad(n, 0.006, 0.16)
    s = (np.sin(2*np.pi*f*x) + 0.42*np.sin(2*np.pi*f*2*x) + 0.18*bright*np.sin(2*np.pi*f*4*x))
    return s * e * 0.17

def bass(f, dur):
    n = int(dur * SR)
    x = np.arange(n) / SR
    e = np.minimum(x / 0.008, 1.0) * np.exp(-x / 0.34)
    e[-int(0.03*SR):] *= np.linspace(1, 0, int(0.03*SR))
    s = np.sin(2*np.pi*f*x) + 0.22*np.sin(2*np.pi*f*2*x)
    return s * e * 0.30

def kick(amp=0.5):
    n = int(0.24 * SR)
    x = np.arange(n) / SR
    f = 46 + 95 * np.exp(-x / 0.035)
    s = np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-x / 0.09)
    return s * amp

def hat(amp=0.055):
    n = int(0.055 * SR)
    noise = rng.standard_normal(n)
    noise = noise - np.convolve(noise, [0.25]*4, mode='same') * 0.98
    e = np.exp(-np.arange(n) / SR / 0.014)
    return noise * e * amp

def snare(amp=0.10):
    n = int(0.18 * SR)
    x = np.arange(n) / SR
    noise = rng.standard_normal(n)
    noise = noise - np.convolve(noise, [0.2]*2, mode='same') * 0.9
    tone = np.sin(2*np.pi*180*x)
    return (noise * 0.7 + tone * 0.32) * np.exp(-x / 0.055) * amp

def riser(dur, amp=0.05):
    n = int(dur * SR)
    noise = rng.standard_normal(n)
    # smooth sweep illusion via moving average width
    ints = np.cumsum(np.concatenate([[0], noise]))
    out = np.zeros(n)
    win = 70
    out = (ints[win:] - ints[:-win]) / win
    out = np.concatenate([np.zeros(win - 1), out])[:n]
    x = np.arange(n) / n
    e = (x ** 2) * np.minimum((1 - x) / 0.12, 1.0)
    return out * e * amp

bars = int(np.ceil(DUR / BAR))
# section colors: [pad, pluck density pattern, kick, bass on?]
def section(b):
    at = b * BAR
    if at < 10.3: return 0
    if at < 21.0: return 1
    if at < 32.9: return 2
    if at < 46.4: return 3
    if at < 62.6: return 4
    if at < 72.8: return 5
    return 6

for b in range(bars):
    at = b * BAR
    if at >= DUR: break
    ci = b % 4
    chord = CHORDS[ci]
    sec = section(b)
    # pads
    for m in chord:
        add(pad_note(hz(m), BAR + 0.3), at, pan=rng.uniform(-0.45, 0.45))
    # bass pattern: 8th-note pulse on roots (some rests)
    root = ROOTS[ci]
    pattern = [0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5] if sec not in (0, 5) else [0, 1.0, 2.0, 2.5, 3.0]
    for k, s in enumerate(pattern):
        bf = hz(root + (12 if (k % 4 == 3 and sec >= 2) else 0))
        add(bass(bf, BEAT * 0.46), at + s * BEAT, pan=0)
    # kick: sections drive
    kpat = []
    if sec == 0: kpat = [0, 2.0]
    elif sec in (1, 3, 4): kpat = [0, 1.0, 2.0, 3.0]
    elif sec in (2, 5): kpat = [0, 1.0, 1.5, 2.0, 3.0, 3.5]
    else: kpat = [0, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5]
    for s in kpat:
        add(kick(0.34 + 0.06 * (sec >= 2)), at + s * BEAT, pan=0)
    # hats 16ths
    h16 = 16 if sec >= 2 else (8 if sec >= 1 else 0)
    for i in range(h16):
        at2 = at + i * BEAT / 4
        if at2 < DUR - 0.05:
            acc = 0.06 if i % 4 == 2 else 0.032
            add(hat(acc), at2, pan=rng.uniform(-0.35, 0.35))
    # snare on beats 2 & 4 from sec 1
    if sec >= 1:
        add(snare(0.075), at + 1 * BEAT, pan=0.05)
        add(snare(0.075), at + 3 * BEAT, pan=-0.05)
    # pluck arpeggio (8th/16th) over chord tones
    steps = 8 if sec not in (2, 5, 6) else 12
    order = [0, 2, 4, 1, 3, 2, 4, 3, 1, 4, 2, 0]
    for i in range(steps):
        at2 = at + i * (BAR / steps)
        if at2 < DUR - 0.1:
            m = chord[order[i % len(order)] % len(chord)] + 12
            add(pluck(hz(m), 0.44, bright=1.0 if sec >= 2 else 0.6), at2, pan=0.42 * np.sin(i * 1.7))
    # sprinkle high bell notes on some bars
    if sec >= 1 and b % 2 == 1:
        add(pluck(hz(chord[-1] + 24), 0.8, 0.4), at + 1.5 * BEAT, pan=-0.3)
    if sec in (2, 5, 6) and b % 2 == 0:
        add(pluck(hz(chord[2] + 24), 0.7, 0.4), at + 2.5 * BEAT, pan=0.3)

# risers into scene cuts
for cut, d in [(10.3, 1.4), (21.0, 1.5), (32.9, 1.4), (46.4, 1.4), (62.6, 1.5), (72.8, 1.6), (86.6, 2.2)]:
    add(riser(d, 0.055), max(0, cut - d), pan=0)

# gentle stereo space: short comb-ish delay on side channel
delay = int(0.23 * SR)
side = (L - R) * 0.5
L += np.concatenate([np.zeros(delay), side[:-delay]]) * 0.18
R -= np.concatenate([np.zeros(delay), side[:-delay]]) * 0.18

# master: soft clip, normalize, fades
peak = np.max(np.abs(np.stack([L, R])))
gain = 0.72 / max(peak, 1e-6)
L *= gain; R *= gain
fade_in = int(0.9 * SR)
fade_out = int(1.0 * SR)
L[:fade_in] *= np.linspace(0, 1, fade_in) ** 1.1
R[:fade_in] *= np.linspace(0, 1, fade_in) ** 1.1
L[-fade_out:] *= np.linspace(1, 0, fade_out) ** 1.2
R[-fade_out:] *= np.linspace(1, 0, fade_out) ** 1.2
L = np.tanh(L * 1.05) / 1.05
R = np.tanh(R * 1.05) / 1.05

out = os.path.join(os.path.dirname(__file__), '..', 'assets', 'audio', 'bgm', 'sakelar-bgm.mp3')
out = os.path.normpath(out)
tmp = tempfile.NamedTemporaryFile(suffix='.wav', delete=False)
with wave.open(tmp.name, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    stereo = np.stack([L, R], axis=1)
    w.writeframes((np.clip(stereo, -1, 1) * 32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp.name, '-codec:a', 'libmp3lame',
                '-b:a', '192k', '-ar', str(SR), '-ac', '2', out], check=True)
os.unlink(tmp.name)
print('wrote', out)
