"""Chapters 7-12 (v2): any factor, finding e, the plus C, sliding n to -1, the constant, the gap.

Same rules as scenes_a (v2): one anchor formula and at most three lane rows, no boxes or
stickers, every value next to what it measures.

Render: see tools/render_chapters.sh. Every cue is a phrase of the narration (timeline.w).
"""
from manim import *
import numpy as np
from scipy.optimize import brentq

from theme import *
from film import *
from chapter import VOICE_CUT
from scenes_a import base_A, bad_row, plot_parts

PL = PLOT


def log_rule(size=LANE_SIZE):
    return MathTex(r"\log(ab)", r"=", r"\log a", r"+", r"\log b", font_size=size, color=GOLD)


# ---------------------------------------------------------------- any factor
class S07AnyFactor(OX):
    def construct(self):
        w = self.w
        ax, cv, reg, A, an = base_A(self)

        # "The same squash works for any factor."
        c1 = slot(MathTex(r"\text{width}\times k,\ \ \text{height}\times\tfrac1k", font_size=46, color=CHALK), 1)
        self.go(w("same squash"), FadeIn(c1, shift=UP * 0.1), rt=0.45)
        self.go(w("any factor"), pulse(c1, 1.08), rt=0.5)
        # "Squash the region from one to three by two and it lands on two to six."
        t3, t6 = tick(3), tick(6)
        g = slab(1, 3, GOLD, 0.38).set_z_index(1)
        self.go(w("from one to three"), FadeIn(t3), FadeIn(g), rt=0.5)
        self.go(w("by two"), Transform(g, scale_about_axis(slab(1, 3, GOLD, 0.38), 2, 1).set_z_index(1)), rt=0.8,
                sfx="swish", gain=FX_MOVE)
        self.go(w("lands"), Transform(g, slab(2, 6, GOLD, 0.45).set_z_index(1)), FadeIn(t6), rt=0.7, sfx="n3",
                gain=FX_NOTE)
        A2 = MathTex(r"A(2)", font_size=40, color=CHALK).move_to(PL.p(1.5, 0.36)).set_z_index(3)
        A3 = MathTex(r"A(3)", font_size=40, color=CHALK).move_to(PL.p(3.4, 0.14)).set_z_index(3)
        self.go(self.now + 0.05, ReplacementTransform(A, A2), FadeIn(A3, scale=1.3), rt=0.4)
        # "So the area to six is the area to two plus the area to three."
        eq = slot(MathTex(r"A(6)", r"=", r"A(2)", r"+", r"A(3)", font_size=LANE_SIZE, color=CHALK), 1)
        eq[2].set_color(TEAL)
        eq[4].set_color(GOLD)
        whole = region(1, 6, CHALK, 0.0).set_stroke(CHALK, 3).set_z_index(2)
        self.go(w("So the area"), FadeOut(c1), rt=0.3)
        self.go(w("area to six"), FadeIn(eq[0], shift=UP * 0.1), Create(whole), rt=0.5, sfx="t1", gain=FX_TICK)
        self.go(w("area to two"), FadeIn(eq[1:3]), FillPulse(reg[0], 0.3), rt=0.45, sfx="t2", gain=FX_TICK)
        self.go(w("area to three"), FadeIn(eq[3:]), FillPulse(g[0], 0.3), FadeOut(whole), rt=0.45, sfx="t3",
                gain=FX_TICK)
        # "Multiply the endpoints, add the areas."
        mul = slot(MathTex(r"2\times3=6", font_size=LANE_SIZE, color=VIOLET), 2)
        self.sfx(w("Multiply the endpoints"), "n2", FX_NOTE)
        self.go(w("Multiply the endpoints"), FadeIn(mul, shift=UP * 0.1),
                ax.tick_labels[2].animate.set_color(VIOLET), t3[1].animate.set_color(VIOLET),
                t6[1].animate.set_color(VIOLET), rt=0.45)
        self.go(w("add the areas"), pulse(eq[3], 1.6), rt=0.45)
        # "That's the defining rule of logarithms."
        lr = slot(log_rule(), 3)
        self.go(w("defining rule"), FadeIn(lr, shift=UP * 0.1), rt=0.6, sfx="chime", gain=FX_KEY)
        self.retire_all(keep=(ax, cv, an, lr), extra=(ax.tick_labels[1].animate.set_color(DIM).scale(1 / 1.3),
                                                      ax.tick_labels[2].animate.set_color(DIM).scale(1 / 1.3),
                                                      lr.animate.move_to([LANE_X, SLOT_Y[1], 0])))
        self.finish()


# ---------------------------------------------------------------- finding e
class S08FindE(OX):
    def construct(self):
        w = self.w
        ax, cv = plot_parts(teal=())
        an = anchor_rule()
        lr = slot(log_rule(), 1)
        self.add(ax, cv, an, lr)

        # "Which one?"
        qm = MathTex("?", font_size=56, color=GOLD).next_to(lr, RIGHT, buff=0.25)
        self.go(w("Which one"), FadeIn(qm, scale=1.3), pulse(lr, 1.06), rt=0.4, sfx="t3", gain=FX_TICK)
        # "Slide the endpoint until the area is exactly one."
        xe = ValueTracker(1.0)
        reg = always_redraw(lambda: region(1, max(xe.get_value(), 1.0001), TEAL, 0.45))
        edge = always_redraw(lambda: Line(PL.p(xe.get_value(), 0), PL.p(xe.get_value(), 1 / xe.get_value()),
                                          color=GOLD, stroke_width=5))
        knob = always_redraw(lambda: Dot(PL.p(xe.get_value(), 0), radius=0.11, color=GOLD))
        lab = MathTex(r"\text{area}=", font_size=LANE_SIZE, color=CHALK)
        num = DecimalNumber(0, num_decimal_places=3, font_size=LANE_SIZE, color=TEAL)
        rd = slot(VGroup(lab, num).arrange(RIGHT, buff=0.18), 2)
        num.add_updater(lambda m: m.set_value(np.log(xe.get_value())).next_to(lab, RIGHT, buff=0.18))
        xlab = MathTex(r"x=", font_size=LANE_SIZE, color=GOLD)
        xnum = DecimalNumber(1, num_decimal_places=3, font_size=LANE_SIZE, color=GOLD)
        xr = slot(VGroup(xlab, xnum).arrange(RIGHT, buff=0.15), 3)
        xnum.add_updater(lambda m: m.set_value(xe.get_value()).next_to(xlab, RIGHT, buff=0.15))
        self.add(reg)
        self.go(w("Slide the endpoint"), FadeIn(knob, scale=1.6), FadeIn(edge), FadeIn(rd), FadeIn(xr), rt=0.4)
        t_s = self.now + 0.05
        for k, a in enumerate((0.25, 0.5, 0.75, 1.0)):      # a soft tick each time the area passes a quarter
            u = brentq(lambda u: 1 + 2.05 * smooth(u) - np.exp(a), 0, 1)
            self.sfx(t_s + 2.05 * u, f"k{k + 1}", FX_TICK - 2)
        self.go(t_s, xe.animate.set_value(3.05), rt=2.05)
        self.go(self.now + 0.05, xe.animate.set_value(np.e), rt=0.9)
        # "It stops at two point seven one eight."
        xnum.clear_updaters()
        self.go(w("It stops at"), pulse(xr, 1.12), pulse(rd, 1.1), rt=0.5)
        # "That number is e."
        tE = MathTex("e", font_size=40, color=GOLD).next_to(PL.p(np.e, 0), DOWN, buff=0.16)
        e_big = slot(MathTex(r"e = 2.718\ldots", font_size=LANE_SIZE, color=GOLD), 3)
        self.go(w("That number is e"), FadeIn(tE, scale=1.4), FadeTransform(xr, e_big), FadeOut(qm), rt=0.5,
                sfx="bell3", gain=FX_KEY)
        # "The area under one over x from one to x is the natural log of x."
        num.clear_updaters()
        lnx = slot(MathTex(r"\int_1^{x}\frac{dt}{t}", r"=", r"\ln x", font_size=46, color=CHALK), 2)
        lnx[2].set_color(GOLD)
        self.go(w("The area under") - 0.4, FadeOut(rd), rt=0.3)
        self.go(w("The area under"), FadeIn(lnx[0], shift=UP * 0.1), rt=0.45)
        self.go(w("one over x", after=w("The area under")), StrokePulse(cv[1], CHALK, 1.7), rt=0.6)
        self.go(w("from one to x"), pulse(lnx[0][1:3], 1.4), rt=0.5)
        rl = always_redraw(lambda: MathTex(r"\ln x", font_size=44, color=CHALK).move_to(
            PL.p(np.sqrt(xe.get_value()), 0.42 / np.sqrt(xe.get_value()))))
        self.go(w("natural log of x"), FadeIn(lnx[1:]), FadeIn(rl), rt=0.5, sfx="chime", gain=FX_KEY)
        self.go(self.now + 0.1, xe.animate.set_value(4.6), rt=1.0)
        # "And the area from one to two is the natural log of two, about 0.693, right between one half and one."
        self.go(w("And the area from one to two"), FadeOut(e_big), rt=0.3)
        self.go(w("from one to two"), xe.animate.set_value(2.0), rt=1.0)
        ln2 = slot(MathTex(r"\ln 2", r"\approx", r"0.693", font_size=LANE_SIZE, color=GOLD), 3)
        self.go(w("natural log of two"), FadeIn(ln2, shift=UP * 0.1), rt=0.45, sfx="n2", gain=FX_NOTE)
        self.go(w("zero point six nine three"), pulse(ln2[2], 1.25), rt=0.5)
        btw = slot(MathTex(r"\tfrac12", r"<", r"\ln 2", r"<", r"1", font_size=LANE_SIZE, color=CHALK), 3)
        btw[2].set_color(GOLD)
        self.go(w("right between"), FadeTransform(ln2, btw), rt=0.5)
        self.go(w("one half and one"), pulse(btw[0], 1.3), rt=0.4, sfx="t1", gain=FX_TICK)
        self.go(w("and one", after=w("one half")), pulse(btw[4], 1.3), rt=0.4, sfx="t3", gain=FX_TICK)
        # hand the frame to S09: the area 1..2 with its ln 2 label stays
        reg2 = region(1, 2, TEAL, 0.45)
        lab2 = MathTex(r"\ln 2", font_size=44, color=CHALK).move_to(PL.p(np.sqrt(2), 0.42 / np.sqrt(2)))
        self.snap(self.END - 0.45, reg2, lab2, remove=(reg, rl, edge, knob))
        self.retire_all(keep=(ax, cv, reg2, lab2, an))
        self.finish()


# ---------------------------------------------------------------- the plus C
RULE_C = np.array([0, 1.2, 0])


class S09PlusC(OX):
    def construct(self):
        w = self.w
        ax, cv = plot_parts(teal=())
        reg = region(1, 2, TEAL, 0.45)
        lab = MathTex(r"\ln 2", font_size=44, color=CHALK).move_to(PL.p(np.sqrt(2), 0.42 / np.sqrt(2)))
        an = anchor_rule()
        self.add(ax, cv, reg, lab, an)

        # "So the area exists, and it's a logarithm."
        ok = slot(MathTex(r"\text{area}=\ln x", font_size=LANE_SIZE, color=GOLD), 1)
        self.go(w("the area exists"), FillPulse(reg, 0.3), rt=0.5)
        self.go(w("it's a logarithm"), FadeIn(ok, shift=UP * 0.1), rt=0.4, sfx="n3", gain=FX_NOTE)
        # "That still leaves the real question."
        rc = rule(72, plus_c=True).move_to(RULE_C)
        rc[3].set_color(DIM).set_opacity(0)
        self.add(rc[3])
        self.go(w("That still"), FadeOut(VGroup(ax, cv, reg, lab, ok)), rt=0.4)
        self.go(self.now + 0.05, ReplacementTransform(an, rc[:3]), rt=0.7, sfx="whoosh", gain=FX_MOVE)
        # "Why did the formula break?"
        bad = bad_row(72)
        bad.shift(np.array([0, -1.0, 0]) - bad[1].get_center())
        self.go(w("Why did the formula"), FadeIn(bad, shift=UP * 0.15), rt=0.5)
        self.go(w("break", after=w("Why did the formula")), pulse(bad[2][3], 1.5), rt=0.5, sfx="thud",
                gain=FX_BREAK)
        # "The answer is hiding in the part everyone skips. The plus C."
        self.go(w("The answer is hiding"), FadeOut(bad), rt=0.4)
        self.go(w("everyone skips"), rc[3].animate.set_opacity(0.45), rt=0.5, sfx="t1", gain=FX_TICK)
        self.go(w("The plus C"), rc[3].animate.set_opacity(1).set_color(GOLD).scale(1.12), rt=0.45,
                sfx="shimmer", gain=FX_KEY)
        self.retire_all(extra=(Transform(rc, anchor_rule(plus_c=True)),), keep=(rc,))
        self.finish()


# ---------------------------------------------------------------- the F_n plot
FP = Plot(origin=(-6.3, -0.75), ux=1.12, uy=1.12)
Y_LO, Y_HI = -2.35, 2.75
FN_POS = np.array([LANE_X + 0.1, 1.55, 0])
NR_POS = np.array([LANE_X, 0.2, 0])
ROW3_POS = np.array([LANE_X, -1.5, 0])


def F(x, n):
    if abs(n + 1) < 1e-9:
        return np.log(x)
    return (x ** (n + 1) - 1) / (n + 1)


def fcurve(n, shift=0.0, color=VIOLET, width=5, x0=0.02, x1=6.0):
    xs = np.geomspace(x0, x1, 260)
    ys = np.array([F(x, n) + shift for x in xs])
    ok = (ys >= Y_LO) & (ys <= Y_HI)
    if ok.sum() < 2:
        return VMobject()
    idx = np.where(ok)[0]
    pts = [FP.p(xs[i], ys[i]) for i in range(idx[0], idx[-1] + 1)]
    return VMobject().set_points_smoothly(pts).set_stroke(color, width)


def fp_axes():
    xa = Line(FP.p(0, 0), FP.p(6.15, 0), color=AXIS, stroke_width=3)
    ya = Line(FP.p(0, Y_LO), FP.p(0, Y_HI), color=AXIS, stroke_width=3)
    g = VGroup(xa, ya)
    for x in range(1, 7):
        g.add(Line(FP.p(x, 0) + DOWN * 0.07, FP.p(x, 0) + UP * 0.07, color=AXIS, stroke_width=3))
        if x in (1, 2, 4, 6):
            g.add(txt(str(x), 24, DIM).next_to(FP.p(x, 0), DOWN, buff=0.14))
    for y in (-2, -1, 1, 2):
        g.add(Line(FP.p(0, y) + LEFT * 0.07, FP.p(0, y) + RIGHT * 0.07, color=AXIS, stroke_width=3))
        g.add(txt(str(y), 24, DIM).next_to(FP.p(0, y), LEFT, buff=0.12))
    return g


def fn_formula(size=56):
    """F_n(x) = (x^(n+1) - 1)/(n+1): n in violet, the constant -1 in gold."""
    m = MathTex(r"F_n(x)", r"=", r"\frac{x^{n+1}-1}{n+1}", font_size=size, color=CHALK)
    paint(m, VIOLET, (0, 1), (2, 1), (2, 2), (2, 3), (2, 7), (2, 8), (2, 9))
    m[2][4:6].set_color(GOLD)
    return m


def n_readout(n):
    nl = MathTex(r"n=", font_size=LANE_SIZE, color=VIOLET)
    nv = DecimalNumber(n, num_decimal_places=2, include_sign=True, font_size=LANE_SIZE, color=VIOLET)
    return VGroup(nl, nv).arrange(RIGHT, buff=0.15).move_to(NR_POS), nl, nv


class S10Slide(OX):
    def construct(self):
        w = self.w
        an = anchor_rule(plus_c=True)
        self.add(an)

        # "Pick the answer which starts at zero when x is one."
        fa = fp_axes()
        pin = Dot(FP.p(1, 0), radius=0.11, color=GOLD).set_z_index(5)
        self.go(w("Pick the answer"), Create(fa), rt=0.7, sfx="whoosh", gain=FX_MOVE)
        self.go(w("starts at zero"), FadeIn(pin, scale=2), rt=0.4, sfx="n1", gain=FX_NOTE)
        f1 = MathTex(r"F(1)=0", font_size=40, color=GOLD).next_to(FP.p(1, 0), UR, buff=0.22)
        self.go(w("when x is one"), FadeIn(f1, shift=DOWN * 0.1), rt=0.4)
        # "F of x equals x to the power n plus one, minus one, all divided by n plus one."
        fm = fn_formula().move_to(FN_POS)
        self.go(w("F of x"), FadeIn(fm[0:2], shift=LEFT * 0.15), rt=0.4, sfx="k1", gain=FX_TICK)
        self.go(w("x to the power"), FadeIn(fm[2][0:4], shift=LEFT * 0.15), rt=0.45)
        self.go(w("minus one", after=w("x to the power")), FadeIn(fm[2][4:6], shift=LEFT * 0.15), rt=0.4,
                sfx="t3", gain=FX_TICK)
        self.go(w("all divided"), FadeIn(fm[2][6:], shift=UP * 0.15), rt=0.45)
        n = ValueTracker(1.0)
        cur = always_redraw(lambda: fcurve(n.get_value()))
        self.go(self.now + 0.1, Create(cur), FadeOut(f1), rt=0.8, sfx="swish", gain=FX_MOVE)
        # "Now slide n down toward minus one."
        nr, nl, nv = n_readout(1.0)
        nv.add_updater(lambda m: m.set_value(n.get_value()).next_to(nl, RIGHT, buff=0.15))
        self.go(w("slide n down"), FadeIn(nr), rt=0.35)
        ghosts = VGroup()
        self.add(ghosts)

        def step(t, target, rt, k):
            ghosts.add(fcurve(n.get_value(), color=VIOLET, width=3).set_stroke(opacity=0.25))
            self.go(max(t, self.now + 0.1), n.animate.set_value(target), rt=rt, sfx=f"k{k}", gain=FX_TICK)
        step(self.now, 0.0, 1.0, 5)                        # n steps down, so the wood ticks step down
        step(self.now, -0.5, 0.8, 4)
        # "The top and the bottom both shrink to zero together."
        self.go(w("top", after=w("slide n down")), pulse(fm[2][0:6], 1.15), rt=0.5)
        self.go(w("bottom"), pulse(fm[2][7:], 1.2), rt=0.5)
        step(w("shrink to zero"), -0.9, 0.9, 3)
        step(self.now, -0.99, 0.8, 2)
        # "The ratio doesn't blow up."
        nv.clear_updaters()
        cur.clear_updaters()
        probe = Dot(FP.p(4, F(4, -0.99)), radius=0.09, color=TEAL).set_z_index(6)
        pv = MathTex(f"{F(4, -0.99):.2f}", font_size=40, color=TEAL).next_to(probe, UL, buff=0.12)
        self.go(w("The ratio"), FadeIn(probe, scale=1.6), FadeIn(pv, shift=DOWN * 0.1), rt=0.4, sfx="n2",
                gain=FX_NOTE)
        self.go(w("doesn't blow up"), pulse(pv, 1.3), rt=0.5)
        self.retire_all(keep=(an, fa, pin, fm, cur, nr))
        self.finish()


class S11Constant(OX):
    def construct(self):
        w = self.w
        an = anchor_rule(plus_c=True)
        fa = fp_axes()
        pin = Dot(FP.p(1, 0), radius=0.11, color=GOLD).set_z_index(5)
        fm = fn_formula().move_to(FN_POS)
        cur = fcurve(-0.99)
        nr, _, _ = n_readout(-0.99)
        self.add(an, fa, cur, pin, fm, nr)

        # "It settles onto one curve, the natural log. Same area we just found."
        lnc = DashedVMobject(fcurve(-1, color=GOLD, width=6), num_dashes=70)
        lnl = MathTex(r"\ln x", font_size=46, color=GOLD).next_to(FP.p(4.6, np.log(4.6)), UP, buff=0.3)
        self.go(w("settles onto"), Create(lnc), rt=1.0, sfx="bell3", gain=FX_KEY - 2)
        self.go(w("the natural log"), FadeIn(lnl, shift=LEFT * 0.1), StrokePulse(cur, GOLD, 1.6), rt=0.5)
        same = MathTex(r"\ln x", r"=", r"\int_1^{x}\frac{dt}{t}", font_size=48, color=GOLD).move_to(ROW3_POS)
        self.go(w("Same area"), FadeIn(same, shift=UP * 0.1), rt=0.45, sfx="n3", gain=FX_NOTE)
        # "Drop the minus one, and the same curves race off to infinity."
        st = cross(fm[2][4:6], RED, 5)
        self.go(w("Drop the minus one"), Create(st), rt=0.35, sfx="thud", gain=FX_BREAK)
        m2 = ValueTracker(0.0)
        red = always_redraw(lambda: fcurve(m2.get_value(), shift=1 / (m2.get_value() + 1), color=RED, width=5))
        self.go(w("same curves"), FadeIn(red), FadeOut(nr), rt=0.6)
        self.go(w("race off"), m2.animate.set_value(-0.9), rt=0.8, rate_func=rush_into, sfx="whoosh",
                gain=FX_MOVE + 2)
        inf = MathTex(r"\frac{x^{n+1}}{n+1}", r"\to", r"\infty", font_size=LANE_SIZE, color=RED).move_to(NR_POS)
        self.go(w("infinity", after=w("race off")), FadeIn(inf, shift=UP * 0.1), m2.animate.set_value(-0.99),
                rt=0.8)
        red.clear_updaters()
        # "The infinity was never in the area."
        self.go(w("The infinity"), pulse(inf[2], 1.3), rt=0.5)
        self.go(w("never in the area"), StrokePulse(lnc, GOLD, 1.8), pulse(same, 1.08), rt=0.6)
        # "It was in the constant we usually throw away."
        split = MathTex(r"F_n(x)", r"=", r"\frac{x^{n+1}}{n+1}", r"-", r"\frac{1}{n+1}", font_size=48,
                        color=CHALK).move_to(NR_POS)
        split[4].set_color(GOLD)
        self.go(w("It was in the constant") - 0.1, FadeTransform(inf, split), FadeOut(red), rt=0.5)
        self.go(w("constant", after=w("It was in the")), pulse(split[4], 1.3), pulse(an[3], 1.3), rt=0.5,
                sfx="chime", gain=FX_KEY)
        self.go(w("throw away"), pulse(split[4], 1.2), rt=0.5)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- the last chapter
HP = Plot(origin=(-3.7, -0.45), ux=0.95, uy=0.95)


def table_rows(size=50):
    specs = [("2", r"\frac{x^{3}}{3}"), ("1", r"\frac{x^{2}}{2}"), ("0", r"x"), ("-1", r"?"), ("-2", r"-x^{-1}")]
    rows = VGroup(*[row(n, r, size) for n, r in specs])
    rows.arrange(DOWN, buff=0.38, aligned_edge=LEFT).move_to([-3.6, 0.1, 0])
    rows[3][2].set_color(RED)
    return rows


class S12Gap(OX):
    def construct(self):
        w = self.w

        # "One honest footnote."
        ha = VGroup(Line(HP.p(-3.1, 0), HP.p(3.1, 0)), Line(HP.p(0, -2.7), HP.p(0, 2.7))).set_stroke(AXIS, 3)
        for x in (-2, -1, 1, 2):
            ha.add(txt(str(x), 24, DIM).next_to(HP.p(x, 0), DOWN if x > 0 else UP, buff=0.14))
        right = HP.curve(0.37, 3.1)
        left = VMobject().set_points_smoothly(HP.curve_points(-3.1, -0.37, n=120)).set_stroke(CHALK, 5)
        self.go(w("One honest footnote"), Create(ha), Create(right), Create(left), rt=0.9, sfx="whoosh",
                gain=FX_MOVE)
        # "For negative x, the same argument gives the log of the absolute value of x."
        rr = HP.region(1, 2, TEAL, 0.45)
        xs = np.linspace(-2, -1, 60)
        lr_ = Polygon(*([HP.p(-2, 0)] + [HP.p(x, 1 / x) for x in xs] + [HP.p(-1, 0)]), stroke_width=0,
                      fill_color=TEAL, fill_opacity=0.45)
        self.go(w("For negative x"), FadeIn(rr), rt=0.4, sfx="n1", gain=FX_NOTE)
        self.go(w("same argument"), TransformFromCopy(rr, lr_, path_arc=PI), rt=0.9, sfx="swish", gain=FX_MOVE)
        abs_ = MathTex(r"\int\frac{1}{x}\,dx", r"=", r"\ln|x|", r"+C", font_size=54, color=CHALK)
        abs_[2:].set_color(GOLD)
        abs_.move_to([LANE_X, 1.7, 0])
        self.go(w("log of the absolute"), FadeIn(abs_, shift=UP * 0.12), rt=0.5, sfx="n3", gain=FX_NOTE)
        self.go(w("value of x"), pulse(abs_[2], 1.2), rt=0.5)
        # "For years I memorized the exception, n not equal to minus one, without asking what was in the gap."
        self.go(w("For years"), FadeOut(VGroup(ha, right, left, rr, lr_)), rt=0.6)
        tb = table_rows(50)
        self.go(w("memorized"), LaggedStart(*[FadeIn(r_, shift=RIGHT * 0.2) for r_ in tb], lag_ratio=0.18), rt=1.0)
        for i, t in enumerate(stagger(w("memorized"), 5, 1.0, 0.18)):
            self.sfx(t + 0.05, f"k{5 - i}", FX_TICK - 2)
        nne = MathTex(r"n\neq-1", font_size=42, color=RED).next_to(tb[3], RIGHT, buff=0.6)
        self.go(w("n not equal"), FadeIn(nne, shift=LEFT * 0.1), rt=0.4, sfx="t1", gain=FX_TICK)
        self.go(w("without asking"), pulse(tb[3][2], 1.4), rt=0.5)
        self.go(w("what was in the gap"), pulse(nne, 1.15), rt=0.5)
        # "It was a logarithm."
        lnrow = MathTex(r"\ln|x|", font_size=50, color=GOLD).move_to(tb[3][2]).align_to(tb[3][2], LEFT).shift(RIGHT * 0.12)
        self.go(w("It was a logarithm"), FadeTransform(tb[3][2], lnrow), FadeOut(nne), rt=0.6, sfx="bell2",
                gain=FX_KEY)
        # "But the power rule only needed its constant back."
        fm = fn_formula(54).move_to([LANE_X, 0.05, 0])
        arrow = MathTex(r"\xrightarrow{\;n\to-1\;}", r"\ln x", font_size=50, color=GOLD).move_to([LANE_X, -1.35, 0])
        self.go(w("the power rule only"), FadeIn(fm, shift=UP * 0.12), rt=0.5, sfx="n2", gain=FX_NOTE)
        self.go(w("its constant back"), pulse(fm[2][4:6], 1.4), FadeIn(arrow, shift=RIGHT * 0.15), rt=0.6,
                sfx="chime", gain=FX_KEY)

        # tail (music only): the core picture comes back, its area sliding under ln x
        self.go(VOICE_CUT + 0.1, FadeOut(tb), FadeOut(lnrow), rt=0.6)
        ax = axes(ticks=(1, 2, 4, 8))
        cv = hyper()
        xe = ValueTracker(1.0)
        reg = always_redraw(lambda: region(1, max(xe.get_value(), 1.0001), TEAL, 0.42))
        lab = always_redraw(lambda: MathTex(r"\ln x", font_size=44, color=CHALK).move_to(
            PL.p(np.sqrt(max(xe.get_value(), 1.3)), 0.42 / np.sqrt(max(xe.get_value(), 1.3)))).set_opacity(
            min(1.0, max(0.0, (xe.get_value() - 1.25) / 0.3))))
        self.go(self.now, FadeIn(ax), Create(cv), rt=0.8)
        self.add(reg, lab)
        for target, rt in ((3.0, 3.2), (1.7, 2.8), (2.8, 3.0)):
            self.go(self.now + 0.1, xe.animate.set_value(target), rt=min(rt, self.END - self.now - 0.2))
        self.finish()
