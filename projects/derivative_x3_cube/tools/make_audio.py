#!/usr/bin/env python3
"""Original sound design for the film, synthesised from the cue sheet (no samples, no licensed music).
Outputs (48 kHz stereo WAV, float -> int16): audio/bed.wav, audio/sfx.wav, audio/sound_design_mix.wav.
Optional guide narration (espeak-ng) for the PROOF only: audio/guide_vo.wav, audio/proof_mix.wav.
The guide voice is a timing placeholder, NOT the channel voice (CLAUDE.md voice-continuity rule)."""
import json, math, subprocess, sys, wave
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
AUD = ROOT / "audio"
SR = 48000
T = json.load(open(AUD / "timing.json"))
FPS = 30
N_FRAMES = int(round(T["duration"] * FPS))
DUR = N_FRAMES / FPS
N = int(round(DUR * SR))
rng = np.random.default_rng(7)

cue = {}
for s in T["sentences"]:
    cue.update(s["cues"])
sent = {s["id"]: s for s in T["sentences"]}
def wt(sid, word, n=0):
    import re
    hits = [w["t0"] for w in sent[sid]["words"] if re.sub(r"[^\w\-]", "", w["w"]).lower() == word]
    return hits[n]

# ---------------------------------------------------------------- synthesis helpers
def tt(d): return np.arange(int(d * SR)) / SR
def expd(d, tau): return np.exp(-tt(d) / tau)
def lowpass(x, fc):
    """time-varying one-pole lowpass; fc scalar or array."""
    a = 1 - np.exp(-2 * np.pi * np.asarray(fc) / SR)
    if np.ndim(a) == 0: a = np.full(len(x), float(a))
    y = np.empty_like(x); s = 0.0
    for i in range(len(x)):
        s += a[i] * (x[i] - s); y[i] = s
    return y
def highpass(x, fc): return x - lowpass(x, fc)

L = np.zeros(N, np.float32); R = np.zeros(N, np.float32)       # sfx bus
BL = np.zeros(N, np.float32); BR = np.zeros(N, np.float32)     # bed bus

def put(sig, t0, gain=1.0, pan=0.0, bus="sfx"):
    i0 = int(round(t0 * SR))
    if i0 >= N or i0 + len(sig) <= 0: return
    a, b = max(0, i0), min(N, i0 + len(sig))
    seg = sig[a - i0:b - i0].astype(np.float32) * gain
    gl, gr = math.cos((pan + 1) * math.pi / 4), math.sin((pan + 1) * math.pi / 4)
    if bus == "sfx": L[a:b] += seg * gl * 1.414; R[a:b] += seg * gr * 1.414
    else: BL[a:b] += seg * gl * 1.414; BR[a:b] += seg * gr * 1.414

def ping(f, d=1.3, bright=1.0):
    x = tt(d); s = np.zeros_like(x)
    for k, (m, a, tau) in enumerate(((1, 1.0, 0.55), (2.76, 0.35 * bright, 0.30), (5.4, 0.16 * bright, 0.16), (1.003, 0.6, 0.7))):
        s += a * np.sin(2 * np.pi * f * m * x) * np.exp(-x / (tau * d))
    return s * np.minimum(1, x / 0.004) * 0.5
def pluck(f, d=0.7):
    x = tt(d); s = np.sin(2 * np.pi * f * x) + 0.4 * np.sin(2 * np.pi * 2 * f * x) * np.exp(-x / 0.12) + 0.2 * np.sin(2 * np.pi * 3 * f * x) * np.exp(-x / 0.06)
    return s * np.exp(-x / (0.22 * d / 0.7 + 0.05)) * np.minimum(1, x / 0.003) * 0.45
def tick(f=2400.0, d=0.05):
    x = tt(d); return (np.sin(2 * np.pi * f * x) * np.exp(-x / 0.012) + 0.35 * highpass(rng.standard_normal(len(x)), 2000) * np.exp(-x / 0.006)) * 0.4
def thump(f0=130.0, f1=38.0, d=0.8, amt=1.0):
    x = tt(d); ph = 2 * np.pi * (f1 * x + (f0 - f1) * 0.07 * (1 - np.exp(-x / 0.07)))
    n = lowpass(rng.standard_normal(len(x)), 400) * np.exp(-x / 0.04) * 0.6
    return (np.sin(ph) * np.exp(-x / 0.25) + n) * amt * 0.9
def whoosh(d=1.2, f0=300.0, f1=5000.0, peak=0.5, up=True):
    n = rng.standard_normal(int(d * SR)); x = np.linspace(0, 1, len(n))
    fc = (f0 * (f1 / f0) ** x) if up else (f1 * (f0 / f1) ** x)
    y = lowpass(n, fc); y = y - lowpass(y, np.maximum(40, fc * 0.12))
    env = np.sin(np.pi * np.clip(x ** (0.7 if up else 1.4), 0, 1)) ** 1.5
    return y * env * peak * 2.2
def riser(d=1.5, f0=200.0, f1=6000.0, peak=0.45):
    n = rng.standard_normal(int(d * SR)); x = np.linspace(0, 1, len(n))
    fc = f0 * (f1 / f0) ** x; y = lowpass(n, fc); y = y - lowpass(y, fc * 0.1)
    t_ = tt(d); tone = np.sin(2 * np.pi * np.cumsum(120 * (8 ** x)) / SR) * 0.25
    return (y * 2.0 + tone) * (x ** 2.2) * peak * np.minimum(1, (1 - x) * 40 + 0.0 + 1) * (1 - 0.0)
def shimmer(d=1.2, peak=0.3):
    x = tt(d); s = np.zeros_like(x)
    for f in (1318.5, 1760, 2093, 2637, 3136):
        s += np.sin(2 * np.pi * f * x + rng.uniform(0, 6)) * (0.6 + 0.4 * np.sin(2 * np.pi * rng.uniform(3, 7) * x))
    env = np.sin(np.pi * np.clip(x / d, 0, 1)) ** 2
    return s / 5 * env * peak
def dust(d=0.9, peak=0.35):
    n = highpass(rng.standard_normal(int(d * SR)), 3500); x = tt(d)
    grains = (rng.random(len(n)) < 0.012).astype(float); grains = lowpass(grains, 600) * 60
    return n * np.clip(grains, 0, 1) * np.exp(-x / (d * 0.5)) * peak

# D natural-minor pentatonic for melodic events (D4 F4 G4 A4 C5 D5 F5 G5 A5)
SCALE = [293.66, 349.23, 392.0, 440.0, 523.25, 587.33, 698.46, 783.99, 880.0]
def note(i): return SCALE[int(i) % len(SCALE)]

# ---------------------------------------------------------------- bed: evolving pad (chords change on act boundaries)
CHORDS = [[146.83, 174.61, 220.0, 261.63, 329.63],      # Dm9
          [116.54, 146.83, 174.61, 220.0, 293.66],      # Bb maj7(9)
          [98.0, 146.83, 196.0, 233.08, 293.66],        # Gm(add9)
          [110.0, 164.81, 220.0, 293.66, 369.99]]       # A7sus4 -> resolving
acts = {a["id"]: a for a in T["acts"]}
chord_times = [0.0, acts["A2"]["start"], acts["A4"]["start"], acts["A6"]["start"]]
def chord_at(i, d):
    x = tt(d); s = np.zeros_like(x)
    for f in CHORDS[i]:
        for det in (-0.9, 0.0, 0.8):
            s += np.sin(2 * np.pi * (f + det * 0.35) * x + rng.uniform(0, 6))
        s += 0.25 * np.sin(2 * np.pi * 2 * f * x + rng.uniform(0, 6))
    s += 1.4 * np.sin(2 * np.pi * (CHORDS[i][0] / 2) * x)
    return s / 12
xfade = 2.5
for i, t0 in enumerate(chord_times):
    t1 = chord_times[i + 1] if i + 1 < len(chord_times) else DUR
    d = (t1 - t0) + 2 * xfade
    seg = chord_at(i, d); x = tt(d)
    env = np.minimum(1, x / xfade) * np.minimum(1, (d - x) / xfade); env = env ** 1.2
    seg = lowpass(seg, 1100 + 500 * np.sin(2 * np.pi * x / 23.0)) * env
    put(seg, t0 - xfade, 1.0, -0.2, "bed")
    put(np.roll(seg, 311) * 0.6, t0 - xfade, 1.0, 0.45, "bed")

# bed level automation (intensity) and the silent prediction hold
tgrid = np.arange(N) / SR
lvl = np.interp(tgrid, [0, 3, 9.0, 9.26, 10.2, 12, 25, 26, 50, 51, 53, 66, 69.6, 72, 76, 100, 109, 110, 124, 150, 158, 177, 200, 213, 219, 224, DUR],
                [0.35, 0.55, 0.60, 0.12, 0.12, 0.55, 0.60, 0.45, 0.50, 0.30, 0.65, 0.65, 0.40, 0.5, 0.55, 0.60, 0.50, 0.40, 0.55, 0.62, 0.50, 0.45, 0.5, 0.45, 0.6, 0.55, 0.0])
BL *= lvl.astype(np.float32); BR *= lvl.astype(np.float32)
# heartbeat-like soft pulse during the log chart (decades dropping) and the macro corner
for k in range(int((acts["A3"]["end"] - acts["A3"]["start"]) / 1.5)):
    put(thump(90, 48, 0.5, 0.18), acts["A3"]["start"] + k * 1.5, 0.5, 0.0, "bed")

# ---------------------------------------------------------------- sfx from the cue sheet
def S(*a, **k): put(*a, **k)
S(shimmer(1.0, 0.35), 0.0, 1.0, 0.0)
S(tick(), cue["side"]); S(ping(note(5), 0.9), cue["side"] + 0.4, 0.5, 0.2)
S(tick(1800), cue["vol"]); S(pluck(note(3)), cue["vol"] + 0.05, 0.6, -0.2)
S(whoosh(0.8, 400, 6000, 0.55), cue["push"] - 0.1, 1.0, 0.0); S(thump(150, 40, 1.0, 0.9), cue["push"], 0.8); S(ping(note(6), 1.4), cue["push"] + 0.1, 0.55, 0.15)
S(tick(2800), cue["hund"])
S(riser(1.3, 250, 5000, 0.35), 7.9, 0.8)
# digits: a pluck per spoken digit (melody from the digits), last one rings
h3 = ["point", "one", "two", "oh", "six", "oh", "one"]
digs = [None, 1, 2, 0, 6, 0, 1]
for k, wd in enumerate(h3):
    tw_ = wt("h3", wd, 1 if (wd in ("oh", "one") and k >= 5) else 0)
    if digs[k] is None: S(tick(1500), tw_, 0.9)
    else: S(pluck(note(2 + digs[k] % 7), 0.8), tw_, 0.8, (k - 3) * 0.12); S(tick(3200, 0.03), tw_, 0.5)
S(ping(note(5), 1.8), wt("h3", "one", 1) + 0.12, 0.9); S(thump(110, 42, 0.9, 0.6), wt("h3", "one", 1) + 0.1, 0.6)
S(ping(note(7), 1.6), cue["pt12"], 0.7); S(thump(120, 40, 0.9, 0.7), cue["pt12"], 0.7)
for k in range(3): S(pluck(note(4 + k), 0.7), cue["slabs3"] + 0.12 * k, 0.85, (k - 1) * 0.3); S(thump(160 - 15 * k, 50, 0.5, 0.5), cue["slabs3"] + 0.12 * k, 0.5)
S(thump(70, 28, 1.6, 1.2), cue["not6"] - 0.05, 0.9); S(whoosh(0.7, 3000, 500, 0.5, up=False), cue["not6"] - 0.1, 0.8)
S(tick(900, 0.08), wt("h5", "six")); S(whoosh(0.35, 2500, 5000, 0.5), wt("h5", "six") + 0.15, 0.7)
eq_words = [("derivative", 0), ("derivative", 0.12), ("x", 0), ("cubed", 0), ("is", 1), ("three", 1), ("x", 1), ("squared", 0)]
for k, (wd, off) in enumerate(eq_words):
    n_ = 1 if wd in ("is", "three") and False else 0
    try: tw_ = wt("h5", wd, 1 if (wd == "is" or (wd == "three") or (wd == "x" and k == 6)) else 0) + (off if wd == "derivative" else 0)
    except Exception: continue
    S(pluck(note(k), 0.6), tw_, 0.6, (k - 4) * 0.12)
S(ping(note(8), 2.4), wt("h5", "squared") + 0.1, 0.9); S(shimmer(1.8, 0.4), wt("h5", "squared"), 1.0); S(thump(100, 38, 1.2, 0.8), wt("h5", "squared") + 0.05, 0.7)
# --- Act 1
for k in ("two1", "two2"): S(tick(2600), cue[k]); S(ping(note(4), 0.8), cue[k] + 0.06, 0.35, 0.3)
S(whoosh(0.9, 300, 4000, 0.45), cue["thick"] - 0.1, 0.9, 0.4); S(ping(note(8), 1.5), cue["thick"] + 0.3, 0.45, 0.4)
S(whoosh(0.6, 3000, 400, 0.4, up=False), cue["four"] + 0.6, 0.7, 0.4)
for k, wd in enumerate(["times", "point"]): S(tick(2000 + 400 * k), wt("a2", wd), 0.8)
S(pluck(note(5), 0.7), cue["three"], 0.7, -0.3); S(pluck(note(6), 0.7), cue["three"] + 0.18, 0.7, 0.0); S(pluck(note(7), 0.7), cue["three"] + 0.36, 0.7, 0.3)
S(ping(note(8), 2.2), cue["sum12"], 0.95); S(thump(120, 40, 1.0, 0.9), cue["sum12"], 0.8); S(shimmer(1.2, 0.35), cue["sum12"], 1.0)
S(thump(60, 30, 1.8, 0.9), cue["miss"], 0.8); S(ping(note(0), 2.0, 0.4), cue["miss"] + 0.1, 0.5, -0.2)
# --- Act 2
S(riser(1.4, 150, 7000, 0.55), cue["zoom"] - 1.3, 1.0); S(whoosh(1.7, 200, 6000, 0.7), cue["zoom"] - 0.1, 1.0); S(thump(90, 26, 2.4, 1.3), cue["zoom"] + 1.3, 1.0)
S(ping(note(5), 1.6), cue["rod"], 0.7, 0.2)
S(ping(note(6), 1.4), cue["rods3"] + 0.6, 0.6, -0.3); S(ping(note(7), 1.4), cue["rods3"] + 1.0, 0.6, 0.3)
S(riser(1.1, 400, 8000, 0.4), cue["speck"] - 0.9, 0.9); S(ping(note(8) * 2, 1.8), cue["speck"] + 0.1, 0.5, 0.1)
S(whoosh(1.8, 6000, 300, 0.55, up=False), cue["close"] - 0.2, 0.9)
S(ping(note(8), 3.0), cue["close"] + 1.1, 1.0); S(thump(100, 34, 1.4, 1.0), cue["close"] + 1.1, 0.9); S(shimmer(2.0, 0.4), cue["close"] + 1.0, 1.0)
# --- Act 3
S(whoosh(1.0, 300, 4500, 0.5), cue["shrink"] - 0.2, 0.9)
for k in ("r1", "r2"): S(tick(2200), cue[k]); S(pluck(note(3), 0.6), cue[k] + 0.05, 0.5)
S(tick(2200), cue["r2"] + 2.4)
for k, nn in (("tenth", 5), ("rodsh", 3), ("speckh", 1)): S(ping(note(nn), 1.4), cue[k] + 1.0, 0.7, 0.0); S(tick(1200, 0.06), cue[k], 0.7)
S(thump(80, 32, 1.2, 1.0), cue["twelve"], 0.9); S(ping(note(8), 3.0), cue["twelve"] + 0.05, 1.0); S(shimmer(1.6, 0.4), cue["twelve"] + 0.1, 1.0)
for k, wd in enumerate(["three", "times", "two", "squared"]): S(pluck(note(3 + k), 0.6), wt("c5", wd), 0.6, (k - 2) * 0.15)
S(ping(note(7), 2.0), wt("c6", "two") + 0.45, 0.7)
# --- Act 3b
S(thump(65, 30, 1.4, 1.0), cue["obj"], 0.9); S(shimmer(1.3, 0.3), cue["obj"] + 0.1, 0.9)
for k in range(6): S(pluck(note(2 + k), 0.6), cue["six"] + 0.5 + 0.1 * k, 0.55, (k - 2.5) * 0.25)
S(ping(note(8), 2.4), cue["same12"] + 0.2, 0.9); S(thump(110, 38, 1.0, 0.8), cue["same12"] + 0.2, 0.7)
# --- Act 4
S(tick(1800), cue["sx"]); S(pluck(note(4), 0.8), cue["sx"] + 0.1, 0.6)
for k, t0_ in enumerate([sent["d2"]["start"] + 0.1, sent["d3"]["start"] + 0.1, cue["t3"] - 0.9]):
    S(whoosh(1.0 + 0.3 * (k == 0), 250, 3800, 0.55), t0_, 0.9, (k - 1) * 0.4); S(thump(120 - 20 * k, 40, 0.6, 0.5), t0_ + 0.7, 0.5, (k - 1) * 0.4)
for wd, n_ in (("three", 0), ("x", 2), ("squared", 0), ("dx", 1)): S(pluck(note(3 + n_ % 3), 0.6), wt("d2", wd, n_), 0.5)
S(whoosh(0.8, 3500, 400, 0.45, up=False), cue["div"], 0.8)
S(dust(1.2, 0.5), cue["gone"], 1.0); S(whoosh(1.0, 2500, 300, 0.4, up=False), cue["gone"], 0.7)
S(whoosh(1.4, 300, 5000, 0.6), cue["only"] - 0.1, 1.0); S(thump(100, 34, 1.4, 1.1), cue["only"] + 0.9, 0.9)
S(riser(1.1, 300, 6000, 0.4), cue["only"] + 0.3, 0.8); S(ping(note(8), 3.2), cue["only"] + 1.65, 1.0); S(shimmer(2.0, 0.4), cue["only"] + 1.6, 1.0)
# --- Act 5
S(whoosh(1.2, 400, 5000, 0.6), cue["plot"] - 0.1, 1.0, 0.3); S(riser(1.4, 300, 4500, 0.3), cue["plot"] + 0.5, 0.7, 0.3)
S(ping(note(6), 1.6), cue["slope2"], 0.7, 0.3); S(tick(2400), wt("e2", "twelve"), 0.8); S(tick(2000), wt("e2", "one"), 0.8)
S(ping(note(7), 1.8), cue["same"], 0.7, -0.2)
S(riser(2.2, 200, 3500, 0.4), cue["at3"] + 0.3, 0.8); S(ping(note(8), 3.0), cue["at3"] + 2.6, 1.0); S(thump(100, 36, 1.0, 0.8), cue["at3"] + 2.6, 0.8)
# --- Act 6
S(whoosh(1.2, 400, 3500, 0.45), cue["x4"] - 0.2, 0.8)
for k, t0_ in enumerate([wt("f2", "one") + 0.1, wt("f2", "factor") + 0.7, wt("f2", "other") + 0.5]): S(pluck(note(2 + k * 2), 0.6), t0_, 0.7, (k - 1) * 0.35); S(tick(2500), t0_, 0.6)
S(ping(note(7), 2.0), cue["choices"] + 0.05, 0.9); S(thump(100, 38, 0.9, 0.7), cue["choices"], 0.7)
S(whoosh(0.6, 500, 3500, 0.4), cue["four_fac"] - 0.2, 0.7)
for k in range(4): S(pluck(note(2 + k * 2 % 8), 0.5), wt("f3", "four", 0) + 0.55 * k, 0.6, (k - 1.5) * 0.3)
S(ping(note(8), 2.0), wt("f3", "four", 1) + 0.2, 0.9); S(thump(100, 38, 0.9, 0.7), wt("f3", "four", 1) + 0.2, 0.7)
S(whoosh(1.0, 500, 3500, 0.4), cue["nfac"] - 0.3, 0.7)
S(ping(note(8), 2.6), wt("f4", "choices") + 0.2, 0.9); S(shimmer(1.5, 0.3), wt("f4", "choices") + 0.3, 1.0)
S(whoosh(1.2, 300, 5000, 0.6), cue["rect"] - 0.2, 1.0); S(shimmer(2.0, 0.35), cue["rect"] + 0.3, 1.0); S(riser(1.6, 250, 5000, 0.3), cue["rect"] + 0.5, 0.7)
S(ping(note(5), 4.0), cue["rect"] + 2.0, 0.6)

# ---------------------------------------------------------------- mixdown helpers
def finalize(l, r, peak=0.92):
    m = max(1e-9, np.max(np.abs(np.concatenate([l, r]))))
    g = peak / m if m > peak else 1.0
    return l * g, r * g
def write_wav(path, l, r):
    arr = np.stack([l, r], 1)
    arr = np.clip(arr, -1, 1)
    data = (arr * 32767).astype("<i2").tobytes()
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data)

BED = 0.5; SFX = 0.9
bl, br = BL * BED, BR * BED
sl, sr = L * SFX, R * SFX
# fade out at the very end
fo = np.clip((DUR - tgrid) / 2.0, 0, 1) ** 1.5
write_wav(AUD / "bed.wav", *finalize(bl * fo, br * fo))
write_wav(AUD / "sfx.wav", *finalize(sl, sr))
ml, mr = finalize((bl + sl) * fo, (br + sr) * fo, 0.9)
write_wav(AUD / "sound_design_mix.wav", ml, mr)
print(f"duration {DUR:.4f}s = {N} samples; frames {N_FRAMES}")

# ---------------------------------------------------------------- guide narration (proof only)
if "--guide" in sys.argv:
    import tempfile, os
    voice = np.zeros(N, np.float32)
    tmp = Path(tempfile.mkdtemp())
    for s in T["sentences"]:
        raw = tmp / f"{s['id']}.wav"; fit = tmp / f"{s['id']}_fit.wav"
        subprocess.run(["espeak-ng", "-v", "en-us", "-s", "152", "-p", "38", "-w", str(raw), s["text"]], check=True)
        want = s["end"] - s["start"]
        with wave.open(str(raw)) as w: have = w.getnframes() / w.getframerate()
        ratio = min(1.6, max(0.62, have / want))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-filter:a", f"atempo={ratio:.4f}", "-ar", str(SR), "-ac", "1", str(fit)], check=True)
        with wave.open(str(fit)) as w:
            x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32768
        i0 = int(round(s["start"] * SR)); i1 = min(N, i0 + len(x))
        voice[i0:i1] += x[:i1 - i0]
    voice *= 0.9 / max(1e-9, np.max(np.abs(voice)))
    write_wav(AUD / "guide_vo.wav", voice, voice)
    # duck bed/sfx under the guide voice
    env = np.zeros(N, np.float32)
    for s in T["sentences"]:
        env[int(s["start"] * SR):int(s["end"] * SR)] = 1.0
    k = int(0.15 * SR); env = np.convolve(env, np.ones(k) / k, "same")
    duck = 1.0 - 0.55 * env
    pl, pr = finalize((bl * duck * 0.8 + sl * (1 - 0.25 * env)) * fo + voice * 0.85, (br * duck * 0.8 + sr * (1 - 0.25 * env)) * fo + voice * 0.85, 0.9)
    write_wav(AUD / "proof_mix.wav", pl, pr)
    print("guide voice + proof mix written")

# ---------------------------------------------------------------- real narration (upload master)
# Editor-style ducking: the voice is the reference. Stem loudness is measured (ffmpeg ebur128) and each stem is set
# RELATIVE to the voice: music -20 dB / SFX -14 dB under speech, music -12 dB / SFX -8 dB in pauses.
# The duck envelope is a keyframe-like ramp: 150 ms look-ahead before speech, gaps < 0.45 s bridged, 120 ms down /
# 450 ms up. Ramps are cosine-shaped so they never click or pump.
def lufs(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    import re as _re
    return float(_re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])

if "--voice" in sys.argv:
    vpath = sys.argv[sys.argv.index("--voice") + 1]
    with wave.open(vpath) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1, "voice must be 48 kHz mono WAV"
        v = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32768
    voice = np.zeros(N, np.float32); voice[:min(N, len(v))] = v[:N]
    VO_T, MUS_SPEECH, MUS_GAP, SFX_SPEECH, SFX_GAP = -16.0, -20.0, -12.0, -14.0, -8.0
    g = lambda db: 10 ** (db / 20)
    gv = g(VO_T - lufs(vpath))
    gb = g(VO_T + MUS_GAP - lufs(AUD / "bed.wav"))      # bed.wav / sfx.wav are the finalized stems written above
    gs = g(VO_T + SFX_GAP - lufs(AUD / "sfx.wav"))
    with wave.open(str(AUD / "bed.wav")) as w: bst = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32).reshape(-1, 2) / 32768
    with wave.open(str(AUD / "sfx.wav")) as w: sst = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32).reshape(-1, 2) / 32768
    # voice activity (10 ms frames): above -42 dBFS after gain, gaps < 0.45 s bridged, 150 ms look-ahead
    win = int(0.01 * SR); nw = N // win
    rms = np.sqrt(np.mean((voice[:nw * win] * gv).reshape(nw, win) ** 2, axis=1) + 1e-12)
    act = (20 * np.log10(rms) > -42.0).astype(np.float32)
    idx = np.flatnonzero(act)
    for a_, b_ in zip(idx[:-1], idx[1:]):
        if 1 < b_ - a_ <= 45: act[a_:b_] = 1.0
    la = 15; act = np.maximum(act, np.concatenate([act[la:], np.zeros(la, np.float32)]))
    # asymmetric smoothing: 120 ms down, 450 ms up, then cosine shaping
    env = np.zeros(nw, np.float32); e = 0.0
    up, dn = 1 - np.exp(-1 / 12.0), 1 - np.exp(-1 / 45.0)
    for k in range(nw):
        e += (up if act[k] > e else dn) * (act[k] - e); env[k] = e
    env = 0.5 - 0.5 * np.cos(np.pi * np.clip(env, 0, 1))
    env = np.pad(np.repeat(env, win), (0, N - nw * win))
    bed_g = g((MUS_SPEECH - MUS_GAP) * env)              # 0 dB in pauses -> -8 dB under speech (relative to gap level)
    sfx_g = g((SFX_SPEECH - SFX_GAP) * env)              # 0 dB in pauses -> -6 dB under speech
    vl = voice * gv
    # per-hit ceiling (the hand-pulled keyframe): while the voice speaks, any 20 ms of music/SFX is held at least
    # CEIL dB under the voice's 300 ms level; 10 ms attack, 300 ms release; pauses are untouched.
    def ceiling(stem_mono, voice_mono, ceil_db, active):
        w2 = int(0.02 * SR); n2 = N // w2
        sdb = 10 * np.log10(np.mean(stem_mono[:n2 * w2].reshape(n2, w2) ** 2, 1) + 1e-12)
        vpow = np.mean(voice_mono[:n2 * w2].reshape(n2, w2) ** 2, 1)
        k = 15; vdb = 10 * np.log10(np.convolve(vpow, np.ones(k) / k, "same") + 1e-12)
        act2 = active[:n2 * w2].reshape(n2, w2).max(1)
        need = np.minimum(0.0, (vdb - ceil_db) - sdb) * act2            # dB of extra reduction
        gr = np.zeros(n2); e2 = 0.0
        for j in range(n2):
            e2 += (0.86 if need[j] < e2 else 0.065) * (need[j] - e2); gr[j] = e2
        gr = np.minimum(gr, np.convolve(need, np.ones(3) / 3, "same"))
        return np.pad(np.repeat(10 ** (gr / 20), w2), (0, N - n2 * w2), constant_values=1.0)
    bed_g = bed_g * ceiling(bst[:N].mean(1) * gb * bed_g, vl, 18.0, env)
    sfx_g = sfx_g * ceiling(sst[:N].mean(1) * gs * sfx_g, vl, 12.0, env)
    L_ = bst[:N, 0] * gb * bed_g + sst[:N, 0] * gs * sfx_g + vl
    R_ = bst[:N, 1] * gb * bed_g + sst[:N, 1] * gs * sfx_g + vl
    write_wav(AUD / "final_mix.wav", *finalize(L_, R_, 0.95))
    # report the voice-to-background margin during speech (300 ms windows)
    bgd = (bst[:N].mean(1) * gb * bed_g + sst[:N].mean(1) * gs * sfx_g)
    w3 = int(0.3 * SR); m = N // w3
    pv = np.sqrt(np.mean(vl[:m * w3].reshape(m, w3) ** 2, 1) + 1e-12); pb = np.sqrt(np.mean(bgd[:m * w3].reshape(m, w3) ** 2, 1) + 1e-12)
    sp = 20 * np.log10(pv) > -36
    marg = 20 * np.log10(pv[sp] / pb[sp])
    print(f"voice gain {20*np.log10(gv):+.1f} dB; bed {20*np.log10(gb):+.1f} dB; sfx {20*np.log10(gs):+.1f} dB")
    print(f"voice-over-background during speech: median {np.median(marg):.1f} dB, 5th percentile {np.percentile(marg, 5):.1f} dB, worst {marg.min():.1f} dB")
    print("narration mix written: audio/final_mix.wav")
