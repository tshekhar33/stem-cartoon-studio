#!/usr/bin/env python3
"""Sound for "Hyperbolic functions": the ElevenLabs narration (voice only, Liam), a quiet synthesised pad, and
synthesised sound effects keyed to the same measured word times and derived times as the picture.

The sound palette follows the Lantern Lake world:
  glass   a mirror flip (a reflection in the glass y-axis)
  plop    a water flip (a reflection in the waterline x-axis) and ripples
  chalk   the chalkboard in the hook
  hum     the lantern's beam sweeping an area
  stretch Pip's elastic tracing the even and odd parts
  ring    the coin in the close
plus the house set from the calculus film (pops, ticks, bells, whooshes, footsteps).

Voice chain (ffmpeg), as the calculus film: 70 Hz high-pass, gentle 3:1 compression on peaks, a fixed gain, a
brick-wall limiter. The narration arrives at -26.4 LUFS with -2.1 dBTP peaks. SFX and pad are ducked 10 dB and 7 dB
while the voice is present. The final mix is limited and checked for -14 LUFS (+/- 1) and a true peak at or below
-1 dBTP.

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
VOICE_GAIN_DB = 16.4
rng = np.random.default_rng(23)

from film_base import C                                    # noqa: E402
import film as FILM                                        # noqa: E402
import sh_open as OP, sh_curves as CV, sh_halves as HV, sh_series as SE, sh_geom as GE, sh_area as AR  # noqa: E402
import sh_complex as CX                                    # noqa: E402

DUR = C.duration
N = int(round(DUR * SR))
L = np.zeros(N, np.float32); R = np.zeros(N, np.float32)
W = C.word_time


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


# ---- the house set (as the calculus film) ---------------------------------------------------------------------------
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
def shimmer(d=1.6, f=1568.0):
    x = tt(d)
    s = sum(np.sin(2 * np.pi * f * r * x + 0.3 * k) for k, r in enumerate((1.0, 1.5, 2.0, 2.5, 3.0)))
    return s * np.sin(np.pi * np.clip(x / d, 0, 1)) ** 1.5 * np.exp(-x * 1.4) * 0.05
def step_sfx(g=1.0):
    d = 0.09; return lp(noise(d), 900) * env(d, 0.002, 0.02) * 0.30 * g
def glide(d=1.6, f0=330, f1=880, g=1.0):
    x = tt(d); f = f0 * (f1 / f0) ** (x / d)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * np.clip(x / d, 0, 1)) * 0.08 * g


# ---- the Lantern Lake set -------------------------------------------------------------------------------------------
def glass(d=1.1, g=1.0):
    """a mirror turn: a soft air swish into a high glassy ting"""
    x = tt(d)
    ting = sum(w * np.sin(2 * np.pi * f * x) * np.exp(-x * k) for f, w, k in
               ((2093.0, 1.0, 4.0), (3136.0, 0.55, 6.0), (4186.0, 0.3, 8.5), (5274.0, 0.18, 11.0)))
    ting = ting * np.minimum(1, x / 0.004) * 0.10
    air = bp(noise(d), 2500, 9000) * np.sin(np.pi * np.clip(x / 0.35, 0, 1)) ** 2 * (x < 0.35) * 0.12
    return (ting + air) * g
def plop(g=1.0):
    """a water flip: a quick downward drop with a small bubble tail"""
    d = 0.45; x = tt(d)
    f = 1300 * np.exp(-x * 14) + 380
    drop = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(d, 0.002, 0.06) * 0.45
    tail = sum(np.sin(2 * np.pi * (700 + 260 * k) * x) * np.exp(-np.maximum(0, x - 0.08 * k) * 30) * (x > 0.08 * k)
               for k in range(1, 4)) * 0.08
    splash = bp(noise(d), 2000, 7000) * env(d, 0.001, 0.025) * 0.18
    return (drop + tail + splash) * g
def chalk(d=1.0, g=1.0):
    """chalk on slate: band-limited noise with a stroke rhythm"""
    x = tt(d)
    strokes = 0.55 + 0.45 * np.abs(np.sin(2 * np.pi * 3.1 * x)) ** 0.6
    return bp(noise(d), 1800, 6500) * strokes * np.minimum(1, np.minimum(x / 0.05, (d - x) / 0.08)) * 0.10 * g
def hum(d=3.0, g=1.0):
    """the lantern: a warm low hum with a slow flicker, faded in and out"""
    x = tt(d)
    s = (np.sin(2 * np.pi * 110 * x) + 0.5 * np.sin(2 * np.pi * 220.6 * x) + 0.25 * np.sin(2 * np.pi * 330.2 * x))
    s = s * (1 + 0.12 * np.sin(2 * np.pi * 5.3 * x))
    fade = np.clip(np.minimum(x / 0.5, (d - x) / 0.8), 0, 1)
    return lp(s, 900) * fade * 0.05 * g
def stretch(d=1.5, g=1.0):
    """the elastic: a soft rubbery creak rising in pitch as it is carried"""
    x = tt(d); f = 180 * (2.0 ** (x / d))
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * x))
    fade = np.clip(np.minimum(x / 0.15, (d - x) / 0.3), 0, 1)
    return (lp(tone, 1200) * 0.05 + bp(noise(d), 300, 1200) * 0.02) * fade * g
def ring(g=1.0):
    """the coin: a struck metal disc (inharmonic partials)"""
    d = 2.2; x = tt(d)
    s = sum(w * np.sin(2 * np.pi * 1320 * r * x) * np.exp(-x * k) for r, w, k in
            ((1.0, 1.0, 1.8), (2.03, 0.5, 2.6), (3.21, 0.35, 3.4), (4.72, 0.22, 4.5)))
    return s * np.minimum(1, x / 0.002) * 0.12 * g
def strike(g=1.0):
    """a cancel: a quick pen stroke"""
    d = 0.18; x = tt(d)
    return bp(noise(d), 1200, 5000) * np.sin(np.pi * np.clip(x / d, 0, 1)) * 0.25 * g
def rewind(d=0.9):
    """tape running backwards: a falling warble"""
    x = tt(d); f = 1600 * (0.25 ** (x / d))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.sin(2 * np.pi * 18 * x))
    return s * np.sin(np.pi * np.clip(x / d, 0, 1)) * 0.07


# ---- the pad --------------------------------------------------------------------------------------------------------
NOTE = {"A2": 110.0, "C3": 130.81, "D3": 146.83, "E3": 164.81, "F2": 87.31, "F3": 174.61, "G2": 98.0, "G3": 196.0,
        "A3": 220.0, "B3": 246.94, "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.0, "A4": 440.0}


def pad_bus():
    """slow, low chords per act, crossfaded over 3 s; heavily low-passed detuned partials"""
    acts = [(0.0, ["A2", "E3", "C4", "E4"]), (C("t1") - 0.5, ["F2", "C3", "A3", "E4"]),
            (C("e1") - 0.5, ["C3", "G3", "E4", "G4"]), (C("trick") - 0.5, ["A2", "E3", "C4", "A4"]),
            (C("c1") - 0.5, ["F2", "C3", "A3", "C4"]), (C("twographs") - 0.5, ["C3", "G3", "E4", "G4"]),
            (C("s1") - 0.5, ["G2", "D3", "B3", "G4"]), (C("d1") - 0.5, ["C3", "G3", "E4", "G4"]),
            (C("g1") - 0.5, ["A2", "E3", "C4", "E4"]), (C("dsq") - 0.5, ["F2", "C3", "A3", "E4"]),
            (C("onhyp") - 0.5, ["C3", "G3", "E4", "G4"]), (C("a1") - 0.5, ["D3", "A3", "F4", "A4"]),
            (C("a4") - 0.5, ["A2", "E3", "C4", "E4"]), (C("samething") - 0.5, ["F2", "C3", "A3", "F4"]),
            (C("geodef") - 0.5, ["C3", "G3", "E4", "G4"]), (C("x1") - 0.5, ["G2", "D3", "B3", "D4"]),
            (C("check") - 0.5, ["A2", "E3", "C4", "E4"]), (C("remsign") - 0.5, ["F2", "C3", "A3", "C4"]),
            (C("coin") - 0.5, ["C3", "G3", "E4", "G4"]), (C.narration_end + 0.2, ["C3", "G3", "C4", "E4"])]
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
    # transitions: a soft swish under each dissolve, a thud on the one hard cut
    for name, ts, kind in FILM.SHOTS[1:]:
        if kind == "cut":
            ev(ts, thud(70, 0.4), 0.8)
        else:
            ev(ts - 0.2, swish(0.5), 0.45)
    # ---- HOOK: the lantern sweeps the cold open, then the chalkboard
    ev(0.4, hum(4.8), 1.0, -0.3); ev(0.6, whoosh(4.2, 200, 1400, 0.6), 0.6)
    ev(C("title") - 0.2, bell(659.3, 2.4), 0.9); ev(C("title") + 0.8, pop(900), 0.5, 0.3)
    footsteps(OP.pip_c, 0.7, xpan); footsteps(OP.pip_b, 0.7, xpan)
    t0, t1 = C("board") + 0.3, W("h2", "two") + 0.2
    ev(t0, chalk(t1 - t0), 1.0, -0.1)
    ev(C("says"), pop(1000), 0.6); ev(C("why"), pop(600, 0.14), 0.9, 0.3)
    ev(C("name"), swish(0.4), 0.6)
    ev(C("cosine"), shimmer(1.2, 1318.5), 0.8, 0.3); ev(C("hyperbola"), pop(700), 0.6, -0.3)
    ev(C("formulas"), whoosh(1.4, 300, 1200), 0.6)
    # ---- THREE: e^x, its mirror image, its water image
    ev(C("ex"), glide(1.0, 330, 660), 0.8, 0.3)
    ev(C("flipy"), glass(), 1.0, -0.2)
    ev(C("flipx") + 0.45, plop(), 1.0, -0.2)
    ev(C("three"), bell(880, 1.8), 0.9)
    # ---- EVEN and ODD
    ev(C("cos"), glide(0.8, 440, 660), 0.6)
    ev(C("cosflip"), glass(), 1.0)
    ev(C("same"), bell(784, 1.6), 0.8); ev(C("survives"), pop(900), 0.5)
    ev(C("even"), pop(1100), 0.6, -0.3); ev(C("odd"), pop(800), 0.6, 0.3)
    ev(C("odd") + 0.6, glass(0.9, 0.8), 0.9, 0.3)
    # ---- TRICK: f, its mirror, the elastic
    ev(C("trick"), shimmer(1.4, 1568), 0.7); ev(C("f"), glide(1.0, 300, 600), 0.7)
    ev(C("mirror"), glass(), 1.0)
    footsteps(CV.pip_t, 0.7, xpan)
    ev(CV.T_WALK + 0.2, stretch(max(0.6, CV.t_walk_end - CV.T_WALK - 0.2)), 1.0, 0.2)
    ev(C("evenpart"), bell(784, 1.6), 0.8, -0.3); ev(C("sum"), pop(900), 0.5, -0.3)
    ev(C("negf") + 0.45, plop(), 1.0)
    ev(CV.T_ODD0, stretch(CV.T_ODD1 - CV.T_ODD0, 0.8), 1.0, 0.2)
    ev(C("oddpart"), bell(659.3, 1.6), 0.8, 0.3); ev(C("diff"), pop(800), 0.5, 0.3)
    # ---- PROOF
    ev(C("prove"), swish(0.4), 0.6); ev(C("swap"), whoosh(0.6, 500, 2500), 0.5)
    ev(C("nochange"), pop(1000), 0.6, -0.3); ev(C("flipsign"), pop(800), 0.6, 0.3)
    ev(C("addboth"), swish(0.4), 0.5); ev(C("cancel"), strike(), 1.0); ev(C("cancel") + 0.25, strike(0.8), 1.0)
    ev(C("back"), pop(1200), 0.6); ev(C("eplus"), bell(880, 2.0), 1.0)
    # ---- HALVES: the names, then the two graphs
    ev(C("doex"), pop(900), 0.5); ev(C("evenex"), pop(1000), 0.5, -0.3); ev(C("oddex"), pop(800), 0.5, 0.3)
    ev(C("names"), bell(659.3, 1.8), 0.9, -0.2); ev(C("sinhname"), bell(784, 1.6), 0.8, 0.2)
    ev(C("halves"), shimmer(1.4, 1318.5), 0.8)
    ev(C("twographs") + 0.2, glass(), 0.9)
    footsteps(HV.pip_h, 0.7, xpan)
    ev(HV.T_U + 0.1, stretch(max(0.6, HV.t_u_end - HV.T_U)), 1.0, 0.0)
    ev(C("mark"), pop(1100), 0.6); ev(C("atone"), pop(900), 0.5)
    ev(C("negcurve") + 0.45, plop(), 1.0)
    ev(HV.T_S + 0.1, stretch(max(0.6, HV.t_s_end - HV.T_S), 0.8), 1.0, 0.0)
    ev(C("symy"), glass(1.0, 0.8), 0.9); ev(C("symo"), whoosh(0.9, 400, 1800), 0.6)
    # ---- SERIES: one tick per term as it lands; the split
    ev(C("taylor"), pop(800), 0.5, -0.5); ev(C("skip"), tick(3000), 0.8, 0.6); ev(C("skip") + 0.1, tick(3400), 0.6, 0.6)
    for n in range(6):
        ev(SE.appear_t(n), pop(700 + 110 * n), 0.45, -0.4 + 0.16 * n)
    ev(C("evenpow"), pop(1000), 0.5, -0.2); ev(C("oddpow"), pop(800), 0.5, 0.2)
    ev(C("split"), whoosh(1.2, 400, 1800), 0.8)
    ev(C("coshser"), bell(659.3, 1.4), 0.6, -0.2); ev(C("sinhser"), bell(784, 1.4), 0.6, 0.2)
    # ---- DERIV
    ev(C("diffr"), pop(900), 0.5); ev(C("powdown"), glide(0.6, 880, 440), 0.7)
    ev(C("cancels"), strike(), 1.0); ev(C("prev"), whoosh(1.0, 600, 2400), 0.6); ev(C("prev") + 1.0, pop(1000), 0.6, 0.2)
    ev(C("dcosh"), bell(659.3, 1.8), 0.9, -0.2); ev(C("dsinh"), bell(784, 1.8), 0.9, 0.2)
    ev(C("dsinh") + 0.6, whoosh(1.0, 300, 1500), 0.5, 0.5)
    # ---- GEOM
    footsteps(GE.pip_g, 0.7, xpan)
    ev(C("nohyp"), pop(700), 0.5); ev(C("circle"), shimmer(1.2, 1318.5), 0.7, -0.1)
    ev(C("hyper"), whoosh(1.2, 300, 1500), 0.6); ev(C("hyper") + 0.9, pop(800), 0.4, 0.4)
    ev(C("onesign") + 0.2, glide(1.8, 660, 330), 0.8)
    ev(C("pyth"), pop(1000), 0.5, -0.5); ev(C("cpoint"), tick(2800), 0.7); ev(C("hpoint"), tick(2400), 0.7, 0.4)
    ev(C("expand"), pop(800), 0.4); ev(C("shortcut"), swish(0.4), 0.5)
    ev(C("dsq"), pop(900), 0.5); ev(W("g10", "equals"), pop(1000), 0.5); ev(C("factor2"), pop(1100), 0.5)
    ev(C("eprod"), pop(800), 0.5); ev(C("one1"), bell(880, 2.2), 1.0)
    ev(C("onhyp") - 0.2, whoosh(3.5, 200, 900, 0.6), 0.6, 0.4); ev(C("onhyp") + 0.3, pop(1200), 0.5, 0.4)
    ev(C("differ"), pop(800), 0.5, 0.5); ev(C("shrinks"), glide(3.0, 660, 440), 0.6, 0.5)
    ev(C("asym"), bell(784, 1.8), 0.9, 0.3)
    # ---- TRAVEL
    ev(C("satisfying"), bell(1046.5, 1.2), 0.6); ev(C("fooling"), pop(400, 0.14), 0.6)
    ev(C("sectan"), tick(2600), 0.7, 0.5)
    for k in range(3):
        ev(C("lots") + 0.2 + 0.3 * k, tick(2200 + 300 * k), 0.6, 0.5)
    ev(C("special"), pop(600, 0.14), 0.9)
    # ---- CIRC: back to trig, the angle, the waves, the lantern, the area
    ev(C("a4") - 0.1, rewind(0.9), 0.9)
    ev(C("regtrig"), shimmer(1.2, 1318.5), 0.7); ev(C("unitc"), pop(900), 0.5)
    ev(C("horiz"), pop(1000), 0.5); ev(C("vert"), pop(800), 0.5)
    ev(C("track"), whoosh(6.4, 200, 600, 0.5), 0.6, 0.3)
    ev(C("coswave"), pop(1100), 0.4, 0.4); ev(C("sinwave"), pop(900), 0.4, 0.5)
    footsteps(AR.pip_a, 0.7, xpan)
    ev(AR.LANTERN_ON, bell(1568, 1.0), 0.5, -0.3); ev(AR.LANTERN_ON + 0.1, hum(C("anglearea") - AR.LANTERN_ON), 0.7, -0.3)
    ev(C("slice"), whoosh(0.8, 300, 1200), 0.5); ev(C("areapi"), shimmer(1.4, 1568), 0.7)
    ev(C("th2"), pop(900), 0.5, 0.5); ev(C("bothsides"), plop(0.8), 1.0)
    ev(C("exth"), pop(1000), 0.5, 0.5); ev(C("redefine"), bell(659.3, 1.6), 0.7)
    ev(C("readoff"), pop(800), 0.5, 0.5); ev(C("anglearea"), bell(880, 1.8), 0.9, 0.5)
    ev(C("carries"), glide(1.6, 440, 880), 0.8)
    # ---- HAREA: the same idea on the hyperbola
    ev(C("region"), hum(C("geodef") - C("region")), 0.7, -0.3); ev(C("region"), whoosh(0.9, 300, 1200), 0.5)
    ev(C("updown"), plop(0.8), 1.0)
    ev(C("totala"), pop(900), 0.5, 0.5); ev(C("a2"), pop(1000), 0.5, 0.5)
    for k in range(8):
        ev(C("givea") + 0.5 + 0.45 * k, tick(2400 + 80 * k), 0.4, 0.4)
    ev(C("hcosh"), pop(900), 0.5); ev(C("hsinh"), pop(800), 0.5, 0.3)
    ev(C("geodef"), bell(659.3, 2.4), 1.1, 0.4)
    # ---- COMPLEX
    ev(C("complex") - 0.1, pop(700, 0.14), 0.8); ev(C("complex") + 0.3, shimmer(1.4, 1760), 0.6)
    ev(C("euler"), bell(784, 1.6), 0.7); ev(C("nextto"), swish(0.4), 0.5)
    ev(C("theorem"), pop(900), 0.5, 0.6); ev(C("defn"), pop(1000), 0.5, 0.6)
    for k in range(3):
        ev(C("alike") + 0.15 * k, tick(2600), 0.6, -0.2 + 0.3 * k)
    ev(C("repl"), whoosh(0.9, 400, 2000), 0.6); ev(C("matching"), pop(1100), 0.6, -0.3)
    ev(C("reim"), pop(800), 0.5); ev(C("cosrel"), bell(659.3, 1.6), 0.8); ev(C("sinrel"), bell(784, 1.6), 0.8)
    ev(C("check"), swish(0.5), 0.6); ev(C("ixform"), pop(900), 0.5); ev(C("cosformula"), bell(880, 2.2), 1.0)
    # ---- SIGN: y -> iy, the minus becomes a plus, the hyperbola becomes the circle
    ev(C("remsign"), pop(700), 0.5); ev(C("yiy"), tick(3000), 0.8, -0.5)
    ev(C("minusplus"), bell(1046.5, 1.4), 0.8); ev(C("becomes"), glide(1.6, 330, 660), 0.8)
    ev(C("becomes") + 1.6, shimmer(1.4, 1318.5), 0.6)
    # ---- COIN
    ev(C("coin") - 0.2, whoosh(0.6, 400, 2000), 0.5); ev(C("coin") + 0.1, ring(), 1.0)
    # ---- OUTRO and END
    footsteps(CX.pip_o, 0.6, xpan)
    ev(C("enjoy"), pop(900), 0.4); ev(C("comments"), pop(1100, 0.14), 0.7)
    ev(CX.T_END + 0.1, bell(784, 2.6), 0.8); ev(CX.T_END + 0.3, swish(0.6), 0.5)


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
                    f"volume={VOICE_GAIN_DB}dB,alimiter=limit=0.71:attack=3:release=60:level=disabled", "-ac", "1",
                    str(vp)], check=True)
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
