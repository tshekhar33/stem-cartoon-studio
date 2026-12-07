"""An original, royalty-free ambient music bed (synthesised here, no samples, no third-party audio) and the
voice-keyed ducking that sits it under the narration.

    ~/.venv-manim/bin/python tools/music.py VOICE.wav OUT.wav          # writes the ducked bed, film length

Bed: slow, warm pads in D major (the key of the film's sound effects): Dmaj9 - Bm7(add11) - Gmaj7 - Asus2, one
chord every 9.6 s with 3 s swells, a soft sine bass an octave under the root, a very sparse glass shimmer on chord
tones, all through a 3 s synthetic hall. Low-passed at ~1.1 kHz so it never competes with the voice's consonants.

Ducking ("perfectly ducked with the voiceover", owner 2026-12-07): a speech mask from the voice's 20 ms RMS, opened
0.25 s before each phrase (look-ahead) and held 0.3 s after it; the gain falls to DUCK_DB with a 0.15 s time constant
and comes back with a 0.7 s one, so the bed breathes up in every pause and is tucked under every word. Levels are
relative to the voice's own speech RMS: BED_DB in the pauses, BED_DB + DUCK_DB under words.
"""
import pathlib
import sys

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))

SR = 48000
BED_DB = -15.0       # bed RMS vs the voice's speech RMS, in the pauses
DUCK_DB = -9.0       # extra cut under words (so about -24 dB under the voice)
CHORD_LEN = 9.6
RNG = np.random.default_rng(11)


def hz(n):
    return 440.0 * 2 ** ((n - 69) / 12)


# MIDI notes: D2=38, A2=45, B2=47, D3=50, E3=52, F#3=54, G3=55, A3=57, B3=59, C#4=61, D4=62, E4=64, F#4=66
CHORDS = [
    ([50, 57, 64, 66, 69], 38),        # Dmaj9 (D3 A3 E4 F#4 A4), bass D2
    ([47, 54, 57, 62, 64], 35),        # Bm7 add11 (B2 F#3 A3 D4 E4), bass B1
    ([43, 50, 59, 66, 67], 31),        # Gmaj7 (G2 D3 B3 F#4 G4), bass G1
    ([45, 52, 57, 59, 64], 33),        # Asus2 (A2 E3 A3 B3 E4), bass A1
]
SHIMMER = {0: [74, 76, 78, 81], 1: [71, 74, 76, 78], 2: [71, 74, 78, 79], 3: [69, 71, 76, 81]}


def env(n, attack, release):
    t = np.arange(n) / SR
    e = np.minimum(1.0, t / attack)
    tail = (n / SR) - t
    e *= np.minimum(1.0, tail / release)
    return np.sin(e * np.pi / 2) ** 2


def pad_note(f, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros((n, 2))
    for k, cents in enumerate((-6.0, 0.0, 6.5)):
        ff = f * 2 ** (cents / 1200)
        ph = RNG.uniform(0, 2 * np.pi)
        v = np.zeros(n)
        for h in range(1, 9):
            if ff * h > 3000:
                break
            v += np.sin(2 * np.pi * ff * h * t + ph * h) / h * np.exp(-(h - 1) / 3.5)
        pan = (-0.45, 0.0, 0.45)[k]
        out[:, 0] += v * np.sqrt(0.5 - pan / 2)
        out[:, 1] += v * np.sqrt(0.5 + pan / 2)
    # slow breathing of the brightness: a gentle amplitude drift instead of a moving filter
    out *= (0.85 + 0.15 * np.sin(2 * np.pi * t / 7.3 + RNG.uniform(0, 6)))[:, None]
    return out * env(n, 3.0, 3.6)[:, None]


def bell(f, dur=3.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    v = (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2.01 * f * t) * np.exp(-t * 3)) * np.exp(-t / 0.9)
    v *= np.minimum(1, t / 0.008)
    pan = RNG.uniform(-0.6, 0.6)
    return np.stack([v * np.sqrt(0.5 - pan / 2), v * np.sqrt(0.5 + pan / 2)], 1)


def add(buf, x, at):
    i = int(at * SR)
    if i < 0:
        x, i = x[-i:], 0
    j = min(len(buf), i + len(x))
    if j > i:
        buf[i:j] += x[: j - i]


def bed(duration):
    n = int((duration + 4) * SR)
    pads = np.zeros((n, 2))
    bass = np.zeros((n, 2))
    glass = np.zeros((n, 2))
    k, t = 0, -1.5
    while t < duration:
        notes, root = CHORDS[k % 4]
        for m in notes:
            add(pads, pad_note(hz(m), CHORD_LEN + 3.6), t)
        bn = int((CHORD_LEN + 3.6) * SR)
        tt = np.arange(bn) / SR
        b = np.sin(2 * np.pi * hz(root + 12) * tt) + 0.3 * np.sin(2 * np.pi * hz(root + 24) * tt)
        add(bass, np.stack([b, b], 1) * env(bn, 2.5, 3.6)[:, None], t)
        for s in np.sort(RNG.uniform(1.5, CHORD_LEN, 2)):
            add(glass, bell(hz(int(RNG.choice(SHIMMER[k % 4])))), t + s)
        k += 1
        t += CHORD_LEN
    lp = butter(2, 1100, "lowpass", fs=SR, output="sos")
    hp = butter(2, 70, "highpass", fs=SR, output="sos")
    pads = sosfilt(lp, pads, axis=0)
    mix = pads / np.max(np.abs(pads)) + 0.35 * bass / np.max(np.abs(bass)) + 0.10 * glass / np.max(np.abs(glass))
    mix = sosfilt(hp, mix, axis=0)
    # synthetic hall: decorrelated decaying noise, 3 s
    ir_n = int(3.0 * SR)
    ti = np.arange(ir_n) / SR
    ir = np.stack([RNG.normal(size=ir_n), RNG.normal(size=ir_n)], 1) * np.exp(-ti / 0.75)[:, None]
    ir = sosfilt(butter(2, 3500, "lowpass", fs=SR, output="sos"), ir, axis=0)
    ir /= np.sqrt((ir ** 2).sum(0))
    wet = np.stack([fftconvolve(mix[:, c], ir[:, c])[:n] for c in range(2)], 1)
    out = 0.65 * mix + 0.55 * wet
    return out[: int(duration * SR)]


def duck_gain(voice, sr_v, n_out, film_end, last_word):
    """Gain curve (linear) at SR for n_out samples from the voice's speech mask."""
    hop = int(0.02 * sr_v)
    frames = len(voice) // hop
    rms = np.sqrt(np.mean(voice[: frames * hop].reshape(frames, hop) ** 2, 1) + 1e-12)
    db = 20 * np.log10(rms)
    speech = db > (np.percentile(db[db > -90], 90) - 30)
    ahead, hold = int(0.25 / 0.02), int(0.30 / 0.02)
    m = speech.copy()
    for i in np.nonzero(speech)[0]:
        m[max(0, i - ahead): i + hold + 1] = True
    target = np.where(m, DUCK_DB, 0.0)
    g = np.zeros_like(target)
    cur = 0.0
    a_down, a_up = np.exp(-0.02 / 0.15), np.exp(-0.02 / 0.7)
    for i, tg in enumerate(target):
        a = a_down if tg < cur else a_up
        cur = a * cur + (1 - a) * tg
        g[i] = cur
    tc = np.arange(len(g)) * 0.02
    t_out = np.arange(n_out) / SR
    gd = np.interp(t_out, tc, g, right=0.0)
    # end screen: after the last word the bed rises a further 3 dB, then fades out over the last 3 s
    gd += 3.0 * np.clip((t_out - last_word - 0.5) / 2.0, 0, 1)
    lin = 10 ** (gd / 20)
    lin *= np.clip((film_end - t_out) / 3.0, 0, 1) * np.clip(t_out / 0.8, 0, 1)
    return lin, speech, rms


def build(voice_path, out_path, film_end, last_word):
    v, sr_v = sf.read(voice_path, dtype="float64")
    if v.ndim > 1:
        v = v.mean(1)
    music = bed(film_end)
    lin, speech, rms = duck_gain(v, sr_v, len(music), film_end, last_word)
    voice_rms = np.sqrt(np.mean(rms[speech] ** 2))
    music_rms = np.sqrt(np.mean(music ** 2))
    music *= 10 ** (BED_DB / 20) * voice_rms / music_rms
    music *= lin[:, None]
    sf.write(out_path, music.astype(np.float32), SR, subtype="FLOAT")
    return music


if __name__ == "__main__":
    from chapter import FILM_END, LAST_WORD
    build(sys.argv[1], sys.argv[2], FILM_END, LAST_WORD)
    print("wrote", sys.argv[2])
