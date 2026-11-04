"""Three slopes at the same height: the film, built on the owner's ElevenLabs narration (audio/narration_v1.mp3,
Liam). Why sine, eˣ and ln x have different slopes at the same height: rotation, proportional growth, and growth
read backward.

"Pier Fair": a small fair on a pier at night; the deck is the x-axis. Pip carries the slope plank, rides the wheel
and the coaster, swings the velocity arrow, typesets the decisive pieces and flips the cards (see
research/STICKMAN-ENGAGEMENT-STUDY.md). Every animated value is a pure function of t, keyed to measured word times.

Preview:  PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/three_slopes/film.py --scale 0.5 \\
              --audio projects/three_slopes/audio/final_mix.wav --out renders/three_slopes_v1/three_slopes_proof_540p_v1.mp4
"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from film_base import *
import kit

MODULES = ["sh_hook", "sh_sine", "sh_exp", "sh_close"]
SHOT_DEFS = [
    ("HOOK", lambda: 0.0, None),
    ("SINE", lambda: C("why") + 0.35, "dissolve"),
    ("EXP", lambda: C("x1") - 0.3, "dissolve"),
    ("CLOSE", lambda: C("c1") - 0.5, "dissolve"),
]
DRAW = {}
for m in MODULES:
    try:
        mod = importlib.import_module(m)
    except ModuleNotFoundError as e:
        if e.name != m:
            raise
        continue
    for name in dir(mod):
        if name.startswith("draw_") and name[5:].isupper():
            DRAW[name[5:]] = getattr(mod, name)
SHOTS = [(n, f(), k) for n, f, k in SHOT_DEFS if n in DRAW]
TR = 0.8


def drift(t):
    return (4.0 * math.sin(2 * math.pi * t / 8.3) + 1.5 * math.sin(2 * math.pi * t / 3.1),
            3.0 * math.sin(2 * math.pi * t / 6.7 + 1.0) + 1.1 * math.sin(2 * math.pi * t / 2.7),
            1.010 + 0.004 * math.sin(2 * math.pi * t / 10.9))


class Film:
    fps = 30

    def __init__(self, scale=1.0):
        self.scale = scale
        self.duration = C.duration

    def blur_samples(self, t):
        return [(-1 / 120, 0.25), (0.0, 0.5), (1 / 120, 0.25)]

    def bloom(self, t):
        return (0.30, 0.22)

    def post_params(self, t):
        return dict(grain=0.010, chroma=0.35, vignette=0.75)

    def active(self, t):
        idx = 0
        for i, (name, ts, kind) in enumerate(SHOTS):
            if t >= ts:
                idx = i
        name, ts, kind = SHOTS[idx]
        if idx > 0 and kind != "cut" and t < ts + TR:
            u = in_out_cubic(clamp((t - ts) / TR))
            return [(SHOTS[idx - 1][0], 1.0), (name, u)]
        return [(name, 1.0)]

    def draw(self, ctx, t):
        dx, dy, s = drift(t)
        with kit.cam(ctx, W / 2, H / 2, W / 2 + dx, H / 2 + dy, s):
            for name, alpha in self.active(t):
                with kit.layer(ctx, alpha):
                    DRAW[name](ctx, t)
