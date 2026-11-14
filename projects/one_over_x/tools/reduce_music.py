"""Turn the music bed down under the narration of the live video's voice-and-music track.

    ~/.venv-manim/bin/python tools/reduce_music.py SOURCE.(m4a|wav) OUT.wav [--pause-db -12]

The owner found the bed too loud (2026-10-25) and no clean voice file was supplied. The bed is a
mono pad of sustained chords below about 1.2 kHz, and the voice is mono too (L - R is 40 dB
down), so the channels cannot separate them. Two things turn it down:

1. The original mix ducks the pad about 8 dB under the voice and lets it swell back in every
   pause (measured on the pad's strongest bins, median -8.3 dB). Each pause of 0.25 s or more
   between aligned words is turned down by `pause_db`, with 0.1 s ramps that stay clear of the
   words on either side. This removes the swell.
2. Under the voice, the pad's partials hold steady for seconds and the voice's harmonics do not,
   so a low percentile of each frequency bin over a 2.5 s window estimates the pad. Each bin is
   turned down by spectral subtraction (over-subtraction `alpha`, never below `floor_db`), with
   the gain smoothed over three frames. Above 3 kHz, where the pad has no energy, nothing is
   touched.

Output: 48 kHz stereo WAV on the source's own timeline. The script prints the level of the
voice's pauses (bed only) and of the speech before and after.
"""
import argparse
import json
import pathlib
import subprocess

import numpy as np
from scipy import ndimage, signal

SR = 48000
HERE = pathlib.Path(__file__).resolve().parent
TIMINGS = HERE.parent / "analysis" / "word_timings_v1.json"


def load(path):
    # average the channels: ffmpeg's own "-ac 1" sums them at -3 dB each, 3 dB hotter than either,
    # which clipped the first v2 mix
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ar", str(SR),
                          "-af", "pan=mono|c0=0.5*c0+0.5*c1", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def reduce(x, alpha=2.0, floor_db=-20.0, pct=30, window_s=2.5, top_hz=3000.0):
    nper, hop = 4096, 1024
    f, _, X = signal.stft(x, SR, window="hann", nperseg=nper, noverlap=nper - hop, boundary="even")
    P = np.abs(X)
    kmax = int(np.searchsorted(f, top_hz))
    span = int(round(window_s * SR / hop)) | 1
    B = ndimage.percentile_filter(P[:kmax], pct, size=(1, span), mode="nearest")
    gmin = 10 ** (floor_db / 20)
    G = np.sqrt(np.clip(1 - alpha * (B / np.maximum(P[:kmax], 1e-12)) ** 2, gmin ** 2, 1.0))
    G = np.sqrt(ndimage.uniform_filter1d(G ** 2, 3, axis=1, mode="nearest"))
    # hand back to unity between 2 and 3 kHz; nothing above
    ramp = np.clip((f[:kmax] - 2000.0) / 1000.0, 0, 1)[:, None]
    G = G * (1 - ramp) + ramp
    Y = X.copy()
    Y[:kmax] *= G
    _, y = signal.istft(Y, SR, window="hann", nperseg=nper, noverlap=nper - hop, boundary=True)
    return y[:len(x)]


def pause_gate(n, words, pause_db, end):
    """Gain envelope: unity on the words, pause_db inside every pause of 0.25 s or more."""
    g = np.ones(n)
    lo = 10 ** (pause_db / 20)
    for a, b in zip(words[:-1], words[1:]):
        if b["s"] - a["e"] < 0.25 or a["e"] > end:
            continue
        d0, d1 = a["e"] + 0.06, a["e"] + 0.16          # down after the word's tail
        u0, u1 = b["s"] - 0.15, b["s"] - 0.05          # back up before the next word
        if d1 > u0:
            d1 = u0 = (d0 + u1) / 2
        i = lambda t: int(round(t * SR))
        g[i(d0):i(d1)] = np.minimum(g[i(d0):i(d1)], 1 + (lo - 1) * 0.5 * (1 - np.cos(np.linspace(0, np.pi, i(d1) - i(d0)))))
        g[i(d1):i(u0)] = lo
        g[i(u0):i(u1)] = np.minimum(g[i(u0):i(u1)], lo + (1 - lo) * 0.5 * (1 - np.cos(np.linspace(0, np.pi, i(u1) - i(u0)))))
    return g


def levels(x, words, end=212.0):
    gi = np.concatenate([np.arange(int((a["e"] + 0.05) * SR), int((b["s"] - 0.05) * SR))
                         for a, b in zip(words[:-1], words[1:]) if b["s"] - a["e"] >= 0.3 and b["s"] < end])
    si = np.concatenate([np.arange(int(w["s"] * SR), int(w["e"] * SR)) for w in words if w["e"] < end])
    db = lambda v: 20 * np.log10(np.sqrt(np.mean(v ** 2)) + 1e-12)
    return db(x[gi]), db(x[si])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("out")
    ap.add_argument("--alpha", type=float, default=2.0)
    ap.add_argument("--floor-db", type=float, default=-20.0)
    ap.add_argument("--pause-db", type=float, default=-12.0)
    ap.add_argument("--end", type=float, default=212.79, help="last word kept (the sign-off is cut later)")
    a = ap.parse_args()
    words = json.loads(TIMINGS.read_text())["words"]
    x = load(a.src)
    y = reduce(x, a.alpha, a.floor_db) * pause_gate(len(x), words, a.pause_db, a.end)
    g0, s0 = levels(x, words)
    g1, s1 = levels(y, words)
    print(f"pauses (bed only): {g0:.1f} -> {g1:.1f} dBFS ({g1 - g0:+.1f} dB)")
    print(f"speech:            {s0:.1f} -> {s1:.1f} dBFS ({s1 - s0:+.1f} dB)")
    pcm = np.clip(np.repeat(y[:, None], 2, axis=1), -1, 1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s16le", a.out], input=pcm.astype(np.float64).tobytes(), check=True)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
