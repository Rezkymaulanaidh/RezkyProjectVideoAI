#!/usr/bin/env python3
"""Synthesize small SFX + ambient BGM for ras-promo (numpy + stdlib wave)."""
import numpy as np, wave, os, subprocess, math, random

SR = 48000
OUT = "/home/rfl/RezkyProjectVideoAI/assets/audio"
SFX = os.path.join(OUT, "sfx")
BGM = os.path.join(OUT, "bgm")
os.makedirs(SFX, exist_ok=True)
os.makedirs(BGM, exist_ok=True)
rng = np.random.default_rng(7)
random.seed(7)


def t_axis(dur):
    return np.arange(int(dur * SR)) / SR


def norm(x, peak=0.88):
    m = np.max(np.abs(x)) if len(x) else 1.0
    return x * (peak / m) if m > 1e-9 else x


def fade_edges(x, ms=4):
    n = int(SR * ms / 1000)
    if len(x) > 2 * n:
        x[:n] *= np.linspace(0, 1, n)
        x[-n:] *= np.linspace(1, 0, n)
    return x


def bandpass_fft(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    mask = ((f >= lo) & (f <= hi)).astype(float)
    # soft edges
    return np.fft.irfft(X * mask, n=len(x))


def write_wav(name, x, stereo=False, peak=0.88):
    x = norm(x, peak)
    if stereo and x.ndim == 1:
        x = np.stack([x, x], axis=1)
    path = os.path.join(SFX, name)
    data = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    ch = 2 if data.ndim == 2 else 1
    with wave.open(path, "wb") as w:
        w.setnchannels(ch)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())
    print("wrote", name, f"{len(data)/SR:.2f}s")


def whoosh(dur=0.75, f0=180, f1=520, tone_amp=0.35, seed=1, reverse=False):
    r = np.random.default_rng(seed)
    t = t_axis(dur)
    n = len(t)
    env = np.sin(np.pi * t / dur) ** 2.2
    noise = r.standard_normal(n)
    noise = bandpass_fft(noise, 250, 3800)
    sweep = f0 + (f1 - f0) * (t / dur)
    ph = 2 * np.pi * np.cumsum(sweep) / SR
    tone = np.sin(ph) * 0.5 + np.sin(2.01 * ph) * 0.16
    x = noise * env * 0.75 + tone * env * tone_amp
    if reverse:
        x = x[::-1]
    return fade_edges(x, 8)


def blip(freq=1200, dur=0.07, amp=1.0, decay=34):
    t = t_axis(dur)
    return amp * np.sin(2 * np.pi * freq * t) * np.exp(-t * decay)


def pop(seed=3):
    r = np.random.default_rng(seed)
    d = 0.26
    t = t_axis(d)
    f = 130 + 320 * np.exp(-t * 26)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t * 15)
    click = bandpass_fft(r.standard_normal(len(t)), 800, 5200) * np.exp(-t * 70) * 0.45
    buzz = np.sign(np.sin(2 * np.pi * 82 * t)) * np.exp(-t * 20) * 0.10
    return fade_edges(body * 0.85 + click + buzz, 3)


def typing(dur=2.0, rate=13, seed=4, tail_click=True):
    r = np.random.default_rng(seed)
    x = np.zeros(int(dur * SR))
    tcur = 0.02
    while tcur < dur - 0.08:
        cl = bandpass_fft(r.standard_normal(int(0.035 * SR)), 1400, 5200)
        tt = np.arange(len(cl)) / SR
        cl = cl * np.exp(-tt * 120) * r.uniform(0.45, 1.0)
        i = int(tcur * SR)
        x[i:i + len(cl)] += cl[: len(x) - i]
        # low thock body
        tb = t_axis(0.03)
        th = np.sin(2 * np.pi * r.uniform(180, 260) * tb) * np.exp(-tb * 150) * 0.5
        x[i:i + len(th)] += th[: len(x) - i]
        tcur += r.uniform(0.55, 1.45) / rate
    return fade_edges(x, 5)


def tick(seed=5, freq=2100):
    t = t_axis(0.11)
    x = np.sin(2 * np.pi * freq * t) * np.exp(-t * 95) + 0.4 * np.sin(2 * np.pi * freq * 0.5 * t) * np.exp(-t * 60)
    r = np.random.default_rng(seed)
    x += bandpass_fft(r.standard_normal(len(t)), 2500, 7000) * np.exp(-t * 160) * 0.3
    return fade_edges(x, 2)


def step_node(seed=6):
    t = t_axis(0.3)
    f = 320 + 240 * np.exp(-t * 30)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-t * 16) * 0.8
    x += np.sin(2 * np.pi * 660 * t) * np.exp(-t * 24) * 0.25
    return fade_edges(x, 4)


def bar_rise(dur=1.7, f0=220, f1=660):
    t = t_axis(dur)
    f = f0 * (f1 / f0) ** (t / dur)
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = (t / dur) ** 0.7 * (1 - np.exp(-t * 3))
    env[-int(0.08 * SR):] *= np.linspace(1, 0, int(0.08 * SR))
    x = np.sin(ph) * 0.55 + np.sin(2 * ph) * 0.18 + np.sin(3 * ph) * 0.06
    x = x * env + bandpass_fft(rng.standard_normal(len(t)), 600, 5000) * env * 0.18
    return fade_edges(x, 6)


def chime(dur=1.4, base=880):
    t = t_axis(dur)
    parts = [(1.0, 0.55, 3.2), (1.5, 0.3, 4.2), (2.0, 0.22, 5.2), (2.67, 0.16, 6.2), (4.0, 0.08, 8.5)]
    x = 0
    for ratio, amp, dec in parts:
        x = x + amp * np.sin(2 * np.pi * base * ratio * t + rng.uniform(0, 2 * np.pi)) * np.exp(-t * dec)
    x = x + 0.25 * np.sin(2 * np.pi * base * 0.5 * t) * np.exp(-t * 2.8)
    return fade_edges(x, 6)


def impact_fail(seed=8):
    dur = 0.85
    t = t_axis(dur)
    f = 95 * np.exp(-t * 1.8) + 46
    ph = 2 * np.pi * np.cumsum(f) / SR
    low = np.sin(ph) * np.exp(-t * 4.5) * 1.0
    buzz = np.sign(np.sin(2 * np.pi * 78 * t)) * np.exp(-t * 6) * 0.22
    crack = bandpass_fft(np.random.default_rng(seed).standard_normal(len(t)), 500, 5000) * np.exp(-t * 40) * 0.45
    x = low + buzz + crack
    x += 0.2 * np.sin(2 * np.pi * 330 * t) * np.exp(-t * 18)
    return fade_edges(x, 4)


def ding(dur=1.0, freq=1568):
    t = t_axis(dur)
    x = np.sin(2 * np.pi * freq * t) * np.exp(-t * 5.5) * 0.7 + np.sin(2 * np.pi * freq * 0.5 * t) * np.exp(-t * 4) * 0.4
    x += np.sin(2 * np.pi * freq * 1.5 * t) * np.exp(-t * 9) * 0.18
    return fade_edges(x, 5)


def badge_pop():
    x = np.zeros(int(0.55 * SR))
    p = pop(11)[: int(0.3 * SR)]
    x[: len(p)] += p * 0.9
    for i, (f, off) in enumerate([(1318, 0.08), (1760, 0.16), (2093, 0.24)]):
        b = blip(f, 0.22, 0.4, 30)
        st = int(off * SR)
        x[st: st + len(b)] += b[: len(x) - st]
    return fade_edges(x, 4)


def logo_sting():
    dur = 2.1
    t = t_axis(dur)
    # A minor add9 rising chord with shimmer
    notes = [(220.0, 0.30, 0.0), (329.63, 0.25, 0.03), (440.0, 0.24, 0.06), (493.88, 0.18, 0.09), (659.25, 0.2, 0.12), (880.0, 0.16, 0.16)]
    x = np.zeros(len(t))
    for f, a, off in notes:
        tt = np.clip(t - off, 0, None)
        env = (1 - np.exp(-tt * 40)) * np.exp(-tt * 2.2)
        ph = 2 * np.pi * f * t
        x += a * env * (np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph))
    # soft sub
    x += 0.28 * np.sin(2 * np.pi * 110 * t) * np.exp(-t * 1.6) * (1 - np.exp(-t * 30))
    # sparkle
    for off in [0.25, 0.42, 0.55, 0.72]:
        b = blip(random.choice([1760, 2093, 2637]), 0.2, 0.12, 22)
        st = int(off * SR)
        x[st: st + len(b)] += b[: len(x) - st]
    return fade_edges(x, 12)


write_wav("ras-intro-type.wav", typing(2.0, 14, 4))
write_wav("ras-whoosh-1.wav", whoosh(0.72, 160, 480, seed=21))
write_wav("ras-whoosh-2.wav", whoosh(0.78, 200, 620, seed=22, reverse=False))
write_wav("ras-whoosh-3.wav", whoosh(0.70, 260, 760, seed=23))
for nm, dur, f0, f1, sd in [("ras-whoosh-1.wav", 0.72, 160, 480, 21), ("ras-whoosh-2.wav", 0.80, 220, 660, 22), ("ras-whoosh-3.wav", 0.70, 280, 820, 23)]:
    pass
write_wav("ras-error-pop.wav", pop())
write_wav("ras-badge-pop.wav", badge_pop())
write_wav("ras-tick-tiers.wav", tick())
write_wav("ras-node-step.wav", step_node())
write_wav("ras-bar-rise.wav", bar_rise(1.75))
write_wav("ras-ring-gate.wav", chime(1.4, 880))
write_wav("ras-hard-fail.wav", impact_fail())
write_wav("ras-eval-ding.wav", ding())
write_wav("ras-typing-loop.wav", typing(2.6, 12, 9))
write_wav("ras-logo-sting.wav", logo_sting())

# ---------------- BGM : ambient tech, 96 bpm, 104.2 s, stereo ----------------
DUR = 104.2
N = int(DUR * SR)
L = np.zeros(N)
R = np.zeros(N)


def add_note(buf_l, buf_r, freq, start, dur, amp, pan=0.0, wave_type="sine", attack=0.01, release=0.25, vib=0.0):
    n = int(dur * SR)
    i0 = int(start * SR)
    if i0 >= N:
        return
    n = min(n, N - i0)
    t = np.arange(n) / SR
    if wave_type == "sine":
        ph = 2 * np.pi * freq * t + vib * np.sin(2 * np.pi * 5.0 * t)
        s = np.sin(ph) + 0.30 * np.sin(2 * np.pi * 2 * freq * t)
    elif wave_type == "pluck":
        ph = 2 * np.pi * freq * t
        s = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)) * np.exp(-t * 4.5)
    elif wave_type == "tri":
        ph = (t * freq) % 1.0
        s = 4 * np.abs(ph - 0.5) - 1
    else:
        s = np.sin(2 * np.pi * freq * t)
        s = np.sign(s) * np.abs(s) ** 0.6
    env = np.ones(n)
    a = int(attack * SR)
    r = int(release * SR)
    if a > 0 and a < n:
        env[:a] = np.linspace(0, 1, a)
    if r > 0 and r < n:
        env[-r:] *= np.linspace(1, 0, r)
    s = s * env * amp
    ang = (pan + 1) * math.pi / 4
    buf_l[i0:i0 + n] += s * math.cos(ang)
    buf_r[i0:i0 + n] += s * math.sin(ang)


BPM = 96.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT

# chord voicings (Hz)
CHORDS = [
    [110.0, 164.81, 246.94, 261.63, 329.63],   # Am9-ish
    [87.31, 130.81, 164.81, 220.0, 261.63],    # Fmaj7
    [65.41, 98.0, 123.47, 164.81, 196.0],      # Cmaj7
    [98.0, 146.83, 164.81, 246.94, 293.66],    # G6
]
ROOTS = [55.0, 43.65, 32.7, 49.0]

n_bars = int(DUR / BAR) + 1
for b in range(n_bars):
    t0 = b * BAR
    ci = b % 4
    chord = CHORDS[ci]
    # Pad chord: whole bar with overlapping release
    for j, f in enumerate(chord):
        amp = 0.085 if j < 3 else 0.06
        add_note(L, R, f, t0, BAR + 0.9, amp, pan=-0.55 + j * 0.27, wave_type="sine", attack=0.55, release=1.1, vib=0.35)
        add_note(L, R, f * 1.005, t0 + 0.02, BAR + 0.8, amp * 0.6, pan=0.5 - j * 0.22, wave_type="tri", attack=0.7, release=1.0)
    # Sub bass on beats 1 & 3
    root = ROOTS[ci] * 2
    for bb in [0, 2]:
        add_note(L, R, root * 2, t0 + bb * BEAT, BEAT * 0.92, 0.16, pan=0.0, wave_type="sine", attack=0.02, release=0.22)
    # Soft pulse bass every beat (very quiet)
    for bb in range(4):
        add_note(L, R, root * 2, t0 + bb * BEAT, BEAT * 0.4, 0.05, pan=0.0, wave_type="tri", attack=0.04, release=0.12)
    # Pluck arpeggio on 8th grid
    grid = 8
    for g in range(grid):
        if random.random() < 0.62:
            pick = random.choice(chord)
            f5 = pick * (4 if random.random() < 0.5 else 8)
            if f5 > 2400:
                f5 /= 2
            pan = random.uniform(-0.7, 0.7)
            add_note(L, R, f5, t0 + g * BEAT / 2, 0.9, 0.055, pan=pan, wave_type="pluck", attack=0.003, release=0.5)
            # echo
            add_note(L, R, f5, t0 + g * BEAT / 2 + BEAT * 0.75, 0.7, 0.022, pan=-pan, wave_type="pluck", attack=0.003, release=0.5)
    # Soft hats on offbeats
    for bb in range(4):
        for off in [0.5]:
            st = t0 + (bb + off) * BEAT
            if random.random() < 0.8:
                n = int(0.05 * SR)
                i0 = int(st * SR)
                if i0 + n < N:
                    h = bandpass_fft(rng.standard_normal(n), 6000, 12000) * np.exp(-np.arange(n) / SR * 80) * 0.035
                    L[i0:i0 + n] += h * 0.8
                    R[i0:i0 + n] += h * 1.0
    # Sparkle note once per 2 bars
    if b % 2 == 1:
        add_note(L, R, random.choice([1318.5, 1568.0, 1760.0]), t0 + BAR * 0.75, 0.9, 0.035, pan=random.uniform(-0.6, 0.6), wave_type="pluck", attack=0.004, release=0.5)

# gentle lowpass-ish smoothing (moving average) to soften highs
for arr in (L, R):
    k = 3
    arr[:] = np.convolve(arr, np.ones(k) / k, mode="same")
# fade in/out
fi = int(0.8 * SR)
fo = int(2.0 * SR)
L[:fi] *= np.linspace(0, 1, fi); R[:fi] *= np.linspace(0, 1, fi)
L[-fo:] *= np.linspace(1, 0, fo); R[-fo:] *= np.linspace(1, 0, fo)
peak = max(np.max(np.abs(L)), np.max(np.abs(R)))
L *= 0.86 / peak; R *= 0.86 / peak
stereo = np.stack([L, R], axis=1)
tmp_wav = "/tmp/opencode/ras-bgm.wav"
with wave.open(tmp_wav, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((stereo * 32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", tmp_wav, "-codec:a", "libmp3lame", "-b:a", "160k", os.path.join(BGM, "ras-bgm.mp3")], check=True)
print("wrote ras-bgm.mp3")
