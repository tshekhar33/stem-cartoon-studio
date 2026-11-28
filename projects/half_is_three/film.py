"""1/2 = 3 (And It's Not A Trick): the film, built on the owner's ElevenLabs recording (audio/narration_v1.mp3, voice
Dan, Friendly Relaxed) of YouTube Studio's chosen script, word for word (package 4, the outline from hook version 2;
Studio's last beat was not recorded, so the film ends on p4's question), with natural pauses (tools/insert_pauses.py)
and a synthesised music bed (tools/make_audio.py).

"The Lily-Pad Clock" (pond.py): a night pond with numbered lily pads in a ring; one hop is one step, and after the
last pad the path returns to 0. Pip hops the arithmetic: by ones to add, by twos to multiply by two, round and round
when no hop lands on 1. Every value is a pure function of t, keyed to measured word times; every number on screen
comes from tools/verify_math.py.

Preview:  PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/half_is_three/film.py --scale 0.5 \\
              --audio projects/half_is_three/audio/final_mix.wav --out renders/half_is_three_v1/half_is_three_proof_540p_v1.mp4
"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from film_base import *
import kit
import pond as R

MODULES = ["sh_hook", "sh_clock", "sh_half", "sh_six", "sh_answer"]
SHOT_DEFS = [
    ("HOOK", lambda: 0.0, None),
    ("CLOCK", lambda: C.end("h6") + 0.05, "dissolve"),
    ("HALF", lambda: C.end("k11") + 0.05, "dissolve"),
    ("SIX", lambda: C.end("d13") + 0.05, "dissolve"),
    ("ANSWER", lambda: C.end("s9") + 0.05, "dissolve"),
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
