"""The Moon Is Falling - the film, built on the user's recorded narration (audio/narration_upload_1.mp3).

One continuous Night Lab world: a sequence of shots joined by camera pans (no hard cuts). Every animated value is a
pure function of absolute time t, keyed to measured word times in audio/timing.json."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from film_base import *
import nl
import kit
import sh_hook, sh_strobe, sh_weight, sh_orbit, sh_moon, sh_end

SHOTS = [
    ("MOON_OPEN", 0.0, None),
    ("BENCH", C("smaller") - 0.55, "rise"),
    ("PROMISE", C("fact") - 0.45, "pan"),
    ("STROBE", C("freeze") - 0.6, "pan"),
    ("WALL", C("numbers") - 0.55, "pan"),
    ("HEAVY", C("weigh") - 0.6, "pan"),
    ("VACUUM", C("noair") - 0.5, "pan"),
    ("FMA", C("pull2") - 0.5, "pan"),
    ("THROW", C("goback") - 0.6, "pan"),
    ("ORBIT", C("falling") - 0.5, "zoom"),
    ("ISS_IN", C("float") - 0.45, "zoom"),
    ("MOONSYS", C("brings") - 0.6, "pan"),
    ("DIVIDE", C("ground5") - 0.55, "pan"),
    ("GEOM", C("check") - 0.55, "pan"),
    ("FOOTNOTE", C("footnote") - 0.55, "pan"),
    ("RECAP", C("chapter") - 0.6, "pan"),
    ("BOOKEND", C("fallingnow") - 0.55, "dissolve"),
    ("SQUARE", C("distances") - 0.55, "pan"),
    ("ENDCARD", C.end("e6") + 0.55, "dissolve"),
]
TR = 0.85          # transition length (s); a transition runs [start - 0.3, start + 0.55]

DRAW = {}
for mod in (sh_hook, sh_strobe, sh_weight, sh_orbit, sh_moon, sh_end):
    for name in dir(mod):
        if name.startswith("draw_"):
            DRAW[name[5:]] = getattr(mod, name)


def drift(t):
    """rostrum float: keeps every hold alive (freezedetect), never noticeable as a move."""
    return (7.0 * math.sin(2 * math.pi * t / 8.3) + 2.0 * math.sin(2 * math.pi * t / 3.1),
            5.0 * math.sin(2 * math.pi * t / 6.7 + 1.0) + 1.5 * math.sin(2 * math.pi * t / 2.7),
            1.010 + 0.006 * math.sin(2 * math.pi * t / 10.9))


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
        """[(shot, kind, u)] with u = transition progress (None when settled)."""
        idx = 0
        for i, (name, ts, kind) in enumerate(SHOTS):
            if t >= ts - 0.3:
                idx = i
        name, ts, kind = SHOTS[idx]
        if idx > 0 and t < ts - 0.3 + TR:
            u = in_out_cubic(clamp((t - (ts - 0.3)) / TR))
            return [(SHOTS[idx - 1][0], kind, -u), (name, kind, 1 - u)], idx - 1 + u
        return [(name, None, 0.0)], float(idx)

    def draw(self, ctx, t):
        c = ctx.c
        nl.draw_bg(ctx)
        shots, prog = self.active(t)
        dx, dy, s = drift(t)
        c.save(); c.translate(W / 2 + dx, H / 2 + dy); c.scale(s, s); c.translate(-W / 2, -H / 2)
        nl.dot_grid(c, cam_x=prog * W * 0.35 + 9.0 * t, cam_y=-4.0 * t, a=1.0)
        for name, kind, off in shots:
            fn = DRAW.get(name)
            c.save()
            alpha = 1.0
            if kind == "pan":
                c.translate(off * W, 0)
            elif kind == "rise":                 # camera descends: old shot leaves upward, new rises from below
                c.translate(0, off * H)
            elif kind == "zoom":
                k = 1.0 + 0.6 * (-off if off < 0 else off * 0.0)
                if off < 0:                      # outgoing: push in and fade
                    k = 1.0 + 1.2 * (-off); alpha = 1.0 + off
                else:                            # incoming: settle from slightly large
                    k = 1.0 + 0.25 * off; alpha = 1.0 - off
                c.translate(W / 2, H / 2); c.scale(k, k); c.translate(-W / 2, -H / 2)
            elif kind == "dissolve":
                alpha = 1.0 + off if off < 0 else 1.0 - off
            if alpha < 0.999:
                c.saveLayerAlpha(None, int(255 * clamp(alpha)))
            if fn:
                fn(ctx, t)
            else:
                nl.text(c, name, W / 2, H / 2, "sans_sb", 64, nl.GREY, 0.8, "c")
            if alpha < 0.999:
                c.restore()
            c.restore()
        c.restore()
