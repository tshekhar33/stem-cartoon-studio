#!/usr/bin/env python3
"""Sound for "The Trig Shortcut That Feels Like Cheating": the ElevenLabs narration (voice only, Joseff Novak) with the
payoff silences already inserted (tools/insert_pauses.py), a quiet synthesised pad per act, and synthesised sound
effects keyed to the same measured word times and derived times as the picture.

The palette follows the Night Blackboard and Pip's jobs: the X slammed (thud and strike), chalk ticks for each root,
pops for values, the cart's whirr round the circle, tile throws and clicks, the board flip, the wall's thunk and ladder
creaks, a rising whistle as the tangent races up and a cut to silence at 90°, a slide-whistle into the negatives,
crate thumps for the squared sines, plumb plinks, the saw, and bells on each payoff.

Voice chain as the earlier films (70 Hz high-pass, 3:1 compressor, fixed gain, limiter); SFX ducked 10 dB and the
pad 7 dB under the voice; gate -15 to -13 LUFS and true peak at or below -1 dBTP.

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
SRC = AUD / "narration_edit.wav"
VOICE_GAIN_DB = 12.6
rng = np.random.default_rng(31)

from film_base import C                                    # noqa: E402
import film as FILM                                        # noqa: E402
import sh_hook as HK, sh_shadows as SH, sh_numbers as NU, sh_tangent as TA, sh_count as CO, sh_close as CL  # noqa: E402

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


# ---- the Pier Fair set ------------------------------------------------------------------------------------------------
def whirr(d=2.0, g=1.0, f=62.0):
    """the wheel turning: a soft low bearing whirr with a slow creak, faded in and out"""
    x = tt(d)
    s = np.sin(2 * np.pi * f * x) * 0.5 + 0.3 * np.sin(2 * np.pi * 2.01 * f * x)
    s = lp(s + 0.4 * bp(noise(d), 200, 700), 900)
    creak = bp(noise(d), 900, 1600) * (np.sin(2 * np.pi * 0.9 * x) > 0.92) * 0.6
    fade = np.clip(np.minimum(x / 0.3, (d - x) / 0.4), 0, 1)
    return (s * 0.05 + creak * 0.05) * fade * g
def clunk(g=1.0):
    d = 0.3; x = tt(d)
    return (np.sin(2 * np.pi * 140 * x) * env(d, 0.001, 0.05) + bp(noise(d), 600, 2500) * env(d, 0.001, 0.015) * 0.6) * 0.45 * g
def clack(g=1.0):
    d = 0.16; x = tt(d)
    knock = np.sin(2 * np.pi * 210 * x) * env(d, 0.001, 0.03)
    edge = bp(noise(d), 1800, 5200) * env(d, 0.0005, 0.008) * 0.6
    return (knock + edge) * 0.45 * g
def thunk(g=1.0):
    """a wooden plank set down, then the spirit level's tiny tick"""
    d = 0.35; x = tt(d)
    body = np.sin(2 * np.pi * 180 * x * (1 + 0.3 * np.exp(-x * 40))) * env(d, 0.001, 0.05)
    tk = np.zeros_like(x); i = int(0.12 * SR); tk[i:i + 400] = bp(noise(400 / SR), 3000, 6000)[:len(tk[i:i + 400])]
    return (body * 0.6 + lp(noise(d), 1500) * env(d, 0.001, 0.02) * 0.4 + tk * 0.25) * g
def click(g=1.0):
    d = 0.06; return bp(noise(d), 2000, 6000) * env(d, 0.0005, 0.006) * 0.9 * g
def flip_snd(d=0.6, g=1.0):
    """a card or board turning over: an airy flap"""
    x = tt(d)
    n = bp(noise(d), 700, 5000) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * x))
    return n * np.sin(np.pi * np.clip(x / d, 0, 1)) ** 2 * 0.25 * g
def zip_snd(d=0.7, g=1.0):
    """a tape pulled out: a fast ratchet"""
    x = tt(d)
    clicks = np.zeros_like(x)
    k = 0.0
    while k < d:
        i = int(k * SR); clicks[i:i + 120] += 1.0
        k += 0.022
    return bp(clicks, 2500, 7000) * np.sin(np.pi * np.clip(x / d, 0, 1)) * 0.18 * g
def creak2(g=1.0):
    d = 0.5; x = tt(d)
    f = 520 + 120 * np.sin(2 * np.pi * 3 * x)
    return bp(np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.6 * noise(d), 400, 1400) * np.sin(np.pi * x / d) * 0.04 * g


# ---- the pad --------------------------------------------------------------------------------------------------------
NOTE = {"A2": 110.0, "C3": 130.81, "D3": 146.83, "E3": 164.81, "F2": 87.31, "F3": 174.61, "G2": 98.0, "G3": 196.0,
        "A3": 220.0, "B3": 246.94, "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.0, "A4": 440.0}


def pad_bus():
    """slow, low chords per act, crossfaded over 3 s; heavily low-passed detuned partials"""
    acts = [(0.0, ["A2", "E3", "C4", "E4"]), (C("steps") - 0.5, ["F2", "C3", "A3", "E4"]),
            (C("s1") - 0.5, ["C3", "G3", "E4", "G4"]), (C("m150") - 0.5, ["A2", "E3", "C4", "A4"]),
            (C("n1") - 0.5, ["G2", "D3", "B3", "G4"]), (C("flip") - 0.5, ["C3", "G3", "E4", "G4"]),
            (C("t1") - 0.5, ["F2", "C3", "A3", "F4"]), (C("t89") - 0.5, ["D3", "A3", "F4", "A4"]),
            (C("t91") - 0.5, ["A2", "E3", "C4", "E4"]), (C("k1") - 0.5, ["F2", "C3", "A3", "C4"]),
            (C("formula") - 0.5, ["C3", "G3", "E4", "G4"]), (C("c1") - 0.5, ["A2", "E3", "C4", "E4"]),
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
    # the tangent's 90°: the pad drops out with the whistle, back on "As a picture"
    t_cut, t_back = C("t90") + 0.4, C("pic")
    k0, k1 = int(t_cut * SR), int(t_back * SR)
    g = np.ones(N, np.float32)
    g[k0:k1] = 0.15
    g = np.convolve(g, np.ones(int(0.25 * SR)) / int(0.25 * SR), mode="same").astype(np.float32)
    return np.stack([PL * g, PR * g], 1)


# ---- events -----------------------------------------------------------------------------------------------------------
EV = []
def ev(t, sig, g=1.0, pan=0.0):
    EV.append((t, sig, g, pan))


def footsteps(actor, g=0.8, pan_fn=lambda x: 0.0, sound=None, t0=-1e9, t1=1e9):
    for sgm in actor.segs:
        if sgm.kind != "walk":
            continue
        s0, dur, stride, n = sgm.fn.__defaults__
        for k in range(1, n + 1):
            tk = s0 + dur * (k - 0.35) / n
            if t0 <= tk <= t1:
                ev(tk, (sound or step_sfx)(g), 1.0, pan_fn(actor.root(tk)[0]))


def xpan(x):
    return float(np.clip((x - 960) / 960, -0.8, 0.8))


def chime(t, f=1046.5, g=0.7):
    ev(t, bell(f, 1.6), g, 0.15); ev(t + 0.09, bell(f * 1.5, 1.4), g * 0.6, -0.15)


def build_events():
    for name, ts, kind in FILM.SHOTS[1:]:
        ev(ts - 0.2, swish(0.5), 0.45)
    # ---- HOOK
    ev(0.15, swish(0.4), 0.4, -0.3)
    footsteps(HK.pip, 0.7, xpan, t0=0.0, t1=C("s1"))
    ev(C("cross") - 0.12, swish(0.3), 0.6, -0.3)
    ev(C("cross"), thud(70, 0.45, 1.0), 1.0, -0.3); ev(C("cross") + 0.2, strike(), 0.6, -0.2)
    ev(C("line"), whoosh(0.6, 300, 1600), 0.6)
    for i, t_ in enumerate(HK.ANG_T):
        ev(t_, pop(700 + 60 * i), 0.4, xpan(HK.XS[i]))
    for i, t_ in enumerate(HK.ROOT_T):
        ev(t_ - 0.3, swish(0.25), 0.4, -0.5); ev(t_, chalk(0.25), 0.9, xpan(HK.XS[i])); ev(t_, tick(2200), 0.5)
    ev(HK.T_BAR, glide(0.6, 300, 600, 0.6), 0.5)
    for i in range(5):
        ev(HK.T_SIMP + 0.1 * i, pop(880 + 110 * i), 0.5, xpan(HK.XS[i]))
    chime(C.word_time("h4", "sheet"))
    ev(HK.T_REV, rewind(0.9), 0.7)
    chime(C.word_time("h5", "cosine"), 1174.7)
    for i, t_ in enumerate(HK.HOPS):
        ev(t_, pop(523.3 * 2 ** (i * 2 / 12)), 0.7, xpan(HK.XS[i]))
    ev(C("q") + 0.2, bell(220, 2.0), 0.5)
    ev(C("promise") + 0.6, shimmer(1.8), 0.4)
    # ---- SHADOWS
    ev(C("circle"), glide(1.0, 330, 990, 0.7), 0.6)
    ev(C("radius") + 0.4, thunk(), 0.8, 0.2)
    ev(C("walk"), whirr(2.8, 1.0), 0.8)
    ev(C("cos") - 0.1, click(), 0.8, 0.3); ev(C("cos") + 0.2, pop(660), 0.5)
    ev(C("sin"), pop(880), 0.5, 0.3)
    ev(C("tri"), glide(0.5, 440, 660, 0.4), 0.4)
    for k, w in enumerate(("cosine", "sine", "one")):
        ev(C.word_time("s4", w) + 0.05, clack(), 0.8, 0.2 * (k - 1))
    chime(C.word_time("s4", "one") + 0.35)
    ev(C("m150"), glass(1.0), 0.6, -0.3)
    ev(C("same") + 0.2, pop(784), 0.6); ev(C("left") + 0.1, pop(392), 0.6, -0.4)
    ev(C("signs"), whirr(3.5, 0.9), 0.7)
    for k, dt in enumerate((0.1, 1.0, 1.9, 2.7)):
        ev(C("signs") + dt, click(), 0.7, [0.4, -0.4, -0.4, 0.4][k])
    chime(C.word_time("s6", "on") + 0.1, 880)
    ev(C("half_q") + 0.3, bell(247, 1.8), 0.5, 0.4)
    # ---- NUMBERS
    for k, t_ in enumerate(NU.TILE_T):
        ev(t_ - 0.2, swish(0.3), 0.5, -0.5); ev(t_ + 0.42, click(), 0.8, 0.1 * k - 0.2)
    ev(C.word_time("n2", "one") + 0.05, pop(660), 0.5); ev(C.word_time("n2", "sixty-degree") + 0.05, pop(784), 0.5)
    ev(C.word_time("n2", "too") - 0.25, pop(988), 0.6)
    ev(C("p30") + 0.1, tick(2000), 0.5, 0.3); ev(C("cut") + 0.05, chalk(0.4), 0.7, 0.3)
    footsteps(NU.pip, 0.6, xpan)
    chime(C("half") + 0.1)
    ev(C("leg"), glide(0.6, 300, 500, 0.6), 0.5); chime(C("r3") + 0.1, 1174.7, 0.5)
    ev(C("flip") + 0.2, flip_snd(0.9, 1.0), 0.9); ev(C("flip") + 0.25, whoosh(1.2, 250, 1500), 0.5)
    ev(C("swap") + 0.1, zip_snd(0.7, 0.9), 0.7, 0.3)
    ev(C("p45"), pop(740), 0.5); ev(C("sq2") + 0.1, clack(), 0.8, -0.2); ev(C("sq2") + 0.3, clack(), 0.8, 0.3)
    chime(C("r2") + 0.1)
    for k in range(10):
        ev(C("filled") + 0.3 + 0.22 * k, tick(2400 + 80 * k), 0.6, -0.4)
    chime(C("filled") + 2.6, 1318.5)
    ev(C("bridge2") + 0.3, glide(0.8, 400, 800, 0.5), 0.4, 0.4)
    # ---- TANGENT
    ev(C("wall"), thunk(), 1.0, 0.2); ev(C("wall") + 0.15, creak2(0.8), 0.5, 0.2)
    ev(C("touch") + 0.05, ring(0.8), 0.6, 0.2)
    ev(C("ray"), whoosh(0.6, 500, 2200), 0.5, 0.2)
    ev(C("hit") + 0.1, click(), 0.9, 0.3)
    t_ = C("hit")
    while t_ < C("t89") + 0.8:
        ev(t_ + 0.25, clack(0.6), 0.35, 0.35)
        t_ += 0.5
    ev(C("sim") + 0.5, glide(1.2, 300, 700, 0.6), 0.5)
    chime(C("ratio") + 0.3)
    for i in range(4):
        ev(TA.T_ROW + 0.3 + 0.55 * i, pop(660 + 110 * i), 0.5, 0.5)
    chime(C.end("t4") - 0.2, 1174.7, 0.5)
    ev(C("ninety") + 0.3, pop(330), 0.6, 0.6)
    ev(C("div0"), strike(), 0.9, 0.4); ev(C("div0"), thud(55, 0.6, 0.8), 0.7)
    ev(C("t89") + 0.1, glide(1.9, 400, 1400, 0.8), 0.5)
    ev(C("t899") + 0.1, glide(1.4, 1400, 3200, 0.8), 0.45)
    ev(C("pic") + 0.05, bell(196, 2.2), 0.6)
    ev(C("t91") + 0.2, rewind(0.9), 0.5)
    ev(C("neg") + 0.1, glide(1.4, 1600, 260, 0.9), 0.7, 0.3)
    ev(C("loop") + 1.4, bell(247, 1.8), 0.5, 0.5)
    # ---- COUNT
    for i in range(5):
        ev(C("sq") + 0.15 * i + 0.3, thud(110 + 15 * i, 0.25, 0.7), 0.6, -0.6)
        ev(C("quarters") + 0.12 * i, pop(523.3 * 2 ** (i * 2 / 12)), 0.5, -0.6)
    for i in range(5):
        ev(C("double") + 0.15 + 0.12 * i, swish(0.3), 0.3, 0.3)
        ev(C("drop") + 0.1 * i + 0.35, plop(0.8), 0.6, xpan(CO.foot_x(i)))
    ev(C("ruler"), clack(), 0.9); chime(C("ruler") + 0.6)
    ev(CO.T_HEX, shimmer(1.4), 0.5)
    ev(C("far") + 0.1, tick(1800), 0.5, -0.3); ev(CO.T_ORIG, pop(660), 0.5, -0.3)
    ev(C("chord"), glide(0.5, 500, 900, 0.6), 0.5, 0.4)
    ev(C("gap") + 0.1, click(), 0.8, 0.4)
    chime(C("formula") + 0.3, 1318.5)
    for k in range(6):
        ev(C("halve") + 0.25 * k, (noise(0.16) * env(0.16, 0.01, 0.06)) * 0.25, 0.6, -0.2)
    for i in range(5):
        ev(C("quarters2") + 0.08 * i, pop(523.3 * 2 ** (i * 2 / 12)), 0.5, xpan(CO.foot_x(i)))
    ev(C("answer") + 0.1, shimmer(1.2), 0.4)
    for i in range(5):
        ev(C("cheat") + 0.12 * i, pop(784 + 60 * i), 0.5, xpan(CO.foot_x(i)))
    ev(C("nomemo") - 0.05, thud(70, 0.45, 1.0), 0.9); ev(C("nomemo") + 0.1, strike(), 0.5)
    chime(C.end("k8") + 0.2, 1046.5, 0.8)
    # ---- CLOSE
    ev(C("bend") + 0.2, pop(660), 0.5)
    ev(C("hyper"), strike(), 0.6); ev(C("hyper") + 0.3, stretch(1.5, 0.8), 0.6)
    ev(C("noangle") + 0.3, bell(220, 2.0), 0.5)
    ev(C("next"), bell(247, 2.0), 0.6, 0.3)
    ev(CL.T_ES, shimmer(2.0), 0.5)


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
