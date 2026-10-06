"""42 Folds to the Moon — the film. One continuous paper world: each act is a page of the desk, and the camera pans
from page to page at act turns. Every animated value is a pure function of absolute time t, keyed to measured
narration cues (audio/timing.json)."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from film_base import *
from pw import *
from sc_hook import HookMixin
from sc_ch1 import Ch1Mixin
from sc_ch2 import Ch2Mixin
from sc_ch3 import Ch3Mixin
from sc_ch4 import Ch4Mixin
from sc_ch5 import Ch5Mixin
from sc_end import EndMixin

ACTS = ["HOOK", "CH1", "CH2", "CH3", "CH4", "CH5", "END"]
PAN = 1.15                                  # seconds per page turn


class Film(HookMixin, Ch1Mixin, Ch2Mixin, Ch3Mixin, Ch4Mixin, Ch5Mixin, EndMixin):
    fps = 30

    def __init__(self, scale=1.0):
        self.scale = scale
        self.duration = C.duration
        ab = {a: (s, e) for a, s, e in act_bounds()}
        # page-turn windows centred just before each act's first word
        self.turns = [(ACTS[i], ACTS[i + 1], ab[ACTS[i + 1]][0] - 0.55) for i in range(len(ACTS) - 1)]

    def blur_samples(self, t): return [(0.0, 1.0)]
    def bloom(self, t): return (0.0, 0.0)
    def post_params(self, t): return dict(grain=0.006, chroma=0.0, vignette=0.55)

    def pages(self, t):
        """[(act, x_offset)] visible at t."""
        cur = ACTS[0]
        for a, b, tc in self.turns:
            if t < tc: return [(cur, 0.0)]
            if t < tc + PAN:
                u = in_out_cubic((t - tc) / PAN)
                return [(a, -W * u), (b, W * (1 - u))]
            cur = b
        return [(cur, 0.0)]

    def draw(self, ctx, t):
        import pw as _pw
        _pw.REG["list"] = ctx.bounds
        draw_stage(ctx, t, float_=True)
        dx, dy, s = drift(t)
        ctx.c.save(); ctx.c.translate(W / 2 + dx, H / 2 + dy); ctx.c.scale(s, s); ctx.c.translate(-W / 2, -H / 2)
        for act, off in self.pages(t):
            fn = getattr(self, "draw_" + act, None)
            ctx.c.save(); ctx.c.translate(off, 0)
            if fn: fn(ctx, t)
            else: self.draw_placeholder(ctx, t, act)
            ctx.c.restore()
        ctx.c.restore()

    def draw_placeholder(self, ctx, t, act):
        c = ctx.c
        card(c, 560, 380, 800, 260, 1.0, lift=0.3)
        eyebrow(c, "in production", 960, 470)
        text(c, act, 960, 560, "ch_b", 72, INK, 1.0, "c")
