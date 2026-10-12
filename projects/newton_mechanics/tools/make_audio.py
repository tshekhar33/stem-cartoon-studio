#!/usr/bin/env python3
"""Sound effects for the Newton film, laid under the user's own narration mix (voice + their music bed).

The user's file already carries a music bed, so no second bed is added. SFX are synthesised (no samples): pops for
labels, whooshes for camera moves, thuds for landings, a strobe flash, paper flutter, a vacuum pump, ticks, and a
soft bell for the gold reveals. Every event is keyed to a measured word time (audio/timing.json) or to the same
derived times the picture uses. Ducking is driven by the user's mix itself: when the voice is present (frame RMS
above a threshold set from the measured voice/bed gap) the SFX sit 10 dB lower than in pauses.

usage: make_audio.py  ->  audio/sfx.wav, audio/final_mix.wav (48 kHz stereo; the user's level, static trim to a
true peak of -2.4 dBTP before AAC; no compression or loudness normalisation touches the voice)
"""
import json, math, re, subprocess, sys, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt

ROOT = Path(__file__).resolve().parents[1]
AUD = ROOT / "audio"
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT.parents[1] / "src"))
SR = 48000
SRC = AUD / "narration_upload_1.mp3"
rng = np.random.default_rng(7)

import film_base as FB                                     # noqa: E402  (same cue access as the picture)
from film_base import C, wt                                # noqa: E402
import sh_hook as HK, sh_strobe as SB, sh_weight as WG, sh_orbit as OB, sh_moon as MN, sh_end as EN   # noqa: E402
import film as FILM                                        # noqa: E402

DUR = FB.C.duration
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


def put(sig, t0, gain=1.0, pan=0.0):
    i0 = int(round(t0 * SR))
    if i0 >= N or i0 + len(sig) <= 0:
        return
    a, b = max(0, i0), min(N, i0 + len(sig))
    seg = np.asarray(sig[a - i0:b - i0], np.float32) * gain
    gl, gr = math.cos((pan + 1) * math.pi / 4), math.sin((pan + 1) * math.pi / 4)
    L[a:b] += seg * gl * 1.414; R[a:b] += seg * gr * 1.414


# ---- instruments -------------------------------------------------------------------------------------------------
def pop(f=1100.0, d=0.09):
    x = tt(d); s = np.sin(2 * np.pi * f * x * (1 + 0.25 * np.exp(-x * 60))) * env(d, 0.002, 0.03)
    return s * 0.5


def tick(f=2400.0):
    return bp(noise(0.02), f * 0.7, f * 1.3) * env(0.02, 0.0005, 0.004) * 0.8


def whoosh(d=0.7, f0=400, f1=2400, g=1.0):
    x = tt(d); n = noise(d)
    out = np.zeros_like(n)
    k = 6
    for i in range(k):
        a, b = int(len(n) * i / k), int(len(n) * (i + 1) / k)
        f = f0 + (f1 - f0) * (i + 0.5) / k
        out[a:b] = bp(n[a:b], f * 0.6, f * 1.4)
    e = np.sin(np.pi * np.clip(x / d, 0, 1)) ** 2
    return lp(out, 6000) * e * 0.35 * g


def thud(f=78.0, d=0.32, g=1.0):
    x = tt(d)
    body = np.sin(2 * np.pi * f * x * (1 + 0.6 * np.exp(-x * 30))) * env(d, 0.002, 0.09)
    click = lp(noise(d), 1800) * env(d, 0.0008, 0.012) * 0.5
    return (body + click) * 0.8 * g


def bell(f=880.0, d=1.4, g=1.0):
    x = tt(d)
    s = (np.sin(2 * np.pi * f * x) * np.exp(-x * 3.2) + 0.45 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-x * 6)
         + 0.25 * np.sin(2 * np.pi * f * 5.4 * x) * np.exp(-x * 9))
    return s * np.minimum(1, x / 0.003) * 0.28 * g


def flash_sfx():
    d = 0.35; x = tt(d)
    s = hp(noise(d), 2500) * env(d, 0.001, 0.05) * 0.6 + np.sin(2 * np.pi * 3200 * x) * env(d, 0.001, 0.08) * 0.15
    return s


def flutter(d=2.7):
    x = tt(d); n = bp(noise(d), 1500, 6000)
    am = 0.5 + 0.5 * np.sin(2 * np.pi * 9 * x + 2 * np.sin(2 * np.pi * 1.3 * x))
    return n * am * np.sin(np.pi * np.clip(x / d, 0, 1)) * 0.10


def hiss(d=1.9):
    x = tt(d); return bp(noise(d), 800, 5000) * np.exp(-x * 1.3) * np.minimum(1, x / 0.05) * 0.20


def swish(d=0.22):
    x = tt(d); return bp(noise(d), 900, 4000) * np.sin(np.pi * np.clip(x / d, 0, 1)) ** 2 * 0.45


def roll(d=1.2):
    x = tt(d); return lp(noise(d), 500) * np.exp(-x * 2.0) * 0.25


def scratch(d=0.4):
    x = tt(d); return bp(noise(d), 2500, 7000) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * x)) * np.sin(np.pi * np.clip(x / d, 0, 1)) * 0.10


# ---- the event list -----------------------------------------------------------------------------------------------
EV = []
def ev(t, sig, g=1.0, pan=0.0):
    EV.append((t, sig, g, pan))


def build_events():
    # transitions
    for i, (name, ts, kind) in enumerate(FILM.SHOTS):
        if i == 0:
            continue
        ev(ts - 0.35, whoosh(0.85, 300, 1800, 0.8 if kind != "dissolve" else 0.4), 1.0, 0.0)
    # HOOK
    ev(C("gravity") + 0.5, whoosh(0.5, 200, 900), 0.6, 0.3)
    for k in range(int(math.floor(6.0 - C("every")))):
        ev(C("every") + k, tick(1800), 0.7, 0.2)
    ev(C("why"), pop(900), 0.8)
    ev(C("ab"), pop(1200), 0.7, 0.2); ev(C("ab") + 0.35, pop(1400), 0.7, 0.3)
    ev(C("which") + 0.1, pop(1000), 0.8)
    ev(C("further") + 0.3, scratch(0.5), 1.0, 0.3); ev(C("awins"), pop(1300), 0.7)
    ev(C("slowmo"), pop(800), 0.7, 0.5)
    ev(HK.T_GO1, swish(0.3), 0.9, 0.2)
    ev(HK.T_LAND1, thud(95, 0.3), 1.0, -0.1); ev(HK.T_LAND1 + 0.005, thud(110, 0.3), 0.8, 0.3)
    ev(HK.T_LAND1 + 0.05, bell(990, 1.0), 0.6)
    for t0, d in HK.REPLAYS:
        ev(t0 + d, thud(110, 0.2), 0.5, 0.1)
    ev(C("flick10") + 0.2, pop(800), 0.7, 0.5)
    ev(HK.T_GO2, swish(0.25), 1.0, 0.3)
    ev(HK.T_LAND2, thud(95, 0.3), 0.9, -0.2); ev(HK.T_LAND2, thud(120, 0.3), 0.7, 0.6)
    ev(HK.T_LAND2 + 0.05, bell(990, 1.0), 0.6)
    ev(C("fact"), pop(1000), 0.8); ev(C("howfar") + 0.6, pop(1100), 0.8)
    ev(C("thismuch"), pop(700), 0.8); ev(C("no"), pop(500, 0.12), 0.7)
    ev(C("mm") + 0.3, bell(1175, 1.4), 1.0)
    t0 = C("billion")
    for k in range(18):
        ev(t0 + k * 0.075, tick(2600), 0.35)
    ev(C("misses") - 0.1, whoosh(1.2, 300, 1200), 0.7, 0.5)
    # STROBE
    ev(C("flash"), flash_sfx(), 1.0, -0.6)
    for k in range(8):
        ev(C("tenps") + 0.12 * k, flash_sfx(), 0.35, -0.6)
    for i, ta in enumerate(SB.A_T):
        ev(ta, pop(900 + 120 * i), 0.6, -0.1)
    for i, tb in enumerate(SB.B_T):
        ev(tb, pop(1000 + 120 * i), 0.5, 0.2)
    ev(C("sameh"), scratch(0.6), 1.0)
    for i in range(4):
        ev(C("cm20s") + 0.18 * i, tick(2000), 0.6, 0.2)
    ev(C("never2"), pop(1200), 0.6)
    ev(C("fallinga"), pop(900), 0.6, 0.5); ev(C("sliding"), pop(900), 0.6, -0.2)
    ev(C("nopush") + 0.2, pop(700), 0.6)
    ev(C("law1"), pop(800), 0.8, 0.5); ev(C("noforce"), bell(880, 1.0), 0.6, 0.5)
    for k in range(3):
        ev(C("where") + 0.15 * k, tick(1800), 0.6)
    ev(C("notwhen"), pop(1000), 0.8, 0.5)
    # WALL
    ev(SB.T_KICK, thud(140, 0.15), 0.8, -0.4)
    for tl in (SB.T_KICK + SB.TF_W, SB.T_REP1 + SB.TF_W * SB.SLOW_W, SB.T_REP2 + SB.TF_W * SB.SLOW_W):
        ev(tl, thud(100, 0.25), 0.7, 0.3)
    ev(C("wall"), pop(800), 0.7, -0.5); ev(C("eight"), pop(1100), 0.7, -0.2); ev(C("out8"), pop(900), 0.7)
    ev(C("onecurve"), pop(1000), 0.6); ev(C("twomotions"), scratch(0.8), 1.0)
    # HEAVY
    ev(C("heavierb"), thud(70, 0.4), 0.6, 0.4)
    ev(C("surely") + 0.3, pop(1000), 0.6, -0.3)
    ev(C("book"), pop(700), 0.6, -0.2); ev(C("sheet"), pop(1300), 0.5, -0.4)
    ev(WG.T_D1 + WG.T_FALL_BOOK, thud(70, 0.45, 1.3), 1.0, -0.1)
    ev(WG.T_D1 + 0.05, flutter(2.7), 1.0, -0.4)
    ev(C("ontop") - 0.1, swish(0.3), 0.5)
    ev(C("landtog"), thud(75, 0.4, 1.2), 1.0); ev(C("landtog") + 0.05, bell(990, 1.0), 0.5)
    ev(C("pushedair") + 0.2, whoosh(1.5, 300, 900), 0.6, 0.5)
    # VACUUM
    ev(C("noair"), hiss(1.9), 1.0, 0.6)
    ev(C("bowling"), pop(600), 0.6, -0.2); ev(C("feather"), pop(1400), 0.6, 0.2)
    ev(WG.T_REL, tick(1500), 0.8)
    ev(C("instant"), thud(70, 0.45, 1.2), 1.0, -0.2); ev(C("instant") + 0.05, bell(990, 1.1), 0.6)
    ev(C("filmed"), pop(1500, 0.06), 0.5, 0.7)
    # FMA
    ev(C("pull2") + 0.3, whoosh(0.4, 200, 600), 0.6); ev(C("twicehard"), whoosh(0.5, 150, 500), 0.7, 0.3)
    ev(C("butball") + 1.15, roll(1.5), 1.0, 0.2); ev(C("twicemove") + 0.05, roll(1.5), 0.8, 0.4)
    ev(C("law2"), pop(800), 0.7)
    for w in ("force", "equals", "mass", "acceleration"):
        ev(wt("m13", w), pop(900), 0.6)
    ev(C("twicepull"), pop(1000), 0.6); ev(C("twicemass"), pop(1000), 0.6)
    ev(C("cancel"), swish(0.25), 0.8); ev(C("everything"), bell(880, 1.0), 0.7)
    for i in range(4):
        ev(C("ten") + 0.55 * i, pop(800 + 150 * i), 0.6, -0.2)
    ev(C("heavylight"), pop(900), 0.6, 0.5); ev(C("thrown"), pop(900), 0.6, 0.5)
    # THROW
    for tt_, v in OB.THROWS:
        ev(tt_, swish(0.25), 0.9, -0.4)
    for tt_, v in OB.THROWS[:3]:
        ev(tt_ + OB.TF_R, thud(100, 0.25), 0.6, 0.3)
    ev(C("notflat"), whoosh(1.4, 150, 700), 0.8)
    ev(C("over8"), scratch(0.8), 1.0); ev(C("curves"), pop(800), 0.6)
    ev(C("five"), pop(1000), 0.6)
    ev(C("kms8"), whoosh(0.5, 400, 2000), 0.7); ev(C("noairway"), pop(1100), 0.6)
    ev(C("falls5"), pop(800), 0.6); ev(C("groundaway"), pop(900), 0.6)
    # ORBIT / ISS
    ev(C("orbit"), bell(784, 1.4), 0.8)
    ev(C("right"), pop(1000), 0.6); ev(C("iss"), pop(800), 0.6); ev(C("issspeed"), pop(1100), 0.6)
    ev(C("km400"), pop(900), 0.6, 0.5); ev(C("ninety"), pop(1100), 0.6, 0.5)
    ev(C("falltog"), whoosh(0.6, 200, 700), 0.6); ev(C("feet"), pop(700), 0.6)
    # MOON
    ev(C("km1"), pop(900), 0.6, 0.6); ev(C("fallin"), pop(1000), 0.7)
    for k in range(0, 61, 3):
        ev(C("sixty") + 0.025 * k, tick(2200), 0.35, -0.8 + 1.6 * k / 60)
    ev(C("guess"), pop(800), 0.6); ev(C("sixsix"), pop(1100), 0.6); ev(C("x3600"), bell(880, 1.2), 0.8)
    ev(MN.T_DROP + 2.0, thud(100, 0.25), 0.6, -0.4)
    ev(C("divide"), pop(900), 0.6); ev(C("mm14"), bell(1175, 1.4), 1.0); ev(C("prediction"), bell(784, 1.2), 0.8)
    ev(C("moves1"), pop(900), 0.6, 0.5); ev(C("abovecurve"), pop(1200), 0.6, 0.5)
    ev(C("gravfall"), pop(800), 0.7, -0.3); ev(C("realcurve"), pop(800), 0.7, 0.3)
    ev(C("same14"), bell(1175, 1.6), 1.0)
    ev(C("weaker"), whoosh(0.9, 300, 1200), 0.6); ev(C("holds"), bell(880, 1.5), 0.8)
    ev(C("footnote"), pop(700), 0.6); ev(C("oval"), pop(900), 0.6); ev(C("drift"), pop(1000), 0.6)
    ev(C("neither"), bell(1046, 1.2), 0.7)
    # END
    ev(C("chapter"), pop(800), 0.6); ev(C("arent"), whoosh(0.6, 300, 900), 0.6); ev(C("orbitfall"), bell(880, 1.4), 0.8)
    for tag in ("eball", "estation", "emoon"):
        ev(C(tag), pop(900), 0.7)
    ev(C("samefall"), pop(700), 0.6); ev(C("onlyside"), pop(1100), 0.6)
    for k in range(4):
        ev(C("fallingnow") + k, tick(1800), 0.6, 0.2)
    for tag in ("d5", "d20", "d45"):
        ev(C(tag), pop(1000), 0.6, -0.3)
    ev(C("whysq"), pop(800), 0.6); ev(C("area"), scratch(0.8), 1.0); ev(C("calculus"), bell(1046, 2.0), 1.0)
    ev(EN.T_EC + 0.2, bell(784, 2.2), 0.8)


def read_src():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(SRC), "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"],
                         capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, 2)
    out = np.zeros((N, 2), np.float32)
    out[:min(N, len(x))] = x[:N]
    return out


def write_wav(path, st):
    a = np.clip(st, -1, 1); a = (a * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())


def main():
    build_events()
    for t, sig, g, pan in EV:
        put(sig, t, g, pan)
    sfx = np.stack([L, R], 1)
    src = read_src()
    # ducking from the user's mix: voice present when 50 ms RMS > threshold
    mono = src.mean(1)
    hop = int(SR * 0.05)
    nfr = N // hop
    rms = np.sqrt(np.mean(mono[:nfr * hop].reshape(nfr, hop) ** 2, 1) + 1e-12)
    db = 20 * np.log10(rms)
    voice = (db > -33.0).astype(np.float32)
    # attack 30 ms / release 300 ms smoothing on the frame grid
    g = np.zeros_like(voice); s = 0.0
    for i, v in enumerate(voice):
        k = 0.8 if v > s else 0.15
        s = s + (v - s) * k; g[i] = s
    duck_db = -10.0 * g                                  # SFX 10 dB lower under speech
    gain = 10 ** (duck_db / 20)
    gain_s = np.repeat(gain, hop)
    gain_s = np.pad(gain_s, (0, N - len(gain_s)), mode="edge")
    SFX_LEVEL = 10 ** (-9 / 20)                          # SFX bus trim: about 12 dB under the voice in pauses
    mix = src + sfx * (SFX_LEVEL * gain_s)[:, None]
    write_wav(AUD / "sfx.wav", sfx * SFX_LEVEL)
    write_wav(AUD / "final_mix_raw.wav", mix)
    # keep the user's voice untouched: no compression or loudness normalisation, only a static trim so the true
    # peak sits at -2.4 dBTP before AAC (the encoder adds about 0.8 dB)
    m = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(AUD / "final_mix_raw.wav"), "-af",
                        "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", m)[-1])
    trim = min(0.0, -2.4 - tp)
    write_wav(AUD / "final_mix.wav", mix * 10 ** (trim / 20))
    print(f"raw true peak {tp:.1f} dBFS, static trim {trim:.2f} dB")
    print(f"events {len(EV)}; sfx/min {len(EV) / (DUR / 60):.1f}; voice frames {voice.mean():.1%}; -> audio/final_mix.wav")


if __name__ == "__main__":
    main()
