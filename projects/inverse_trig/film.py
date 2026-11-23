"""The Visual Proof That Makes Inverse Trig Obvious: the film, built on the owner's ElevenLabs recording
(audio/narration_v1.mp3) of YouTube Studio's chosen script, word for word (hook version 1 and its outline), with a
natural rhythm of pauses (tools/insert_pauses.py) and a synthesised music bed (tools/make_audio.py).

"The Reverse Circle" (reverse.py): the thumbnail's navy board, one white unit circle, a cyan beam for the input and a
magenta arc for the output. Pip (pip2.py) has a face, expressions, reaction marks, hops and a scarf, and walks round
the circle itself, since the arc he walks is the angle. Every value is a pure function of t, keyed to measured word
times; every number on screen comes from tools/verify_math.py and research/compute_inverse_trig.py.

Preview:  PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/inverse_trig/film.py --scale 0.5 \\
              --audio projects/inverse_trig/audio/final_mix.wav --out renders/inverse_trig_v1/inverse_trig_proof_540p_v1.mp4
"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from film_base import *
import kit
import reverse as R

MODULES = ["sh_hook", "sh_arc", "sh_choice", "sh_zigzag", "sh_slopes", "sh_pi", "sh_next"]
SHOT_DEFS = [
    ("HOOK", lambda: 0.0, None),
    ("ARC", lambda: C("a1") - 2.5, "dissolve"),
    ("CHOICE", lambda: C("k1") - 3.0, "dissolve"),
    ("ZIGZAG", lambda: C("z1") - 3.0, "dissolve"),
    ("SLOPES", lambda: C("s1") - 3.0, "dissolve"),
    ("PI", lambda: C("p1") - 3.0, "dissolve"),
    ("NEXT", lambda: C("x1") - 3.0, "dissolve"),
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
        R.bg(ctx.c, t)
        dx, dy, s = drift(t)
        with kit.cam(ctx, W / 2, H / 2, W / 2 + dx, H / 2 + dy, s):
            for name, alpha in self.active(t):
                with kit.layer(ctx, alpha):
                    DRAW[name](ctx, t)
