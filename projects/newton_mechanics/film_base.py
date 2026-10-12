"""Shared timing helpers for the Newton film (narration: the user's recording, measured word times)."""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from mograph.cues import Cues
from mograph.ease import *          # noqa: F401,F403

C = Cues(HERE / "audio" / "timing.json")
S, E = C.start, C.end
W, H = 1920.0, 1080.0
G_ACC = 9.81


def wt(sid, word, n=0):
    return C.word_time(sid, word, n)


def wend(sid, word, n=0):
    hits = [t1 for t0, t1, w in C.words(sid) if w == word]
    return hits[n]


def kf(t, keys, ease=smooth):
    """piecewise interpolation through [(t, v), ...] with per-segment easing; holds outside."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys[:-1], keys[1:]):
        if t <= t1:
            u = (t - t0) / max(1e-6, t1 - t0)
            return v0 + (v1 - v0) * ease(u)
    return keys[-1][1]


def kfv(t, keys, ease=smooth):
    """kf for tuples."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys[:-1], keys[1:]):
        if t <= t1:
            u = ease((t - t0) / max(1e-6, t1 - t0))
            return tuple(a + (b - a) * u for a, b in zip(v0, v1))
    return keys[-1][1]


def appear(t, t0, dur=0.3):
    return smooth(clamp((t - t0) / dur))


def vis(t, t0, t1, fi=0.3, fo=0.3):
    return window(t, t0, t1, fi, fo)
