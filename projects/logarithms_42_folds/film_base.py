"""Shared timing helpers for the logarithm film."""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from mograph.cues import Cues
from mograph.ease import *          # noqa: F401,F403

C = Cues(HERE / "audio" / "timing.json")
S, E = C.start, C.end
W, H = 1920.0, 1080.0

def wt(sid, word, n=0):
    return C.word_time(sid, word, n)

def kf(t, keys, ease=smooth):
    """piecewise interpolation through [(t, v), ...] with per-segment easing; holds outside."""
    if t <= keys[0][0]: return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys[:-1], keys[1:]):
        if t <= t1:
            u = (t - t0) / max(1e-6, t1 - t0)
            return v0 + (v1 - v0) * ease(u)
    return keys[-1][1]

def fmt_height(m):
    if m < 0.01: return f"{m * 1000:.1f} mm"
    if m < 1.0: return f"{m * 100:.0f} cm" if m >= 0.1 else f"{m * 1000:.0f} mm"
    if m < 1000: return f"{m:,.0f} m" if m >= 10 else f"{m:.1f} m"
    return f"{m / 1000:,.0f} km" if m >= 10000 else f"{m / 1000:,.1f} km"

def act_bounds():
    acts = C.data["acts"]
    return [(a["id"], a["start"], a["end"]) for a in acts]
