"""Hyperbolic functions: the film, built on the owner's ElevenLabs narration (audio/narration_v1.mp3, Liam).

"Lantern Lake": one night lake; the x-axis is the waterline (flips over it are reflections), the y-axis a glass
mirror, the origin Pip's lantern. Shots join by dissolves inside one world (one deliberate hard cut to the
chalkboard). Every animated value is a pure function of t, keyed to measured word times in audio/timing.json.

Preview:  PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/hyperbolic_functions/film.py --scale 0.5 \\
              --audio projects/hyperbolic_functions/audio/final_mix.wav --out renders/hyperbolic_functions_v1/proof_540p.mp4
"""
import sys
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from film_base import *
import kit
import hk
import sh_open, sh_curves, sh_halves, sh_series, sh_geom, sh_area, sh_complex

SHOTS = [
    ("COLD", 0.0, None),
    ("BOARD", C("worst") - 0.15, "cut"),
    ("THREE", C("geometry") + 0.5, "dissolve"),
    ("EVEN", C("e1") - 0.2, "dissolve"),
    ("TRICK", C("trick") - 0.2, "dissolve"),
    ("PROOF", C("prove") - 0.3, "dissolve"),
    ("HALVES", C("c1") - 0.5, "dissolve"),
    ("SERIES", C("s1") - 0.3, "dissolve"),
    ("DERIV", C("d1") - 0.2, "dissolve"),
    ("GEOM", C("g1") - 0.1, "dissolve"),
    ("TRAVEL", C("a1") - 0.3, "dissolve"),
    ("CIRC", C("a4") - 0.3, "dissolve"),
    ("HAREA", C("samething") - 0.7, "dissolve"),
    ("COMPLEX", C("x1") - 0.3, "dissolve"),
    ("SIGN", C("remsign") - 0.4, "dissolve"),
    ("COIN", C("coin") - 0.5, "dissolve"),
    ("OUTRO", C("o1") - 0.4, "dissolve"),
]
TR = 0.8
WATERLINE = {"THREE": 610, "EVEN": 600, "TRICK": 600, "PROOF": 600, "HALVES": 600, "SERIES": 600, "DERIV": 600,
             "GEOM": 560, "TRAVEL": 560, "CIRC": 560, "HAREA": 560, "COMPLEX": 600, "SIGN": 560, "COIN": 600,
             "OUTRO": 640}
DRAW = {}
for mod in (sh_open, sh_curves, sh_halves, sh_series, sh_geom, sh_area, sh_complex):
    for name in dir(mod):
        if name.startswith("draw_") and name[5:].isupper():
            DRAW[name[5:]] = getattr(mod, name)
for name, _, _ in SHOTS:
    assert name in DRAW, name


def drift(t):
    return (5.0 * math.sin(2 * math.pi * t / 8.3) + 1.8 * math.sin(2 * math.pi * t / 3.1),
            4.0 * math.sin(2 * math.pi * t / 6.7 + 1.0) + 1.3 * math.sin(2 * math.pi * t / 2.7),
            1.012 + 0.005 * math.sin(2 * math.pi * t / 10.9))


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
                    wl = WATERLINE.get(name)
                    if wl is not None:
                        hk.lake(ctx, wl, t, moon=(name == "OUTRO"), moon_xy=(1800.0, 110.0) if name == "OUTRO" else None)
                    DRAW[name](ctx, t)
