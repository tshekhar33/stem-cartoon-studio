#!/usr/bin/env python3
"""Sound for "The Visual Proof That Makes Inverse Trig Obvious": the owner's ElevenLabs narration with its natural
rhythm of pauses (tools/insert_pauses.py: chapter interludes, payoff silences, breaths), a synthesised music bed, and
effects keyed to the measured word times and to what Pip does on screen (his steps on the laps, the trapdoor, the
stomp, the flips, the slide, the leaps along the series).

The music bed: 96 BPM, a four-chord loop per chapter (pad, plucked arpeggio, sub bass, a soft kick and shaker from
chapter 1 on), ducked about 11 dB under the voice and swelling in the pauses; a riser into each chapter card and a soft
hit on each chapter's first word; it resolves over the 15 s end screen. Nothing is sampled (audio/MUSIC-PROVENANCE.md).

Voice chain as the earlier films (70 Hz high-pass, 3:1 compressor, fixed gain, limiter); gate -15 to -13 LUFS and
true peak at or below -1 dBTP.

usage: .venv/bin/python projects/inverse_trig/tools/make_audio.py  ->  audio/voice_proc.wav, audio/music.wav,
       audio/final_mix.wav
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
VOICE_GAIN_DB = 12.8
rng = np.random.default_rng(31)

from film_base import C                                    # noqa: E402
import script_source as S                                  # noqa: E402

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



# ---- the music bed ----------------------------------------------------------------------------------------------------
NOTE = {"E2": 82.41, "F2": 87.31, "G2": 98.0, "A2": 110.0, "C3": 130.81, "D3": 146.83, "E3": 164.81, "F3": 174.61,
        "G3": 196.0, "A3": 220.0, "B3": 246.94, "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.0,
        "A4": 440.0, "B4": 493.88, "C5": 523.25, "D5": 587.33, "E5": 659.26}
CH = {"Am": ("A2", ["A3", "C4", "E4", "A4"]), "F": ("F2", ["F3", "A3", "C4", "F4"]), "C": ("C3", ["C4", "E4", "G4", "C5"]),
      "G": ("G2", ["G3", "B3", "D4", "G4"]), "Dm": ("D3", ["D4", "F4", "A4", "D5"]), "Em": ("E2", ["E3", "G3", "B3", "E4"]),
      "E": ("E2", ["E3", "G3", "B3", "E4"])}
BPM = 96.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
# (start time, chord loop, intensity 0-1)
SECTIONS = [(0.0, ["Am", "F", "C", "G"], 0.55), (C.start("a1") - 2.5, ["Am", "F", "C", "G"], 0.72),
            (C.start("k1") - 3.0, ["F", "G", "Am", "Em"], 0.78), (C.start("z1") - 3.0, ["Dm", "Am", "E", "Am"], 0.82),
            (C.start("s1") - 3.0, ["F", "G", "C", "Am"], 0.8), (C.start("p1") - 3.0, ["Am", "F", "C", "G"], 0.85),
            (C.start("x1") - 3.0, ["Dm", "Am", "F", "E"], 0.65), (C.narration_end + 0.3, ["C", "G", "Am", "F"], 0.9)]
CHAPTERS = ("a1", "k1", "z1", "s1", "p1", "x1")


def section_at(t):
    cur = SECTIONS[0]
    for sct in SECTIONS:
        if t >= sct[0]:
            cur = sct
    return cur


def pluck(f, d=0.55, bright=1.0):
    x = tt(d)
    s = np.sin(2 * np.pi * f * x) + 0.35 * bright * np.sin(2 * np.pi * 2 * f * x) + 0.12 * bright * np.sin(2 * np.pi * 3 * f * x)
    return s * np.minimum(1, x / 0.004) * np.exp(-x / (0.16 + 0.1 * bright)) * 0.22


def bass(f, d):
    x = tt(d)
    return np.sin(2 * np.pi * f * x) * np.minimum(1, x / 0.02) * np.exp(-x / (0.8 * d + 0.05)) * 0.35


def kick():
    d = 0.3; x = tt(d)
    return np.sin(2 * np.pi * 55 * x * (1 + 1.5 * np.exp(-x * 40))) * np.exp(-x / 0.08) * 0.5


def shaker():
    d = 0.06; return hp(noise(d), 6000) * env(d, 0.002, 0.018) * 0.12


def pad_tone(notes, d):
    x = tt(d); s = np.zeros_like(x)
    for j, nm in enumerate(notes):
        f = NOTE[nm]
        for det, w in ((0.0, 1.0), (0.35, 0.6), (-0.3, 0.6)):
            s += w * (np.sin(2 * np.pi * (f + det) * x + j) + 0.25 * np.sin(2 * np.pi * 2 * (f + det) * x))
    fade = np.clip(np.minimum(x / 0.4, (d - x) / 0.4), 0, 1)
    return lp(s, 1200, 2) * fade * 0.012


def riser(d=2.6):
    x = tt(d); n = noise(d); out = np.zeros_like(n); k = 10
    for i in range(k):
        a, b = int(len(n) * i / k), int(len(n) * (i + 1) / k)
        f = 400 * (12 ** ((i + 0.5) / k))
        out[a:b] = bp(n[a:b], f * 0.7, min(18000, f * 1.4))
    return out * (x / d) ** 2 * 0.10


def music_bus():
    ML = np.zeros(N, np.float32); MR = np.zeros(N, np.float32)
    bus = (ML, MR)
    nbars = int(DUR / BAR) + 2
    for b in range(nbars):
        t0 = b * BAR
        if t0 >= DUR:
            break
        st, loop, inten = section_at(t0 + 0.01)
        name = loop[b % len(loop)]
        root, tones = CH[name]
        put(pad_tone(tones, BAR + 0.4), t0, 0.9 * inten, -0.2, bus); put(pad_tone(tones, BAR + 0.4), t0 + 0.011, 0.8 * inten, 0.2, bus)
        put(bass(NOTE[root], 2 * BEAT), t0, inten, 0.0, bus); put(bass(NOTE[root], 2 * BEAT), t0 + 2 * BEAT, 0.8 * inten, 0.0, bus)
        pattern = [0, 2, 1, 3, 2, 1, 3, 2]               # an eighth-note arpeggio over the bar
        for k, idx in enumerate(pattern):
            tk = t0 + k * BEAT / 2
            f = NOTE[tones[idx]] * (2 if (b % 4 == 3 and k >= 6) else 1)
            put(pluck(f, 0.55, 0.6 + 0.6 * inten), tk, 0.55 + 0.45 * inten, -0.35 if k % 2 else 0.35, bus)
        if inten >= 0.7:                                  # from chapter 1 on: a soft pulse
            for k in range(4):
                if k in (0, 2):
                    put(kick(), t0 + k * BEAT, 0.55 * inten, 0.0, bus)
            for k in range(8):
                put(shaker(), t0 + k * BEAT / 2 + BEAT / 4, 0.8 * inten, 0.25, bus)
    # a riser into each chapter interlude and a soft hit on each chapter's first word
    for sid in CHAPTERS:
        ts = C.start(sid)
        put(riser(2.6), ts - 2.8, 0.9, 0.0, bus)
        put(bell(523.25, 1.6), ts - 0.05, 0.25, 0.2, bus); put(bell(783.99, 1.4), ts, 0.15, -0.2, bus)
        put(thud(60, 0.5, 0.7), ts - 0.05, 0.35, 0.0, bus)
    # fade in at the very start and out at the end of the end screen
    t = np.arange(N) / SR
    g = np.clip(t / 0.6, 0, 1) * np.clip((DUR - t) / 3.0, 0, 1)
    return np.stack([ML * g, MR * g], 1)


# ---- a few effects on the spoken numbers and the claim ------------------------------------------------------------------
EV = []
def ev(t, sig, g=1.0, pan=0.0):
    EV.append((t, sig, g, pan))


def chime(t, f=1046.5, g=0.7):
    ev(t, bell(f, 1.6), g, 0.15); ev(t + 0.09, bell(f * 1.5, 1.4), g * 0.6, -0.15)


def steps(t0, t1, every, g=0.35, pan=0.0):
    k = 0
    while t0 + k * every < t1:
        ev(t0 + k * every, step_sfx(1.0), g * (0.8 + 0.2 * (k % 2)), pan)
        k += 1


def build_events():
    import sh_hook as H, sh_arc as A, sh_choice as K, sh_zigzag as Z, sh_slopes as SL, sh_pi as PI, sh_next as NX
    # the hook
    ev(C.word_time("h1", "height"), pop(784), 0.4)
    ev(H.T_HT2, whoosh(0.5, 600, 2400, 0.7), 0.5, 0.3)
    ev(C("angle"), glide(0.7, 500, 1000, 0.7), 0.5)
    ev(C("arc"), shimmer(1.4), 0.45)
    chime(C("pi6"), 1046.5, 0.4)
    chime(H.T_EXACT + 0.6, 1318.5, 0.35)
    for k, tg in enumerate(("range", "name", "pi")):
        ev(C(tg), pop(587 + 150 * k), 0.45, -0.3 + 0.3 * k)
    ev(H.RISE0, glide(H.T_MISS - H.RISE0, 300, 900, 0.7), 0.45)
    ev(H.T_MISS, thud(70, 0.45, 0.8), 0.6); ev(H.T_MISS + 0.15, pop(440), 0.4)
    # chapter 1
    ev(A.UN0, zip_snd(1.2, 1.0), 0.55)
    chime(C("arcsine") + 0.5, 1046.5, 0.45)
    ev(A.T_OPEN, clunk(), 0.7); ev(A.T_OPEN + 0.05, whoosh(0.5, 1200, 300, 0.6), 0.4)
    steps(A.TRAP_A - 0.3, A.T_OPEN - 0.1, 0.33, 0.3, -0.3)
    ev(C("recip"), pop(523), 0.4)
    ev(A.T_HOP, whoosh(0.6, 500, 2000, 0.6), 0.4); ev(A.T_HOP + 0.62, thud(90, 0.3, 0.6), 0.4)
    ev(A.T_STAMP, thud(60, 0.45, 1.0), 0.75); ev(A.T_STAMP + 0.02, clack(), 0.5)
    # chapter 2
    ev(C("dilemma"), pop(660), 0.45, -0.3); ev(C("dilemma") + 0.12, pop(660), 0.45, 0.3)
    steps(K.T_RUN, K.ARRIVE, 0.2, 0.22, 0.2)
    for tg in (K.T_30, K.T_150, K.T_MORE, K.T_510, K.T750, K.T750 + 0.5):
        ev(tg, tick(2600), 0.5)
    ev(C("infinite"), shimmer(1.6), 0.45)
    ev(K.ARRIVE, bell(330, 1.6, 0.8), 0.35); ev(K.ARRIVE + 0.3, glide(1.2, 700, 350, 0.5), 0.3)
    ev(K.T_DISC + 0.37, clunk(), 0.7); ev(K.T_DISC + 0.4, strike(1.2), 0.5)
    chime(K.T_ONCE + 0.2, 1046.5, 0.45)
    ev(C("double"), pop(523), 0.45, -0.3); ev(C("double") + 0.12, pop(523), 0.45, 0.3)
    chime(C("upper") + 0.2, 880, 0.4)
    ev(K.FLY0, whoosh(0.85, 400, 2400, 0.8), 0.5); ev(K.FLY1, thud(110, 0.25, 0.6), 0.4)
    steps(K.T_UPRUN, K.T_UPRUN + 1.8, 0.17, 0.25)
    ev(C("million") - 1.2, glide(1.6, 300, 2400, 0.7), 0.45)
    ev(K.T_899, tick(3000), 0.5)
    ev(K.FLY2, whoosh(0.7, 2000, 500, 0.6), 0.4); ev(K.FLY3, thud(90, 0.25, 0.6), 0.4)
    ev(C("usual"), thud(60, 0.45, 0.9), 0.6)
    # chapter 3
    ev(C("beyond"), pop(880), 0.45)
    steps(Z.T_LAPS0, Z.T_LAPS1, 0.2, 0.2, -0.2)
    chime(C("zigzag"), 1046.5, 0.45)
    ev(C("f60"), glass(1.1), 0.5); ev(C("three"), glass(1.1), 0.5)
    chime(C("ninety"), 1318.5, 0.45)
    # chapter 4
    steps(SL.T_PEAK, SL.ARR, 0.36, 0.25, 0.3)
    for hv in (0.5, 0.9, 0.999):
        if hv in SL.PASS:
            ev(SL.PASS[hv], tick(2200 + 600 * hv), 0.5)
    ev(C("x22"), thud(70, 0.45, 0.9), 0.6); chime(C("x22") + 0.1, 1046.5, 0.4)
    ev(SL.SL0, whoosh(1.0, 1500, 400, 0.8), 0.5); ev(SL.FL1, thud(90, 0.3, 0.6), 0.45)
    ev(SL.T_LEAVE, whoosh(0.8, 600, 3000, 0.7), 0.45)
    ev(C("notrig"), thud(60, 0.45, 0.9), 0.6)
    # chapter 5
    ev(PI.T_KEY, bell(1568, 1.2, 0.8), 0.45)
    ev(PI.ROLL0, chalk(PI.ROLL1 - PI.ROLL0, 0.8), 0.6)
    chime(C("quarter"), 1046.5, 0.5)
    for th in PI.HOPS:
        ev(th, whoosh(0.5, 500, 1800, 0.5), 0.35)
    chime(C("reach"), 1318.5, 0.45)
    ev(C("madhava"), pop(523), 0.45); ev(C("gregory"), pop(659), 0.45); ev(PI.T_LEIB, pop(784), 0.45)
    steps(PI.T_MORE, PI.T_MORE + 2.4, 0.24, 0.25)
    for k in range(20):
        ev(PI.T_SUM + 0.075 * k, tick(2800), 0.2, -0.3 + 0.03 * k)
    chime(C("t3"), 1046.5, 0.5)
    # the puzzle
    for k in range(9):
        ev(NX.T_26 - 0.2 + k / 9.0, tick(3200), 0.25, 0.4); ev(NX.T_18 - 0.2 + k / 9.0, tick(2900), 0.25, 0.4)
    ev(NX.SNAP0, whoosh(NX.SNAP1 - NX.SNAP0, 400, 1400, 0.6), 0.4)
    ev(C("f45"), thud(70, 0.5, 1.0), 0.65); chime(C("f45") + 0.05, 1046.5, 0.55)
    ev(C("why"), bell(247, 1.8), 0.45)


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
    use_music = "--no-music" not in sys.argv
    vp = AUD / "voice_proc.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(SRC), "-af",
                    "aresample=48000,highpass=f=70,acompressor=threshold=0.15:ratio=3:attack=4:release=80:knee=4,"
                    f"volume={VOICE_GAIN_DB}dB,alimiter=limit=0.71:attack=3:release=60:level=disabled", "-ac", "1",
                    str(vp)], check=True)
    voice = read_wav_f32(vp, 1)[:, 0]
    if len(voice) < N:
        voice = np.pad(voice, (0, N - len(voice)))
    voice = voice[:N]
    build_events()
    for t, sig, g, pan in EV:
        put(sig, t, g, pan)
    sfx = np.stack([L, R], 1)
    music = music_bus() if use_music else np.zeros((N, 2), np.float32)
    # voice activity from the processed voice (50 ms RMS) drives the ducking
    hop = int(SR * 0.05); nfr = N // hop
    rms = np.sqrt(np.mean(voice[:nfr * hop].reshape(nfr, hop) ** 2, 1) + 1e-12)
    act = (20 * np.log10(rms) > -32.0).astype(np.float32)
    g = np.zeros_like(act); s_ = 0.0
    for i, v in enumerate(act):
        s_ = s_ + (v - s_) * (0.6 if v > s_ else 0.06); g[i] = s_
    gs = np.pad(np.repeat(g, hop), (0, N - nfr * hop), mode="edge")
    SFX_LEVEL = 10 ** (-8 / 20)
    MUSIC_LEVEL = 10 ** (-3 / 20)
    sfx_g = SFX_LEVEL * 10 ** (-8 * gs / 20)
    music_g = MUSIC_LEVEL * 10 ** (-11 * gs / 20)            # about 11 dB down under the voice, up in the pauses
    mix = voice[:, None] * np.array([[0.7071, 0.7071]], np.float32) + sfx * sfx_g[:, None] + music * music_g[:, None]
    write_wav(AUD / "music.wav", music * MUSIC_LEVEL)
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
    mI, _ = ffmpeg_measure(AUD / "music.wav")
    print(f"voice {vI:.1f} LUFS / {vtp:.1f} dBTP; music bed alone {mI:.1f} LUFS; final {I:.1f} LUFS / {tp:.1f} dBTP; "
          f"{DUR:.1f} s ({int(DUR // 60)}:{DUR % 60:04.1f})")
    print(f"events {len(EV)}; voice frames {act.mean():.1%}")
    ok = (-15.0 <= I <= -13.0) and tp <= -1.0
    print("PASS loudness" if ok else "FAIL loudness")


if __name__ == "__main__":
    main()
