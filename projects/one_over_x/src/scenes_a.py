"""Chapters 1-6: the power rule's missing case, the area under 1/x, and the doubling squash.

Render: see tools/render_chapters.sh. Every cue is a phrase of the narration (timeline.w).
"""
from manim import *
import numpy as np

from theme import *
from film import *

PL = PLOT
RULE_POS = np.array([LANE_X, 3.05, 0])
ROW_X = 0.95                  # left edge of the worked rows in the lane
ROW_Y = (1.42, 0.3, -0.82)


def rule_card(size=62):
    r = rule(size).move_to(RULE_POS)
    frame = SurroundingRectangle(r, buff=0.24, corner_radius=0.12, stroke_color=AXIS, stroke_width=2,
                                 fill_color=PANEL, fill_opacity=1)
    return VGroup(frame, r)


def first_frame():
    """Frame 0 (and the thumbnail's picture): the curve, the area from 1 to 2 with a question mark."""
    ax = axes()
    cv = hyper()
    reg = slab(1, 2, TEAL, 0.42)
    qm = MathTex("?", font_size=86, color=CHALK).move_to(PL.p(1.5, 0.36))
    return ax, cv, reg, qm


class S01Rule(OX):
    def construct(self):
        w = self.w
        ax, cv, reg, qm = first_frame()
        card = rule_card()
        self.add(ax, cv, reg, qm, card)

        rows = []
        specs = [("2", r"\frac{x^{3}}{3}", "x squared", "x cubed", "over three"),
                 ("5", r"\frac{x^{6}}{6}", "x to the fifth", "gives x to the sixth", "over six"),
                 ("-2", r"\frac{x^{-1}}{-1}", "x to the minus two", "gives x to the minus one", "over minus one")]
        for k, (n, res, say_in, say_res, say_den) in enumerate(specs):
            m = row(n, res, 48)
            m.move_to([0, ROW_Y[k], 0]).align_to([ROW_X, 0, 0], LEFT)
            paint(m, VIOLET, (2, 1), (2, 2)) if n != "-2" else paint(m, VIOLET, (2, 1), (2, 2), (2, 4), (2, 5))
            if n == "-2":
                m[2][3].set_color(CHALK)
            t_in = w(say_in)
            self.go(t_in, FadeIn(m[0], shift=RIGHT * 0.25), rt=0.45, sfx=f"n{k + 1}", gain=-2)
            t_res = w(say_res)
            plus = tex(r"+1", size=30, color=VIOLET).next_to(m[0], UP, buff=0.02).shift(RIGHT * 0.05)
            self.go(t_res, FadeIn(m[1]), FadeIn(m[2], shift=LEFT * 0.2), FadeIn(plus, shift=UP * 0.15),
                    rt=0.45, sfx="swish", gain=-3)
            t_den = w(say_den, after=t_res)
            den = m[2][-2:] if n == "-2" else m[2][-1]
            self.go(t_den, pulse(den, 1.35), FadeOut(plus), rt=0.45)
            ck = check(44).next_to(m, RIGHT, buff=0.35)
            extra = [FillPulse(reg[0], 0.25), pulse(qm, 1.15)] if k == 1 else []
            self.go(self.now + 0.05, FadeIn(ck, scale=1.4), *extra, rt=0.3, sfx=f"t{k + 1}", gain=-2)
            rows.append(VGroup(m, ck))

        # "Add one to the power, divide by the new power."
        r = card[1]
        top = SurroundingRectangle(r[2][1:4], buff=0.06, color=VIOLET, stroke_width=3, corner_radius=0.05)
        bot = SurroundingRectangle(r[2][5:8], buff=0.06, color=VIOLET, stroke_width=3, corner_radius=0.05)
        self.go(w("Add one to the power"), Create(top), pulse(r[2][1:4], 1.2), rt=0.5, sfx="k1", gain=-3)
        self.go(w("divide by the new power"), ReplacementTransform(top, bot), pulse(r[2][5:8], 1.2), rt=0.5,
                sfx="k3", gain=-3)
        self.go(self.now + 0.15, *[pulse(rw[1], 1.3) for rw in rows], FadeOut(bot), FillPulse(reg[0], 0.2),
                rt=0.6)
        self.finish()


def power_line():
    """The powers n = -4 ... 4 on a short violet number line in the lane."""
    xs = {n: 1.25 + 0.66 * (n + 4) for n in range(-4, 5)}
    y = -1.35
    line = Line([xs[-4] - 0.3, y, 0], [xs[4] + 0.3, y, 0], color=AXIS, stroke_width=3)
    ticks = VGroup(*[Line([xs[n], y - 0.07, 0], [xs[n], y + 0.07, 0], color=AXIS, stroke_width=3) for n in xs])
    labs = VGroup(*[MathTex(str(n), font_size=30, color=DIM).move_to([xs[n], y - 0.36, 0]) for n in xs])
    nlab = MathTex("n", font_size=36, color=VIOLET).move_to([xs[-4] - 0.65, y, 0])
    return VGroup(line, ticks, labs, nlab), xs, y


class S02Except(OX):
    def construct(self):
        w = self.w
        ax, cv, reg, qm = first_frame()
        card = rule_card()
        rows = []
        specs = [("2", r"\frac{x^{3}}{3}"), ("5", r"\frac{x^{6}}{6}"), ("-2", r"\frac{x^{-1}}{-1}")]
        for k, (n, res) in enumerate(specs):
            m = row(n, res, 48).move_to([0, ROW_Y[k], 0]).align_to([ROW_X, 0, 0], LEFT)
            paint(m, VIOLET, (2, 1), (2, 2)) if n != "-2" else paint(m, VIOLET, (2, 1), (2, 2), (2, 4), (2, 5))
            if n == "-2":
                m[2][3].set_color(CHALK)
            rows.append(VGroup(m, check(44).next_to(m, RIGHT, buff=0.35)))
        self.add(ax, cv, reg, qm, card, *rows)

        # "It works for every power you try, except one."
        pline, xs, y = power_line()
        self.go(self.START + 0.02, FadeIn(pline, shift=UP * 0.15), rt=0.3, sfx="swish", gain=-4)
        scan = Dot([xs[4], y, 0], radius=0.09, color=VIOLET)
        self.add(scan)
        dots = VGroup()
        t0 = w("works")
        order = [4, 3, 2, 1, 0, -1, -2, -3, -4]
        step = 0.15
        for i, n in enumerate(order):
            if n == -1:
                d = Circle(radius=0.11, color=DIM, stroke_width=3).move_to([xs[n], y, 0])
            else:
                d = Dot([xs[n], y, 0], radius=0.1, color=GREEN)
            self.go(t0 + i * step, scan.animate.move_to([xs[n], y, 0]), FadeIn(d, scale=1.6), rt=step - 0.02)
            if n != -1:
                self.sfx(self.now - 0.02, "tick", -8)
            dots.add(d)
        self.go(self.now, FadeOut(scan), rt=0.2)
        hole = dots[order.index(-1)]
        nlab = MathTex(r"n=-1", font_size=40, color=RED).move_to([xs[-1], y + 0.55, 0])
        self.go(w("except one"), hole.animate.set_stroke(RED, width=5).scale(1.35), FadeIn(nlab, shift=DOWN * 0.1),
                rt=0.4, sfx="thud", gain=-6)
        # "One over x."
        xm1 = MathTex(r"x^{-1}=\tfrac{1}{x}", font_size=44, color=CHALK).next_to(nlab, RIGHT, buff=0.4)
        self.go(w("One over x"), FadeIn(xm1, shift=LEFT * 0.2), StrokePulse(cv[1], RED, 2.0), rt=0.6)

        # "Add one to minus one, you get zero."
        self.go(w("Add one to minus one") - 0.35, *[FadeOut(r_) for r_ in rows], rt=0.3)
        bad = row("-1", r"\frac{x^{0}}{0}", 72).move_to([LANE_X, 0.95, 0])
        paint(bad, VIOLET, (0, 2), (0, 3))
        bad[2][1].set_color(RED)
        bad[2][3].set_color(RED)
        step1 = MathTex(r"-1+1=0", font_size=40, color=VIOLET).next_to(bad, DOWN, buff=0.35)
        self.go(w("Add one to minus one"), FadeIn(bad[0], shift=RIGHT * 0.2), FadeIn(step1), rt=0.5, sfx="n1", gain=-3)
        self.go(w("you get zero"), FadeIn(bad[1]), FadeIn(bad[2], shift=LEFT * 0.2), rt=0.45, sfx="n2", gain=-3)
        # "Now divide by that zero."
        zbox = SurroundingRectangle(bad[2][3], buff=0.08, color=RED, stroke_width=4, corner_radius=0.05)
        self.go(w("divide by that zero"), Create(zbox), pulse(bad[2][3], 1.4), rt=0.5, sfx="thud", gain=-3)
        self.go(self.now + 0.1, Wiggle(bad[2], scale_value=1.06, rotation_angle=0.03 * TAU), rt=0.7)

        # "So is the area under one over x infinite?"
        inf = chip("∞ ?", RED, 30).move_to(PL.p(2.75, 0.95))
        self.go(w("So is the area"), FillPulse(reg[0], 0.3), rt=0.6)
        self.go(w("infinite"), FadeIn(inf, scale=1.3), rt=0.35, sfx="pop", gain=-4)
        # "No."
        st = cross(inf)
        self.go(w("No", after=w("infinite")), Create(st), rt=0.25, sfx="thud", gain=-8)
        # "Look at it between one and two."
        l1, l2 = ax.tick_labels[1], ax.tick_labels[2]
        self.go(w("Look at it"), FadeOut(VGroup(inf, st)), FadeOut(qm), rt=0.3)
        self.go(w("between one and two"), l1.animate.set_color(TEAL).scale(1.3), l2.animate.set_color(TEAL).scale(1.3),
                FillPulse(reg[0], 0.25), rt=0.5, sfx="k2", gain=-4)
        # "It fits inside a one by one square."
        sq = DashedVMobject(PL.rect(1, 2, 0, 1, stroke_color=CHALK, stroke_width=4), num_dashes=40)
        sqlab = chip("1 × 1", CHALK, 26).move_to(PL.p(1.5, 1.2))
        self.go(w("It fits inside"), Create(sq), rt=0.8, sfx="swish", gain=-4)
        self.go(w("square", after=w("It fits inside")), FadeIn(sqlab, shift=DOWN * 0.1), rt=0.3, sfx="pop", gain=-5)
        self.finish()


class S03Exists(OX):
    def construct(self):
        w = self.w
        ax, cv, reg, qm = first_frame()
        ax.tick_labels[1].set_color(TEAL).scale(1.3)
        ax.tick_labels[2].set_color(TEAL).scale(1.3)
        card = rule_card()
        pline, xs, y = power_line()
        dots = VGroup(*[Dot([xs[n], y, 0], radius=0.1, color=GREEN) for n in xs if n != -1])
        hole = Circle(radius=0.11, color=RED, stroke_width=5).move_to([xs[-1], y, 0]).scale(1.35)
        nlab = MathTex(r"n=-1", font_size=40, color=RED).move_to([xs[-1], y + 0.55, 0])
        xm1 = MathTex(r"x^{-1}=\tfrac{1}{x}", font_size=44, color=CHALK).next_to(nlab, RIGHT, buff=0.4)
        bad = row("-1", r"\frac{x^{0}}{0}", 72).move_to([LANE_X, 0.95, 0])
        paint(bad, VIOLET, (0, 2), (0, 3))
        bad[2][1].set_color(RED)
        bad[2][3].set_color(RED)
        step1 = MathTex(r"-1+1=0", font_size=40, color=VIOLET).next_to(bad, DOWN, buff=0.35)
        zbox = SurroundingRectangle(bad[2][3], buff=0.08, color=RED, stroke_width=4, corner_radius=0.05)
        sq = DashedVMobject(PL.rect(1, 2, 0, 1, stroke_color=CHALK, stroke_width=4), num_dashes=40)
        sqlab = chip("1 × 1", CHALK, 26).move_to(PL.p(1.5, 1.2))
        self.add(ax, cv, reg, card, pline, dots, hole, nlab, xm1, bad, step1, zbox, sq, sqlab)

        # "So the formula fails on an area that clearly exists."
        fails = chip("formula: ÷ 0", RED, 28).next_to(bad, RIGHT, buff=0.3)
        fails.shift(LEFT * max(0, fails.get_right()[0] - 6.9))
        self.go(self.START + 0.02, FadeOut(VGroup(pline, dots, hole, nlab, xm1, step1)), rt=0.3)
        bad_g = VGroup(bad, zbox)
        self.go(w("formula fails"), bad_g.animate.move_to([LANE_X - 0.7, 1.05, 0]), rt=0.45)
        fails.next_to(bad_g, DOWN, buff=0.3)
        self.go(self.now, FadeIn(fails, shift=LEFT * 0.15), rt=0.3, sfx="thud", gain=-8)
        exists = chip("area < 1  ✓", GREEN, 28).move_to(PL.p(1.5, 1.2))
        self.go(w("clearly exists"), ReplacementTransform(sqlab, exists), FillPulse(reg[0], 0.3), rt=0.5,
                sfx="t3", gain=-3)
        # "By the end, you'll see what that area is,"
        self.go(w("By the end"), StrokePulse(sq, GOLD, 1.6), pulse(exists, 1.08), rt=0.7)
        qm2 = MathTex("?", font_size=86, color=GOLD).move_to(PL.p(1.5, 0.36))
        self.go(w("what that area is"), FadeIn(qm2, scale=1.4), FillPulse(reg[0], 0.25), rt=0.5,
                sfx="sparkle", gain=-6)
        # "and why the power rule never really broke."
        halo = SurroundingRectangle(card, buff=0.06, color=GOLD, stroke_width=3, corner_radius=0.14)
        self.go(w("power rule never"), Create(halo), pulse(card[1], 1.05), rt=0.6, sfx="shimmer", gain=-6)
        self.go(w("broke", after=w("power rule never")), FadeOut(halo), rt=0.4)
        self.retire_all(keep=(ax, cv, reg, qm2, sq))
        self.finish()


class S04PinDown(OX):
    def construct(self):
        w = self.w
        ax = axes()
        ax.tick_labels[1].set_color(TEAL).scale(1.3)
        ax.tick_labels[2].set_color(TEAL).scale(1.3)
        cv = hyper()
        reg = slab(1, 2, TEAL, 0.42)
        qm = MathTex("?", font_size=86, color=GOLD).move_to(PL.p(1.5, 0.36))
        sq = DashedVMobject(PL.rect(1, 2, 0, 1, stroke_color=CHALK, stroke_width=4), num_dashes=40)
        self.add(ax, cv, reg, qm, sq)

        # "First, pin the area down."
        self.go(w("pin the area"), FadeOut(qm, scale=0.6), FillPulse(reg[0], 0.3), rt=0.5, sfx="swish", gain=-5)
        # "The rectangle under the curve has area one half."
        under = PL.rect(1, 2, 0, 0.5, stroke_color=TEAL, stroke_width=4, fill_color=TEAL_D, fill_opacity=0.55)
        hlab = MathTex(r"\tfrac12", font_size=48, color=CHALK).move_to(PL.p(1.5, 0.25))
        l_under = MathTex(r"1\times\tfrac12=\tfrac12", font_size=50, color=CHALK)
        under_t = VGroup(txt("under", 28, TEAL), l_under).arrange(RIGHT, buff=0.3).move_to([LANE_X, 1.9, 0])
        self.go(w("The rectangle under"), GrowFromEdge(under, DOWN), rt=0.6, sfx="k1", gain=-3)
        self.go(w("has area one half"), FadeIn(hlab, scale=1.3), FadeIn(under_t, shift=LEFT * 0.2), rt=0.45,
                sfx="pop", gain=-4)
        # "The rectangle over it has area one."
        over = PL.rect(1, 2, 0, 1, stroke_color=CHALK, stroke_width=4)
        l_over = MathTex(r"1\times1=1", font_size=50, color=CHALK)
        over_t = VGroup(txt("over", 28, CHALK), l_over).arrange(RIGHT, buff=0.3)
        over_t.next_to(under_t, UP, buff=0.4).align_to(under_t, LEFT)
        self.go(w("The rectangle over"), ReplacementTransform(sq, over), rt=0.6, sfx="k3", gain=-3)
        self.go(w("has area one", after=w("The rectangle over")), FadeIn(over_t, shift=LEFT * 0.2),
                StrokePulse(over, CHALK, 1.8), rt=0.45, sfx="pop", gain=-4)
        # "So the area is somewhere in between."
        bounds = MathTex(r"\tfrac12", r"<", r"A", r"<", r"1", font_size=96, color=CHALK)
        bounds[2].set_color(TEAL)
        bounds.next_to(under_t, DOWN, buff=0.55).set_x(LANE_X)
        self.go(w("somewhere in between"), FadeIn(bounds, shift=UP * 0.2), FillPulse(reg[0], 0.3), rt=0.5,
                sfx="n3", gain=-3)
        # "Call it A."
        A = MathTex("A", font_size=72, color=CHALK).move_to(PL.p(1.5, 0.36))
        self.go(w("Call it A"), FadeIn(A, scale=1.5), pulse(bounds[2], 1.3), FadeOut(hlab), rt=0.4,
                sfx="bell1", gain=-6)
        self.retire_all(keep=(ax, cv, reg, A))
        self.finish()


def a_label(a, b, size=64):
    return mid_label(a, b, "A", size=size, frac=0.5)


def base_with_A(self):
    ax = axes()
    ax.tick_labels[1].set_color(TEAL).scale(1.3)
    ax.tick_labels[2].set_color(TEAL).scale(1.3)
    cv = hyper()
    reg = slab(1, 2, TEAL, 0.42)
    A = MathTex("A", font_size=72, color=CHALK).move_to(PL.p(1.5, 0.36))
    self.add(ax, cv, reg, A)
    return ax, cv, reg, A


class S05Squash(OX):
    def construct(self):
        w = self.w
        ax, cv, reg, A = base_with_A(self)

        # "Now do something strange to that region."
        cp = slab(1, 2, TEAL, 0.42).set_z_index(2)
        lift = cp.copy().shift(UP * 0.12)
        lift[0].set_fill(opacity=0.62)
        cp[0].set_fill(opacity=0)
        cp[1].set_stroke(opacity=0)
        self.add(cp)
        self.go(w("something strange"), Transform(cp, lift), rt=0.6, sfx="rise", gain=-6)
        # "Stretch it to twice the width,"
        wide = scale_about_axis(slab(1, 2, TEAL, 0.42), 2, 1).set_z_index(2)
        c_w = chip("2× wide", TEAL, 30).move_to([LANE_X, 2.3, 0])
        self.go(w("Stretch it"), Transform(cp, wide), FadeIn(c_w, shift=DOWN * 0.1), rt=1.0, sfx="whoosh", gain=-4)
        # "then squash it to half the height."
        flat = scale_about_axis(slab(1, 2, TEAL_D, 0.5), 2, 0.5).set_z_index(2)
        c_h = chip("½ tall", TEAL, 30).next_to(c_w, DOWN, buff=0.25)
        self.go(w("squash it"), Transform(cp, flat), FadeIn(c_h, shift=DOWN * 0.1), rt=1.0, sfx="swish", gain=-3)
        # "Twice as wide and half as tall, the area hasn't changed."
        prod = MathTex(r"2\times\tfrac12=1", font_size=60, color=CHALK).next_to(c_h, DOWN, buff=0.4)
        self.go(w("Twice as wide"), pulse(c_w, 1.12), rt=0.4)
        self.go(w("half as tall"), pulse(c_h, 1.12), FadeIn(prod, shift=UP * 0.15), rt=0.4)
        A2 = a_label(2, 4).set_z_index(3)
        same = txt("same area", 30, TEAL, weight=BOLD).next_to(prod, DOWN, buff=0.3)
        self.go(w("area hasn't changed"), FadeIn(A2, scale=1.4), FadeIn(same), rt=0.45, sfx="pop", gain=-4)
        # "And look where it lands."
        top = PL.curve(2, 4, color=TEAL, width=8)
        self.go(w("look where it lands"), Create(top), rt=0.8)
        # "It sits on the curve exactly, from two to four."
        l2, l4 = ax.tick_labels[2], ax.tick_labels[4]
        self.go(w("on the curve exactly"), StrokePulse(top, CHALK, 1.6), FillPulse(cp[0], 0.3), rt=0.7,
                sfx="chime", gain=-6)
        self.go(w("from two to four"), l4.animate.set_color(TEAL).scale(1.3), pulse(l2, 1.25), rt=0.5)
        self.go(self.now + 0.2, FadeOut(top), rt=0.4)
        # "That's the special thing about one over x."
        self.go(w("special thing"), FadeOut(VGroup(c_w, c_h, prod, same)), rt=0.35)
        self.go(w("about one over x"), StrokePulse(cv[1], GOLD, 2.0), rt=0.8)
        # "Double x and the height halves, so the curve maps onto itself."
        eq = MathTex(r"\left(x,\tfrac1x\right)", r"\;\to\;", r"\left(2x,\tfrac1{2x}\right)", font_size=56, color=CHALK)
        eq[2].set_color(GOLD)
        eq.move_to([LANE_X, 1.9, 0])
        self.go(w("Double x"), FadeIn(eq, shift=UP * 0.15), rt=0.5)
        arrows, pts = VGroup(), VGroup()
        for x in (0.7, 1.25, 2.3):
            a, b = PL.p(x, 1 / x), PL.p(2 * x, 1 / (2 * x))
            pts.add(Dot(a, radius=0.07, color=CHALK), Dot(b, radius=0.07, color=GOLD))
            arrows.add(CurvedArrow(a + UR * 0.06, b + UL * 0.06, angle=-PI / 3, color=GOLD, stroke_width=4,
                                   tip_length=0.18))
        self.go(w("height halves"), LaggedStart(*[Create(a_) for a_ in arrows], lag_ratio=0.25), FadeIn(pts),
                rt=0.9, sfx="whoosh", gain=-6)
        ghost = PL.curve(0.53, 4.45).set_stroke(GOLD, 4, opacity=0.8)
        moved = scale_about_axis(ghost.copy(), 2, 0.5)
        self.go(w("maps onto itself"), Transform(ghost, moved), rt=0.8, sfx="shimmer", gain=-6)
        self.retire_all(keep=(ax, cv, reg, A, cp, A2))
        self.finish()


def base_with_two(self):
    ax, cv, reg, A = base_with_A(self)
    ax.tick_labels[4].set_color(TEAL).scale(1.3)
    s2 = slab(2, 4, TEAL_D, 0.5)
    A2 = a_label(2, 4).set_z_index(3)
    self.add(s2, A2)
    return ax, cv, reg, A, s2, A2


class S06Doublings(OX):
    def construct(self):
        w = self.w
        ax, cv, reg, A, s2, A2 = base_with_two(self)

        # "So do it again, four to eight."
        cp = slab(2, 4, TEAL_D, 0.5).set_z_index(2)
        cp[0].set_fill(opacity=0)
        cp[1].set_stroke(opacity=0)
        self.add(cp)
        tall = scale_about_axis(slab(2, 4, TEAL, 0.42), 2, 1).set_z_index(2)
        flat = slab(4, 8, TEAL, 0.42).set_z_index(2)
        self.go(w("do it again"), Transform(cp, tall), rt=0.75, sfx="whoosh", gain=-5)
        A3 = a_label(4, 8, 56).set_z_index(3)
        self.go(w("four to eight"), Transform(cp, flat), ax.tick_labels[8].animate.set_color(TEAL).scale(1.3),
                rt=0.6, sfx="swish", gain=-3)
        self.go(self.now, FadeIn(A3, scale=1.4), rt=0.3, sfx="pop", gain=-4)
        # "Then again, to sixteen."
        far = slab(8, 8.9, TEAL_D, 0.5).set_z_index(2)
        arrow = Arrow(PL.p(8.0, 0.35), PL.p(8.95, 0.35), buff=0, color=TEAL, stroke_width=5,
                      max_tip_length_to_length_ratio=0.35)
        c16 = MathTex(r"\to 16:\ A", font_size=44, color=TEAL).next_to(arrow, UP, buff=0.12).shift(LEFT * 0.4)
        self.go(w("Then again"), FadeIn(far, shift=RIGHT * 0.3), rt=0.5, sfx="whoosh", gain=-6)
        self.go(w("to sixteen"), GrowArrow(arrow), FadeIn(c16, shift=LEFT * 0.15), rt=0.45, sfx="pop", gain=-5)
        # "Every doubling adds the same area."
        t0 = w("Every doubling")
        for i, (s, lab) in enumerate(((reg, A), (s2, A2), (cp, A3))):
            self.go(t0 + i * 0.55, FillPulse(s[0], 0.35), pulse(lab, 1.3), rt=0.5, sfx=f"n{i + 1}", gain=-2)
        # "And from one to eight is three doublings, so three A."
        hops, hopl = VGroup(), VGroup()
        for a, b in ((1, 2), (2, 4), (4, 8)):
            pa, pb = PL.p(a, 1 / a), PL.p(b, 1 / b)
            h = CurvedArrow(pa + UP * 0.08, pb + UP * 0.08, angle=-PI / 2.4, color=GOLD, stroke_width=4,
                            tip_length=0.16)
            hops.add(h)
            top = h.point_from_proportion(0.5)
            hopl.add(MathTex(r"\times2", font_size=36, color=GOLD).next_to(top, UP, buff=0.08))
        t1 = w("from one to eight")
        for i in range(3):
            self.go(t1 + 0.35 * i, Create(hops[i]), FadeIn(hopl[i]), rt=0.33, sfx=f"k{i + 1}", gain=-3)
        three = MathTex(r"1\to8:", r"\ 3\ \text{doublings}", font_size=50, color=CHALK).move_to([LANE_X, 2.5, 0])
        three[1].set_color(GOLD)
        self.go(w("three doublings"), FadeIn(three, shift=UP * 0.15), rt=0.4)
        threeA = MathTex(r"\text{area}=3A", font_size=60, color=TEAL).next_to(three, DOWN, buff=0.35)
        self.go(w("so three A"), FadeIn(threeA, scale=1.2), rt=0.4, sfx="bell2", gain=-6)
        # "This area isn't measuring how far you go."
        far_t = MathTex(r"\text{how far: } 8-1=7", font_size=46, color=DIM).next_to(threeA, DOWN, buff=0.45)
        self.go(w("isn't measuring"), FadeIn(far_t, shift=UP * 0.1), rt=0.4)
        ruler = Line(PL.p(1, 0) + UP * 0.02, PL.p(8, 0) + UP * 0.02, color=DIM, stroke_width=7)
        self.go(w("how far you go"), Create(ruler), rt=0.6)
        st = cross(far_t)
        self.go(self.now + 0.1, Create(st), FadeOut(ruler), rt=0.35, sfx="thud", gain=-8)
        # "It counts how many times you double."
        cnt = VGroup(*[Circle(radius=0.2, color=GOLD, stroke_width=3).add(MathTex(str(i + 1), font_size=32, color=GOLD))
                       .next_to(hopl[i], UP, buff=0.08) for i in range(3)])
        t2 = w("counts how many")
        for i in range(3):
            self.go(t2 + 0.33 * i, StrokePulse(hops[i], GOLD, 2.0), FadeIn(cnt[i], scale=1.5), rt=0.32,
                    sfx=f"t{i + 1}", gain=-4)
        # "And counting multiplications is exactly what a logarithm does."
        lg = MathTex(r"3", r"=", r"\log_2 8", font_size=72, color=GOLD).next_to(far_t, DOWN, buff=0.45)
        self.go(w("counting multiplications"), FadeOut(VGroup(far_t, st)), rt=0.3)
        t3 = w("multiplications")
        for i in range(3):
            self.go(t3 + 0.3 * i, pulse(hopl[i], 1.35), rt=0.3, sfx=f"n{i + 1}", gain=-6)
        self.go(w("is exactly"), pulse(cnt, 1.15), FillPulse(VGroup(reg[0], s2[0], cp[0]), 0.2), rt=0.6)
        self.go(w("logarithm does") - 0.3, FadeIn(lg, shift=UP * 0.2), rt=0.5, sfx="chime", gain=-6)
        self.go(self.now + 0.1, Create(box(lg)), rt=0.4)
        l4, l8 = ax.tick_labels[4], ax.tick_labels[8]
        self.retire_all(keep=(ax, cv, reg, A), extra=(l4.animate.set_color(DIM).scale(1 / 1.3),
                                                      l8.animate.set_color(DIM).scale(1 / 1.3)))
        self.finish()
