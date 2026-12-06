"""This Fraction Fakes π to 6 Decimal Places: film 2 of the map-of-maths series, built on the owner's ElevenLabs
recording (audio/narration_v1.mp3, Dan, Friendly Relaxed, 6 Dec 2026) of the script in script_source.py, with natural
pauses (tools/insert_pauses.py, natural rhythm: 3:20) and a synthesised music bed (tools/make_audio.py).

One world (world.py): the hub's fraction machine and what is inside it. The hook shows 355/113 against π and the
machine jamming; the game chapter opens the machine into the measuring game (five stacked bars: 3, 7, 15, 1, then the
comb of 292) and the continued fraction; the close chapter takes 355/113 round the Earth and to the jam at 52163/16604;
the last chapters play the game on a whole-number fraction (it stops), on a square (it never stops) and hand pi to
Lambert; the next film's five-hour clock closes. Every value is a pure function of t, keyed to the measured word
times; every number on screen is in verify_fraction.py.

Preview:  PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/pi_fraction/film.py --scale 0.5 \\
              --audio projects/pi_fraction/audio/final_mix.wav --out renders/pi_fraction_v1/pi_fraction_proof_540p_v1.mp4
"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from film_base import *
import kit
import atlas as A
import world as Wd

MODULES = ["sh_hook", "sh_game", "sh_close", "sh_never", "sh_next"]
SHOT_DEFS = [
    ("HOOK", lambda: 0.0, None),
    ("GAME", lambda: C.end("h6") + 0.1, "dissolve"),
    ("CLOSE", lambda: C.end("g8") + 0.1, "dissolve"),
    ("NEVER", lambda: C.end("z3") + 0.1, "dissolve"),
    ("NEXT", lambda: C.end("l2") + 0.1, "dissolve"),
]
# chapter bands over the music interludes: (number, title, from, to)
CHAPTERS = [("1", "A measuring game", C.end("h6") + 0.3, C.start("g1") - 0.1),
            ("2", "How close is close?", C.end("g8") + 0.3, C.start("z1") - 0.1),
            ("3", "A game no fraction can win", C.end("z3") + 0.3, C.start("p1") - 0.1),
            ("4", "A size, or a move?", C.end("l2") + 0.3, C.start("x1") - 0.1)]
T_MAP = C("map")
T_HUD_END = C.duration + 1.0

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
NEXT_SLOTS = getattr(sys.modules.get("sh_next"), "T_SLOTS", None)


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
            for num, title, t0, t1 in CHAPTERS:
                A.P.chapter_band(ctx, t, t0, t1, num, title)
            hide0 = NEXT_SLOTS - 0.3 if NEXT_SLOTS else None
            Wd.map_overlay(ctx, t, T_MAP, T_HUD_END, hide0, T_HUD_END + 5 if hide0 else None)
