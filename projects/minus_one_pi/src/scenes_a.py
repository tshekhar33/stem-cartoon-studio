"""Chapters 1-4: the question, powers as we know them, the negative base, the many logarithms of -1
(0:00-1:01)."""
from manim import *
import numpy as np

from theme import *
from film import *
from components import circle_mob, re_axis, im_axis, axis_labels, value_dot, rim_delta, trail, arc_mob

HOOK_POS = np.array([0, 0.35, 0])
TOP_POS = np.array([0, 2.75, 0])


def hook_question():
    """(-1)^pi = ? at hook size, centred."""
    q = tex(r"(-1)^{\pi}", size=150)
    eq = tex("=", size=120)
    mark = tex("?", size=150, color=TEAL)
    g = VGroup(q, eq, mark).arrange(RIGHT, buff=0.4).move_to(HOOK_POS)
    return g


def top_anchor():
    return tex(r"(-1)^{\pi}", size=64).move_to(TOP_POS)


def rule_row(size=64):
    return tex(r"(b^{r})^{s}", "=", r"b^{rs}", size=size)


class S01Hook(Film):
    """0:00 "I'm going to try and figure out why minus one to the power of pi is so much weirder than
    you might think." The hook shows only what the voice says."""

    def construct(self):
        w = self.w
        g = hook_question()
        q, eq, mark = g
        home = q.get_center()
        q.move_to(HOOK_POS).scale(0.94)
        self.add(q)
        # a slow push-in from frame zero, so the frame is never still while the voice starts
        self.go(0.0, q.animate.scale(1 / 0.94), rt=2.4, rate_func=smooth)
        self.go(w("minus one to the"), pulse(q, 1.06), rt=0.7, sfx="n1", gain=FX_NOTE)
        self.go(w("weirder"), q.animate.move_to(home), FadeIn(eq), FadeIn(mark, scale=1.4), rt=0.6,
                sfx="n3", gain=FX_NOTE)
        self.finish()


class S02Powers(Film):
    """0:07 Powers with a positive base behave nicely; the rule we expect to hold."""

    def construct(self):
        w = self.w
        g = hook_question()
        q, eq, mark = g
        self.add(g)
        top = top_anchor()
        self.go(w("Exponentiation"), Transform(q, top), FadeOut(eq), FadeOut(mark), rt=1.1,
                sfx="swish", gain=FX_MOVE)
        self.go(w("for granted."), pulse(q, 1.08), rt=0.6)

        ra = tex(r"b^{n}", "=", r"\underbrace{b\cdot b\cdots b}_{n\ \text{times}}", size=56).move_to([0, 1.25, 0])
        pos = tex(r"b > 0", size=44, color=ACTIVE).next_to(ra, RIGHT, 0.7)
        ok = check_mark(44).next_to(pos, RIGHT, 0.25)
        VGroup(ra, pos, ok).shift(RIGHT * -VGroup(ra, pos, ok).get_center()[0])
        self.go(w("Multiply a base"), FadeIn(ra, shift=UP * 0.15), rt=0.5, sfx="n1", gain=FX_NOTE)
        self.go(w("number of times,"), Indicate(ra[2], color=TEAL, scale_factor=1.06), rt=0.6)
        self.go(w("positive,"), FadeIn(pos, shift=LEFT * 0.15), rt=0.4, sfx="n2", gain=FX_NOTE)
        self.go(w("nicely."), FadeIn(ok, scale=1.3), rt=0.35, sfx="chime", gain=FX_KEY - 3)

        rb = tex(r"2^{3}", "=", r"2\cdot 2\cdot 2", size=56).move_to([0, -0.15, 0])
        self.go(w("two cubed"), FadeIn(rb[0], shift=UP * 0.15), rt=0.4, sfx="n3", gain=FX_NOTE)
        self.go(w("two times two"), FadeIn(rb[1:], shift=LEFT * 0.1), rt=0.5)
        rc = tex(r"5^{1/2}", "=", r"\sqrt{5}", size=56).move_to([0, -1.45, 0])
        self.go(w("five to the half"), FadeIn(rc[0], shift=UP * 0.15), rt=0.4, sfx="n4", gain=FX_NOTE)
        self.go(w("square root of five"), FadeIn(rc[1:], shift=LEFT * 0.1), rt=0.5)

        rule = rule_row().move_to([0, 0.25, 0])
        self.go(w("and we expect"), FadeOut(VGroup(ra, pos, ok, rb, rc)), rt=0.4)
        self.go(w("rules"), FadeIn(rule, shift=UP * 0.15), rt=0.35, sfx="n5", gain=FX_NOTE)
        tick = check_mark(56).next_to(rule, RIGHT, 0.35)
        self.go(w("hold without"), FadeIn(tick, scale=1.3), rt=0.4, sfx="chime", gain=FX_KEY - 3)
        self.finish()


class S03Negative(Film):
    """0:26 "But as soon as the base goes negative, the intuition starts to wobble, and the math gets a
    lot more interesting." The real line, the base sliding to -1, then the complex plane."""

    def construct(self):
        w = self.w
        q = top_anchor()
        rule = rule_row().move_to([0, 0.25, 0])
        tick = check_mark(56).next_to(rule, RIGHT, 0.35)
        self.add(q, rule, tick)
        self.go(w("But as soon"), FadeOut(rule), FadeOut(tick), Transform(q, anchor()), rt=0.6,
                sfx="swish", gain=FX_MOVE)

        pl = plane()
        base = value_dot(0.0, TEAL, 0.075)
        self.go(self.now + 0.02, Create(pl.re), FadeIn(base, scale=1.5), rt=0.5, sfx="n1", gain=FX_NOTE)
        self.go(w("negative,"), base.animate.move_to(P(PI)).set_fill(INK), rt=0.8, rate_func=smooth,
                sfx="swish", gain=FX_MOVE - 2)
        self.go(self.now, FadeIn(pl.m1_label, shift=DOWN * 0.1), rt=0.3, sfx="k1", gain=FX_TICK)

        # the intuition wobbles: the base shakes on its spot and settles
        u = ValueTracker(0.0)
        p0 = P(PI)
        base.add_updater(lambda m: m.move_to(p0 + UP * 0.16 * np.sin(4 * TAU * u.get_value())
                                             * (1 - u.get_value()) ** 1.5))
        self.add(u)
        self.go(w("to wobble,"), u.animate.set_value(1.0), rt=0.8, rate_func=linear)
        base.clear_updaters()
        base.move_to(p0)
        self.remove(u)

        draw = Arc(radius=R, start_angle=PI, angle=-TAU, arc_center=C, color=INK, stroke_width=4.5)
        self.go(w("the math gets"), Create(pl.im), rt=0.45)
        self.go(w("gets a lot"), Create(draw), rt=1.0, rate_func=smooth, sfx="whoosh", gain=FX_MOVE)
        self.go(self.now + 0.05, FadeIn(pl.labels), FadeIn(rim_delta(0.0)), rt=0.45, sfx="pop", gain=FX_NOTE)
        self.finish()


class S04Branches(Film):
    """0:33 Exponentiation runs through the logarithm, and -1 is reached by walking pi, 3 pi, 5 pi ...
    round the circle: its logarithm is not unique, so (-1)^pi is a family of values."""

    def construct(self):
        w = self.w
        pl = plane()
        q = anchor()
        self.add(pl, q)
        self.stand(0.0)

        self.go(w("complex numbers,"), StrokePulse(pl.circle, TEAL, factor=2.2), rt=0.8)
        neg = Line(C, C + LEFT * (R + 0.55), color=INK, stroke_width=7)
        self.go(w("non-positive real"), ShowPassingFlash(neg, time_width=0.6), rt=0.9)
        self.go(w("minus one to a"), pulse(pl.m1, 1.8), pulse(pl.m1_label, 1.15), rt=0.6, sfx="n1",
                gain=FX_NOTE)
        self.go(w("real exponent"), Indicate(q[0][4], color=TEAL, scale_factor=1.3), rt=0.6)
        self.go(w("single-valued"), pulse(q, 1.1), rt=0.6)

        r1 = row(r"a^{b}", "=", r"e^{\,b\log a}", n=1)
        r1[2][2:5].set_color(TEAL)
        self.go(w("exponentiation relies"), FadeIn(r1[0:2], shift=UP * 0.12), rt=0.4, sfx="n2", gain=FX_NOTE)
        self.go(w("logarithm,"), FadeIn(r1[2], shift=LEFT * 0.12), rt=0.45)

        # the walks from 1 to -1: pi, then a full lap more, then another
        r2 = log_row()
        pen = value_dot(0.0, TEAL, 0.07)
        laps = lap_trails(3)
        ends = [(0, PI), (PI, 3 * PI), (3 * PI, 5 * PI)]

        def pen_walk(t, k, rt):
            a0, a1 = ends[k]
            s = ValueTracker(a0)
            from components import trail_r
            pen.add_updater(lambda m: m.move_to(C + trail_r(s.get_value()) * np.array(
                [np.cos(s.get_value()), np.sin(s.get_value()), 0])))
            col, wd = laps[k].get_stroke_color(), laps[k].get_stroke_width()
            op = laps[k].get_stroke_opacity()
            grow = always_redraw(lambda: trail(a0, s.get_value(), col, wd).set_stroke(opacity=op))
            self.add(s)
            self.snap(t, grow)
            self.go(t, s.animate.set_value(a1), rt=rt, rate_func=smooth, sfx="swish", gain=FX_MOVE - 2)
            pen.clear_updaters()
            self.snap(self.now, laps[k], remove=[grow, s])

        self.go(w("the logarithm of a"), FadeIn(pen, scale=1.5), rt=0.25)
        pen_walk(self.now, 0, 1.3)
        self.go(self.now, FadeIn(r2[0:3], shift=UP * 0.12), rt=0.4, sfx="n3", gain=FX_NOTE)
        pen_walk(w("unique in the"), 1, 2.3)
        self.go(self.now, FadeIn(r2[3], shift=LEFT * 0.1), rt=0.35, sfx="n4", gain=FX_NOTE)
        pen_walk(w("complex logarithm can"), 2, 1.5)
        self.go(self.now, FadeIn(r2[4], shift=LEFT * 0.1), rt=0.35, sfx="n5", gain=FX_NOTE)
        self.go(w("values,", after=50.0), FadeIn(r2[5], shift=LEFT * 0.1), FadeOut(pen), rt=0.35)

        self.go(w("minus one to the power", after=52.0), pulse(q, 1.12), rt=0.6)
        real = Line(C + LEFT * (R + 0.55), C + RIGHT * (R + 0.55), color=TEAL, stroke_width=7)
        self.go(w("settle on one"), ShowPassingFlash(real, time_width=0.5), rt=0.85)
        self.go(w("real answer."), StrokePulse(pl.m1, TEAL, factor=3.0), pulse(pl.m1, 1.8), rt=0.6)

        r3 = row(r"(-1)^{\pi}", "=", r"e^{\,\pi\log(-1)}", n=3)
        r3[2][2:9].set_color(TEAL)
        self.go(w("whole family"), FadeIn(r3, shift=UP * 0.12), rt=0.5, sfx="n3", gain=FX_NOTE + 1)
        for i, (t, glyphs) in enumerate(((w("branch of the log"), r2[2]), (w("branch of the log") + 0.45, r2[3]),
                                         (w("pick."), r2[4]))):
            self.go(t, StrokePulse(laps[i], VIOLET, factor=1.9), Indicate(glyphs, color=VIOLET, scale_factor=1.15),
                    rt=0.4, sfx=f"t{i + 1}", gain=FX_TICK)
        self.finish()
