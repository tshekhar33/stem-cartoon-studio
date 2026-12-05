"""Walk a Circle in This City and π Comes Out as 4: film 1 of the map-of-maths series, built on the owner's ElevenLabs
recording (audio/narration_v1.mp3, Dan, Friendly Relaxed, 5 Dec 2026) of the script in script_source.py, with natural
pauses (tools/insert_pauses.py) and a synthesised music bed (tools/make_audio.py).

One world (world.py): the hub's grid city seen from above at a slant. The hook walks its diamond; the city chapter
builds it from a plain plane (a circle is a rule, distance is a rule too); the rules chapter turns it into a
chessboard (the king's square), slides between the rules (pi falls to 3.14159 at straight lines and climbs back), lays
triangle streets (the hexagon, pi = 3) and drops Gołąb's 2,000 random rules into the range from 3 to 4; the round
chapter turns the shapes; the last chapter runs the digits on. Every value is a pure function of t, keyed to the
measured word times; every number on screen is in verify_city.py.

Preview:  PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/pi_city/film.py --scale 0.5 \\
              --audio projects/pi_city/audio/final_mix.wav --out renders/pi_city_v1/pi_city_proof_540p_v1.mp4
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

MODULES = ["sh_hook", "sh_city", "sh_rules", "sh_round", "sh_next"]
SHOT_DEFS = [
    ("HOOK", lambda: 0.0, None),
    ("CITY", lambda: C.end("h7") + 0.1, "dissolve"),
    ("RULES", lambda: C.end("c7") + 0.1, "dissolve"),
    ("ROUND", lambda: C.end("r7") + 0.1, "dissolve"),
    ("NEXT", lambda: C.end("o5") + 0.1, "dissolve"),
]
# chapter bands over the music interludes: (number, title, from, to)
CHAPTERS = [("1", "A circle is a rule", C.end("h7") + 0.3, C.start("c1") - 0.1),
            ("2", "Every rule, its own π", C.end("c7") + 0.3, C.start("r1") - 0.1),
            ("3", "The only round one", C.end("r7") + 0.3, C.start("o1") - 0.1),
            ("4", "Can you write it down?", C.end("o5") + 0.3, C.start("x1") - 0.1)]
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
