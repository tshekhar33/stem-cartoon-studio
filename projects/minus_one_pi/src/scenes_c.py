"""Chapters 7-9: the exponent rule breaks, the summary, and the values of (-1)^pi filling the circle
under the call to action (2:02-3:08)."""
from manim import *
import numpy as np

from theme import *
from film import *
from components import value_dot, trail, k_angle
from scenes_b import (half_arc, pi_label, log_principal_row, power_row, land_dot, pi2_label, value_row,
                      reach_seg, height_seg, k_row, k_dot, K_ORDER)

BACK = PI - 4      # ((-1)^pi)^(1/pi) = e^(i (pi^2 - 4 pi) / pi) = e^(i (pi - 4)): -49.2 degrees


def value_top():
    return value_row(r"(-1)^{\pi}", r"\approx", "-0.9027", "-", r"0.4303\,i", n=1)


def rule_struck(n=2):
    r = row(r"(b^{r})^{s}", "=", r"b^{rs}", n=n)
    s = Line(r.get_left() + LEFT * 0.15 + DOWN * 0.05, r.get_right() + RIGHT * 0.15 + UP * 0.05,
             color=RED, stroke_width=4).set_z_index(4)
    return r, s


def nonsense_row():
    m = row(r"\big((-1)^{\pi}\big)^{1/\pi}", r"\ne", r"(-1)^{1}", n=3)
    m[1].set_color(RED)
    return m


def back_dot():
    return value_dot(BACK, RED, 0.09)


def back_label(dot):
    return tex(r"0.654 - 0.757\,i", size=30, color=RED).next_to(dot, DR, 0.08)


class S07Rule(Film):
    """2:02 The familiar rule (b^r)^s = b^(rs) breaks: ((-1)^pi)^(1/pi) is not (-1)^1 = -1."""

    def construct(self):
        w = self.w
        pl = plane()
        q = anchor()
        half, pil, walk = half_arc(), pi_label(), trail(0.0, PI2, TEAL, 7)
        land, lab, reach, height = land_dot(), pi2_label(), reach_seg(), height_seg()
        r1, r2 = log_principal_row(), power_row()
        r3 = value_row(r"\approx", "-0.9027", "-", r"0.4303\,i")
        self.add(pl, q, half, pil, walk, reach, height, land, lab, r1, r2, r3)
        self.stand(PI2)

        v1 = value_top()
        self.go(w("Notice how"), *[FadeOut(m) for m in (r1, r2, half, pil, walk, lab, reach, height)],
                ReplacementTransform(r3, v1), rt=0.6, sfx="swish", gain=FX_MOVE - 2)

        rule, strike = rule_struck()
        self.go(w("b to the power of r"), FadeIn(rule[0], shift=UP * 0.12), rt=0.4, sfx="n2", gain=FX_NOTE)
        self.go(w("equals b to the"), FadeIn(rule[1:], shift=LEFT * 0.1), rt=0.45)
        self.go(w("breaks down."), Create(strike), rt=0.4, sfx="thud", gain=FX_BREAK)

        self.go(w("first compute"), pulse(v1, 1.06), pulse(land, 1.8), rt=0.6)
        real = Line(C + LEFT * (R + 0.55), C + RIGHT * (R + 0.55), color=TEAL, stroke_width=7)
        self.go(w("a real number"), ShowPassingFlash(real, time_width=0.5), rt=0.9)
        bad = nonsense_row()
        self.go(w("raise it to"), FadeIn(bad[0], shift=UP * 0.12), rt=0.4, sfx="n3", gain=FX_NOTE)
        dot = back_dot()
        dlab = back_label(dot)
        self.go(w("you get nonsense."), FadeIn(bad[1:], shift=LEFT * 0.1), FadeIn(dot, scale=2.2), FadeIn(dlab),
                pulse(pl.m1, 2.0), rt=0.5, sfx="thud", gain=FX_BREAK - 2)

        self.go(w("principal value gives"), pulse(land, 1.8), rt=0.5)
        self.go(w("concrete answer,"), Indicate(v1, color=ACTIVE, scale_factor=1.06), rt=0.7,
                sfx="chime", gain=FX_KEY - 3)
        self.go(w("usual exponent"), Indicate(VGroup(rule, strike), color=RED, scale_factor=1.08), rt=0.6)
        self.go(w("negative or"), pulse(pl.m1, 2.0), pulse(pl.m1_label, 1.2), rt=0.5)
        self.go(w("complex territory."), StrokePulse(pl.circle, TEAL, factor=1.6), rt=0.7)
        self.finish()


class S08Summary(Film):
    """2:26 The weirdness comes from the many logarithms of -1 and the choice of the principal one."""

    def construct(self):
        w = self.w
        pl = plane()
        q = anchor()
        land = land_dot()
        v1 = value_top()
        rule, strike = rule_struck()
        bad = nonsense_row()
        dot = back_dot()
        dlab = back_label(dot)
        self.add(pl, q, land, v1, rule, strike, bad, dot, dlab)
        self.stand(PI2)

        self.retire(w("So the weirdness"), v1, rule, strike, bad, dot, dlab, rt=0.4)
        self.go(w("minus one to the power", after=147.0), pulse(q, 1.12), rt=0.6)

        s1 = k_row(n=1)
        others = [k_dot(k) for k in K_ORDER if k != 0]
        self.go(w("comes straight"), FadeIn(s1, shift=UP * 0.12), rt=0.45, sfx="n1", gain=FX_NOTE)
        t0 = w("multivalued nature")
        for i, t in enumerate(stagger(t0, len(others), 1.0, 0.3)):
            self.sfx(t, f"t{i + 1}", FX_TICK)
        self.go(t0, LaggedStart(*[FadeIn(d, scale=2.2) for d in others], lag_ratio=0.3), rt=1.0)
        self.go(w("necessity"), pulse(land, 1.8), rt=0.5)

        s2 = log_principal_row(n=2)
        self.go(w("principal value.", after=154.0), FadeIn(s2, shift=UP * 0.12),
                *[d.animate.set_fill(GHOST) for d in others], pulse(land, 1.8), rt=0.6, sfx="bell1", gain=FX_KEY)

        self.go(w("mystery"), pulse(q, 1.1), rt=0.6)
        self.go(w("well-established"), Indicate(VGroup(s1, s2), color=ACTIVE, scale_factor=1.05), rt=0.7)
        self.go(w("exponentiation works"), pulse(q, 1.1), rt=0.6)
        self.go(w("complex plane,", after=160.0), StrokePulse(pl.circle, TEAL, factor=2.2), rt=0.8)
        r3, strike3 = rule_struck(n=3)
        self.go(w("algebraic rules"), FadeIn(r3, shift=UP * 0.12), rt=0.4, sfx="n3", gain=FX_NOTE)
        self.go(self.now, Create(strike3), rt=0.35, sfx="thud", gain=FX_BREAK - 4)
        self.finish()


class Cloud(VGroup):
    """More values of (-1)^pi (k = 4, -5, 5, -6, ...) arrive on the rim at a steady rate, each fading in;
    it runs on the chapter clock, so it keeps going under every other animation."""

    def __init__(self, t0, start, every=0.25, k_from=4, n_pairs=84, fade=0.45, opacity=0.8):
        super().__init__()
        self.t = t0
        self.fade, self.opacity = fade, opacity
        self.pending = []
        for j in range(n_pairs):
            for i, k in enumerate((k_from + j, -(k_from + j) - 1)):
                self.pending.append((start + every * j + every / 2 * i, k))
        self.live = []
        self.add_updater(lambda m, dt: m._tick(dt))

    def _tick(self, dt):
        self.t += dt
        while self.pending and self.pending[0][0] <= self.t + 1e-6:
            ts, k = self.pending.pop(0)
            d = value_dot(k_angle(k), VIOLET, 0.045, z=4).set_fill(opacity=0).set_stroke(width=0)
            self.add(d)
            self.live.append((ts, d))
        for ts, d in self.live:
            d.set_fill(opacity=self.opacity * min(1.0, (self.t - ts) / self.fade))


class S09Oddity(Film):
    """2:46 The call to action; under it the values of (-1)^pi keep arriving: no two are equal and none of
    them is real. Delta waves, then walks a lap round them through the end-screen tail."""

    def construct(self):
        w = self.w
        pl = plane()
        q = anchor()
        land = land_dot()
        others = VGroup(*[k_dot(k).set_fill(GHOST) for k in K_ORDER if k != 0])
        s1, s2 = k_row(n=1), log_principal_row(n=2)
        r3, strike3 = rule_struck(n=3)
        self.add(pl, q, others, land, s1, s2, r3, strike3)
        self.stand(PI2)

        self.retire(w("If this sparked"), s1, s2, r3, strike3, rt=0.4)
        cloud = Cloud(self.START, w("If this sparked") + 0.5)
        self.add(cloud)

        o1 = row(r"(-1)^{\pi}", "=", r"e^{\,i\pi^2(2k+1)}", n=1)
        o1[2][1:].set_color(TEAL)
        o1[2][5].set_color(VIOLET)
        self.go(w("drop a comment"), FadeIn(o1, shift=UP * 0.12), rt=0.45, sfx="n1", gain=FX_NOTE)
        o2 = txt("no two of them are equal", 32).move_to(row_pos(2))
        self.go(w("mathematical oddity,"), FadeIn(o2, shift=UP * 0.12), rt=0.45, sfx="n2", gain=FX_NOTE)
        o3 = txt("none of them is real", 32).move_to(row_pos(3))
        self.go(w("and don't forget"), FadeIn(o3, shift=UP * 0.12), rt=0.45, sfx="n3", gain=FX_NOTE)

        self.wave(w("hit subscribe"), 2.2)
        self.walk_to(w("concepts.") + 0.9, PI2 + TAU, 9.0)
        self.wave(self.now + 0.1, self.END - self.now - 0.3)
        self.finish()
