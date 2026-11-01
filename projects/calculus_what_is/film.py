"""What Is Calculus, Really? - the film, built on the ElevenLabs narration (audio/narration_v1.mp3, Liam).

One continuous Dusk Railway world: shots joined by camera moves (pans, a rise into the stars, dissolves); no hard
cuts. Every animated value is a pure function of absolute time t, keyed to measured word times in audio/timing.json.

Preview:  PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/calculus_what_is/film.py --scale 0.5 \\
              --audio projects/calculus_what_is/audio/final_mix.wav --out renders/calculus_what_is_v1/proof_540p.mp4
"""
import sys
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from film_base import *
import kit
import sh_hook, sh_strange, sh_zoom, sh_odo, sh_onedial, sh_end

SHOTS = [
    ("HOOK", 0.0, None),
    ("STOA", C("older") - 0.3, "up"),
    ("DESKS", C("z4") - 0.35, "pan"),
    ("NOENTRY", C("z5") - 0.3, "dissolve"),
    ("DERIV", C("graph") + 0.1, "dissolve"),
    ("ODO", C("turn") - 0.05, "dissolve"),
    ("ICONS", C("f1") - 0.2, "pan"),
    ("STACK", C("f2") - 0.3, "pan"),
    ("FTC", C("ftc") - 0.6, "dissolve"),
    ("SHORTCUT", C("shortcut") - 0.4, "pan"),
    ("OBJECTION", C("o1") - 0.3, "pan"),
    ("CLOSE", C("c1") + 0.4, "dissolve"),
    ("QUESTION", C("c4") - 0.3, "dissolve"),
    ("SIGNOFF", C("signoff") - 0.4, "dissolve"),
]
TR = 0.85          # a transition runs [start - 0.3, start + 0.55]

DRAW = {}
for mod in (sh_hook, sh_strange, sh_zoom, sh_odo, sh_onedial, sh_end):
    for name in dir(mod):
        if name.startswith("draw_") and name[5:].isupper():
            DRAW[name[5:]] = getattr(mod, name)
for name, _, _ in SHOTS:
    assert name in DRAW, name

FAST = [(0.0, sh_hook.T_FREEZE + 0.05), (sh_hook.T_UNFREEZE - 0.05, sh_hook.T_UNFREEZE + 7.0)]


def drift(t):
    """rostrum float: keeps every hold alive (freezedetect), never noticeable as a move."""
    return (6.0 * math.sin(2 * math.pi * t / 8.3) + 2.0 * math.sin(2 * math.pi * t / 3.1),
            4.5 * math.sin(2 * math.pi * t / 6.7 + 1.0) + 1.5 * math.sin(2 * math.pi * t / 2.7),
            1.012 + 0.005 * math.sin(2 * math.pi * t / 10.9))


class Film:
    fps = 30

    def __init__(self, scale=1.0):
        self.scale = scale
        self.duration = C.duration

    def blur_samples(self, t):
        if any(a <= t <= b for a, b in FAST):
            return [(-1 / 60, 0.1), (-1 / 120, 0.2), (0.0, 0.4), (1 / 120, 0.2), (1 / 60, 0.1)]
        return [(-1 / 120, 0.25), (0.0, 0.5), (1 / 120, 0.25)]

    def bloom(self, t):
        return (0.30, 0.22)

    def post_params(self, t):
        return dict(grain=0.010, chroma=0.35, vignette=0.75)

    def active(self, t):
        idx = 0
        for i, (name, ts, kind) in enumerate(SHOTS):
            if t >= ts - 0.3:
                idx = i
        name, ts, kind = SHOTS[idx]
        if idx > 0 and t < ts - 0.3 + TR:
            u = in_out_cubic(clamp((t - (ts - 0.3)) / TR))
            return [(SHOTS[idx - 1][0], kind, -u), (name, kind, 1 - u)]
        return [(name, None, 0.0)]

    def draw(self, ctx, t):
        c = ctx.c
        shots = self.active(t)
        dx, dy, s = drift(t)
        with kit.cam(ctx, W / 2, H / 2, W / 2 + dx, H / 2 + dy, s):
            kit.sky(c, 900, 0.06, 0.6, t)
            for name, kind, off in shots:
                for cv in (ctx.c, ctx.g):
                    cv.save()
                alpha = 1.0
                if kind == "pan":
                    for cv in (ctx.c, ctx.g):
                        cv.translate(off * W, 0)
                elif kind == "up":
                    for cv in (ctx.c, ctx.g):
                        cv.translate(0, -off * H)
                elif kind == "dissolve":
                    alpha = 1.0 + off if off < 0 else 1.0 - off
                if kind is not None:
                    ctx.c.clipRect(skia.Rect(-60, -60, W + 60, H + 60), True)
                with kit.layer(ctx, alpha):
                    DRAW[name](ctx, t)
                ctx.c.restore(); ctx.g.restore()
