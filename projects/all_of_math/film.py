"""All of Math Explained in 8 Minutes With One Number: the hub film of the map-of-maths series, built on the owner's
ElevenLabs recording (audio/narration_v1.mp3, Dan, Friendly Relaxed, 4 Dec 2026) of the script in script_source.py,
with natural pauses (tools/insert_pauses.py) and a synthesised music bed (tools/make_audio.py).

"The Atlas" (atlas.py): a map of maths, six regions round a glowing pi. One chapter per region; at every chapter break
the map grows, turns a sixth and lights the next region, so six stops make one full turn (the "why" chapter pays it).
Pip runs each region's experiment: he marks the grid city's corners and rides the taxi, cranks the fraction machine,
hops the five-pad pond, rides the plank over three-cornered rollers, stacks the tower of squares and draws numbers from
two hats. Every value is a pure function of t, keyed to measured word times; every number on screen is in
verify_hub.py.

Preview:  PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/all_of_math/film.py --scale 0.5 \\
              --audio projects/all_of_math/audio/final_mix.wav --out renders/all_of_math_v1/all_of_math_proof_540p_v1.mp4
"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from film_base import *
import kit
import atlas as A

MODULES = ["sh_hook", "sh_map", "sh_geo", "sh_num", "sh_alg", "sh_shape", "sh_calc", "sh_chance", "sh_why", "sh_next"]
SHOT_DEFS = [
    ("HOOK", lambda: 0.0, None),
    ("MAP", lambda: C.end("h7") + 0.05, "dissolve"),
    ("GEOMETRY", lambda: A.interlude(0)[0] + 0.35, "dissolve"),
    ("NUMBERS", lambda: A.interlude(1)[0] + 0.35, "dissolve"),
    ("ALGEBRA", lambda: A.interlude(2)[0] + 0.35, "dissolve"),
    ("SHAPES", lambda: A.interlude(3)[0] + 0.35, "dissolve"),
    ("CALCULUS", lambda: A.interlude(4)[0] + 0.35, "dissolve"),
    ("CHANCE", lambda: A.interlude(5)[0] + 0.35, "dissolve"),
    ("WHY", lambda: C.end("p9") + 0.05, "dissolve"),
    ("NEXT", lambda: C.end("w6") + 0.05, "dissolve"),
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
        return (0.34, 0.24)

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
            return [(SHOTS[idx - 1][0], 1.0 - u), (name, u)]
        return [(name, 1.0)]

    def draw(self, ctx, t):
        A.bg(ctx.c, t)
        dx, dy, s = drift(t)
        with kit.cam(ctx, W / 2, H / 2, W / 2 + dx, H / 2 + dy, s):
            for name, alpha in self.active(t):
                with kit.layer(ctx, alpha):
                    DRAW[name](ctx, t)
            A.overlay(ctx, t)
