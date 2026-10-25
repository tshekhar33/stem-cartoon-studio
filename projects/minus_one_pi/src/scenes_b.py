"""Chapters 5-6: every integer k gives a value of (-1)^pi; the principal branch walks pi half-turns
(1:01-2:02)."""
from manim import *
import numpy as np

from theme import *
from film import *
from components import value_dot, arc_mob, trail, k_angle, rim_delta

# ---- the principal value's objects (S06 builds them; S07 opens on them) ---------------------------
def half_arc():
    return arc_mob(0, PI, TEAL, width=10)


def pi_label():
    return tex(r"\pi", size=40, color=TEAL).move_to(P(PI / 2 + 0.38, R - 0.75))


def log_principal_row(n=1):
    m = row(r"\mathrm{Log}(-1)", "=", r"i\pi", n=n)
    m[0][0:3].set_color(TEAL)
    m[2].set_color(TEAL)
    return m


def power_row():
    m = row(r"(-1)^{\pi}", "=", r"e^{\,\pi\cdot i\pi}", "=", r"e^{\,i\pi^2}", n=2)
    m[2][1:].set_color(TEAL)
    m[4][1:].set_color(TEAL)
    return m


def land_dot():
    return value_dot(PI2, TEAL, 0.1)


def pi2_label():
    return tex(r"\pi^2 \approx 9.87", size=34, color=TEAL).move_to(P(np.radians(232), 1.45))


def value_row(*parts, n=3):
    m = row(*parts, n=n)
    paint(m, COS, (len(parts) - 3, None))
    paint(m, SIN, (len(parts) - 1, None))
    return m


def reach_seg():
    return DashedLine(C, C + RIGHT * R * np.cos(PI2), color=COS, stroke_width=6, dash_length=0.12).set_z_index(3)


def height_seg():
    return Line(C + RIGHT * R * np.cos(PI2), P(PI2), color=SIN, stroke_width=6).set_z_index(3)


K_ORDER = (0, 1, -1, 2, -2, 3, -3)
K_LABELLED = (0, 1, -1, 2, -2)


def k_row(n=2):
    """log(-1) = i(pi + 2k pi), with k in violet."""
    m = row(r"\log(-1)", "=", r"i(\pi + 2k\pi)", n=n)
    m[2].set_color(TEAL)
    m[2][5].set_color(VIOLET)
    return m


def family_row():
    """(-1)^pi = e^(pi i (pi + 2k pi)), with k in violet."""
    m = row(r"(-1)^{\pi}", "=", r"e^{\,\pi\, i(\pi + 2k\pi)}", n=3)
    m[2][2:10].set_color(TEAL)
    m[2][7].set_color(VIOLET)
    return m


def k_dot(k, r=0.08, color=VIOLET):
    return value_dot(k_angle(k), color, r)


def k_label(k):
    """k = ... beside its value, outward from the rim (k = 1 sits low, so its label goes inside the
    circle to stay above the safe bottom)."""
    a = k_angle(k)
    m = tex(f"k={k}".replace("-", "{-}"), size=28, color=VIOLET)
    out = np.array([np.cos(a), np.sin(a), 0.0])
    if k == 1:
        return m.move_to(P(a, R - 0.5) + LEFT * 0.3)
    return m.next_to(P(a), out, buff=0.16)


class S05Family(Film):
    """1:01 log(-1) = i(pi + 2k pi) for any integer k; each k gives a different value of (-1)^pi."""

    def construct(self):
        w = self.w
        pl = plane()
        q = anchor()
        laps = lap_trails(3)
        r1 = row(r"a^{b}", "=", r"e^{\,b\log a}", n=1)
        r1[2][2:5].set_color(TEAL)
        r2 = log_row()
        r3 = row(r"(-1)^{\pi}", "=", r"e^{\,\pi\log(-1)}", n=3)
        r3[2][2:9].set_color(TEAL)
        self.add(pl, q, laps, r1, r2, r3)
        self.stand(0.0)

        self.go(w("multivaluedness"), pulse(r3, 1.06), rt=0.6)
        self.go(w("minus one has"), pulse(pl.m1, 1.8), pulse(pl.m1_label, 1.15), rt=0.6)
        self.go(w("infinitely many complex"), pulse(r2, 1.06), rt=0.6, sfx="n1", gain=FX_NOTE)
        self.go(w("integer k,"), StrokePulse(laps, VIOLET, factor=1.8), rt=0.8, sfx="t2", gain=FX_TICK)
        r2b = k_row()
        self.go(w("i pi plus two"), ReplacementTransform(r2, r2b), rt=1.0, sfx="n2", gain=FX_NOTE)
        self.go(w("plug that into"), pulse(r2b, 1.06), rt=0.5)
        self.go(w("definition"), pulse(r1, 1.1), rt=0.5)
        self.go(w("b equals e", after=75.0), Indicate(r1[0], color=TEAL, scale_factor=1.15), rt=0.5)
        self.go(w("times log a,"), Indicate(r1[2], color=TEAL, scale_factor=1.1), rt=0.5)
        self.go(w("minus one to the power", after=79.0), Indicate(r3[0], color=TEAL, scale_factor=1.12), rt=0.6)
        r3b = family_row()
        self.go(w("equals e to the power of pi times", after=80.0), ReplacementTransform(r3, r3b), rt=1.2,
                sfx="n3", gain=FX_NOTE)
        self.go(w("plus two k pi.", after=84.0), Indicate(r3b[2][7], color=VIOLET, scale_factor=1.6), rt=0.6)

        # each k lands somewhere else on the circle
        self.go(w("Each k"), FadeOut(laps), FadeOut(r1), rt=0.4)
        dots = {k: k_dot(k) for k in K_ORDER}
        labels = {k: k_label(k) for k in K_LABELLED}
        t = self.now + 0.05
        for i, k in enumerate(K_ORDER):
            anims = [FadeIn(dots[k], scale=2.2)]
            if k in labels:
                anims.append(FadeIn(labels[k]))
            self.go(t + 0.3 * i, *anims, rt=0.28, sfx=f"t{i + 1}", gain=FX_TICK)

        many = VGroup(*[k_dot(k, r=0.05).set_fill(opacity=0.75) for j in range(4, 61) for k in (j, -j - 1)])
        self.go(w("without further"), LaggedStart(*[FadeIn(d, scale=1.6) for d in many], lag_ratio=0.03),
                rt=2.6, sfx="sparkle", gain=FX_NOTE)

        self.go(w("It's only"), FadeOut(VGroup(*labels.values())), rt=0.35)
        others = VGroup(*[dots[k] for k in K_ORDER if k != 0], *many)
        self.go(w("particular branch"), others.animate.set_fill(GHOST), Indicate(r2b[2][5], color=VIOLET, scale_factor=1.5),
                Indicate(r3b[2][7], color=VIOLET, scale_factor=1.5), rt=0.7)
        self.go(w("pin down"), dots[0].animate.set_fill(TEAL).scale(1.3), rt=0.5, sfx="bell1", gain=FX_KEY)
        self.go(w("single value."), pulse(dots[0], 1.8), rt=0.5)
        self.retire(self.END - 0.4, others, dots[0], r2b, r3b, rt=0.35)
        self.finish()


class S06Principal(Film):
    """1:38 The principal branch: Log(-1) = i pi, so (-1)^pi = e^(pi * i pi) = e^(i pi^2): Delta walks pi
    half-turns, a distance of pi^2, and lands on cos pi^2 + i sin pi^2 = -0.9027 - 0.4303 i.

    In the recording, the line after "becomes e to the power of pi times i pi" was wrong (it said
    e^(-pi^2) (cos 0 + i sin 0)); tools/edit_voice.py cut it, and this chapter shows the right step
    without narration in the 3.3 s left in its place."""

    def construct(self):
        w = self.w
        pl = plane()
        q = anchor()
        self.add(pl, q)
        self.stand(0.0)

        half = half_arc()
        self.go(w("principal branch"), Create(half), rt=0.9, sfx="swish", gain=FX_MOVE)
        pil = pi_label()
        self.go(self.now, FadeIn(pil), rt=0.3)

        r1 = log_principal_row()
        self.go(w("Log minus one"), FadeIn(r1[0], shift=UP * 0.12), rt=0.4, sfx="n1", gain=FX_NOTE)
        self.go(w("equals i pi.", after=104.0), FadeIn(r1[1:], shift=LEFT * 0.1), StrokePulse(half, TEAL, 1.6),
                rt=0.5, sfx="n2", gain=FX_NOTE)
        self.go(w("that convention,"), Indicate(r1, color=TEAL, scale_factor=1.06), rt=0.6)

        r2 = power_row()
        self.go(w("minus one to the power", after=106.5), FadeIn(r2[0], shift=UP * 0.12), rt=0.4)
        self.go(w("e to the power of pi times", after=108.5), FadeIn(r2[1:3], shift=LEFT * 0.1), rt=0.5,
                sfx="n3", gain=FX_NOTE)

        # pi half-turns: Delta walks pi times as far as the half-turn to -1
        # (the row's second half lands mid-walk, in the silence after "...times i pi")
        t_walk = w("times i pi,", after=110.0)
        silence = w("i pi,", after=110.5, end=True) + 0.1
        self.walk_to(t_walk, PI2, 3.8, trail_from=0.0, ticks=(PI, TAU, 3 * PI),
                     during=[(silence, [FadeIn(r2[3:], shift=LEFT * 0.1)], 0.5)])
        land = land_dot()
        lab = pi2_label()
        self.go(self.now, FadeIn(land, scale=2.2), FadeIn(lab), rt=0.4, sfx="bell2", gain=FX_KEY)

        r3a = value_row("=", r"\cos\pi^2", "+", r"i\sin\pi^2")
        self.go(self.now, FadeIn(r3a, shift=UP * 0.12), rt=0.4, sfx="n4", gain=FX_NOTE)

        reach = reach_seg()
        r3b = value_row(r"\approx", "-0.9027", "+", r"i\sin\pi^2")
        self.go(w("minus zero point nine"), Create(reach), ReplacementTransform(r3a, r3b), rt=0.6,
                sfx="k1", gain=FX_TICK)
        height = height_seg()
        r3c = value_row(r"\approx", "-0.9027", "-", r"0.4303\,i")
        self.go(w("minus zero point four"), Create(height), ReplacementTransform(r3b, r3c), rt=0.6,
                sfx="k2", gain=FX_TICK)
        self.go(w("three i.", after=120.0), pulse(r3c, 1.08), pulse(land, 1.8), rt=0.6, sfx="chime", gain=FX_KEY - 2)
        self.finish()
