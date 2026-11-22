"""The $1M Riemann Trap: Solved at Last?: the film, built on the owner's ElevenLabs recording (audio/narration_v1.mp3,
voice Dan) of YouTube Studio's chosen script, word for word (hook version 2 and its outline), stretched to 3:15 with
pauses and a synthesised music bed (tools/insert_pauses.py, tools/make_audio.py).

"The Proof Room" (proofroom.py): the cover's ink-navy board, Lean text drifting, one 1914-2026 progress bar that
returns, white for counts, yellow for what the voice names, green for proved, dashed yellow for claimed, red only for
the hypothetical off-line zero. Every number on screen comes from tools/verify_math.py, research/rh_numbers.json and
data/rh_film.json (mpmath: the zeros, the waves of Riemann's formula, |zeta| on the strip). Studio's beats are the
storyboard (design/STORYBOARD.md). Every value is a pure function of t, keyed to measured word times.

Preview:  PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/riemann_hypothesis/film.py --scale 0.5 \\
              --audio projects/riemann_hypothesis/audio/final_mix.wav --out renders/riemann_v1/riemann_proof_540p_v1.mp4
"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from film_base import *
import kit
import proofroom as R

MODULES = ["sh_hook", "sh_wobble", "sh_euler", "sh_line", "sh_close"]
SHOT_DEFS = [
    ("HOOK", lambda: 0.0, None),
    ("WOBBLE", lambda: C("w1") - 3.0, "dissolve"),
    ("EULER", lambda: C("e1") - 3.0, "dissolve"),
    ("LINE", lambda: C("n1") - 3.0, "dissolve"),
    ("CLOSE", lambda: C("c1") - 3.0, "dissolve"),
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
