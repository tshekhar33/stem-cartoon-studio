#!/usr/bin/env python3
"""Sound for "What Is Calculus, Really?": the ElevenLabs narration (voice only), a quiet synthesised pad, and
synthesised sound effects keyed to the same measured word times and derived times as the picture.

Voice chain (ffmpeg): 70 Hz high-pass, gentle 3:1 compression on peaks, +14.5 dB, a brick-wall limiter. The narration
arrives at -26 LUFS with -2.7 dBTP plosive peaks, so a static gain alone cannot reach -14 LUFS without clipping.
SFX and pad are ducked 10 dB and 7 dB while the voice is present. The final mix is limited to -1.5 dBFS and checked
for -14 LUFS (+/- 1) and a true peak at or below -1 dBTP.

usage: python tools/make_audio.py [--no-pad]  ->  audio/voice_proc.wav, audio/sfx.wav, audio/final_mix.wav
"""
import math, re, subprocess, sys, wave
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfilt

ROOT = Path(__file__).resolve().parents[1]
AUD = ROOT / "audio"
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT.parents[1] / "src"))
SR = 48000
SRC = AUD / "narration_v1.mp3"
rng = np.random.default_rng(11)

import film_base as FB                                     # noqa: E402
from film_base import C                                    # noqa: E402
import film as FILM                                        # noqa: E402
import sh_hook as HK, sh_strange as ST, sh_zoom as ZM, sh_odo as OD, sh_onedial as OND, sh_end as EN  # noqa: E402

DUR = C.duration
N = int(round(DUR * SR))
L = np.zeros(N, np.float32); R = np.zeros(N, np.float32)


def tt(d): return np.arange(int(max(1, d * SR))) / SR
def sos(kind, fc, order=2):
    if kind == "band":
        return butter(order, [max(20, fc[0]), min(SR / 2 - 100, fc[1])], "bandpass", fs=SR, output="sos")
    return butter(order, min(SR / 2 - 100, max(10, fc)), kind, fs=SR, output="sos")
def lp(x, fc, o=2): return sosfilt(sos("low", fc, o), x)
def hp(x, fc, o=2): return sosfilt(sos("high", fc, o), x)
def bp(x, f0, f1, o=2): return sosfilt(sos("band", (f0, f1), o), x)
def noise(d): return rng.standard_normal(int(max(1, d * SR)))
def env(d, a=0.004, r=0.1):
    x = tt(d); return np.minimum(1, x / max(a, 1e-4)) * np.exp(-np.maximum(0, x - a) / r)


def put(sig, t0, gain=1.0, pan=0.0, bus=None):
    Lb, Rb = (L, R) if bus is None else bus
    i0 = int(round(t0 * SR))
    if i0 >= N or i0 + len(sig) <= 0:
        return
    a, b = max(0, i0), min(N, i0 + len(sig))
    seg = np.asarray(sig[a - i0:b - i0], np.float32) * gain
    gl, gr = math.cos((pan + 1) * math.pi / 4), math.sin((pan + 1) * math.pi / 4)
    Lb[a:b] += seg * gl * 1.414; Rb[a:b] += seg * gr * 1.414


# ---- instruments ----------------------------------------------------------------------------------------------------
def pop(f=1100.0, d=0.09):
    x = tt(d); return np.sin(2 * np.pi * f * x * (1 + 0.25 * np.exp(-x * 60))) * env(d, 0.002, 0.03) * 0.5
def tick(f=2400.0):
    return bp(noise(0.02), f * 0.7, f * 1.3) * env(0.02, 0.0005, 0.004) * 0.8
def whoosh(d=0.7, f0=400, f1=2400, g=1.0):
    x = tt(d); n = noise(d); out = np.zeros_like(n); k = 6
    for i in range(k):
        a, b = int(len(n) * i / k), int(len(n) * (i + 1) / k)
        f = f0 + (f1 - f0) * (i + 0.5) / k
        out[a:b] = bp(n[a:b], f * 0.6, f * 1.4)
    return lp(out, 6000) * np.sin(np.pi * np.clip(x / d, 0, 1)) ** 2 * 0.35 * g
def thud(f=78.0, d=0.32, g=1.0):
    x = tt(d)
    body = np.sin(2 * np.pi * f * x * (1 + 0.6 * np.exp(-x * 30))) * env(d, 0.002, 0.09)
    return (body + lp(noise(d), 1800) * env(d, 0.0008, 0.012) * 0.5) * 0.8 * g
def bell(f=880.0, d=1.4, g=1.0):
    x = tt(d)
    s = (np.sin(2 * np.pi * f * x) * np.exp(-x * 3.2) + 0.45 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-x * 6)
         + 0.25 * np.sin(2 * np.pi * f * 5.4 * x) * np.exp(-x * 9))
    return s * np.minimum(1, x / 0.003) * 0.28 * g
def swish(d=0.22):
    x = tt(d); return bp(noise(d), 900, 4000) * np.sin(np.pi * np.clip(x / d, 0, 1)) ** 2 * 0.45
def scratch(d=0.4):
    x = tt(d)
    return bp(noise(d), 2500, 7000) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * x)) * np.sin(np.pi * np.clip(x / d, 0, 1)) * 0.10
def clack(g=1.0):
    """a rail joint / sleeper landing: a short wooden knock with a metallic edge"""
    d = 0.16; x = tt(d)
    knock = np.sin(2 * np.pi * 190 * x) * env(d, 0.001, 0.03)
    edge = bp(noise(d), 1800, 5200) * env(d, 0.0005, 0.008) * 0.6
    return (knock + edge) * 0.55 * g
def buzz(d=0.45, f=110.0):
    x = tt(d); sq = np.sign(np.sin(2 * np.pi * f * x)) * 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * f * 1.5 * x))
    gate = (np.sin(2 * np.pi * 7 * x) > -0.2).astype(float)
    return lp(sq * gate, 2200) * env(d, 0.005, 0.25) * 0.12
def twang(f=196.0, d=0.9):
    x = tt(d)
    s = sum(np.sin(2 * np.pi * f * k * x) * np.exp(-x * (3 + 2 * k)) / k for k in range(1, 6))
    return s * np.minimum(1, x / 0.002) * 0.35
def shimmer(d=1.6, f=1568.0):
    x = tt(d)
    s = sum(np.sin(2 * np.pi * f * r * x + 0.3 * k) for k, r in enumerate((1.0, 1.5, 2.0, 2.5, 3.0)))
    return s * np.sin(np.pi * np.clip(x / d, 0, 1)) ** 1.5 * np.exp(-x * 1.4) * 0.05
def roll(d=0.6):
    x = tt(d); clicks = np.zeros_like(x)
    for k in range(int(d * 28)):
        i = int(k / 28 * SR)
        clicks[i:i + 200] += env(200 / SR, 0.0002, 0.0015)[:len(clicks[i:i + 200])]
    return bp(clicks, 1500, 6000) * 0.5 * np.exp(-x * 1.5)
def step_sfx(g=1.0):
    d = 0.09; return lp(noise(d), 900) * env(d, 0.002, 0.02) * 0.30 * g
def descend(d=1.6, f0=880, f1=330):
    x = tt(d); f = f0 * (f1 / f0) ** (x / d)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * np.clip(x / d, 0, 1)) * 0.08


# ---- the train ------------------------------------------------------------------------------------------------------
def train_bus(t0, t1, level_of, pan_of):
    """rumble + paired wheel clacks between t0 and t1; level_of(t) 0..1, pan_of(t) -1..1"""
    d = t1 - t0
    if d <= 0:
        return
    n = noise(d)
    x = t0 + tt(d)
    rum = lp(n, 220, 4) * 0.9 + bp(n, 300, 900) * 0.15
    lev = np.array([level_of(v) for v in x[::480]]); lev = np.repeat(lev, 480)[:len(x)]
    pan = np.array([pan_of(v) for v in x[::480]]); pan = np.repeat(pan, 480)[:len(x)]
    sig = rum * lev * 0.35
    i0 = int(round(t0 * SR)); i1 = min(N, i0 + len(sig))
    gl = np.cos((pan + 1) * np.pi / 4); gr = np.sin((pan + 1) * np.pi / 4)
    L[i0:i1] += (sig * gl * 1.414)[:i1 - i0]; R[i0:i1] += (sig * gr * 1.414)[:i1 - i0]
    k = 0
    tc = t0 + 0.05
    while tc < t1:
        lv = level_of(tc)
        if lv > 0.02:
            put(clack(0.9 * lv), tc, 1.0, pan_of(tc)); put(clack(0.7 * lv), tc + 0.11, 1.0, pan_of(tc))
        tc += 0.42 + 0.03 * math.sin(k); k += 1


# ---- the pad --------------------------------------------------------------------------------------------------------
NOTE = {"A2": 110.0, "C3": 130.81, "D3": 146.83, "E3": 164.81, "F2": 87.31, "F3": 174.61, "G2": 98.0, "G3": 196.0,
        "A3": 220.0, "B3": 246.94, "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.0, "A4": 440.0}


def pad_bus():
    """slow, low chords per act, crossfaded over 3 s; heavily low-passed detuned partials"""
    acts = [(0.0, ["A2", "E3", "C4", "E4"]), (C("older") - 0.5, ["F2", "C3", "A3", "E4"]),
            (C("z5") - 0.5, ["G2", "D3", "B3", "D4"]), (C("d1") - 0.5, ["C3", "G3", "E4", "G4"]),
            (C("d12") - 1.0, ["A2", "E3", "C4", "A4"]), (C("i1") - 0.5, ["F2", "C3", "A3", "C4"]),
            (C("i8") - 0.5, ["C3", "G3", "E4", "G4"]), (C("i12") - 0.5, ["G2", "D3", "B3", "G4"]),
            (C("f1") - 0.5, ["A2", "E3", "C4", "E4"]), (C("f8") - 0.6, ["F2", "C3", "A3", "F4"]),
            (C("f9") - 0.5, ["C3", "G3", "E4", "G4"]), (C("o1") - 0.5, ["D3", "A3", "F4", "A4"]),
            (C("c1") - 0.5, ["A2", "E3", "C4", "E4"]), (C("c2") - 0.5, ["F2", "C3", "A3", "E4"]),
            (C.end("c2") + 0.2, ["C3", "G3", "E4", "G4"]), (C("c5") - 0.5, ["F2", "C3", "A3", "C4"]),
            (C.narration_end + 0.2, ["C3", "G3", "C4", "E4"])]
    PL = np.zeros(N, np.float32); PR = np.zeros(N, np.float32)
    XF = 3.0
    for i, (ts, notes) in enumerate(acts):
        te = acts[i + 1][0] if i + 1 < len(acts) else DUR
        a, b = max(0.0, ts - XF / 2), min(DUR, te + XF / 2)
        d = b - a
        x = tt(d)
        s = np.zeros_like(x)
        for j, nm in enumerate(notes):
            f = NOTE[nm]
            for det, w in ((0.0, 1.0), (0.31, 0.6), (-0.27, 0.6)):
                s += w * (np.sin(2 * np.pi * (f + det) * x + j) + 0.3 * np.sin(2 * np.pi * 2 * (f + det) * x + 0.5 * j))
        s = lp(s, 700, 2) * (1 + 0.15 * np.sin(2 * np.pi * 0.07 * x))
        fade = np.minimum(1, np.minimum(x / XF, (d - x) / XF))
        fade = np.clip(fade, 0, 1) ** 1.2
        s = s * fade * 0.010
        put(s, a, 1.0, -0.25, (PL, PR)); put(s * 0.9, a + 0.013, 1.0, 0.25, (PL, PR))
    return np.stack([PL, PR], 1)


# ---- events -----------------------------------------------------------------------------------------------------------
EV = []
def ev(t, sig, g=1.0, pan=0.0):
    EV.append((t, sig, g, pan))


def footsteps(actor, g=0.8, pan_fn=lambda x: 0.0):
    for sgm in actor.segs:
        if sgm.kind != "walk":
            continue
        t0, dur, stride, n = sgm.fn.__defaults__
        for k in range(1, n + 1):
            tk = t0 + dur * (k - 0.35) / n
            ev(tk, step_sfx(g), 1.0, pan_fn(actor.root(tk)[0]))


def xpan(x):
    return float(np.clip((x - 960) / 960, -0.8, 0.8))


def build_events():
    TF, TU = HK.T_FREEZE, HK.T_UNFREEZE
    # transitions
    for name, ts, kind in FILM.SHOTS[1:]:
        if kind in ("pan", "up"):
            ev(ts - 0.3, whoosh(0.85, 300, 2200), 0.8)
        else:
            ev(ts - 0.3, swish(0.5), 0.5)
    # ---- HOOK: the train arrives, the freeze
    nose = HK.nose
    train_bus(0.0, TF, lambda t: (0.35 if t < 3.2 else 0.35 + 0.65 * clamp_((t - 3.2) / 2.0)),
              lambda t: xpan(nose(t) - 500) if t > 3.2 else 0.0)
    ev(3.15, whoosh(1.0, 200, 1600), 0.9)
    ev(C("impossible"), shimmer(1.2, 1760), 0.8)
    ev(TF, thud(55, 0.6), 1.1); ev(TF, shimmer(2.2, 1318.5), 1.4); ev(TF + 0.02, hp(noise(0.25), 3000) * env(0.25, 0.001, 0.05) * 0.25, 1.0)
    footsteps(HK.pip, 0.8, xpan)
    ev(C("nodist"), pop(900), 0.7, 0.4); ev(C("notime"), tick(3200), 0.9, 0.3); ev(C("notime") + 0.5, tick(3200), 0.7, 0.3)
    ev(C("dist"), pop(1000), 0.6, -0.4); ev(C("zz"), pop(700), 0.6, -0.2); ev(C("zz") + 0.12, pop(760), 0.6, -0.1)
    ev(C("calc"), buzz(0.5), 1.0, -0.1)
    ev(C("needle"), bell(1046.5, 1.6), 0.9, 0.5)
    ev(C("odo"), roll(0.7), 0.9, 0.7)
    ev(C("one"), whoosh(0.9, 300, 1800), 0.7)
    ev(C.word_time("h7", "calculus"), bell(784, 2.2), 1.0)
    for tag in ("p1", "p2", "p3"):
        ev(C(tag) - 0.15, pop(1200), 0.5)
    # ---- STOA
    ev(ST.T_AIM, scratch(0.6), 1.2, -0.5); ev(ST.T_REL, twang(196), 0.9, -0.5)
    ev(ST.T_REL, whoosh(0.5, 800, 3000), 0.8, 0.0); ev(ST.T_FRZ, shimmer(1.8, 1318.5), 1.2, 0.3); ev(ST.T_FRZ, thud(60, 0.4), 0.6)
    for k in range(6):
        ev(C("sits") + 0.22 * k, tick(2600), 0.6, -0.6 + 0.24 * k)
    ev(C.word_time("z2", "move"), pop(600), 0.6, 0.3)
    for k in range(18):
        ev(C("z3") + 0.25 + 0.14 * k, tick(1800 + 40 * k), 0.35)
    # ---- DESKS
    ev(C("newton"), scratch(1.6), 1.2, -0.6); ev(C("leibniz"), scratch(1.4), 1.2, 0.6)
    ev(C.word_time("z4", "same"), bell(880, 1.6), 0.8)
    for k in range(7):
        t0 = C("argue") - 0.15 + 0.32 * k
        ev(t0, swish(0.4), 0.5, -0.5 if k % 2 == 0 else 0.5); ev(t0 + 0.75, pop(1400), 0.35, 0.5 if k % 2 == 0 else -0.5)
    # ---- NOENTRY
    ev(C("never"), buzz(0.35, 140), 0.6, 0.5)
    footsteps(ST.pip_ne, 0.8, xpan)
    # ---- DERIV
    for k in range(26):
        ev(C("d2") + 0.2 + 0.085 * k, tick(2000 + 40 * k), 0.25, -0.6 + 0.05 * k)
    ev(C("bends"), descend(1.4, 330, 660), 0.6)
    ev(C("at40"), pop(900), 0.6); ev(C("m400"), pop(700), 0.5)
    ev(C("w1") - 1.2, whoosh(1.1, 200, 1200), 0.6)
    for tag in ("w1", "w01", "w001", "w0001"):
        ev(C(tag), tick(2800), 0.6, 0.6)
    for tq in (C.word_time("d4", "twenty", 1), C("r01"), C("r001"), C("r0001")):
        for k in range(5):
            ev(tq + 0.08 * k, tick(3400), 0.3, 0.6)
    ev(C("r0001") + 0.4, bell(1046.5, 1.2), 0.6, 0.5)
    ev(C("nozero"), pop(800), 0.5, 0.5)
    ev(C.word_time("d9", "twenty"), bell(784, 1.8), 0.9, 0.5)
    ev(C("k72"), bell(1174.7, 1.6), 0.9, 0.6)
    ev(C("rush") - 0.3, whoosh(1.0, 400, 3000), 0.9)
    ev(C.word_time("d11", "zero"), buzz(0.3, 150), 0.5)
    ev(C("limit"), bell(659.3, 2.0), 1.0, 0.5)
    ev(C("secant") - 0.2, whoosh(3.6, 200, 900, 0.6), 0.6)
    ev(C("touch"), bell(987.8, 1.6), 0.9)
    for tq in (C.word_time("d13", "point") - 0.1, C.word_time("d13", "straightens") + 0.1, C("cant") - 0.1):
        ev(tq, whoosh(0.7, 300, 1500), 0.6)
    ev(C("steep"), pop(800), 0.5); ev(C("derivative"), bell(880, 1.8), 1.0, 0.5)
    ev(C("t20h"), pop(1000), 0.5, 0.5); ev(C("melts") - 1.5, descend(2.0, 660, 220), 0.7, 0.5)
    ev(C("anyt"), whoosh(3.5, 200, 800, 0.5), 0.5)
    ev(C("rule"), pop(700), 0.5, 0.5); ev(C("every"), shimmer(1.8, 1568), 1.0)
    # ---- ODO
    ev(C("rect"), pop(600), 0.5); ev(C("climbs"), descend(1.2, 330, 520), 0.5)
    for k in range(4):
        x = OD.P0.X(k * 10 + 5)
        tp = OD._PASS.get((round(x, 1), OD.T_W4))
        if tp is None:
            OD.rise_k(OD.T_W4 + 0.01, x, OD.T_W4, OD.t_end4); OD.rise_k(OD.t_end4, x, OD.T_W4, OD.t_end4)
            tp = OD._PASS.get((round(x, 1), OD.T_W4), OD.T_W4)
        ev(tp + 0.15, clack(1.0 if k else 0.4), 1.0, xpan(x))
    footsteps(OD.pip_o, 0.7, xpan)
    ev(C("u300"), pop(700), 0.6, 0.6); ev(C("o500"), pop(1100), 0.6, 0.6)
    for k in range(10):
        ev(C("ten") + 0.09 * k, clack(0.6), 1.0, -0.6 + 0.12 * k)
    for k in range(25):
        ev(C("hundred") + 0.036 * k, clack(0.3), 1.0, -0.6 + 0.05 * k)
    ev(C("f400"), bell(784, 2.0), 1.0, 0.6)
    ev(C("agree"), pop(900), 0.5, -0.3)
    ev(C("integral"), bell(659.3, 2.2), 1.0); ev(C("talls"), swish(0.6), 0.7, 0.2)
    ev(C("triangle"), pop(600), 0.5); ev(C("notri"), hp(noise(0.5), 2000) * env(0.5, 0.001, 0.12) * 0.25, 1.0)
    ev(C("notri") + 0.5, thud(90, 0.3), 0.5)
    ev(C("run") - 0.1, whoosh(1.6, 200, 1200), 0.8)
    for k in range(5):
        ev(C("strips2") + 0.75 * k, whoosh(0.5, 600, 2500), 0.4)
    ev(C("km2"), bell(784, 2.4), 1.1, 0.5)
    # ---- ONE DIAL
    ev(C("slope"), pop(900), 0.5, -0.3); ev(C("area"), pop(700), 0.5, 0.3); ev(C("same"), bell(880, 2.0), 0.9)
    ev(C("top"), whoosh(0.6, 300, 1400), 0.5); ev(C("bottom"), whoosh(0.6, 300, 1400), 0.5)
    ev(C("lantern"), bell(1568, 1.0), 0.5, -0.5)
    footsteps(OND.pip_l, 0.6, xpan)
    ev(C("sliver"), pop(1200), 0.6); ev(C("turns"), roll(1.2), 0.8, 0.6)
    ev(C("f7"), swish(0.4), 0.5, 0.5); ev(C("areabot"), swish(0.4), 0.5, 0.6); ev(C("undo"), shimmer(1.6, 1318.5), 1.0, 0.5)
    ev(C("ftc"), bell(523.25, 2.6), 1.1); ev(C("two"), swish(0.4), 0.6); ev(C("dash"), thud(80, 0.4), 0.7)
    ev(C("qt2"), pop(900), 0.6, 0.4); ev(C("f400b"), bell(784, 2.0), 1.0, 0.4)
    ev(C.word_time("f9", "done"), pop(500), 0.7, 0.4)
    # ---- OBJECTION
    ev(C("objection"), pop(500), 0.6, -0.6)
    rate = EN.TEETH * EN.REV_S
    t = C("pulses") - 0.2
    while t < C("o2") + 0.2:
        ev(t, tick(4200), 0.18, 0.2)
        t += 1.0 / rate
    ev(C.word_time("o1", "average"), pop(600), 0.7, 0.6)
    ev(C("footnote"), swish(0.4), 0.5, 0.5); ev(C.word_time("o2", "trail"), descend(1.8, 520, 180), 0.6, 0.5)
    ev(C("err"), pop(800), 0.5, 0.5); ev(C.word_time("o3", "tenth"), descend(1.0, 660, 330), 0.5, 0.5)
    ev(C("cm"), bell(1046.5, 1.6), 0.9, 0.5)
    # ---- CLOSE
    ev(C("back"), shimmer(1.8, 1318.5), 0.9, 0.5)
    for i in range(4):
        ev(C("every2") + 0.3 * i, tick(3000), 0.5, 0.4)
    ev(C("every2") + 1.3, bell(1046.5, 1.8), 0.9, 0.5)
    ev(C("twoch"), swish(0.4), 0.5); ev(C.word_time("c2", "idea"), thud(80, 0.4), 0.6)
    ev(C("now"), pop(900), 0.5, -0.2); ev(C("sofar"), pop(700), 0.5, 0.2)
    ev(TU, whoosh(1.2, 2000, 200), 1.0); ev(TU, thud(50, 0.6), 0.9)
    train_bus(TU, TU + 7.5, lambda t: clamp_(1.0 - (t - TU) / 7.5) ** 1.5,
              lambda t: float(np.clip((t - TU) / 4.0, 0, 0.9)))
    footsteps(EN.pip_c, 0.7, xpan)
    ev(C("next"), pop(800), 0.6)
    ev(C("c4"), pop(1200), 0.6)
    ev(C.word_time("c4", "speedometer"), pop(900), 0.6, -0.3); ev(C.word_time("c4", "odometer"), pop(700), 0.6, 0.3)
    ev(C("signoff"), bell(659.3, 2.4), 0.9)
    ev(EN.T_EC + 0.1, bell(784, 2.6), 0.8)


def clamp_(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ffmpeg_measure(path):
    m = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null",
                        "-"], capture_output=True, text=True).stderr
    m = m[m.rfind("Summary:"):]
    I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", m).group(1))
    tp = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", m).group(1))
    return I, tp


def read_wav_f32(path, ch):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ar", str(SR), "-ac", str(ch), "-f", "f32le", "-"],
                         capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, ch)
    out = np.zeros((N, ch), np.float32)
    out[:min(N, len(x))] = x[:N]
    return out


def write_wav(path, st):
    a = np.clip(st, -1, 1); a = (a * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())


def main():
    use_pad = "--no-pad" not in sys.argv
    vp = AUD / "voice_proc.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(SRC), "-af",
                    "aresample=48000,highpass=f=70,acompressor=threshold=0.15:ratio=3:attack=4:release=80:knee=4,"
                    "volume=15.3dB,alimiter=limit=0.71:attack=3:release=60:level=disabled", "-ac", "1", str(vp)],
                   check=True)
    voice = read_wav_f32(vp, 1)[:, 0]
    build_events()
    for t, sig, g, pan in EV:
        put(sig, t, g, pan)
    sfx = np.stack([L, R], 1)
    pad = pad_bus() if use_pad else np.zeros((N, 2), np.float32)
    # voice activity from the processed voice (50 ms RMS)
    hop = int(SR * 0.05); nfr = N // hop
    rms = np.sqrt(np.mean(voice[:nfr * hop].reshape(nfr, hop) ** 2, 1) + 1e-12)
    act = (20 * np.log10(rms) > -32.0).astype(np.float32)
    g = np.zeros_like(act); s = 0.0
    for i, v in enumerate(act):
        s = s + (v - s) * (0.8 if v > s else 0.12); g[i] = s
    gs = np.pad(np.repeat(g, hop), (0, N - nfr * hop), mode="edge")
    SFX_LEVEL = 10 ** (-8 / 20)
    sfx_g = SFX_LEVEL * 10 ** (-10 * gs / 20)
    pad_g = 10 ** (-7 * gs / 20)
    mix = voice[:, None] * np.array([[0.7071, 0.7071]], np.float32) + sfx * sfx_g[:, None] + pad * pad_g[:, None]
    write_wav(AUD / "sfx.wav", sfx * SFX_LEVEL + pad)
    write_wav(AUD / "final_mix_raw.wav", mix)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(AUD / "final_mix_raw.wav"), "-af",
                    "alimiter=limit=0.84:attack=2:release=50:level=disabled", str(AUD / "final_mix.wav")], check=True)
    I, tp = ffmpeg_measure(AUD / "final_mix.wav")
    if tp > -1.0:
        trim = -1.2 - tp
        x = read_wav_f32(AUD / "final_mix.wav", 2) * 10 ** (trim / 20)
        write_wav(AUD / "final_mix.wav", x)
        I, tp = ffmpeg_measure(AUD / "final_mix.wav")
    vI, vtp = ffmpeg_measure(vp)
    print(f"voice {vI:.1f} LUFS / {vtp:.1f} dBTP; final {I:.1f} LUFS / {tp:.1f} dBTP; pad {'on' if use_pad else 'off'}")
    print(f"events {len(EV)}; sfx/min {len(EV) / (DUR / 60):.1f}; voice frames {act.mean():.1%}")
    ok = (-15.0 <= I <= -13.0) and tp <= -1.0
    print("PASS loudness" if ok else "FAIL loudness")


if __name__ == "__main__":
    main()
