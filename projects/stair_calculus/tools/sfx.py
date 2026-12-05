"""Soft sound effects for the film, synthesised (no samples), placed from the scenes' cue logs.

    ~/.venv-manim/bin/python tools/sfx.py MEDIA_DIR OUT.wav [--demo DEMO.wav]

Every scene logs `SFX-CUE <film time> <kind> <gain dB>` to stderr (Chapter.sfx); render_chapters.sh
keeps those logs in MEDIA_DIR/<Scene>.log. This script synthesises each kind, places it at its
frame-exact time, adds a short soft room reverb so nothing sounds dry or clicky, and writes one
48 kHz stereo float WAV the length of the film. tools/assemble_preview.py mixes it under the voice
after the voice gain and before the limiter, so the levels below are final-mix levels.

Kinds: pop, tick, click, swish, whoosh, rise, riffle, thud, count, shimmer, sparkle, chime,
bell1-3 (D, F#, A), n1.. (marimba plucks on D-major pentatonic from D5), k1.. (wood ticks on the
same scale from F#5), t1.. (glass ticks from E6).

Every pitch is on the D-major pentatonic (D E F# A B), the palette of the 1/x master. This film
has no music bed, so the effects are the only tonal layer under the voice.
"""
import pathlib
import re
import sys

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve, stft, istft

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))

SR = 48000
PENTA = [0, 2, 4, 7, 9]
D5 = 587.33
RNG = np.random.default_rng(7)

# peak level of each kind in the final mix (dBFS), before the cue's own gain
# recorded samples: Kenney "Interface Sounds" (CC0), public/sfx/kenney/ (see SOURCE.md); kind -> file prefix
KENNEY = {"key": "switch", "sel": "select", "ok": "confirmation", "err": "error", "glitch": "glitch",
          "drop": "drop", "max": "maximize", "min": "minimize", "q": "question", "bong": "bong"}
KDIR = HERE.parent / "public" / "sfx" / "kenney"
LEVEL = {"key": -24, "sel": -24, "ok": -21, "err": -22, "glitch": -26, "drop": -23, "max": -25, "min": -25,
         "q": -23, "bong": -21,
         "pop": -19, "tick": -23, "click": -23, "swish": -25, "whoosh": -23, "rise": -25, "riffle": -28,
         "thud": -19, "count": -19, "shimmer": -23, "sparkle": -23, "chime": -19, "bell": -18, "n": -19,
         "k": -21, "t": -23}


def t_axis(dur):
    return np.arange(int(dur * SR)) / SR


def env(t, attack, tau):
    a = np.clip(t / max(attack, 1e-4), 0, 1)
    return a * a * (3 - 2 * a) * np.exp(-np.maximum(t - attack, 0) / tau)


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], btype="band", fs=SR, output="sos"), x)


def lp(x, f, order=2):
    return sosfilt(butter(order, f, btype="low", fs=SR, output="sos"), x)


def hp(x, f, order=2):
    return sosfilt(butter(order, f, btype="high", fs=SR, output="sos"), x)


def penta(base_hz, k):
    """k = 1, 2, ... steps up the major pentatonic from base_hz."""
    k -= 1
    semis = 12 * (k // 5) + PENTA[k % 5]
    return base_hz * 2 ** (semis / 12)


def sine(t, f):
    """f may be an array (a glide)."""
    if np.ndim(f) == 0:
        return np.sin(2 * np.pi * f * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def mono(x, pan=0.0):
    """Equal-power pan, pan in [-1, 1]."""
    a = (pan + 1) * np.pi / 4
    return np.stack([x * np.cos(a), x * np.sin(a)], axis=1)


def norm(x):
    return x / (np.max(np.abs(x)) + 1e-12)


def marimba(f, dur=0.7):
    t = t_axis(dur)
    x = sine(t, f) * env(t, 0.004, 0.22) + 0.22 * sine(t, 4 * f) * env(t, 0.002, 0.05) \
        + 0.08 * sine(t, 10 * f) * env(t, 0.001, 0.015)
    return norm(x)


def glass(f, dur=0.35):
    t = t_axis(dur)
    x = sine(t, f) * env(t, 0.002, 0.07) + 0.4 * sine(t, 2.76 * f) * env(t, 0.002, 0.04)
    return norm(x)


def bell(f, dur=1.8):
    t = t_axis(dur)
    x = np.zeros_like(t)
    for ratio, amp, tau in ((1, 1.0, 0.9), (2.0, 0.3, 0.5), (2.76, 0.35, 0.4), (5.4, 0.1, 0.15), (8.9, 0.04, 0.08)):
        x += amp * sine(t, f * ratio) * env(t, 0.003, tau)
    return norm(x)


def wood(f, dur=0.14):
    t = t_axis(dur)
    glide = f * (1 + 0.5 * np.exp(-t / 0.006))
    x = sine(t, glide) * env(t, 0.001, 0.035)
    click = bp(RNG.standard_normal(len(t)), 2500, 7000) * env(t, 0.0005, 0.004) * 0.3
    return norm(x + click)


def synth(kind):
    """Return a stereo float array for one sound, peak 1.0."""
    m = re.match(r"([a-z]+)(\d*)$", kind)
    name, idx = m.group(1), int(m.group(2) or 1)
    if name in KENNEY:
        from scipy.signal import resample_poly
        sr, x = wavfile.read(KDIR / f"{KENNEY[name]}_{idx:03d}.wav")
        x = x.astype(np.float64)
        if x.ndim > 1:
            x = x.mean(axis=1)
        x = resample_poly(x, SR, sr) if sr != SR else x
        x = x / (np.max(np.abs(x)) + 1e-12)
        fade = np.ones(len(x))
        n = min(len(x), int(0.004 * SR))
        fade[-n:] = np.linspace(1, 0, n)
        return mono(x * fade, 0.0)
    if name == "n":
        return mono(marimba(penta(D5, idx)), 0.08 * ((idx % 3) - 1))
    if name == "k":
        return mono(wood(penta(D5, idx + 2)), -0.1)
    if name == "t":
        return mono(glass(penta(2 * D5, idx + 1)), 0.15)
    if name == "bell":
        return mono(bell(penta(D5, {1: 1, 2: 3, 3: 4}.get(idx, idx))), 0.0)
    if name == "chime":
        a = bell(880.0)
        b = bell(2 * D5)
        x = np.zeros(len(a) + int(0.07 * SR))
        x[:len(a)] += a
        x[int(0.07 * SR):] += 0.8 * b
        return np.stack([x * 0.9, np.roll(x, int(0.01 * SR)) * 0.9], axis=1) / 1.8
    if name == "sparkle":
        out = np.zeros((int(0.9 * SR), 2))
        for i, k in enumerate((6, 8, 9, 10, 11)):
            g = glass(penta(2 * D5, k - 5), 0.45) * (0.85 ** i)
            s = int(i * 0.05 * SR)
            out[s:s + len(g)] += mono(g, -0.6 + 0.3 * i)
        return out / np.max(np.abs(out))
    if name == "shimmer":
        out = np.zeros((int(1.2 * SR), 2))
        for i, k in enumerate((1, 3, 4, 6)):
            g = glass(penta(2 * D5, k), 0.7) * 0.8
            s = int(i * 0.07 * SR)
            out[s:s + len(g)] += mono(g, -0.4 + 0.27 * i)
        t = t_axis(1.2)
        air = hp(RNG.standard_normal(len(t)), 5000) * np.sin(np.pi * np.clip(t / 0.6, 0, 1)) ** 2 * 0.06
        out += mono(air, 0.0)
        return out / np.max(np.abs(out))
    if name == "pop":
        t = t_axis(0.16)
        glide = 300 + 380 * np.exp(-t / 0.018)
        x = sine(t, glide) * env(t, 0.002, 0.045)
        return mono(norm(x), 0.0)
    if name == "tick":
        return mono(glass(1760.0, 0.12) * 0.9, 0.05)
    if name == "click":
        t = t_axis(0.06)
        x = sine(t, 4 * D5) * env(t, 0.0008, 0.012) + 0.4 * hp(RNG.standard_normal(len(t)), 3000) * env(t, 0.0003, 0.002)
        return mono(norm(x), 0.0)
    if name == "riffle":
        t = t_axis(0.03)
        x = bp(RNG.standard_normal(len(t)), 2500, 6000) * env(t, 0.001, 0.006)
        return mono(norm(x), RNG.uniform(-0.3, 0.3))
    if name == "thud":
        t = t_axis(0.3)
        glide = 85 + 70 * np.exp(-t / 0.04)
        x = sine(t, glide) * env(t, 0.003, 0.09) + 0.2 * lp(RNG.standard_normal(len(t)), 400) * env(t, 0.001, 0.02)
        return mono(norm(x), 0.0)
    if name == "count":
        return mono(wood(880.0, 0.16), 0.0)
    if name in ("swish", "whoosh", "rise"):
        dur = {"swish": 0.28, "whoosh": 0.75, "rise": 0.6}[name]
        t = t_axis(dur)
        shape = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
        if name == "rise":
            x = sine(t, 280 * 2 ** (1.6 * t / dur)) * shape * 0.6
            x += hp(RNG.standard_normal(len(t)), 3000) * shape * 0.05
            return mono(norm(x), 0.0)
        noise = RNG.standard_normal(len(t) + 2048)
        lo, hi = (1800, 7000) if name == "swish" else (250, 3200)
        # a band that glides up through the noise (time-varying filter in the STFT domain)
        f, tt, Z = stft(noise, fs=SR, nperseg=1024)
        for j, tj in enumerate(tt):
            c = lo * (hi / lo) ** min(tj / dur, 1.0)
            Z[:, j] *= np.exp(-0.5 * (np.log2(np.maximum(f, 1.0) / c) / 0.7) ** 2)
        out = istft(Z, fs=SR, nperseg=1024)[1][:len(t)]
        x = norm(out * shape)
        pan = np.linspace(-0.5, 0.5, len(t)) if name == "whoosh" else np.zeros(len(t))
        a = (pan + 1) * np.pi / 4
        return np.stack([x * np.cos(a), x * np.sin(a)], axis=1)
    raise ValueError(f"unknown sound kind {kind!r}")


def room(x, wet_db=-13.0, tail=0.7):
    """A soft stereo room: decorrelated exponentially decaying noise, darkened."""
    t = t_axis(tail)
    irs = []
    for _ in range(2):
        ir = RNG.standard_normal(len(t)) * np.exp(-t / 0.18)
        ir = lp(ir, 5000)
        ir[: int(0.012 * SR)] = 0      # pre-delay
        irs.append(ir / np.sqrt(np.sum(ir ** 2)))
    wet = np.stack([fftconvolve(x[:, 0], irs[0])[:len(x)], fftconvolve(x[:, 1], irs[1])[:len(x)]], axis=1)
    return x + wet * 10 ** (wet_db / 20)


def read_cues(media):
    cues = []
    for log in sorted(pathlib.Path(media).glob("*.log")):
        for line in log.read_text(errors="replace").splitlines():
            m = re.search(r"SFX-CUE (\S+) (\S+) (\S+)", line)
            if m:
                cues.append((float(m.group(1)), m.group(2), float(m.group(3)), log.stem))
    return sorted(cues)


HEADLINE = {"chime", "bell", "err", "glitch", "ok", "q", "thud", "sparkle", "max", "whoosh"}
MIN_GAP = 0.4   # soft SFX on meaningful events only: a cue closer than this to the last kept one is dropped


def thin(cues):
    """Keep every headline cue; drop a small cue (tick, note, pop, ...) that lands within MIN_GAP of a kept cue."""
    kept, last = [], -9.0
    for c in sorted(cues, key=lambda c: c[0]):
        base = re.match(r"[a-z]+", c[1]).group(0)
        if base in HEADLINE or c[0] - last >= MIN_GAP:
            kept.append(c)
            last = c[0]
    return kept


def build(media, out, film_end):
    cues = thin(read_cues(media))
    n = int(round(film_end * SR))
    track = np.zeros((n + SR * 3, 2))
    cache = {}
    for t, kind, gain, _ in cues:
        if kind not in cache:
            cache[kind] = synth(kind)
        x = cache[kind]
        base = re.match(r"[a-z]+", kind).group(0)
        amp = 10 ** ((LEVEL[base] + gain) / 20)
        s = int(round(t * SR))
        track[s:s + len(x)] += amp * x
    track = room(track)[:n]
    wavfile.write(out, SR, track.astype(np.float32))
    return cues, track


def main():
    from chapter import FILM_END
    media, out = sys.argv[1], sys.argv[2]
    cues, track = build(media, out, FILM_END)
    kinds = {}
    for _, k, _, _ in cues:
        kinds[re.match(r"[a-z]+", k).group(0)] = kinds.get(re.match(r"[a-z]+", k).group(0), 0) + 1
    peak = 20 * np.log10(np.max(np.abs(track)) + 1e-12)
    print(f"{len(cues)} cues, {len(kinds)} kinds: " + ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())))
    print(f"sfx track peak {peak:.1f} dBFS, wrote {out}")
    if "--demo" in sys.argv:
        demo = sys.argv[sys.argv.index("--demo") + 1]
        order = sorted(set(k for _, k, _, _ in cues))
        parts = []
        for k in order:
            x = synth(k) * 10 ** (LEVEL[re.match(r"[a-z]+", k).group(0)] / 20)
            parts += [x, np.zeros((int(0.35 * SR), 2))]
        wavfile.write(demo, SR, room(np.concatenate(parts)).astype(np.float32))
        print("demo order: " + " ".join(order))


if __name__ == "__main__":
    main()
