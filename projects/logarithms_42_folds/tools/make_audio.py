#!/usr/bin/env python3
"""Original sound design for "42 Folds to the Moon", synthesised from the cue sheet (no samples, no licensed music).

Bed:  a kalimba ostinato (D major, 84 BPM, I-vi-IV-V loop restarted at every act), soft pad and sub; the hook's
      ascent doubles the pulse under a riser and drops to silence on fold 42 until the Moon is touched.
SFX:  paper foley (folds, crinkles, slides, tag flutters, page turns), pencil and ink scratches, stamps, plucks for
      counting tokens, snips, a seismograph rumble, candles, true-pitch piano octaves, coins, a bell for the payoffs.
Mix:  --voice <48k mono wav> writes audio/final_mix.wav with voice-referenced ducking (music -20 dB / SFX -14 dB
      under speech, -12 / -8 dB in pauses, per-hit ceilings), then normalise with ffmpeg loudnorm (two-pass).
Outputs: audio/bed.wav, audio/sfx.wav, audio/sound_design_mix.wav, audio/final_mix.wav (48 kHz stereo)."""
import json, math, re, subprocess, sys, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt, lfilter

ROOT = Path(__file__).resolve().parents[1]
AUD = ROOT / "audio"
SR = 48000
T = json.load(open(AUD / "timing.json"))
FPS = 30
N_FRAMES = int(round(T["duration"] * FPS))
DUR = N_FRAMES / FPS
N = int(round(DUR * SR))
rng = np.random.default_rng(42)

cue = {}
for s in T["sentences"]: cue.update(s["cues"])
sent = {s["id"]: s for s in T["sentences"]}
acts = {a["id"]: a for a in T["acts"]}
def C(k): return cue[k] if k in cue else sent[k]["start"]
def S_(sid): return sent[sid]["start"]
def E_(sid): return sent[sid]["end"]
def wt(sid, word, n=0):
    hits = [w["t0"] for w in sent[sid]["words"] if re.sub(r"[^\w\-]", "", w["w"]).lower() == word]
    return hits[n]
NARR_END = T["narration_end"]

# ---------------------------------------------------------------- filters and helpers
def tt(d): return np.arange(int(max(1, d * SR))) / SR
def _sos(kind, fc, order=2):
    if kind == "band": return butter(order, [max(20, fc[0]), min(SR / 2 - 100, fc[1])], "bandpass", fs=SR, output="sos")
    return butter(order, min(SR / 2 - 100, max(10, fc)), kind, fs=SR, output="sos")
def lp(x, fc, o=2): return sosfilt(_sos("low", fc, o), x)
def hp(x, fc, o=2): return sosfilt(_sos("high", fc, o), x)
def bp(x, f0, f1, o=2): return sosfilt(_sos("band", (f0, f1), o), x)
def tv_lp(x, fc, block=256):
    """time-varying one-pole lowpass (fc array, per-sample)."""
    y = np.empty_like(x); zi = np.zeros(1)
    for i in range(0, len(x), block):
        f = float(np.mean(fc[i:i + block]))
        a = 1 - math.exp(-2 * math.pi * f / SR)
        y[i:i + block], zi = lfilter([a], [1, -(1 - a)], x[i:i + block], zi=zi)
    return y
def noise(d): return rng.standard_normal(int(max(1, d * SR)))
def env_ar(d, a=0.005, r=None):
    x = tt(d); r = r or d * 0.4
    return np.minimum(1, x / max(a, 1e-4)) * np.exp(-np.maximum(0, x - a) / r)

L = np.zeros(N, np.float32); R = np.zeros(N, np.float32)       # sfx bus
BL = np.zeros(N, np.float32); BR = np.zeros(N, np.float32)     # bed bus
def put(sig, t0, gain=1.0, pan=0.0, bus="sfx"):
    i0 = int(round(t0 * SR))
    if i0 >= N or i0 + len(sig) <= 0: return
    a, b = max(0, i0), min(N, i0 + len(sig))
    seg = np.asarray(sig[a - i0:b - i0], np.float32) * gain
    gl, gr = math.cos((pan + 1) * math.pi / 4), math.sin((pan + 1) * math.pi / 4)
    if bus == "sfx": L[a:b] += seg * gl * 1.414; R[a:b] += seg * gr * 1.414
    else: BL[a:b] += seg * gl * 1.414; BR[a:b] += seg * gr * 1.414

def lay(out, sig, t0):
    """add sig into out at t0 seconds, clipped to out's length."""
    i = int(t0 * SR); n = max(0, min(len(sig), len(out) - i))
    out[i:i + n] += sig[:n]
    return out

def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)

# ---------------------------------------------------------------- instruments
def kalimba(f, d=1.8, vel=1.0):
    x = tt(d)
    s = np.sin(2 * np.pi * f * x) * np.exp(-x / 0.9)
    s += 0.30 * np.sin(2 * np.pi * f * 5.95 * x) * np.exp(-x / 0.08)          # tine overtone
    s += 0.12 * np.sin(2 * np.pi * f * 2.0 * x) * np.exp(-x / 0.35)
    click = bp(noise(0.012), 2000, 6000) * np.exp(-tt(0.012) / 0.003) * 0.25
    s[:len(click)] += click
    return s * np.minimum(1, x / 0.002) * 0.35 * vel
def pluck(f, d=0.6, vel=1.0):
    x = tt(d)
    s = np.sin(2 * np.pi * f * x) + 0.4 * np.sin(4 * np.pi * f * x) * np.exp(-x / 0.08)
    return s * np.exp(-x / (d * 0.3)) * np.minimum(1, x / 0.002) * 0.4 * vel
def bell(f=880.0, d=3.0, vel=1.0):
    x = tt(d); s = np.zeros_like(x)
    for m, a, tau in ((1, 1.0, 1.0), (2.0, 0.5, 0.6), (2.76, 0.35, 0.4), (5.4, 0.18, 0.18), (8.9, 0.08, 0.08)):
        s += a * np.sin(2 * np.pi * f * m * x) * np.exp(-x / (tau * d * 0.5))
    return s * np.minimum(1, x / 0.002) * 0.35 * vel
def piano(f, d=2.4, vel=1.0):
    x = tt(d); s = np.zeros_like(x)
    for k in range(1, 9):
        fk = f * k * (1 + 0.0004 * k * k)
        s += (0.9 / k ** 1.2) * np.sin(2 * np.pi * fk * x) * np.exp(-x / (1.4 / (1 + 0.35 * k)))
    ham = lp(noise(0.02), 3000) * np.exp(-tt(0.02) / 0.005) * 0.3
    s[:len(ham)] += ham
    return s * np.minimum(1, x / 0.003) * 0.32 * vel
def thump(f0=140.0, f1=45.0, d=0.5, vel=1.0):
    x = tt(d); ph = 2 * np.pi * (f1 * x + (f0 - f1) * 0.05 * (1 - np.exp(-x / 0.05)))
    return (np.sin(ph) * np.exp(-x / 0.12) + lp(noise(d), 500) * np.exp(-x / 0.03) * 0.4) * 0.8 * vel
def snap(d=0.04, vel=1.0):
    return hp(noise(d), 1800) * np.exp(-tt(d) / 0.006) * 0.5 * vel
def stamp(vel=1.0):
    s = thump(170, 55, 0.45, 1.0); sn = snap(0.05, 1.2); s[:len(sn)] += sn
    return s * vel
def tap(f=1800.0, vel=1.0):
    x = tt(0.06); return (np.sin(2 * np.pi * f * x) * np.exp(-x / 0.012) + snap(0.06, 0.4)) * 0.45 * vel
def pop(f=900.0, vel=1.0):
    x = tt(0.12); fs = f * (1 + 0.6 * np.exp(-x / 0.01))
    return np.sin(2 * np.pi * np.cumsum(fs) / SR) * np.exp(-x / 0.035) * 0.5 * vel
def crinkle(d=0.35, vel=1.0, density=0.03, f0=1800, f1=8000):
    n = int(d * SR)
    grains = (rng.random(n) < density).astype(float) * rng.uniform(0.3, 1.0, n)
    g = lfilter([1], [1, -0.985], grains)
    s = bp(noise(d), f0, f1) * np.clip(g, 0, 3) * 0.35
    x = tt(d); return s * np.sin(np.pi * np.clip(x / d, 0, 1)) ** 0.6 * vel
def swish(d=0.4, f0=500.0, f1=4000.0, vel=1.0):
    n = noise(d); x = np.linspace(0, 1, len(n))
    fc = f0 * (f1 / f0) ** np.sin(np.pi * x / 2)
    y = tv_lp(n, fc); y = y - tv_lp(y, np.maximum(60, fc * 0.15))
    return y * np.sin(np.pi * x) ** 1.4 * 1.4 * vel
def fold(vel=1.0, pitch=1.0):
    s = swish(0.38, 400 * pitch, 3500 * pitch, 0.8); c = crinkle(0.32, 0.9)
    out = np.zeros(int(0.7 * SR)); lay(out, s, 0); lay(out, c, 0.06); lay(out, thump(120 * pitch, 50, 0.3, 0.35), 0.32)
    return out * vel
def page_turn(vel=1.0):
    s = swish(1.0, 250, 5000, 1.0); c = crinkle(0.8, 0.7, 0.02)
    out = np.zeros(int(1.1 * SR)); lay(out, s, 0); lay(out, c, 0.15)
    return out * vel
def flutter(d=0.55, vel=1.0):
    n = int(d * SR); x = tt(d)
    flap = (np.sin(2 * np.pi * 13 * x) > 0.6).astype(float) * np.exp(-x / 0.18)
    s = bp(noise(d), 1200, 6000) * lfilter([0.08], [1, -0.92], flap) * 3.0
    return s * vel
def pencil(d=0.45, vel=1.0):
    x = tt(d); n = hp(noise(d), 2500)
    am = (0.4 + 0.6 * np.abs(np.sin(2 * np.pi * (14 + 6 * np.sin(2 * np.pi * 1.7 * x)) * x))) ** 2
    return n * am * np.sin(np.pi * np.clip(x / d, 0, 1)) ** 0.5 * 0.22 * vel
def ink(d=0.4, vel=1.0): return lp(pencil(d, vel), 6000) * 0.8
def snip(vel=1.0):
    out = np.zeros(int(0.25 * SR))
    for k, t0 in enumerate((0.0, 0.07)):
        x = tt(0.09); m = (np.sin(2 * np.pi * 3100 * x) + 0.6 * np.sin(2 * np.pi * 4730 * x)) * np.exp(-x / 0.015) * 0.3
        m += snap(0.09, 0.7)
        lay(out, m, t0)
    return out * vel
def whoosh(d=0.8, f0=300.0, f1=4500.0, vel=1.0): return swish(d, f0, f1, vel)
def riser(d=10.0, vel=1.0):
    n = noise(d); x = np.linspace(0, 1, len(n))
    fc = 200 * (7000 / 200) ** x
    y = tv_lp(n, fc); y = y - tv_lp(y, fc * 0.15)
    tone = np.sin(2 * np.pi * np.cumsum(110 * 4 ** x) / SR) * 0.3 + np.sin(2 * np.pi * np.cumsum(165 * 4 ** x) / SR) * 0.2
    return (y * 1.6 + tone) * x ** 2.0 * 0.6 * vel
def rumble(d=1.5, vel=1.0):
    x = tt(d); y = lp(noise(d), 110, 4) * 4
    return y * np.sin(np.pi * np.clip(x / d, 0, 1)) ** 0.7 * vel
def candle_on(vel=1.0):
    d = 0.5; x = tt(d); y = lp(noise(d), 900) * 2
    return y * np.minimum(1, x / 0.08) * np.exp(-x / 0.18) * vel
def coin(vel=1.0):
    x = tt(0.6); s = np.zeros_like(x)
    for f, a, tau in ((2350, 1.0, 0.18), (3810, 0.6, 0.12), (5420, 0.35, 0.07), (6930, 0.2, 0.05)):
        s += a * np.sin(2 * np.pi * f * x) * np.exp(-x / tau)
    return s * 0.18 * vel + np.pad(snap(0.03, 0.5), (0, len(x) - int(0.03 * SR)))
def whirr(d=0.6, up=False, vel=1.0):
    x = tt(d); f = (220 * 3 ** (x / d)) if up else (660 / 3 ** (x / d))
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.2
    return lp(s, 2500) * np.sin(np.pi * np.clip(x / d, 0, 1)) * vel
def shimmer(d=1.5, vel=1.0):
    x = tt(d); s = np.zeros_like(x)
    for f in (1318.5, 1760, 2217.5, 2637, 3322):
        s += np.sin(2 * np.pi * f * x + rng.uniform(0, 6)) * (0.6 + 0.4 * np.sin(2 * np.pi * rng.uniform(3, 7) * x))
    return s / 5 * np.sin(np.pi * np.clip(x / d, 0, 1)) ** 2 * 0.35 * vel
def tick_clock(vel=1.0): return tap(3200, 0.6 * vel)
def geiger(d=3.0, rate=9.0, vel=1.0):
    out = np.zeros(int(d * SR))
    k = 0.0
    while True:
        k += rng.exponential(1 / rate)
        if k > d - 0.02: break
        lay(out, snap(0.01, 0.6), k)
    return out * vel
def bubble(f=500.0, vel=1.0):
    x = tt(0.15); fs = f * (1 + 1.5 * x / 0.15)
    return np.sin(2 * np.pi * np.cumsum(fs) / SR) * np.exp(-x / 0.05) * 0.35 * vel
def glide(d=1.2, f0=300.0, f1=900.0, vel=1.0):
    x = tt(d); f = f0 * (f1 / f0) ** (x / d)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)) * np.sin(np.pi * np.clip(x / d, 0, 1)) ** 0.8 * 0.22 * vel
def steps(t0, t1, every=0.36, vel=0.5, pan=0.0):
    k = 0
    while t0 + k * every < t1:
        put(thump(220, 120, 0.08, 0.35 * vel) + np.pad(snap(0.02, 0.2 * vel), (0, int(0.08 * SR) - int(0.02 * SR))), t0 + k * every, 1.0, pan)
        k += 1

PENTA = [62, 64, 66, 69, 71, 74, 76, 78, 81, 83, 86]           # D major pentatonic from D4
def pn(i): return mtof(PENTA[int(i) % len(PENTA)] + 12 * (int(i) // len(PENTA)))

# ================================================================ BED
BPM = 84.0; BEAT = 60.0 / BPM
PROG = [[50, 57, 62, 64, 66, 69], [47, 54, 59, 62, 66, 69], [43, 50, 55, 59, 62, 66], [45, 52, 57, 59, 62, 64]]
T_ASC = 17.30
sections = [(0.35, T_ASC, "sparse"), (T_ASC, C("f42") - 0.05, "drive"), (C("moonhit"), acts["CH1"]["start"] - 0.6, "soft")]
for a in ("CH1", "CH2", "CH3", "CH4", "CH5"):
    sections.append((acts[a]["start"] - 0.55, acts[a]["end"] + 0.4, "flow"))
sections.append((acts["END"]["start"] - 0.55, NARR_END + 0.1, "soft"))
sections.append((NARR_END + 0.1, DUR, "outro"))
modes = {"sparse": (BEAT, 0.75, 0.55), "drive": (BEAT / 4, 0.95, 0.6), "soft": (BEAT, 0.6, 0.45), "flow": (BEAT / 2, 0.7, 0.5),
         "outro": (BEAT / 2, 0.55, 0.45)}
for (t0, t1, mode) in sections:
    step, dens, vel = modes[mode]
    k = 0
    while t0 + k * step < t1:
        tn = t0 + k * step
        bar = int(((tn - t0) / BEAT) // 4); chord = PROG[bar % 4]
        pos = k % 8
        if (k * step) % (4 * BEAT) < 1e-6:                     # chord change: bass and pad
            put(np.sin(2 * np.pi * mtof(chord[0] - 12) * tt(4 * BEAT + 1.0)) * env_ar(4 * BEAT + 1.0, 0.08, 1.6) * 0.30, tn, 1.0, 0.0, "bed")
            for m in chord[1:5]:
                d = 4 * BEAT + 1.2; x = tt(d)
                pad = (np.sin(2 * np.pi * mtof(m) * x) + 0.3 * np.sin(2 * np.pi * mtof(m) * 1.003 * x)) * np.minimum(1, x / 0.6) * np.minimum(1, (d - x) / 0.6)
                put(lp(pad, 1500) * 0.035, tn, 1.0, rng.uniform(-0.5, 0.5), "bed")
        if rng.random() < dens:
            idx = [2, 3, 4, 5, 4, 3, 5, 2][pos]
            m = chord[idx] + (12 if (mode == "drive" and (k // 8) % 2 == 1) else 0)
            accent = 1.0 if pos in (0, 4) else 0.75
            put(kalimba(mtof(m + 12 if mode in ("sparse", "soft", "outro") else m), 1.6 if mode != "drive" else 0.8, vel * accent),
                tn + rng.normal(0, 0.006), 1.0, rng.uniform(-0.45, 0.45), "bed")
        k += 1
# end chord rings over the end screen
for m in (50, 57, 62, 66, 69, 76):
    put(kalimba(mtof(m + 12), 4.0, 0.8), NARR_END + 0.05 + 0.04 * (m % 5), 1.0, (m % 7 - 3) * 0.12, "bed")

# bed level automation (before the voice ducking)
tg = np.arange(N) / SR
keys = [(0, 0.0), (0.3, 0.7), (T_ASC - 0.3, 0.75), (C("f42") - 0.3, 1.0), (C("f42") - 0.05, 0.0), (C("moonhit") - 0.02, 0.0),
        (C("moonhit") + 0.05, 0.8), (C("real"), 0.6), (acts["CH1"]["start"], 0.7)]
dark0, dark1 = wt("s8", "dark"), wt("s8", "add")
keys += [(dark0 - 0.3, 0.7), (dark0 + 0.3, 0.25), (dark1 - 0.2, 0.25), (dark1 + 0.4, 0.6), (S_("s10") - 0.3, 0.6), (S_("s10") + 0.2, 0.3),
         (S_("n1") - 0.6, 0.3), (S_("n1"), 0.7), (DUR - 2.5, 0.7), (DUR, 0.0)]
keys.sort()
lvl = np.interp(tg, [k[0] for k in keys], [k[1] for k in keys]).astype(np.float32)
BL *= lvl; BR *= lvl

# ================================================================ SFX
def X(sig, t, g=1.0, pan=0.0): put(sig, t, g, pan)
# act page turns
for a in ("CH1", "CH2", "CH3", "CH4", "CH5", "END"):
    X(page_turn(0.9), acts[a]["start"] - 0.62, 0.9)
# ---------------- HOOK
X(crinkle(0.5, 0.8), C("sheet") - 0.05, 0.8, -0.2); X(swish(0.4, 600, 3000, 0.5), C("sheet"), 0.6)
X(pop(1400), C("tenth"), 0.6, 0.4); X(tap(2600), C("tenth") + 0.25, 0.6, 0.4)
for k, tf in enumerate((C("f1"), C("f2"), C("f3"))):
    X(fold(1.0, 1 + 0.15 * k), tf - 0.05, 0.9, 0.1)
for k, wd in enumerate(("two", "four", "eight")):
    X(stamp(0.7), wt("h2", wd), 0.7); X(kalimba(pn(3 + 2 * k), 1.2), wt("h2", wd), 0.5)
X(whoosh(0.9, 300, 3500, 0.6), C("moon") - 0.2, 0.7, 0.3)
for k in range(4): X(tap(2200 + 200 * k, 0.5), C("moon") + 0.15 + 0.12 * k, 0.6, 0.4)
for tg_ in (C("thousand"), C("million")): X(flutter(0.5, 0.9), tg_ - 0.05, 0.8, -0.1); X(tap(2000), tg_ + 0.35, 0.5)
X(pop(700), C("guess"), 0.6, 0.5)
t_ = C("guess") + 0.25
while t_ < T_ASC - 0.1: X(tick_clock(), t_, 0.7, 0.3); t_ += 0.5
X(riser(C("f42") - T_ASC, 1.0), T_ASC, 0.55)
# fold counter clicks during the ascent (k(t) as in the hook scene)
MOON_CONTACT = 376.292e6
ASC = [(T_ASC, 3.0), (wt("h5", "twenty-three"), 23.0), (C("f27"), 27.0), (C("f32"), 32.0), (C("f42"), 41.0), (C("moonhit"), math.log2(MOON_CONTACT / 1e-4))]
def asc_k(t):
    if t <= ASC[0][0]: return ASC[0][1]
    for (t0, v0), (t1, v1) in zip(ASC[:-1], ASC[1:]):
        if t <= t1:
            u = (t - t0) / max(1e-6, t1 - t0); u = u * u * (3 - 2 * u); return v0 + (v1 - v0) * u
    return ASC[-1][1]
prev = 3
for i in range(int((C("moonhit") - T_ASC) * 200)):
    t = T_ASC + i / 200
    k = int(asc_k(t))
    if k > prev:
        X(tap(1500 + 40 * k, 0.55), t, 0.6, 0.0); prev = k
X(whoosh(0.8, 200, 3000, 0.6), wt("h5", "twenty-three") - 0.3, 0.6, -0.3)
X(whoosh(0.7, 800, 6000, 0.7), C("f27") - 0.1, 0.6, 0.4)
X(shimmer(2.0, 0.8), C("f32") - 0.2, 0.7)
X(bell(880, 3.5, 1.0), C("moonhit"), 0.9); X(stamp(1.0), C("moonhit"), 0.9); X(shimmer(2.0, 0.6), C("moonhit") + 0.1, 0.7)
X(swish(0.5, 500, 3000, 0.6), C("real") - 0.1, 0.7, -0.3); X(crinkle(0.5, 0.6), C("real"), 0.6, -0.3)
X(page_turn(0.7), C("arith") + 0.25, 0.7)
X(ink(0.8), C("islog"), 0.8); X(pencil(0.6), C("howmany") + 0.1, 0.8)
X(pop(1100), C("head") - 0.1, 0.6, -0.4)
for k, tg_ in enumerate((C("quake"), C("ears"), C("money"))): X(flutter(0.5, 0.8), tg_ - 0.05, 0.7, 0.2 + 0.2 * k)
# ---------------- CH1
w = wt
X(flutter(0.5, 0.7), S_("c1") - 0.6, 0.6)
for k in range(3):
    X(fold(1.0, 1 + 0.12 * k), w("c1", "two", k) - 0.2, 0.85); X(kalimba(pn(2 + 2 * k), 1.0), w("c1", "two", k), 0.5)
for k in range(2): X(tap(2000), w("c1", "times", k), 0.5)
X(tap(1600), w("c1", "is"), 0.5); X(stamp(0.8), w("c1", "eight") + 0.2, 0.7)
X(swish(0.5, 600, 3500, 0.6), w("c2", "power") - 0.35, 0.7); X(stamp(0.8), w("c2", "three"), 0.8); X(kalimba(pn(7), 1.4), w("c2", "three"), 0.5)
X(pencil(0.4), w("c2", "three", 1) - 0.1, 0.7); X(pencil(0.4), w("c2", "eight") - 0.1, 0.7)
X(swish(0.6, 300, 2500, 0.6), w("c3", "logarithm") + 0.2, 0.7)
X(thump(160, 60, 0.4, 0.7), w("c3", "machine") - 0.2, 0.7); X(pop(800), w("c3", "machine") - 0.1, 0.5)
X(whirr(0.55, False, 1.0), w("c3", "backwards"), 0.6); X(flutter(0.5, 0.7), C("back") + 0.1, 0.6)
X(pop(600), w("c3", "backwards") + 0.12, 0.6, -0.4); X(tap(1400), w("c3", "eight"), 0.6, 0.5)
X(stamp(0.9), w("c4", "three"), 0.8, -0.4); X(kalimba(pn(5), 1.2), w("c4", "three"), 0.4)
X(ink(0.45), w("c4", "log"), 0.7)
for k, t0 in enumerate((w("c4", "two"), w("c4", "eight"), w("c4", "three", 1))):
    X(whoosh(0.4, 600, 4000, 0.4), t0 - 0.4, 0.5); X(kalimba(pn(4 + 2 * k), 1.0), t0, 0.5)
X(stamp(0.8), w("c4", "three", 1), 0.7)
X(swish(0.7, 400, 2500, 0.5), S_("c5") + 0.2, 0.6); steps(S_("c5"), S_("c5") + 1.2, 0.34, 0.6, -0.6)
for k, wd in enumerate(("base", "target", "answer")): X(pencil(0.45), w("c5", wd) - 0.1, 0.7, (k - 1) * 0.4); X(kalimba(pn(3 + k), 1.0), w("c5", wd), 0.4)
X(swish(0.6, 500, 3000, 0.6), S_("c6") - 0.5, 0.6); X(tap(1200), S_("c6") + 0.25, 0.6, -0.7)
for sid, ans, tans in (("c6", "three", w("c6", "three")), ("c7", "four", w("c7", "four", 1)), ("c8", "one", w("c8", "one", 1))):
    X(ink(0.45), w(sid, "log"), 0.6); X(stamp(0.8), tans, 0.7)
for k in range(3): X(pop(900 + 100 * k), w("c6", "ten", k + 1) - 0.05, 0.5, 0.4); X(pluck(pn(3 + k), 0.5), w("c6", "ten", k + 1) + 0.05, 0.6, 0.4)
t0f, t1f = w("c7", "fold") - 0.1, w("c7", "times") + 0.15
for k in range(4): ts = t0f + k * (t1f - t0f) / 3.0; X(crinkle(0.3, 0.8), ts, 0.7, 0.4); X(pluck(pn(3 + k), 0.5), ts, 0.6, 0.4)
X(pencil(0.4), w("c7", "eighty-one", 1) - 0.05, 0.6, 0.5)
X(pop(900), w("c8", "one") - 0.05, 0.5, 0.4); X(pluck(pn(3), 0.5), w("c8", "one") + 0.05, 0.6, 0.4)
X(swish(0.6, 500, 3000, 0.5), S_("c9") - 0.4, 0.6); steps(S_("c9"), S_("c9") + 1.3, 0.22, 0.4, 0.6)
X(ink(0.4), w("c9", "log"), 0.6); X(whoosh(0.4, 500, 3500, 0.5), w("c9", "one", 1) - 0.4, 0.5); X(pop(600), w("c9", "one", 1) + 0.25, 0.6)
X(pop(1000), w("c10", "one", 0), 0.4, 0.2); X(pop(1100), w("c10", "one", 1), 0.4, 0.3); X(pencil(0.35), w("c10", "turn"), 0.5)
X(stamp(0.6), C("none"), 0.6); X(crinkle(0.4, 0.5), C("none"), 0.5, -0.4); X(stamp(0.8), C("zero"), 0.7); X(kalimba(pn(2), 1.2), C("zero"), 0.4)
for k in range(5): X(tap(1700, 0.5), w("c10", "every") + k / 3.2, 0.5)
X(ink(0.45), w("c11", "log"), 0.6); X(pop(500), w("c11", "do") - 0.1, 0.6, 0.5)
t_cut = [C("cut") + 0.05, w("c11", "sheet") - 0.05, w("c11", "times") + 0.15]
for k, tc in enumerate(t_cut):
    X(snip(1.0), tc - 0.05, 0.8, -0.3); X(flutter(0.6, 0.5), tc + 0.3, 0.5, -0.2); X(stamp(0.5), tc + 0.3, 0.5, -0.5)
X(pop(800), w("c11", "holding"), 0.5, -0.3); X(stamp(0.9), C("minus3"), 0.8); X(kalimba(pn(1), 1.4), C("minus3"), 0.4)
X(crinkle(0.9, 0.7, 0.02), C("ruler") - 0.15, 0.6); X(swish(0.9, 300, 2500, 0.5), C("ruler") - 0.15, 0.6)
X(thump(200, 80, 0.25, 0.6), C("one0") + 0.15, 0.6); X(kalimba(pn(3), 1.0), C("one0") + 0.2, 0.4)
t_r0 = C("right") + 0.05
steps(t_r0, t_r0 + 1.8, 0.3, 0.5, 0.3)
for k in range(1, 4): X(pluck(pn(3 + k), 0.5), t_r0 + 1.8 * (k - 0.5) / 3, 0.6, 0.3 + 0.1 * k)
X(thump(240, 100, 0.2, 0.5), C("left") - 0.1, 0.5)
steps(C("left"), C("left") + 1.05, 0.18, 0.4, -0.3)
for k in range(1, 4): X(pluck(pn(3 - k + 1), 0.5), C("left") + 1.05 * (k - 0.5) / 3, 0.6, -0.1 * k)
# ---------------- CH2
X(flutter(0.5, 0.7), S_("d1") - 0.45, 0.6); X(pop(700), w("d1", "ten") - 0.15, 0.6, -0.5)
t_num = [w("d2", "ten"), w("d2", "hundred"), w("d2", "thousand"), w("d2", "ten", 1)]
t_log = [w("d2", "one"), w("d2", "two"), w("d2", "three"), w("d2", "four")]
for k in range(4):
    X(ink(0.35), t_num[k] - 0.05, 0.5); X(pencil(0.25), t_log[k] - 0.3, 0.4); X(stamp(0.6), t_log[k], 0.6); X(kalimba(pn(2 + k), 1.0), t_log[k], 0.45)
t_z = w("d2", "counts") - 0.1
for k in range(4):
    for j in range(k + 1): X(pluck(pn(5 + j), 0.3, 0.7), t_z + 0.25 * k + 0.07 * j, 0.45)
X(crinkle(0.8, 0.6, 0.02), S_("d3") - 0.2, 0.6); X(flutter(0.5, 0.7), w("d3", "five") - 0.1, 0.6, 0.4); X(pop(800), w("d3", "four"), 0.5, 0.4)
X(swish(0.8, 400, 3000, 0.6), C("tendigit") - 0.15, 0.6); X(flutter(0.5, 0.7), C("tendigit") + 0.3, 0.6, 0.5)
for k in range(10): X(tap(1500 + 60 * k, 0.4), S_("d4") + 0.03 * k, 0.4); X(pluck(pn(k), 0.25, 0.6), w("d4", "number") + 0.045 * k, 0.35)
X(pencil(0.25), w("d4", "minus") - 0.05, 0.6); X(stamp(0.7), w("d4", "one"), 0.6)
X(swish(1.2, 300, 3000, 0.5), w("d5", "ruler") - 0.1, 0.6, 0.6); X(crinkle(0.6, 0.7), w("d5", "page") - 0.2, 0.7, 0.8)
X(thump(120, 50, 0.4, 0.5), w("d6", "moon") - 0.1, 0.6, 0.7); X(pencil(0.9, 0.8), w("d6", "moon") - 0.1, 0.4); X(pop(900), w("d6", "sheet") - 0.1, 0.5, -0.6)
X(swish(0.5, 2000, 6000, 0.3), w("d6", "vanishes"), 0.5, -0.6)
X(crinkle(0.8, 0.8, 0.025), C("logscale") + 0.1, 0.6)
for k in range(4): X(pop(700 + 120 * k), C("logscale") + 0.6 + 0.15 * k, 0.4)
for k in range(12): X(tap(1800 + 50 * k, 0.35), w("d7", "each") + 0.11 * k, 0.45, -0.6 + 0.1 * k)
for k in range(12): X(pluck(pn(k), 0.3, 0.6), w("d7", "twelve") + 0.04 * k, 0.4, -0.6 + 0.1 * k)
X(pluck(pn(12), 0.5), w("d7", "half"), 0.5, 0.6); X(stamp(0.7), w("d7", "ticks"), 0.6)
X(swish(0.6, 400, 1600, 0.6), C("inhead") - 0.3, 0.6, 0.2); X(pop(500), C("inhead"), 0.5)
X(pop(900), C("tenfolds"), 0.5, -0.4); X(pencil(0.3), w("d8", "give"), 0.5); X(pop(1100), w("d8", "twenty-four") - 0.3, 0.5)
X(pencil(0.25), C("callit") + 0.3, 0.6); X(stamp(0.7), w("d8", "thousand", 1), 0.6)
for k in range(4): X(pop(800 + 100 * k), w("d9", "every") + 0.28 * k, 0.5, -0.4 + 0.25 * k)
for k in range(4): X(pluck(pn(5 + k), 0.4), w("d9", "three") + 0.1 * k, 0.5, -0.4 + 0.25 * k)
for wd in ("times", "ten", "over", "three", "about"): X(tap(1800, 0.4), w("d10", wd), 0.45)
X(stamp(1.0), w("d10", "forty-two"), 0.85); X(bell(880, 3.0, 0.8), w("d10", "forty-two"), 0.6)
X(crinkle(0.9, 0.7, 0.02), w("d11", "change"), 0.6); X(swish(0.9, 300, 2500, 0.5), w("d11", "change"), 0.6)
for k in range(4): X(pencil(0.2, 0.6), w("d11", "same") + 0.15 * k, 0.5, -0.5 + 0.3 * k)
X(pencil(0.5), C("x33"), 0.6, 0.6); X(stamp(0.8), w("d11", "three") - 0.05, 0.7, 0.5)
# ---------------- CH3
X(flutter(0.5, 0.7), S_("m1") - 0.45, 0.6); X(ink(0.6), S_("m1") - 0.1, 0.6)
X(flutter(0.7, 1.0), w("m1", "superpower") - 0.1, 0.7, -0.2); X(whoosh(0.5, 400, 3000, 0.6), w("m1", "superpower") - 0.05, 0.5)
X(swish(0.6, 500, 3000, 0.5), w("m1", "they") - 0.15, 0.5); X(thump(140, 50, 0.4, 0.8), w("m1", "multiplying") - 0.2, 0.7)
X(whoosh(0.5, 600, 5000, 0.7), w("m1", "adding") - 0.15, 0.6); X(bell(1174.7, 2.0, 0.7), w("m1", "adding"), 0.55); X(stamp(0.7), w("m1", "adding"), 0.6)
X(pop(800), S_("m2"), 0.5, 0.6); X(fold(1.0, 1.1), w("m2", "more") - 0.1, 0.8, 0.6); X(fold(1.0, 1.25), w("m2", "folds", 1) + 0.1, 0.8, 0.6)
for wd, sid, n in (("eight", "m2", 0), ("four", "m2", 0), ("thirty-two", "m3", 0), ("two", "m2", 0), ("five", "m3", 0)):
    X(stamp(0.6), w(sid, wd, n), 0.6, -0.4)
X(stamp(0.6), S_("m2"), 0.5, -0.4); X(pencil(0.5), w("m3", "three"), 0.6, -0.4)
X(pencil(0.4), w("m4", "multiplied") - 0.1, 0.6, -0.4); X(pencil(0.4), w("m4", "added") - 0.1, 0.6, -0.4)
for t0 in (w("m4", "log"), w("m4", "product"), w("m4", "sum")): X(ink(0.35), t0, 0.5, -0.3)
X(fold(0.8, 0.9), C("unfold") + 0.0, 0.7, 0.6); X(fold(0.8, 0.8), C("unfold") + 0.45, 0.7, 0.6)
for t0 in (w("m5", "dividing"), w("m5", "subtracting")): X(ink(0.35), t0, 0.5, -0.3)
X(swish(0.7, 300, 2500, 0.5), S_("m6") - 0.3, 0.6); X(flutter(0.4, 0.6), w("m6", "sixteen") - 0.1, 0.6, -0.6); X(thump(150, 60, 0.3, 0.5), w("m6", "sixteen") + 0.2, 0.6, -0.6)
X(flutter(0.5, 0.7), w("m6", "john") - 0.1, 0.6); X(thump(110, 45, 0.5, 0.9), w("m6", "published"), 0.8)
X(pencil(1.0, 0.8), w("m6", "twenty"), 0.5, 0.5); X(stamp(0.7), w("m6", "years"), 0.6, 0.5)
X(swish(0.6, 400, 3000, 0.6), S_("m7") - 0.3, 0.6)
X(flutter(0.5, 0.6), w("m7", "astronomers") - 0.1, 0.6, -0.6); X(flutter(0.5, 0.6), w("m7", "navigators") - 0.05, 0.6, 0.6)
X(ink(0.4), w("m7", "spent"), 0.5); X(ink(0.4), w("m7", "days"), 0.5)
for k in range(6): X(ink(0.25), w("m7", "multiplying") + 0.25 * k, 0.5)
X(ink(0.5), w("m7", "hand") + 0.2, 0.5); X(pencil(0.4), w("m7", "slip") - 0.05, 0.7); X(kalimba(mtof(58), 1.5), w("m7", "slip"), 0.45)
X(pencil(0.35), w("m7", "ruin") - 0.05, 0.7); X(thump(90, 40, 0.5, 0.8), w("m7", "weeks"), 0.7)
X(swish(0.8, 300, 2500, 0.6), S_("m8") - 0.2, 0.6, -0.5); X(thump(120, 50, 0.4, 0.7), w("m8", "book") - 0.2, 0.6, 0.4); X(crinkle(0.4, 0.6), w("m8", "book") - 0.1, 0.5, 0.4)
X(pencil(0.35), w("m8", "two") - 0.1, 0.6, 0.4); X(pencil(0.35), w("m8", "numbers") - 0.05, 0.6, 0.4)
X(pop(900), w("m8", "two") + 0.15, 0.4, -0.5); X(pop(1000), w("m8", "numbers") + 0.2, 0.4, -0.5); X(stamp(0.5), w("m8", "add") + 0.15, 0.5, -0.5)
X(page_turn(0.5), w("m8", "look", 1) - 0.25, 0.5, 0.4); X(pencil(0.35), w("m8", "answer") - 0.1, 0.6, 0.4); X(pop(1100), w("m8", "answer") + 0.1, 0.4, -0.5)
X(pop(700), w("m8", "day") - 0.1, 0.5, -0.5); X(pencil(0.25), w("m8", "minute") - 0.05, 0.6, -0.5); X(stamp(0.8), w("m8", "minute") + 0.1, 0.7, -0.4)
X(flutter(0.4, 0.6), w("m9", "sixteen") - 0.1, 0.6, 0.6); X(flutter(0.5, 0.7), w("m9", "william") - 0.1, 0.6)
X(thump(220, 120, 0.15, 0.6), w("m9", "log"), 0.6); X(thump(240, 110, 0.15, 0.7), w("m9", "side") + 0.3, 0.6)
X(swish(1.2, 200, 1200, 0.5), w("m10", "one"), 0.5); X(swish(0.6, 200, 1200, 0.6), w("m10", "slide", 1) - 0.15, 0.6); X(tap(900), w("m10", "slide", 1) + 0.45, 0.7)
X(pencil(0.35), w("m10", "read") - 0.15, 0.6); X(stamp(0.8), w("m10", "six"), 0.7); X(bell(1174.7, 1.8, 0.6), w("m10", "six"), 0.4)
X(swish(0.7, 500, 4000, 0.6), w("m11", "slide") - 0.2, 0.6); X(swish(0.6, 300, 1500, 0.6), w("m11", "pockets") - 0.4, 0.6, -0.2)
X(pop(700), w("m11", "three") - 0.1, 0.4, -0.2)
X(shimmer(1.6, 0.8), w("m11", "flew") - 0.3, 0.6, 0.5)
for k in range(3): X(pop(1800, 0.5), w("m11", "flew") + 0.2 + 0.18 * k, 0.35, 0.5)
X(stamp(0.7), w("m11", "apollo"), 0.6, 0.5)
# ---------------- CH4
X(flutter(0.5, 0.7), S_("s1") - 0.45, 0.6)
X(pluck(pn(10), 0.4, 0.6), w("s1", "tiny"), 0.5); X(thump(70, 30, 1.0, 1.0), w("s1", "gigantic"), 0.7)
X(crinkle(0.8, 0.7, 0.02), w("s1", "counting") - 0.2, 0.6)
for k in range(12): X(pluck(pn(k), 0.3, 0.6), w("s1", "steps") + 0.06 * k, 0.4, -0.6 + 0.1 * k)
X(stamp(0.7), w("s1", "ten"), 0.6)
X(flutter(0.5, 0.7), S_("s2") - 0.1, 0.6); X(swish(0.5, 500, 3000, 0.5), S_("s2") - 0.2, 0.5, -0.4)
t5, t6 = w("s2", "magnitude") - 0.1, w("s2", "ten") - 0.1
X(pencil(1.1, 0.4), t5, 0.4, -0.3); X(pencil(1.1, 1.0), t6, 0.6, -0.3); X(rumble(1.4, 0.9), t6 + 0.2, 0.8)
X(pencil(0.4), w("s2", "swing") - 0.1, 0.6); X(stamp(0.7), w("s2", "swing") + 0.2, 0.6)
for k in range(32): X(tap(1300 + 20 * k, 0.25), w("s2", "thirty-two") + 0.6 * k / 32, 0.4, 0.5)
X(stamp(0.7), w("s2", "energy"), 0.6, 0.5)
X(swish(0.7, 400, 2500, 0.5), S_("s3") - 0.1, 0.5); X(pop(600), w("s3", "seven") - 0.1, 0.5)
X(pop(900), w("s3", "bit") - 0.1, 0.4, 0.6); X(pencil(0.25), w("s3", "six") - 0.05, 0.5, 0.6)
ts_ = w("s3", "thirty-two") - 0.1
for k in range(32): X(tap(1000 + 25 * k, 0.3), ts_ + 0.025 * k, 0.4)
X(rumble(1.8, 1.2), ts_, 0.9); X(pencil(0.45), ts_, 0.5)
X(pop(800), w("s3", "thousand") - 0.1, 0.5, 0.5)
for tt_ in (S_("s4") - 0.6, S_("s6") - 0.6, S_("s7") - 0.6): X(page_turn(0.6), tt_, 0.6)
X(flutter(0.5, 0.7), S_("s4") - 0.2, 0.6)
x_ = tt(1.2); X(np.sin(2 * np.pi * 1000 * x_) * np.sin(np.pi * x_ / 1.2) ** 2 * 0.05, w("s4", "quietest"), 1.0, -0.6)
x_ = tt(1.0); X(lp(np.sign(np.sin(2 * np.pi * 110 * x_)) * 0.25, 1200) * np.sin(np.pi * x_ / 1.0) ** 0.5, w("s4", "loudest"), 0.55, -0.6)
X(whoosh(1.6, 300, 5000, 0.7), w("s4", "loudest"), 0.6, 0.6); X(stamp(0.8), w("s4", "trillion"), 0.7)
X(crinkle(0.8, 0.7, 0.02), S_("s5") - 0.1, 0.6)
for k in range(4): X(flutter(0.4, 0.5), w("s5", "count") + 0.18 * k, 0.5, -0.6 + 0.4 * k)
for k in range(12): X(tap(1700 + 40 * k, 0.35), w("s5", "every") + 0.1 * k, 0.4, -0.6 + 0.1 * k)
for k in range(12): X(pluck(pn(k), 0.3, 0.6), w("s5", "fits") + 0.06 * k, 0.4, -0.6 + 0.1 * k)
X(pencil(0.6), w("s5", "trillion") - 0.1, 0.6); X(pop(800), w("s5", "hundred"), 0.5)
X(flutter(0.5, 0.7), S_("s6") - 0.2, 0.6); X(crinkle(0.9, 0.6, 0.02), S_("s6") - 0.6, 0.5)
X(thump(160, 70, 0.3, 0.5), w("s6", "lemon") + 0.15, 0.6, -0.6); X(crinkle(0.3, 0.6, 0.06, 600, 3000), w("s6", "ph") - 0.3, 0.6, -0.6)
X(bubble(900, 0.9), w("s6", "ph") + 0.3, 0.6, -0.6); X(coin(0.5), w("s6", "water") + 0.2, 0.4)
for k in range(5): X(tap(1800, 0.35), w("s6", "five") + 0.13 * k, 0.4); X(pluck(pn(3 + k), 0.3, 0.6), w("s6", "five") + 0.13 * k, 0.4)
X(stamp(0.8), w("s6", "hundred"), 0.7); X(pencil(0.4), w("s6", "apart"), 0.5)
X(flutter(0.5, 0.7), S_("s7") - 0.2, 0.6); X(tap(900, 0.8), w("s7", "senses"), 0.6, -0.5)
X(candle_on(1.0), w("s8", "candle") - 0.1, 0.7, -0.1); X(candle_on(1.0), w("s8", "second") - 0.1, 0.7, 0.1)
X(bell(1318.5, 1.4, 0.5), w("s8", "doubles"), 0.4); X(pop(1200), w("s8", "notice"), 0.4, -0.5)
for k in range(12): X(candle_on(0.3), w("s8", "add") + 0.035 * k, 0.4, -0.5 + 0.08 * k)
X(candle_on(0.5), w("s8", "one", 1), 0.5, 0.6); X(crinkle(0.4, 0.4), w("s8", "nothing"), 0.4, -0.5)
X(pop(700), w("s8", "one", 1) + 0.2, 0.4, 0.5); X(pop(800), S_("s9") - 0.3, 0.4, -0.3)
X(pencil(0.35), w("s9", "ratios") - 0.05, 0.6); X(pencil(0.25), w("s9", "differences") - 0.05, 0.6)
for f, wd in ((130.81, "octave"), (261.63, "doubles"), (523.25, "frequency")): X(piano(f, 2.4, 1.0), w("s10", wd), 0.8)
X(crinkle(0.5, 0.5), w("s10", "same") - 0.2, 0.5)
for k, f in enumerate((130.81, 261.63, 523.25)): X(piano(f, 1.6, 0.6), w("s10", "same") + 0.1 + 0.25 * k, 0.5)
# ---------------- CH5
X(flutter(0.5, 0.7), S_("n1") - 0.45, 0.6)
X(stamp(0.8), w("n1", "special") - 0.05, 0.7, 0.2); X(crinkle(0.4, 0.6), w("n1", "special"), 0.5, 0.2)
for k, (wd, n, m) in enumerate((("two", 0, 64), ("seven", 0, 71), ("one", 1, 62), ("eight", 0, 74))):
    X(kalimba(mtof(m + 12), 1.0), w("n1", wd, n), 0.45, 0.2)
X(tap(2400, 0.4), w("n1", "point"), 0.4); X(stamp(0.9), w("n1", "e"), 0.8, 0.3); X(bell(1174.7, 2.4, 0.8), w("n1", "e"), 0.55, 0.3)
X(pop(600), S_("n2") - 0.2, 0.5, -0.6); X(whoosh(0.5, 2000, 600, 0.4), w("n2", "dollar") - 0.3, 0.5, -0.6); X(coin(1.0), w("n2", "dollar") + 0.4, 0.6, -0.6)
X(stamp(0.6), w("n2", "hundred"), 0.6, -0.6); X(pencil(0.8, 0.6), w("n2", "bank"), 0.5)
curves = [(1, w("n3", "paid") + 0.1), (2, w("n4", "paid") + 0.1), (12, w("n5", "monthly")), (365, w("n5", "daily"))]
for n, tc in curves:
    if n <= 12:
        for k in range(1, n + 1): X(pluck(pn(2 + k * 7 // n), 0.35, 0.7), tc + 1.0 * k / n, 0.4, -0.2 + 0.4 * k / n)
    else:
        X(glide(1.0, 400, 900, 0.6), tc, 0.4)
for wd, sid, n in (("two", "n3", 0), ("two", "n4", 0), ("two", "n5", 0), ("two", "n5", 1)): X(coin(0.6), w(sid, wd, n), 0.5, -0.7)
X(glide(1.2, 300, 1000, 1.0), w("n6", "pay") - 0.05, 0.5); X(pencil(0.5, 0.6), w("n6", "explode") - 0.25, 0.5)
X(coin(0.7), w("n6", "two"), 0.5, -0.7); X(stamp(0.9), w("n6", "e"), 0.8, 0.5); X(bell(1174.7, 2.4, 0.8), w("n6", "e"), 0.5, 0.5)
X(pop(800), w("n7", "hundred") - 0.2, 0.5); X(pencil(0.4), w("n7", "growth"), 0.5)
X(pop(700), S_("n8") - 0.3, 0.5); X(whirr(0.55, False, 1.0), w("n8", "backwards") - 0.1, 0.6); X(pop(900), w("n8", "how"), 0.5, 0.4)
X(pencil(0.4), w("n8", "target") - 0.3, 0.6, -0.4); X(pencil(0.5, 0.7), w("n9", "double"), 0.5); X(pencil(0.4, 0.7), w("n9", "double") + 0.5, 0.5)
X(stamp(0.9), w("n9", "three"), 0.8); X(kalimba(pn(4), 1.2), w("n9", "three"), 0.45)
X(pop(700), S_("n10") - 0.2, 0.5)
for wd, n in (("grow", 0), ("wait", 0), ("hundred", 0), ("over", 0), ("r", 1), ("sixty-nine", 0), ("over", 1), ("r", 2)): X(tap(1700, 0.4), w("n10", wd, n), 0.45)
X(stamp(0.6), w("n10", "sixty-nine"), 0.5)
for k in range(8): X(tap(2000 + 120 * k, 0.35), w("n11", "seventy-two") - 0.2 + 0.06 * k, 0.45)
X(stamp(0.8), w("n11", "seventy-two") + 0.3, 0.7)
for k in range(7): X(pop(800 + 80 * k), w("n11", "divides") + 0.07 * k, 0.4, -0.5 + 0.15 * k)
X(pop(600), w("n11", "almost") - 0.2, 0.5, 0.5); X(pencil(0.4), w("n11", "eight") - 0.1, 0.6, 0.5)
X(flutter(0.5, 0.8), w("n11", "rule") - 0.15, 0.7); X(stamp(0.8), w("n11", "rule") + 0.3, 0.6)
X(pop(800), w("n12", "seventy-two"), 0.5, 0.5); X(stamp(0.8), w("n12", "eight"), 0.7, 0.5)
for k in range(9): X(coin(0.5), w("n12", "your") + 0.16 * k, 0.4, -0.5 + 0.12 * k)
X(stamp(0.8), w("n12", "doubles") + 0.9, 0.7, 0.6); X(kalimba(pn(8), 1.4), w("n12", "doubles") + 0.9, 0.45)
for k, wd in enumerate(("bacteria", "radioactive", "loan")): X(pop(700 + 150 * k), w("n13", wd) - 0.1, 0.5, -0.6 + 0.6 * k)
for k in range(4): X(bubble(400 + 80 * k, 0.8), w("n13", "bacteria") - 0.1 + 0.7 * (k + 1) - 0.2, 0.5, -0.6)
X(geiger(3.2, 7.0, 0.8), w("n13", "radioactive"), 0.4, 0.0)
for k in range(6): X(tap(2200 + 150 * k, 0.3), w("n13", "loan") + 0.4 * k, 0.35, 0.6)
X(pop(800), w("n13", "whenever"), 0.4)
X(stamp(0.7), w("n13", "e") - 0.05, 0.6, -0.1); X(stamp(0.7), w("n13", "e") + 0.2, 0.6, 0.1); X(tap(1400), w("n13", "counting"), 0.6)
X(bell(880, 2.6, 0.6), w("n13", "counting") + 0.1, 0.45)
# ---------------- END
X(crinkle(0.6, 0.5), C("backsheet") + 0.4, 0.5); X(pencil(0.4), w("z1", "sheet") - 0.1, 0.5)
for k, tf in enumerate((w("z2", "fold") - 0.1, w("z2", "doubled") + 0.15, w("z2", "stack") + 0.2)):
    X(fold(0.9, 1 + 0.15 * k), tf - 0.05, 0.8, -0.3); X(pluck(pn(3 + 2 * k), 0.5), tf + 0.3, 0.5, 0.4)
X(pencil(0.4), w("z2", "jumps") - 0.1, 0.5, 0.4)
X(glide(1.6, 250, 600, 0.8), w("z2", "growth"), 0.5, 0.3)
for k in range(4): X(pencil(0.3, 0.6), w("z2", "growing") + 0.3 * k, 0.5, 0.2 + 0.15 * k)
X(shimmer(1.4, 0.6), w("z3", "only"), 0.5, 0.3); X(pencil(0.5), w("z3", "slope") - 0.3, 0.5, 0.4); X(pop(900), w("z3", "equals"), 0.4, 0.4)
X(ink(0.6), w("z3", "e") - 0.15, 0.6); X(bell(1174.7, 3.0, 0.9), w("z3", "e") + 0.1, 0.55); X(stamp(0.9), w("z3", "next"), 0.8)
X(page_turn(0.6), NARR_END - 0.2, 0.6)

# ================================================================ write stems
def finalize(l, r, peak=0.92):
    m = max(1e-9, float(np.max(np.abs(np.concatenate([l, r])))))
    g = peak / m if m > peak else 1.0
    return l * g, r * g
def write_wav(path, l, r):
    arr = np.clip(np.stack([l, r], 1), -1, 1)
    with wave.open(str(path), "wb") as w_:
        w_.setnchannels(2); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((arr * 32767).astype("<i2").tobytes())
fo = (np.clip((DUR - tg) / 2.0, 0, 1) ** 1.5).astype(np.float32)
bl, br = BL * fo, BR * fo
sl, sr = L * fo, R * fo
write_wav(AUD / "bed.wav", *finalize(bl, br))
write_wav(AUD / "sfx.wav", *finalize(sl, sr))
write_wav(AUD / "sound_design_mix.wav", *finalize(bl * 0.6 + sl, br * 0.6 + sr, 0.9))
print(f"duration {DUR:.4f}s = {N} samples; frames {N_FRAMES}")

# ================================================================ narration mix (voice-first ducking)
def lufs(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])

if "--voice" in sys.argv:
    vpath = sys.argv[sys.argv.index("--voice") + 1]
    with wave.open(vpath) as w_:
        assert w_.getframerate() == SR and w_.getnchannels() == 1, "voice must be 48 kHz mono WAV"
        v = np.frombuffer(w_.readframes(w_.getnframes()), "<i2").astype(np.float32) / 32768
    voice = np.zeros(N, np.float32); voice[:min(N, len(v))] = v[:N]
    VO_T, MUS_SPEECH, MUS_GAP, SFX_SPEECH, SFX_GAP = -16.0, -20.0, -12.0, -14.0, -8.0
    g = lambda db: 10 ** (db / 20)
    gv = g(VO_T - lufs(vpath))
    gb = g(VO_T + MUS_GAP - lufs(AUD / "bed.wav"))
    gs = g(VO_T + SFX_GAP - lufs(AUD / "sfx.wav"))
    def readst(p):
        with wave.open(str(p)) as w_: return np.frombuffer(w_.readframes(w_.getnframes()), "<i2").astype(np.float32).reshape(-1, 2) / 32768
    bst, sst = readst(AUD / "bed.wav"), readst(AUD / "sfx.wav")
    win = int(0.01 * SR); nw = N // win
    rms = np.sqrt(np.mean((voice[:nw * win] * gv).reshape(nw, win) ** 2, axis=1) + 1e-12)
    act = (20 * np.log10(rms) > -42.0).astype(np.float32)
    idx = np.flatnonzero(act)
    for a_, b_ in zip(idx[:-1], idx[1:]):
        if 1 < b_ - a_ <= 45: act[a_:b_] = 1.0
    la = 15; act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, np.float32)]))
    env = np.zeros(nw, np.float32); e = 0.0
    up, dn = 1 - np.exp(-1 / 12.0), 1 - np.exp(-1 / 45.0)
    for k in range(nw):
        e += (up if act[k] > e else dn) * (act[k] - e); env[k] = e
    env = 0.5 - 0.5 * np.cos(np.pi * np.clip(env, 0, 1))
    env = np.pad(np.repeat(env, win), (0, N - nw * win))
    bed_g = g((MUS_SPEECH - MUS_GAP) * env)
    sfx_g = g((SFX_SPEECH - SFX_GAP) * env)
    vl = voice * gv
    def ceiling(stem_mono, voice_mono, ceil_db, active):
        w2 = int(0.02 * SR); n2 = N // w2
        sdb = 10 * np.log10(np.mean(stem_mono[:n2 * w2].reshape(n2, w2) ** 2, 1) + 1e-12)
        vpow = np.mean(voice_mono[:n2 * w2].reshape(n2, w2) ** 2, 1)
        k = 15; vdb = 10 * np.log10(np.convolve(vpow, np.ones(k) / k, "same") + 1e-12)
        act2 = active[:n2 * w2].reshape(n2, w2).max(1)
        need = np.minimum(0.0, (vdb - ceil_db) - sdb) * act2
        gr = np.zeros(n2); e2 = 0.0
        for j in range(n2):
            e2 += (0.86 if need[j] < e2 else 0.065) * (need[j] - e2); gr[j] = e2
        gr = np.minimum(gr, np.convolve(need, np.ones(3) / 3, "same"))
        return np.pad(np.repeat(10 ** (gr / 20), w2), (0, N - n2 * w2), constant_values=1.0)
    bed_g = bed_g * ceiling(bst[:N].mean(1) * gb * bed_g, vl, 18.0, env)
    sfx_g = sfx_g * ceiling(sst[:N].mean(1) * gs * sfx_g, vl, 12.0, env)
    L_ = bst[:N, 0] * gb * bed_g + sst[:N, 0] * gs * sfx_g + vl
    R_ = bst[:N, 1] * gb * bed_g + sst[:N, 1] * gs * sfx_g + vl
    write_wav(AUD / "final_mix_raw.wav", *finalize(L_, R_, 0.95))
    bgd = bst[:N].mean(1) * gb * bed_g + sst[:N].mean(1) * gs * sfx_g
    w3 = int(0.3 * SR); m = N // w3
    pv = np.sqrt(np.mean(vl[:m * w3].reshape(m, w3) ** 2, 1) + 1e-12); pb = np.sqrt(np.mean(bgd[:m * w3].reshape(m, w3) ** 2, 1) + 1e-12)
    sp = 20 * np.log10(pv) > -36
    marg = 20 * np.log10(pv[sp] / pb[sp])
    print(f"voice gain {20*np.log10(gv):+.1f} dB; bed {20*np.log10(gb):+.1f} dB; sfx {20*np.log10(gs):+.1f} dB")
    print(f"voice-over-background during speech: median {np.median(marg):.1f} dB, 5th percentile {np.percentile(marg, 5):.1f} dB, worst {marg.min():.1f} dB")
    # two-pass loudnorm to -16 LUFS integrated, -2.4 dBTP (AAC adds ~0.8 dB of true peak)
    r1 = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(AUD / "final_mix_raw.wav"), "-af",
                         "loudnorm=I=-16:TP=-2.4:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    js = json.loads(r1[r1.rindex("{"):r1.rindex("}") + 1])
    flt = (f"loudnorm=I=-16:TP=-2.4:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
           f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(AUD / "final_mix_raw.wav"), "-af", flt, "-ar", str(SR), "-c:a", "pcm_s16le",
                    str(AUD / "final_mix.wav")], check=True)
    print("narration mix written: audio/final_mix.wav (loudnorm -16 LUFS, -2.4 dBTP pre-AAC so the AAC master stays under -1.5 dBTP)")
