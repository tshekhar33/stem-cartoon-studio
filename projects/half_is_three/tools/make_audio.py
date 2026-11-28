#!/usr/bin/env python3
"""Sound for "1/2 = 3 (And It's Not A Trick)": the owner's ElevenLabs narration (Dan, Friendly Relaxed) with natural
pauses (tools/insert_pauses.py: 25.5 s by meaning, held beats before "one", "three" and "anything"), a synthesised
music bed, and effects keyed to the measured word times and to what Pip does on screen: a water plop on every pad
he lands on (pitched by the pad's number), the splash when he jumps for 0.5, the cake cut, the scale's needle
ratchet, the wall clock's ticks, the door's creak, the knife thrown into the pond.

The music bed: 96 BPM, a four-chord loop per chapter (pad, plucked arpeggio, sub bass; a soft kick and shaker from
chapter 1 on), ducked about 11 dB under the voice and swelling in the pauses; every pause of 1.3 s or more after the
hook carries a short plucked motif from the current chord. A riser leads into each chapter card. The film ends on an
open question (4 s), then the 12 s end screen gets two outro bars and one resolving chord that fades: the music is
not stretched there. Nothing is sampled (audio/MUSIC-PROVENANCE.md).

Voice chain as the earlier films; make-up gain to -14 LUFS; gate -15 to -13 LUFS and true peak at or below -1 dBTP.

usage: .venv/bin/python projects/half_is_three/tools/make_audio.py  ->  audio/voice_proc.wav, audio/music.wav,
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
TARGET_LUFS = -14.0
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


# ---- shared effects from the earlier films ---------------------------------------------------------------------------
def glass(d=1.1, g=1.0):
    """a mirror turn: a soft air swish into a high glassy ting"""
    x = tt(d)
    ting = sum(w * np.sin(2 * np.pi * f * x) * np.exp(-x * k) for f, w, k in
               ((2093.0, 1.0, 4.0), (3136.0, 0.55, 6.0), (4186.0, 0.3, 8.5), (5274.0, 0.18, 11.0)))
    ting = ting * np.minimum(1, x / 0.004) * 0.10
    air = bp(noise(d), 2500, 9000) * np.sin(np.pi * np.clip(x / 0.35, 0, 1)) ** 2 * (x < 0.35) * 0.12
    return (ting + air) * g
def stretch(d=1.5, g=1.0):
    """the elastic: a soft rubbery creak rising in pitch as it is carried"""
    x = tt(d); f = 180 * (2.0 ** (x / d))
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * x))
    fade = np.clip(np.minimum(x / 0.15, (d - x) / 0.3), 0, 1)
    return (lp(tone, 1200) * 0.05 + bp(noise(d), 300, 1200) * 0.02) * fade * g
def strike(g=1.0):
    """a cancel: a quick pen stroke"""
    d = 0.18; x = tt(d)
    return bp(noise(d), 1200, 5000) * np.sin(np.pi * np.clip(x / d, 0, 1)) * 0.25 * g
def rewind(d=0.9):
    """tape running backwards: a falling warble"""
    x = tt(d); f = 1600 * (0.25 ** (x / d))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.sin(2 * np.pi * 18 * x))
    return s * np.sin(np.pi * np.clip(x / d, 0, 1)) * 0.07
def whirr(d=2.0, g=1.0, f=62.0):
    """the wheel turning: a soft low bearing whirr with a slow creak, faded in and out"""
    x = tt(d)
    s = np.sin(2 * np.pi * f * x) * 0.5 + 0.3 * np.sin(2 * np.pi * 2.01 * f * x)
    s = lp(s + 0.4 * bp(noise(d), 200, 700), 900)
    creak = bp(noise(d), 900, 1600) * (np.sin(2 * np.pi * 0.9 * x) > 0.92) * 0.6
    fade = np.clip(np.minimum(x / 0.3, (d - x) / 0.4), 0, 1)
    return (s * 0.05 + creak * 0.05) * fade * g
def clack(g=1.0):
    d = 0.16; x = tt(d)
    knock = np.sin(2 * np.pi * 210 * x) * env(d, 0.001, 0.03)
    edge = bp(noise(d), 1800, 5200) * env(d, 0.0005, 0.008) * 0.6
    return (knock + edge) * 0.45 * g
def flip_snd(d=0.6, g=1.0):
    """a card or board turning over: an airy flap"""
    x = tt(d)
    n = bp(noise(d), 700, 5000) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * x))
    return n * np.sin(np.pi * np.clip(x / d, 0, 1)) ** 2 * 0.25 * g


# ---- the Lily-Pad set ---------------------------------------------------------------------------------------------
def plop(g=1.0, pitch=1.0):
    """a landing on a lily pad: a quick downward drop with a small bubble tail"""
    d = 0.45; x = tt(d)
    f = (1300 * np.exp(-x * 14) + 380) * pitch
    drop = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(d, 0.002, 0.06) * 0.45
    tail = sum(np.sin(2 * np.pi * (700 + 260 * k) * pitch * x) * np.exp(-np.maximum(0, x - 0.08 * k) * 30) * (x > 0.08 * k)
               for k in range(1, 4)) * 0.08
    splash = bp(noise(d), 2000, 7000) * env(d, 0.001, 0.025) * 0.18
    return (drop + tail + splash) * g
def splash(g=1.0):
    """a body into the pond: a noisy burst, a low gulp and bubbles"""
    d = 1.2; x = tt(d)
    burst = bp(noise(d), 400, 6000) * env(d, 0.004, 0.18) * 0.5
    gulp = np.sin(2 * np.pi * np.cumsum(220 * np.exp(-x * 3) + 90) / SR) * env(d, 0.01, 0.2) * 0.35
    bub = sum(np.sin(2 * np.pi * (500 + 170 * k) * x) * np.exp(-np.maximum(0, x - 0.12 * k) * 18) * (x > 0.12 * k)
              for k in range(1, 7)) * 0.06
    return (burst + gulp + bub) * g
def click(g=1.0):
    d = 0.06; return bp(noise(d), 2000, 6000) * env(d, 0.0005, 0.006) * 0.9 * g
def lerp(a, b, u):
    return a + (b - a) * u
def creak2(g=1.0, d=0.9):
    x = tt(d)
    f = 420 + 160 * np.sin(2 * np.pi * 1.6 * x)
    return bp(np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.6 * noise(d), 300, 1400) * np.sin(np.pi * x / d) * 0.06 * g


# ---- the Flipping Sheet set -------------------------------------------------------------------------------------------
def snip(g=1.0):
    """scissors: two quick metal clicks and a tiny ring"""
    d = 0.22; x = tt(d)
    c1 = bp(noise(d), 3000, 8000) * env(d, 0.0005, 0.006)
    c2 = np.zeros_like(c1); i = int(0.055 * SR); c2[i:] = c1[:len(c2) - i] * 0.8
    ring_ = np.sin(2 * np.pi * 4200 * x) * np.exp(-x * 30) * 0.15
    return (c1 + c2 + ring_) * 0.45 * g
def tug(g=1.0):
    """a rope pulled tight: a short fibrous creak over a low thump"""
    d = 0.24; x = tt(d)
    f = 260 + 140 * x / d
    creak = bp(np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.8 * noise(d), 250, 1100) * np.sin(np.pi * x / d) * 0.10
    thump = np.sin(2 * np.pi * 95 * x) * env(d, 0.002, 0.05) * 0.25
    return (creak + thump) * g
def alarm(d=1.2, g=1.0):
    """the alarm bell: a hammer on a small bell, 14 strikes a second"""
    out = np.zeros(int(d * SR))
    k = 0.0
    while k < d - 0.02:
        b = bell(1760.0, 0.25, 1.0)
        i = int(k * SR); n = min(len(b), len(out) - i)
        out[i:i + n] += b[:n]
        k += 1 / 14.0
    x = tt(d)
    return out * np.clip((d - x) / 0.2, 0, 1) * 0.6 * g
def implode(d=2.0, g=1.0):
    """the collapse: a falling tone and darkening air drawn in, cut off at the line"""
    x = tt(d); f = 260 * (0.18 ** (x / d))
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR)
    air = lp(noise(d), 2400) * (x / d)
    shape = (x / d) ** 1.6 * np.clip((d - x) / 0.06, 0, 1)
    return (tone * 0.22 + air * 0.10) * shape * g
def ratchet(d=2.0, g=1.0, every=0.07):
    """the crank's pawl: evenly spaced clicks"""
    out = np.zeros(int(d * SR)); k = 0.0
    c = bp(noise(0.02), 1800, 6000) * env(0.02, 0.0005, 0.004)
    while k < d - 0.02:
        i = int(k * SR); n = min(len(c), len(out) - i); out[i:i + n] += c[:n]
        k += every
    x = tt(d)
    return out * np.clip(np.minimum(x / 0.1, (d - x) / 0.15), 0, 1) * 0.5 * g


# ---- the music bed ----------------------------------------------------------------------------------------------------
NOTE = {"E2": 82.41, "F2": 87.31, "G2": 98.0, "A2": 110.0, "C3": 130.81, "D3": 146.83, "E3": 164.81, "F3": 174.61,
        "G3": 196.0, "A3": 220.0, "B3": 246.94, "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.0,
        "A4": 440.0, "B4": 493.88, "C5": 523.25, "D5": 587.33, "E5": 659.26}
CH = {"Am": ("A2", ["A3", "C4", "E4", "A4"]), "F": ("F2", ["F3", "A3", "C4", "F4"]), "C": ("C3", ["C4", "E4", "G4", "C5"]),
      "G": ("G2", ["G3", "B3", "D4", "G4"]), "Dm": ("D3", ["D4", "F4", "A4", "D5"]), "E": ("E2", ["E3", "G3", "B3", "E4"])}
BPM = 96.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
T_ES = C.narration_end + 4.0                             # the open question holds 4 s, then the end screen
# (start time, chord loop, intensity 0-1); each chapter's loop starts on its card
SECTIONS = [(0.0, ["Am", "F", "C", "G"], 0.55), (C.start("k1") - 3.0, ["C", "G", "Am", "F"], 0.72),
            (C.start("d1") - 3.0, ["Am", "F", "C", "G"], 0.78), (C.start("s1") - 3.0, ["Dm", "Am", "E", "Am"], 0.80),
            (C.start("p1") - 3.0, ["F", "G", "Am", "C"], 0.86), (C.start("p4") - 0.6, ["Dm", "Am", "F", "E"], 0.66),
            (T_ES, ["F", "G"], 0.55)]
CHAPTERS = ("k1", "d1", "s1", "p1")
END_CHORD = math.ceil((T_ES + 1.5) / BAR) * BAR + BAR      # two outro bars, then the resolving chord
FREEZE = 27.5                                            # the hook keeps its pace: no motifs before this
MOTIF_MIN = 1.1                                          # a pause this long (s) gets a short motif


def section_at(t):
    cur = SECTIONS[0]
    for sct in SECTIONS:
        if t >= sct[0]:
            cur = sct
    return cur


def chord_at(t):
    st, loop, inten = section_at(t)
    b = int(t // BAR)
    return CH[loop[b % len(loop)]], inten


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


def pad_tone(notes, d, fade_out=0.4):
    x = tt(d); s = np.zeros_like(x)
    for j, nm in enumerate(notes):
        f = NOTE[nm]
        for det, w in ((0.0, 1.0), (0.35, 0.6), (-0.3, 0.6)):
            s += w * (np.sin(2 * np.pi * (f + det) * x + j) + 0.25 * np.sin(2 * np.pi * 2 * (f + det) * x))
    fade = np.clip(np.minimum(x / 0.4, (d - x) / fade_out), 0, 1)
    return lp(s, 1200, 2) * fade * 0.012


def riser(d=2.6):
    x = tt(d); n = noise(d); out = np.zeros_like(n); k = 10
    for i in range(k):
        a, b = int(len(n) * i / k), int(len(n) * (i + 1) / k)
        f = 400 * (12 ** ((i + 0.5) / k))
        out[a:b] = bp(n[a:b], f * 0.7, min(18000, f * 1.4))
    return out * (x / d) ** 2 * 0.10


def silences(voice, thr_db=-32.0):
    """spans (s) where the processed voice is quiet, from 50 ms RMS frames"""
    hop = int(SR * 0.05); nfr = len(voice) // hop
    rms = np.sqrt(np.mean(voice[:nfr * hop].reshape(nfr, hop) ** 2, 1) + 1e-12)
    quiet = 20 * np.log10(rms) <= thr_db
    spans, i = [], 0
    while i < nfr:
        if quiet[i]:
            j = i
            while j < nfr and quiet[j]:
                j += 1
            spans.append((i * 0.05, j * 0.05)); i = j
        else:
            i += 1
    return spans


def motif_times(voice):
    """the pauses after the hook that get a motif: long enough, clear of the chapter risers and the end screen"""
    out = []
    risers = [(C.start(s) - 3.4, C.start(s) + 0.4) for s in CHAPTERS]
    for s0, s1 in silences(voice):
        if s1 - s0 < MOTIF_MIN or s0 < FREEZE or s1 > C.narration_end + 0.05:
            continue
        if any(s0 < r1 and s1 > r0 for r0, r1 in risers):
            continue
        out.append((s0 + 0.18, s1 - s0))
    return out


def music_bus(motifs):
    ML = np.zeros(N, np.float32); MR = np.zeros(N, np.float32)
    bus = (ML, MR)
    nbars = int(DUR / BAR) + 2
    for b in range(nbars):
        t0 = b * BAR
        if t0 >= END_CHORD - 1e-6:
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
            for k in (0, 2):
                put(kick(), t0 + k * BEAT, 0.55 * inten, 0.0, bus)
            for k in range(8):
                put(shaker(), t0 + k * BEAT / 2 + BEAT / 4, 0.8 * inten, 0.25, bus)
    # the end: one resolving C chord that rings and fades before the film ends
    ring_d = DUR - END_CHORD - 0.2
    for off, pan in ((0.0, -0.2), (0.011, 0.2)):
        put(pad_tone(CH["C"][1], ring_d, fade_out=ring_d * 0.7), END_CHORD + off, 0.55, pan, bus)
    put(bass(NOTE["C3"], ring_d * 0.6), END_CHORD, 0.5, 0.0, bus)
    put(bell(523.25, 3.0), END_CHORD, 0.35, -0.15, bus); put(bell(783.99, 2.6), END_CHORD + 0.12, 0.22, 0.15, bus)
    # the pause motifs: three or four plucked chord tones, rising, an octave up
    for k, (tm, span) in enumerate(motifs):
        (root, tones), inten = chord_at(tm)
        notes = [tones[1], tones[2], tones[3]] + ([tones[2]] if span >= 2.2 else [])
        for j, nm in enumerate(notes):
            put(pluck(NOTE[nm] * 2, 0.9, 0.9), tm + j * BEAT / 2, 0.55, (0.3 if k % 2 else -0.3) * (1 - 0.6 * j / 3), bus)
        if span >= 2.2:
            put(pad_tone(tones, min(span, 3.0), fade_out=0.8), tm, 0.5, 0.0, bus)
    # a riser into each chapter card and a soft hit on each chapter's first word
    for sid in CHAPTERS:
        ts = C.start(sid)
        put(riser(2.6), ts - 2.8, 0.9, 0.0, bus)
        put(bell(523.25, 1.6), ts - 0.05, 0.25, 0.2, bus); put(bell(783.99, 1.4), ts, 0.15, -0.2, bus)
        put(thud(60, 0.5, 0.7), ts - 0.05, 0.35, 0.0, bus)
    # fade in at the very start and out at the very end
    t = np.arange(N) / SR
    g = np.clip(t / 0.6, 0, 1) * np.clip((DUR - t) / 1.5, 0, 1)
    return np.stack([ML * g, MR * g], 1)


# ---- effects keyed to the words and to what the two Pips do --------------------------------------------------------
EV = []
def ev(t, sig, g=1.0, pan=0.0):
    EV.append((t, sig, g, pan))


def chime(t, f=1046.5, g=0.7):
    ev(t, bell(f, 1.6), g, 0.15); ev(t + 0.09, bell(f * 1.5, 1.4), g * 0.6, -0.15)


def pan_x(x):
    return max(-0.7, min(0.7, (x - 960.0) / 960.0 * 0.8))


def footsteps(pip, g=0.3):
    """one soft step per footfall of every walk the host makes (the rig stores each walk's step count)"""
    for sg in pip.segs:
        if sg.kind != "walk":
            continue
        n = sg.fn.__defaults__[3]
        dur = sg.t1 - sg.t0
        for i in range(n):
            ts = sg.t0 + (i + 0.5) * dur / n
            ev(ts, step_sfx(1.0), g * (0.85 + 0.15 * (i % 2)), pan_x(pip.root(ts)[0]))


def landings(hopper, g=0.5, take_off=True):
    """a plop for every pad Pip lands on (pitched by height on screen: the back pads a little higher), a soft air
    swish at each take-off"""
    for t0, dur, p0, p1, h in hopper.ev:
        if dur < 0.05:
            continue
        pitch = 1.0 + 0.25 * (1.0 - clamp((p1[1] - 360.0) / 700.0))
        if h > 0:
            ev(t0 + dur, plop(1.0, pitch), g, pan_x(p1[0]))
            if take_off:
                ev(t0, swish(0.22), 0.25, pan_x(p0[0]))


def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))


def build_events():
    import sh_hook as H, sh_clock as K, sh_half as D, sh_six as X, sh_answer as A
    # the hook: the cover, the cake, the scale, no tricks, the badge, the dial lifts and lands as the pond
    ev(0.15, shimmer(1.4), 0.35)
    ev(H.T_OBJ, pop(784), 0.4, -0.4)
    ev(H.T_CUT - 0.45, whoosh(0.4, 900, 2600, 0.6), 0.4, -0.2)
    ev(H.T_CUT, thud(80, 0.3, 0.8), 0.55, -0.3); ev(H.T_CUT + 0.02, clack(), 0.45, -0.3)
    ev(H.T_ZP5, pop(587), 0.4, -0.5)
    ev(H.T_SCALE - 0.6, whoosh(0.7, 400, 1400, 0.6), 0.4, 0.6)
    footsteps(H.pip, 0.28)
    ev(H.DROP1, thud(120, 0.25, 0.6), 0.45, 0.5); ev(H.DROP1 + 0.02, clack(), 0.35, 0.5)
    ev(H.DROP1 + 0.05, ratchet(H.T_THREE - 0.35 - H.DROP1, 0.8, 0.06), 0.5, 0.5)
    chime(H.T_THREE, 1046.5, 0.45)
    ev(H.T_TRICKS + 0.1, click(1.0), 0.5, -0.2); ev(H.T_TRICKS + 0.12, strike(1.0), 0.5, -0.2)
    ev(H.T_CHEATS + 0.1, strike(1.0), 0.5, 0.2)
    ev(H.T_VER, thud(60, 0.45, 1.0), 0.6); chime(H.T_VER + 0.05, 1318.5, 0.4); ev(H.T_VER + 0.1, shimmer(1.2), 0.3)
    ev(H.T_SMALL, pop(523), 0.35, -0.5); ev(H.T_SMALL + 0.4, pop(659), 0.35, 0.5)
    for k in range(5):
        ev(H.T_HIDE + 0.22 * k, bell(1046.5 * (1.0 + 0.12 * k), 0.6, 0.6), 0.3, 0.5)
    ev(H.LIFT0, glide(H.LIFT1 - H.LIFT0, 400, 1100, 0.7), 0.45)
    ev(H.LIFT1 - 0.05, plop(1.2, 0.8), 0.55); chime(H.LIFT1, 880, 0.35)
    # chapter 1: the wall clock, six hops, 2 x 3 = 1
    for i, h in enumerate(K.HOURS):
        ev(h + 0.4, clack(), 0.35, 0.3); ev(h + 0.4, tick(2600), 0.35, -0.3)
    ev(K.T_15 + 0.1, strike(1.0), 0.5, 0.2); chime(K.T_GET3, 1046.5, 0.4)
    landings(K.hop, 0.5)
    for k in range(5):
        ev(lerp(K.T_FIVE, K.T_FOUR, k / 4.0), pop(523 * (1.0 + 0.125 * k)), 0.3, -0.4 + 0.2 * k)
    for th, _, _ in K.GROUP_A + K.GROUP_B:
        ev(th + 0.42, tick(3000), 0.3)
    chime(K.T_S1, 1318.5, 0.4)
    ev(K.T_WRAP - 0.1, glide(1.1, 600, 1200, 0.6), 0.4, -0.3)
    ev(K.T_L1 - 1.1, pop(587), 0.3, -0.2); ev(K.T_L1 - 0.5, pop(784), 0.3, 0.2)
    ev(K.T_NOT6 + 0.1, strike(1.0), 0.5)
    ev(K.T_EQ1, thud(70, 0.4, 0.8), 0.5); chime(K.T_EQ1 + 0.02, 1046.5, 0.55); ev(K.T_EQ1 + 0.1, shimmer(1.4), 0.35)
    ev(K.T_START, pop(659), 0.35)
    ev(K.T_BACK - 0.2, rewind(0.9), 0.5)
    # chapter 2: division as a question, the splash, hops by twos, 1/2 = 3, a sixth pad
    ev(D.T_TOP - 0.2, pop(784), 0.35, -0.5); ev(D.T_BOT - 0.2, pop(587), 0.35, -0.5)
    ev(D.T_X2 - 0.1, pop(659), 0.3); chime(D.T_NORM, 880, 0.3)
    landings(D.hop, 0.5)
    ev(D.SPLASH - 0.02, splash(1.0), 0.75, pan_x(D.GAP[0]))
    ev(D.T_NOEX + 0.1, strike(1.0), 0.5, 0.3)
    ev(D.CLIMB, splash(0.6), 0.45, pan_x(D.GAP[0]))
    for _, k0, k1, td in D.DECIMALS:
        ev(td, plop(0.9, 1.3), 0.45, -0.3 + 0.2 * k0)
    for k, tw in enumerate(D.POS_WORDS):
        ev(tw, pop(523 * (1.0 + 0.125 * k)), 0.3, -0.4 + 0.2 * k)
    ev(D.T_PROVED - 0.2, whoosh(0.5, 600, 2000, 0.5), 0.35, 0.5)
    for i, (th, k0, k1) in enumerate(D.HOPS2):
        ev(th + 0.6, tick(2400 + 400 * i), 0.4)
    chime(D.T_LAND1 + 0.05, 1318.5, 0.45)
    ev(D.T_BROKEN, clack(), 0.45, 0.6); ev(D.T_BROKEN + 0.35, strike(1.0), 0.45, 0.6)
    ev(D.T_G3, thud(65, 0.45, 1.0), 0.6); chime(D.T_G3 + 0.05, 1046.5, 0.55)
    ev(D.T_H3, thud(60, 0.45, 0.9), 0.55, 0.4); ev(D.T_H3 + 0.05, shimmer(1.3), 0.35)
    ev(D.MORPH0 - 0.4, whoosh(1.4, 300, 1200, 0.6), 0.4, -0.6)
    for k in range(3):
        ev(D.T_MORE + 0.2 + 0.5 * k, bell(1760, 0.3, 0.6), 0.25)
    # chapter 3: two, four, zero, for ever; dividing by 2 breaks
    landings(X.hop, 0.55)
    ev(X.T_NEED, pop(880), 0.35, 0.5)
    for tl in X.LANDS:
        ev(tl, tick(2800), 0.35)
    ev(X.T_FOREVER + 0.3, glide(2.0, 900, 500, 0.5), 0.35)
    ev(X.T_SKIPS, thud(70, 0.4, 0.6), 0.4, 0.5)
    ev(X.T_BREAKS, thud(55, 0.5, 1.0), 0.6, -0.4); ev(X.T_BREAKS + 0.03, strike(1.2), 0.5, -0.4)
    ev(X.T_NOT3, pop(440), 0.35, 0.5)
    ev(X.T_ANY + 0.1, thud(90, 0.3, 0.5), 0.4); ev(X.T_ANY + 0.2, bell(247, 1.4), 0.3)
    ev(X.T_IMP, pop(392), 0.3, 0.5)
    # the climax: no knife; partners; four dials; the door; the open question; the end screen
    ev(A.T_PARA, pop(659), 0.35)
    ev(A.T_CUTW - 0.45, whoosh(0.4, 900, 2600, 0.6), 0.4)
    ev(A.T_CUTW, thud(80, 0.3, 0.8), 0.55); ev(A.T_CUTW + 0.02, clack(), 0.45)
    ev(A.T_CUTW + 0.55, strike(1.2), 0.5, -0.3)
    ev(A.T_CUTW + 1.0, whoosh(0.9, 2400, 500, 0.6), 0.45, 0.7); ev(A.T_CUTW + 2.1, plop(0.8, 1.4), 0.35, 0.9)
    landings(A.hb, 0.5)
    ev(A.SC_B0 + 0.9, shimmer(1.0), 0.3, -0.3)
    ev(A.T_PART - 0.5, glide(0.8, 500, 1000, 0.6), 0.4); chime(A.T_PART + 0.2, 1046.5, 0.45)
    for i in range(4):
        ev(A.SC_C0 + 0.25 * i, pop(523 * (1.0 + 0.2 * i)), 0.3, -0.6 + 0.4 * i)
        ev(A.SC_C0 + 0.8 + 0.3 * i, glide(0.8, 600, 900, 0.4), 0.25, -0.6 + 0.4 * i)
    footsteps(A.pc, 0.25)
    chime(A.T_PRIME, 1318.5, 0.45)
    landings(A.hd, 0.5)
    ev(A.T_DOOR - 0.2, creak2(1.0, 1.1), 0.6, 0.3); ev(A.T_OPENS, shimmer(1.8), 0.45, 0.3)
    ev(A.T_SQRT, bell(247, 1.8), 0.45); ev(A.T_SQRT + 0.8, pop(440), 0.35, 0.6)
    ev(A.T_ES + 0.3, pop(659), 0.3)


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
    motifs = motif_times(voice)
    music = music_bus(motifs) if use_music else np.zeros((N, 2), np.float32)
    per30 = [sum(1 for tm, _ in motifs if k * 30 <= tm < (k + 1) * 30) for k in range(int(DUR // 30) + 1)]
    print(f"pause motifs {len(motifs)}; per 30 s: {per30}; end chord at {END_CHORD:.1f} s (end screen {T_ES:.1f} s)")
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
    # make-up gain to the -14 LUFS target (this recording has many long pauses, which pull the integrated level
    # down), then the same limiter as the earlier films
    raw_I, _ = ffmpeg_measure(AUD / "final_mix_raw.wav")
    makeup = TARGET_LUFS - raw_I
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(AUD / "final_mix_raw.wav"), "-af",
                    f"volume={makeup:.2f}dB,alimiter=limit=0.84:attack=2:release=50:level=disabled",
                    str(AUD / "final_mix.wav")], check=True)
    print(f"make-up gain {makeup:+.1f} dB (raw mix {raw_I:.1f} LUFS)")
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
