"""Shared timing helpers for film 1 of the map-of-maths series (narration: ElevenLabs, measured word times after the pause edit)."""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, str(HERE))
from mograph.cues import Cues
import mograph.stickrig3 as _rig3
_rig3.WALK_CACHE_PATH = str(HERE / ".walk_cache.json")
from mograph.ease import *          # noqa: F401,F403

C = Cues(HERE / "audio" / "timing.json")
S, E = C.start, C.end
W, H = 1920.0, 1080.0


def kf(t, keys, ease=smooth):
    """Piecewise interpolation through [(t, v), ...] with per-segment easing; holds outside."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys[:-1], keys[1:]):
        if t <= t1:
            u = (t - t0) / max(1e-6, t1 - t0)
            return v0 + (v1 - v0) * ease(u)
    return keys[-1][1]


def appear(t, t0, dur=0.35):
    return smooth(clamp((t - t0) / dur))


def vis(t, t0, t1, fi=0.3, fo=0.3):
    return window(t, t0, t1, fi, fo)
