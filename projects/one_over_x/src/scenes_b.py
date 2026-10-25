"""Chapters 7-12: any factor, finding e, the plus C, sliding n to -1, the constant, the gap.

Render: see tools/render_chapters.sh. Every cue is a phrase of the narration (timeline.w).
"""
from manim import *
import numpy as np

from theme import *
from film import *
from chapter import VOICE_CUT

PL = PLOT
RULE_POS = np.array([LANE_X, 3.05, 0])


def base_A(self, label="A"):
    """The opening state of S07: axes, curve, the region 1..2 labelled A (1, 2 in teal)."""
    ax = axes()
    for k in (1, 2):
        ax.tick_labels[k].set_color(TEAL).scale(1.3)
    cv = hyper()
    reg = slab(1, 2, TEAL, 0.42)
    A = MathTex(label, font_size=72, color=CHALK).move_to(PL.p(1.5, 0.36))
    self.add(ax, cv, reg, A)
    return ax, cv, reg, A


def log_rule(size=56):
    m = MathTex(r"\log(ab)", r"=", r"\log a", r"+", r"\log b", font_size=size, color=GOLD)
    return m


class S07AnyFactor(OX):
    def construct(self):
        w = self.w
        ax, cv, reg, A = base_A(self)

        # "The same squash works for any factor."
        c1 = MathTex(r"\text{stretch}\times k,\ \ \text{squash}\times\tfrac1k", font_size=48, color=CHALK)
        c1.move_to([LANE_X, 2.85, 0])
        self.go(w("same squash"), FadeIn(c1, shift=DOWN * 0.15), rt=0.45, sfx="swish", gain=-5)
        self.go(w("any factor"), pulse(c1, 1.08), rt=0.5)
        # "Squash the region from one to three by two and it lands on two to six."
        t3, t6 = tick(3), tick(6)
        g = slab(1, 3, GOLD, 0.38).set_z_index(1)
        self.go(w("from one to three"), FadeIn(t3), FadeIn(g), rt=0.5, sfx="k2", gain=-3)
        tall = scale_about_axis(slab(1, 3, GOLD, 0.38), 2, 1).set_z_index(1)
        self.go(w("by two"), Transform(g, tall), rt=0.8, sfx="whoosh", gain=-5)
        flat = slab(2, 6, GOLD, 0.45).set_z_index(1)
        self.go(w("two to six"), Transform(g, flat), FadeIn(t6), rt=0.7, sfx="swish", gain=-3)
        A2 = MathTex(r"A(2)", font_size=50, color=CHALK).move_to(PL.p(1.5, 0.36))
        A3 = MathTex(r"A(3)", font_size=50, color=CHALK).move_to(PL.p(3.4, 0.14))
        self.go(self.now + 0.05, ReplacementTransform(A, A2), FadeIn(A3, scale=1.3), rt=0.4, sfx="pop", gain=-5)
        # "So the area to six is the area to two plus the area to three."
        eq = MathTex(r"A(6)", r"=", r"A(2)", r"+", r"A(3)", font_size=70, color=CHALK)
        eq[2].set_color(TEAL)
        eq[4].set_color(GOLD)
        eq.move_to([LANE_X, 1.65, 0])
        whole = VGroup(region(1, 6, CHALK, 0.0).set_stroke(CHALK, 3))
        self.go(w("area to six"), FadeIn(eq[0], shift=UP * 0.15), Create(whole), rt=0.5)
        self.go(w("area to two"), FadeIn(eq[1:3]), FillPulse(reg[0], 0.3), pulse(A2, 1.2), rt=0.4, sfx="n2", gain=-3)
        self.go(w("area to three"), FadeIn(eq[3:]), FillPulse(g[0], 0.3), pulse(A3, 1.2), FadeOut(whole), rt=0.4,
                sfx="n3", gain=-3)
        # "Multiply the endpoints, add the areas."
        mul = MathTex(r"2\times3=6", font_size=50, color=VIOLET).next_to(eq, DOWN, buff=0.45).align_to(eq, LEFT)
        add = MathTex(r"\text{add the areas}", font_size=42, color=CHALK).next_to(mul, RIGHT, buff=0.6)
        self.go(w("Multiply the endpoints"), FadeIn(mul, shift=UP * 0.1),
                ax.tick_labels[2].animate.set_color(VIOLET), t3[1].animate.set_color(VIOLET),
                t6[1].animate.set_color(VIOLET), rt=0.45, sfx="k3", gain=-3)
        self.go(w("add the areas"), FadeIn(add, shift=UP * 0.1), pulse(eq[3], 1.6), rt=0.45, sfx="k5", gain=-3)
        gen = MathTex(r"A(ab)", r"=", r"A(a)", r"+", r"A(b)", font_size=60, color=CHALK)
        gen.next_to(mul, DOWN, buff=0.45).set_x(LANE_X)
        self.go(self.now + 0.15, FadeIn(gen, shift=UP * 0.15), rt=0.45)
        # "That's the defining rule of logarithms."
        lr = log_rule(60).next_to(gen, DOWN, buff=0.4).set_x(LANE_X)
        self.go(w("defining rule"), FadeTransform(gen.copy(), lr), rt=0.6, sfx="chime", gain=-6)
        self.go(w("logarithms"), Create(box(lr)), rt=0.4)
        keep_lr = VGroup(lr)
        self.retire_all(keep=(ax, cv, keep_lr), extra=(ax.tick_labels[1].animate.set_color(DIM).scale(1 / 1.3),
                                                       ax.tick_labels[2].animate.set_color(DIM).scale(1 / 1.3),
                                                       keep_lr.animate.move_to([LANE_X, 2.95, 0])))
        self.finish()


def ln_readout(xe):
    lab = MathTex(r"\text{area}=", font_size=56, color=CHALK)
    num = DecimalNumber(0, num_decimal_places=3, font_size=56, color=TEAL)
    return lab, num


class S08FindE(OX):
    def construct(self):
        w = self.w
        ax = axes()
        cv = hyper()
        lr = log_rule(60).move_to([LANE_X, 2.95, 0])
        self.add(ax, cv, lr)

        # "Which one?"
        q = chip("which log?", GOLD, 28).next_to(lr, DOWN, buff=0.3)
        self.go(w("Which one"), FadeIn(q, scale=1.2), pulse(lr, 1.06), rt=0.4, sfx="pop", gain=-5)
        # "Slide the endpoint until the area is exactly one."
        xe = ValueTracker(1.0)
        reg = always_redraw(lambda: region(1, max(xe.get_value(), 1.0001), TEAL, 0.45))
        edge = always_redraw(lambda: Line(PL.p(xe.get_value(), 0), PL.p(xe.get_value(), 1 / xe.get_value()),
                                          color=GOLD, stroke_width=5))
        knob = always_redraw(lambda: Dot(PL.p(xe.get_value(), 0), radius=0.11, color=GOLD))
        lab = MathTex(r"\text{area}=", font_size=56, color=CHALK)
        num = DecimalNumber(0, num_decimal_places=3, font_size=56, color=TEAL)
        num.add_updater(lambda m: m.set_value(np.log(xe.get_value())))
        rd = VGroup(lab, num).arrange(RIGHT, buff=0.2).move_to([LANE_X, 1.4, 0])
        num.add_updater(lambda m: m.next_to(lab, RIGHT, buff=0.2))
        xlab = MathTex(r"x=", font_size=50, color=GOLD)
        xnum = DecimalNumber(1, num_decimal_places=3, font_size=50, color=GOLD)
        xnum.add_updater(lambda m: m.set_value(xe.get_value()))
        xr = VGroup(xlab, xnum).arrange(RIGHT, buff=0.15).next_to(rd, DOWN, buff=0.3)
        xnum.add_updater(lambda m: m.next_to(xlab, RIGHT, buff=0.15))
        self.add(reg)
        self.go(w("Slide the endpoint"), FadeIn(knob, scale=1.6), FadeIn(edge), FadeIn(rd), FadeIn(xr), rt=0.4,
                sfx="click", gain=-3)
        self.sfx(self.now, "rise", -8)
        self.go(self.now + 0.05, xe.animate.set_value(3.05), rt=2.05, rate_func=smooth)
        self.go(self.now + 0.05, xe.animate.set_value(np.e), rt=0.9, rate_func=smooth)
        # "It stops at two point seven one eight."
        xnum.clear_updaters()
        self.go(w("It stops at"), pulse(xr, 1.15), pulse(rd, 1.12), rt=0.5, sfx="t3", gain=-3)
        # "That number is e."
        tE = VGroup(Line(PL.p(np.e, 0) + DOWN * 0.08, PL.p(np.e, 0) + UP * 0.08, color=GOLD, stroke_width=3),
                    MathTex("e", font_size=56, color=GOLD).next_to(PL.p(np.e, 0), DOWN, buff=0.12))
        e_big = MathTex(r"e = 2.718\ldots", font_size=62, color=GOLD).move_to(xr).align_to(xr, LEFT)
        self.go(w("That number is e"), FadeIn(tE, scale=1.5), FadeTransform(xr, e_big), FadeOut(q),
                rt=0.5, sfx="bell3", gain=-5)
        # "The area under one over x from one to x is the natural log of x."
        lnx = MathTex(r"\int_1^{x}\frac{1}{t}\,dt", r"=", r"\ln x", font_size=60, color=CHALK)
        lnx[2].set_color(GOLD)
        lnx.move_to([LANE_X, -0.62, 0])
        rl = always_redraw(lambda: MathTex(r"\ln x", font_size=50, color=CHALK).move_to(
            PL.p(np.sqrt(xe.get_value()), 0.45 / np.sqrt(xe.get_value()))))
        self.go(w("The area under one over x"), FadeIn(lnx[0], shift=UP * 0.1), rt=0.45)
        self.go(w("one over x", after=w("The area under")), StrokePulse(cv[1], CHALK, 1.7), rt=0.6)
        self.go(w("from one to x"), pulse(lnx[0][1:3], 1.4),
                Flash(PL.p(np.e, 0), color=GOLD, line_length=0.22, flash_radius=0.3), rt=0.6)
        self.go(w("natural log of x"), FadeIn(lnx[1:]), Create(box(lnx)), FadeIn(rl), rt=0.5, sfx="chime", gain=-6)
        self.go(self.now + 0.1, xe.animate.set_value(4.6), rt=1.0, rate_func=smooth)
        # "And the area from one to two is the natural log of two, about 0.693, right between one half and one."
        self.go(w("And the area from one to two"), xe.animate.set_value(2.0), FadeOut(e_big), rt=1.0,
                rate_func=smooth, sfx="swish", gain=-5)
        ln2 = MathTex(r"\ln 2 \approx 0.693", font_size=62, color=GOLD).move_to([LANE_X, 0.8, 0])
        self.go(w("natural log of two"), FadeIn(ln2, shift=UP * 0.1), FadeOut(rd), rt=0.45)
        self.go(w("zero point six nine three"), pulse(ln2, 1.1), rt=0.5, sfx="t4", gain=-4)
        btw = MathTex(r"\tfrac12", r"<", r"0.693", r"<", r"1", font_size=62, color=CHALK)
        btw[2].set_color(GOLD)
        btw.next_to(lnx, DOWN, buff=0.35)
        ck = check(48).next_to(btw, RIGHT, buff=0.3)
        self.go(w("right between"), FadeIn(btw, shift=UP * 0.1), rt=0.45)
        self.go(w("one half and one"), FadeIn(ck, scale=1.5), rt=0.35, sfx="t5", gain=-3)
        # hand the frame to S09: the area 1..2 with its ln 2 label stays
        reg2 = region(1, 2, TEAL, 0.45)
        lab2 = MathTex(r"\ln 2", font_size=56, color=CHALK).move_to(PL.p(1.5, 0.36))
        self.snap(self.END - 0.45, reg2, lab2, remove=(reg, rl, edge, knob))
        self.retire_all(keep=(ax, cv, reg2, lab2))
        self.finish()


class S09PlusC(OX):
    def construct(self):
        w = self.w
        ax = axes()
        cv = hyper()
        reg = region(1, 2, TEAL, 0.45)
        lab = MathTex(r"\ln 2", font_size=56, color=CHALK).move_to(PL.p(1.5, 0.36))
        self.add(ax, cv, reg, lab)

        # "So the area exists, and it's a logarithm."
        ok = VGroup(MathTex(r"\text{area}=\ln x", font_size=62, color=GOLD), check(52)).arrange(RIGHT, buff=0.3)
        ok.move_to([LANE_X, 2.4, 0])
        self.go(w("the area exists"), FillPulse(reg, 0.3), FadeIn(ok[0], shift=UP * 0.1), rt=0.5)
        self.go(w("it's a logarithm"), FadeIn(ok[1], scale=1.5), rt=0.35, sfx="t3", gain=-3)
        # "That still leaves the real question."
        plot = VGroup(ax, cv, reg, lab)
        self.go(w("still leaves"), plot.animate.fade(0.78), ok.animate.fade(0.6), rt=0.8)
        # "Why did the formula break?"
        bad = row("-1", r"\frac{x^{0}}{0}", 84).move_to([0.9, 0.55, 0])
        paint(bad, VIOLET, (0, 2), (0, 3))
        bad[2][1].set_color(RED)
        bad[2][3].set_color(RED)
        zb = SurroundingRectangle(bad[2][3], buff=0.08, color=RED, stroke_width=4, corner_radius=0.05)
        self.go(w("Why did the formula"), FadeIn(bad, scale=0.92), rt=0.5, sfx="thud", gain=-6)
        self.go(w("break", after=w("Why did the formula")), Create(zb), Wiggle(bad[2], scale_value=1.05), rt=0.6)
        # "The answer is hiding in the part everyone skips."
        rc = rule(78, plus_c=True).move_to([0.9, -1.75, 0])
        rc[3].set_opacity(0.25)
        self.go(w("The answer is hiding"), FadeIn(rc[:3], shift=UP * 0.15), rt=0.5)
        self.go(w("everyone skips"), FadeIn(rc[3]), rt=0.6)
        # "The plus C."
        cb = box(rc[3], GOLD, 0.12, 4)
        self.go(w("The plus C"), rc[3].animate.set_opacity(1).set_color(GOLD), Create(cb), rt=0.45,
                sfx="chime", gain=-4)
        hold = VGroup(rc, cb)
        self.retire_all(keep=(hold,), extra=(hold.animate.scale(0.72).move_to(RULE_POS),))
        self.finish()


# ---------------------------------------------------------------- the F_n plot
FP = Plot(origin=(-6.3, -0.75), ux=1.12, uy=1.12)
Y_LO, Y_HI = -2.35, 2.75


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


def fn_formula(size=66):
    m = MathTex(r"F_n(x)", r"=", r"\frac{x^{n+1}-1}{n+1}", font_size=size, color=CHALK)
    paint(m, VIOLET, (0, 1), (2, 1), (2, 2), (2, 3), (2, 7), (2, 8), (2, 9))
    m[2][4:6].set_color(GOLD)
    return m


FN_POS = np.array([LANE_X + 0.2, 1.35, 0])


def rule_c_small():
    rc = rule(78, plus_c=True)
    rc[3].set_color(GOLD)
    cb = box(rc[3], GOLD, 0.12, 4)
    return VGroup(rc, cb).scale(0.72).move_to(RULE_POS)


class S10Slide(OX):
    def construct(self):
        w = self.w
        rcs = rule_c_small()
        self.add(rcs)

        # "Pick the answer which starts at zero when x is one."
        fa = fp_axes()
        pin = Dot(FP.p(1, 0), radius=0.11, color=GOLD).set_z_index(5)
        ring = Circle(radius=0.22, color=GOLD, stroke_width=3).move_to(pin)
        self.go(w("Pick the answer"), Create(fa), rt=0.7, sfx="swish", gain=-5)
        f1 = MathTex(r"F(1)=0", font_size=46, color=GOLD).next_to(FP.p(1, 0), UR, buff=0.25)
        self.go(w("starts at zero"), FadeIn(pin, scale=2), Create(ring), rt=0.45, sfx="pop", gain=-3)
        self.go(w("when x is one"), FadeIn(f1, shift=DOWN * 0.1), FadeOut(ring), rt=0.4)
        # "F of x equals x to the power n plus one, minus one, all divided by n plus one."
        fm = fn_formula(66).move_to(FN_POS)
        self.go(w("F of x"), FadeIn(fm[0:2], shift=LEFT * 0.15), rt=0.4)
        self.go(w("x to the power"), FadeIn(fm[2][0:4], shift=LEFT * 0.15), rt=0.45, sfx="n1", gain=-4)
        self.go(w("minus one", after=w("x to the power")), FadeIn(fm[2][4:6], shift=LEFT * 0.15), rt=0.4,
                sfx="n2", gain=-4)
        self.go(w("all divided"), FadeIn(fm[2][6:], shift=UP * 0.15), rt=0.45, sfx="n3", gain=-4)
        n = ValueTracker(1.0)
        cur = always_redraw(lambda: fcurve(n.get_value()))
        self.go(self.now + 0.1, Create(cur), FadeOut(f1), rt=0.8, sfx="whoosh", gain=-6)
        # "Now slide n down toward minus one."
        nl = MathTex(r"n=", font_size=56, color=VIOLET)
        nv = DecimalNumber(1.0, num_decimal_places=2, include_sign=True, font_size=56, color=VIOLET)
        nr = VGroup(nl, nv).arrange(RIGHT, buff=0.15).next_to(fm, DOWN, buff=0.45)
        nv.add_updater(lambda m: m.set_value(n.get_value()))
        nv.add_updater(lambda m: m.next_to(nl, RIGHT, buff=0.15))
        self.go(w("slide n down"), FadeIn(nr), rt=0.35, sfx="click", gain=-3)
        ghosts = VGroup()
        self.add(ghosts)
        # (target n, earliest start, run time); the last two steps play under "shrink to zero together"
        steps = [(0.0, self.now + 0.05, 1.1), (-0.5, None, 0.7), (-0.9, w("shrink to zero"), 0.9),
                 (-0.99, None, 0.8)]
        for i, (target, t0, rt) in enumerate(steps):
            g = fcurve(n.get_value(), color=VIOLET, width=3).set_stroke(opacity=0.3)
            ghosts.add(g)
            extra = []
            if i == 2:
                extra = [Indicate(self.readouts[0][0][0], color=YEL, scale_factor=1.06),
                         Indicate(self.readouts[0][1][0], color=YEL, scale_factor=1.06)]
            self.go(max(t0 or 0, self.now + 0.1), n.animate.set_value(target), *extra, rt=rt, sfx=f"k{i + 1}",
                    gain=-5)
            if i == 1:
                # "The top and the bottom both shrink to zero together." readouts at x = 4
                mark = DashedLine(FP.p(4, Y_LO), FP.p(4, Y_HI), dash_length=0.1, color=DIM, stroke_width=2)
                top_l = MathTex(r"\text{top: }4^{n+1}-1=", font_size=40, color=CHALK)
                top_v = DecimalNumber(3, num_decimal_places=3, font_size=40, color=CHALK)
                bot_l = MathTex(r"\text{bottom: }n+1=", font_size=40, color=CHALK)
                bot_v = DecimalNumber(1, num_decimal_places=3, font_size=40, color=VIOLET)
                rat_l = MathTex(r"\text{ratio}=", font_size=46, color=CHALK)
                rat_v = DecimalNumber(3, num_decimal_places=3, font_size=46, color=TEAL)
                rows = VGroup(VGroup(top_l, top_v), VGroup(bot_l, bot_v), VGroup(rat_l, rat_v))
                for r_ in rows:
                    r_.arrange(RIGHT, buff=0.12)
                rows.arrange(DOWN, buff=0.28, aligned_edge=LEFT).next_to(nr, DOWN, buff=0.45).set_x(LANE_X + 0.2)
                top_v.add_updater(lambda m: m.set_value(4 ** (n.get_value() + 1) - 1).next_to(top_l, RIGHT, buff=0.12))
                bot_v.add_updater(lambda m: m.set_value(n.get_value() + 1).next_to(bot_l, RIGHT, buff=0.12))
                rat_v.add_updater(lambda m: m.set_value(F(4, n.get_value())).next_to(rat_l, RIGHT, buff=0.12))
                self.readouts = (rows, mark)
                self.go(max(self.now, w("The top and the bottom") - 0.1), FadeIn(rows[0:2], shift=UP * 0.1),
                        Create(mark), rt=0.4)
        rows, mark = self.readouts
        # "The ratio doesn't blow up."
        self.go(max(self.now, w("The ratio")), FadeIn(rows[2], shift=UP * 0.1), rt=0.4, sfx="t3", gain=-3)
        self.go(max(self.now, w("doesn't blow up")), pulse(rows[2], 1.12), rt=0.5)
        cur.clear_updaters()
        nv.clear_updaters()
        self.retire_all(keep=(rcs, fa, pin, fm, cur, nr), extra=())
        self.finish()


class S11Constant(OX):
    def construct(self):
        w = self.w
        rcs = rule_c_small()
        fa = fp_axes()
        pin = Dot(FP.p(1, 0), radius=0.11, color=GOLD).set_z_index(5)
        fm = fn_formula(66).move_to(FN_POS)
        cur = fcurve(-0.99)
        nl = MathTex(r"n=", font_size=56, color=VIOLET)
        nv = DecimalNumber(-0.99, num_decimal_places=2, include_sign=True, font_size=56, color=VIOLET)
        nr = VGroup(nl, nv).arrange(RIGHT, buff=0.15).next_to(fm, DOWN, buff=0.45)
        self.add(rcs, fa, cur, pin, fm, nr)

        # "It settles onto one curve, the natural log."
        lnc = DashedVMobject(fcurve(-1, color=GOLD, width=6), num_dashes=70)
        lnl = VGroup(DashedLine(ORIGIN, RIGHT * 0.7, dash_length=0.09, color=GOLD, stroke_width=5),
                     MathTex(r"\ln x", font_size=56, color=GOLD)).arrange(RIGHT, buff=0.2)
        lnl.move_to([-5.0, 2.85, 0])
        self.go(w("settles onto"), Create(lnc), rt=1.0, sfx="shimmer", gain=-6)
        self.go(w("the natural log"), FadeIn(lnl, shift=DOWN * 0.1), StrokePulse(cur, GOLD, 1.6), rt=0.5)
        # "Same area we just found."
        same = MathTex(r"=\int_1^{x}\frac{dt}{t}", font_size=50, color=GOLD).next_to(lnl, RIGHT, buff=0.18)
        self.go(w("Same area"), FadeIn(same, shift=UP * 0.1), rt=0.4, sfx="t4", gain=-4)
        # "Drop the minus one, and the same curves race off to infinity."
        st = cross(fm[2][4:6], RED, 5)
        self.go(w("Drop the minus one"), Create(st), rt=0.35, sfx="thud", gain=-6)
        m2 = ValueTracker(0.0)
        red = always_redraw(lambda: fcurve(m2.get_value(), shift=1 / (m2.get_value() + 1), color=RED, width=5))
        shift_l = MathTex(r"+\tfrac{1}{n+1}", font_size=48, color=RED).move_to(FP.p(4.5, 2.25))
        self.go(w("same curves"), FadeIn(red), FadeIn(shift_l), rt=0.6, sfx="k2", gain=-5)
        self.go(w("race off"), m2.animate.set_value(-0.9), rt=0.8, rate_func=rush_into, sfx="whoosh", gain=-4)
        inf = MathTex(r"\to\infty", font_size=56, color=RED).next_to(shift_l, RIGHT, buff=0.2)
        self.go(w("infinity", after=w("race off")), FadeIn(inf, scale=1.3), m2.animate.set_value(-0.99), rt=0.8)
        red.clear_updaters()
        # "The infinity was never in the area."
        self.go(w("The infinity"), pulse(inf, 1.25), rt=0.5)
        self.go(w("never in the area"), StrokePulse(lnc, GOLD, 1.8), pulse(same, 1.1), rt=0.6)
        # "It was in the constant we usually throw away."
        split = MathTex(r"F_n(x)", r"=", r"\frac{x^{n+1}}{n+1}", r"-", r"\frac{1}{n+1}", font_size=52, color=CHALK)
        split[4].set_color(GOLD)
        split.next_to(nr, DOWN, buff=0.5).set_x(LANE_X)
        cl = txt("the constant", 28, GOLD, weight=BOLD).next_to(split[4], DOWN, buff=0.22)
        cl.align_to(split, RIGHT)
        self.go(w("It was in the constant") - 0.1, FadeIn(split, shift=UP * 0.15), FadeOut(VGroup(shift_l, inf)),
                rt=0.5)
        cb = box(split[4], GOLD, 0.1, 3)
        self.go(w("constant", after=w("It was in the")), Create(cb), FadeIn(cl), pulse(rcs[0][3], 1.3), rt=0.5,
                sfx="chime", gain=-5)
        self.go(w("throw away"), pulse(VGroup(split[4], cb), 1.15), rt=0.5)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- the last chapter
HP = Plot(origin=(-3.7, -0.45), ux=0.95, uy=0.95)


def table_rows(size=50):
    specs = [("2", r"\frac{x^{3}}{3}"), ("1", r"\frac{x^{2}}{2}"), ("0", r"x"), ("-1", r"?"), ("-2", r"-x^{-1}")]
    rows = VGroup(*[row(n, r, size) for n, r in specs])
    rows.arrange(DOWN, buff=0.38, aligned_edge=LEFT).move_to([-3.3, 0.1, 0])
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
        self.go(w("One honest footnote"), Create(ha), Create(right), Create(left), rt=0.9, sfx="swish", gain=-5)
        # "For negative x, the same argument gives the log of the absolute value of x."
        rr = HP.region(1, 2, TEAL, 0.45)
        xs = np.linspace(-2, -1, 60)
        lr_ = Polygon(*([HP.p(-2, 0)] + [HP.p(x, 1 / x) for x in xs] + [HP.p(-1, 0)]), stroke_width=0,
                      fill_color=TEAL, fill_opacity=0.45)
        self.go(w("For negative x"), FadeIn(rr), rt=0.4)
        self.go(w("same argument"), TransformFromCopy(rr, lr_, path_arc=PI), rt=0.9, sfx="whoosh", gain=-5)
        abs_ = MathTex(r"\int\frac{1}{x}\,dx", r"=", r"\ln|x|", r"+C", font_size=72, color=CHALK)
        abs_[2].set_color(GOLD)
        abs_[3].set_color(GOLD)
        abs_.move_to([LANE_X, 1.0, 0])
        self.go(w("log of the absolute"), FadeIn(abs_, shift=UP * 0.15), rt=0.5)
        abox = box(abs_[2])
        self.go(w("value of x"), Create(abox), rt=0.45, sfx="chime", gain=-6)
        # "For years I memorized the exception, n not equal to minus one, without asking what was in the gap."
        self.go(w("For years"), FadeOut(VGroup(ha, right, left, rr, lr_)), VGroup(abs_, abox).animate.scale(0.75).move_to([LANE_X, 2.9, 0]),
                rt=0.6)
        tb = table_rows(50)
        self.go(w("memorized"), LaggedStart(*[FadeIn(r_, shift=RIGHT * 0.2) for r_ in tb], lag_ratio=0.18), rt=1.0,
                sfx="riffle", gain=-4)
        sticker = chip("n ≠ −1", RED, 30, fill=RED).move_to(tb[3][2].get_center() + RIGHT * 0.6).rotate(-0.08)
        self.go(w("n not equal"), FadeIn(sticker, scale=1.6), rt=0.35, sfx="thud", gain=-6)
        self.go(w("without asking"), Wiggle(sticker, scale_value=1.1), rt=0.7)
        self.go(w("what was in the gap"), sticker.animate.shift(UP * 0.32 + RIGHT * 0.1).rotate(0.14), rt=0.5,
                sfx="pop", gain=-8)
        # "It was a logarithm."
        lnrow = MathTex(r"\ln|x|", font_size=50, color=GOLD).move_to(tb[3][2]).align_to(tb[3][2], LEFT).shift(RIGHT * 0.1)
        self.go(w("It was a logarithm"), sticker.animate.shift(DOWN * 1.4).rotate(-0.5).set_opacity(0),
                ReplacementTransform(tb[3][2], lnrow), rt=0.6, sfx="bell2", gain=-5)
        self.go(self.now + 0.05, Create(box(lnrow, buff=0.08)), rt=0.35)
        # "But the power rule only needed its constant back."
        fm = fn_formula(62).move_to([LANE_X + 0.1, 0.55, 0])
        arrow = MathTex(r"\xrightarrow{\;n\to-1\;}", r"\ln x", font_size=56, color=GOLD).next_to(fm, DOWN, buff=0.4)
        self.go(w("the power rule only"), FadeIn(fm, shift=UP * 0.15), rt=0.5)
        glow_box = box(fm[2][4:6], GOLD, 0.08, 4)
        self.go(w("its constant back"), Create(glow_box), pulse(fm[2][4:6], 1.35), FadeIn(arrow, shift=RIGHT * 0.2),
                rt=0.6, sfx="chime", gain=-4)

        # tail (music only): the family of curves keeps sliding onto ln x, small, under the formula
        mini = Plot(origin=(1.75, -2.75), ux=0.62, uy=0.62)
        mx = VGroup(Line(mini.p(0, 0), mini.p(6.6, 0)), Line(mini.p(0, -1.4), mini.p(0, 2.2))).set_stroke(AXIS, 2)

        def mcurve(nv, color=VIOLET, width=4):
            xs = np.geomspace(0.12, 6.5, 160)
            ys = np.array([F(x, nv) for x in xs])
            ok = (ys >= -1.4) & (ys <= 2.2)
            idx = np.where(ok)[0]
            if len(idx) < 2:
                return VMobject()
            return VMobject().set_points_smoothly([mini.p(xs[i], ys[i]) for i in range(idx[0], idx[-1] + 1)]
                                                  ).set_stroke(color, width)
        gold = DashedVMobject(mcurve(-1, GOLD, 4), num_dashes=40)
        k = ValueTracker(0.0)
        mc = always_redraw(lambda: mcurve(-1 + 0.8 * (0.5 + 0.5 * np.cos(k.get_value()))))
        self.go(VOICE_CUT + 0.1, Create(mx), Create(gold), FadeIn(mc), rt=0.8, sfx="shimmer", gain=-8)
        loop_end = self.END - 0.1
        self.go(self.now, k.animate.set_value(3 * TAU * (loop_end - self.now) / 9.0), rt=loop_end - self.now,
                rate_func=linear)
        self.finish()
