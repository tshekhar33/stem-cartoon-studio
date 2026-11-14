"""Chapters 1-6 (v2): the power rule's missing case, the area under 1/x, and the doubling squash.

v2 follows the owner's review of proof v1 ("too much overlaps, extra figure in the hook ... create
like we did so far, don't try too much"): the hook shows only what the voice says, the lane holds
at most an anchor and three rows, and nothing is boxed or labelled twice.

Render: see tools/render_chapters.sh. Every cue is a phrase of the narration (timeline.w).
"""
from manim import *
import numpy as np

from theme import *
from film import *

PL = PLOT

# ---------------------------------------------------------------- the hook
HOOK = [("2", r"\frac{x^{3}}{3}", 2, "x squared", "you get", "over three"),
        ("5", r"\frac{x^{6}}{6}", 2, "x to the fifth", "gives x to the sixth", "over six"),
        ("-2", r"\frac{x^{-1}}{-1}", 3, "x to the minus two", "gives x to the minus one", "over minus one")]
HOOK_Y = (2.05, 0.0, -2.05)
HOOK_SIZE = 66
RULE_C = np.array([0, 1.2, 0])          # the big rule in the middle of the frame (end of S01, S02)


def hook_rows():
    """The three worked examples, aligned on "=", with the new power in violet."""
    rows = []
    for (n, res, k, *_), y in zip(HOOK, HOOK_Y):
        m = row(n, res, HOOK_SIZE)
        m[2][1:k].set_color(VIOLET)
        m[2][k + 1:].set_color(VIOLET)
        m.shift(np.array([0, y, 0]) - m[1].get_center())
        rows.append(m)
    return rows


def big_rule():
    return rule(72).move_to(RULE_C)


class S01Rule(OX):
    def construct(self):
        w = self.w
        rows = hook_rows()
        self.add(rows[0][0])
        # "Integrate x squared and you get x cubed over three. x to the fifth ... over minus one."
        for i, ((n, res, k, say_in, say_res, say_den), m) in enumerate(zip(HOOK, rows)):
            if i > 0:
                self.go(w(say_in), FadeIn(m[0], shift=RIGHT * 0.2), rt=0.45)
            t_res = w(say_res, after=w(say_in))
            self.go(t_res, FadeIn(m[1]), FadeIn(m[2][:k], shift=LEFT * 0.15), rt=0.45, sfx=f"n{i + 1}",
                    gain=FX_NOTE)
            self.go(w(say_den, after=t_res), FadeIn(m[2][k:], shift=UP * 0.12), rt=0.4)
        # "Add one to the power, divide by the new power."
        self.go(w("Add one to the power"),
                LaggedStart(*[pulse(m[2][1:k], 1.25) for (_, _, k, *_), m in zip(HOOK, rows)], lag_ratio=0.3),
                rt=0.9)
        self.go(w("divide by the new power"),
                LaggedStart(*[pulse(m[2][k + 1:], 1.25) for (_, _, k, *_), m in zip(HOOK, rows)], lag_ratio=0.3),
                rt=0.9)
        # the three examples fold into the rule
        self.go(w("divide by the new power") + 0.95, FadeTransform(VGroup(*rows), big_rule()), rt=0.5,
                sfx="bell1", gain=FX_KEY)
        self.finish()


# ---------------------------------------------------------------- the missing case
NL_Y = -0.9
NL_X = {n: 1.15 * n for n in range(-3, 4)}


def number_line():
    line = Line([NL_X[-3] - 0.45, NL_Y, 0], [NL_X[3] + 0.45, NL_Y, 0], color=AXIS, stroke_width=3)
    ticks = VGroup(*[Line([x, NL_Y - 0.07, 0], [x, NL_Y + 0.07, 0], color=AXIS, stroke_width=3)
                     for x in NL_X.values()])
    labs = {n: MathTex(str(n), font_size=32, color=DIM).move_to([NL_X[n], NL_Y - 0.42, 0]) for n in NL_X}
    nl = MathTex("n", font_size=38, color=VIOLET).move_to([NL_X[-3] - 0.85, NL_Y, 0])
    return VGroup(line, ticks, *labs.values(), nl), labs


def bad_row(size=72):
    """∫ x^-1 dx = x^0 / 0, the zeros in red."""
    m = row("-1", r"\frac{x^{0}}{0}", size)
    m[2][1].set_color(RED)
    m[2][3].set_color(RED)
    return m


def plot_parts(teal=(1, 2)):
    ax = axes()
    for k in teal:
        ax.tick_labels[k].set_color(TEAL).scale(1.3)
    return ax, hyper()


def square():
    return DashedVMobject(PL.rect(1, 2, 0, 1, stroke_color=CHALK, stroke_width=4), num_dashes=40)


class S02Except(OX):
    def construct(self):
        w = self.w
        rl = big_rule()
        self.add(rl)

        # "It works for every power you try, except one."
        nlg, labs = number_line()
        self.go(self.START + 0.03, FadeIn(nlg, shift=UP * 0.1), rt=0.25)
        dots, ring = VGroup(), None
        for n in (3, 2, 1, 0, -1, -2, -3):
            if n == -1:
                ring = Circle(radius=0.12, color=DIM, stroke_width=3).move_to([NL_X[n], NL_Y, 0])
                dots.add(ring)
            else:
                dots.add(Dot([NL_X[n], NL_Y, 0], radius=0.1, color=GREEN))
        self.go(w("works"), LaggedStart(*[FadeIn(d, scale=1.6) for d in dots], lag_ratio=0.6), rt=1.3)
        for i, t in enumerate(stagger(w("works"), 7, 1.3, 0.6)):
            if i != 4:                              # every power that works ticks; the ring at -1 is silent
                self.sfx(t + 0.05, f"k{7 - i}", FX_TICK - 3)
        self.go(w("except one"), ring.animate.set_stroke(RED, width=5).scale(1.3),
                labs[-1].animate.set_color(RED).scale(1.25), rt=0.45, sfx="thud", gain=FX_BREAK)
        self.go(w("One over x") - 0.4, FadeOut(VGroup(nlg, dots)), rt=0.35)
        # "One over x. Add one to minus one, you get zero. Now divide by that zero."
        bad = bad_row(72)
        bad.shift(np.array([0, -1.0, 0]) - bad[1].get_center())
        self.go(w("One over x"), FadeIn(bad[0], shift=UP * 0.15), rt=0.5)
        self.go(w("Add one to minus one"), pulse(bad[0][2:4], 1.2), pulse(rl[2][1:4], 1.12), rt=0.6)
        self.go(w("you get zero"), FadeIn(bad[1]), FadeIn(bad[2][:2], shift=LEFT * 0.15), rt=0.45)
        self.go(w("divide by that zero"), FadeIn(bad[2][2:], shift=UP * 0.12), rt=0.4)
        self.go(self.now + 0.05, pulse(bad[2][3], 1.5), rt=0.5, sfx="thud", gain=FX_BREAK)

        # "So is the area under one over x infinite? No."
        an = anchor_rule()
        self.go(w("So is the area"), ReplacementTransform(rl, an),
                bad.animate.scale(LANE_SIZE / 72).move_to([LANE_X, SLOT_Y[1], 0]), rt=0.5, sfx="swish",
                gain=FX_MOVE)
        ax, cv = plot_parts(teal=())
        self.go(w("area under", after=w("So is the area") - 0.1), FadeIn(ax), Create(cv), rt=1.1, sfx="whoosh",
                gain=FX_MOVE)
        self.go(w("infinite"), StrokePulse(cv[1], CHALK, 1.8), rt=0.6)
        # "Look at it between one and two. It fits inside a one by one square."
        reg = slab(1, 2, TEAL, 0.42)
        self.go(w("between one and two"), FadeIn(reg),
                ax.tick_labels[1].animate.set_color(TEAL).scale(1.3),
                ax.tick_labels[2].animate.set_color(TEAL).scale(1.3), rt=0.6, sfx="n1", gain=FX_NOTE)
        self.go(w("It fits inside"), Create(square()), rt=0.9, sfx="k3", gain=FX_TICK)
        self.finish()


class S03Exists(OX):
    def construct(self):
        w = self.w
        ax, cv = plot_parts()
        reg = slab(1, 2, TEAL, 0.42)
        sq = square()
        an = anchor_rule()
        bad = slot(bad_row(LANE_SIZE), 1)
        self.add(ax, cv, reg, sq, an, bad)

        # "So the formula fails on an area that clearly exists."
        self.go(w("formula fails"), pulse(bad[2][3], 1.5), rt=0.5, sfx="thud", gain=FX_BREAK - 2)
        self.go(w("clearly exists"), FillPulse(reg[0], 0.3), rt=0.6)
        # "By the end, you'll see what that area is, and why the power rule never really broke."
        self.go(w("By the end"), FadeOut(sq), rt=0.6)
        qm = MathTex("?", font_size=72, color=CHALK).move_to(PL.p(1.5, 0.36))
        self.go(w("what that area is"), FadeIn(qm, scale=1.3), rt=0.5, sfx="t3", gain=FX_TICK)
        self.go(w("power rule never"), pulse(an, 1.12), rt=0.6)
        self.go(w("broke", after=w("power rule never")), FadeOut(bad), rt=0.4)
        self.finish()


# ---------------------------------------------------------------- pinning the area
def base_A(self):
    ax, cv = plot_parts()
    reg = slab(1, 2, TEAL, 0.42)
    A = MathTex("A", font_size=64, color=CHALK).move_to(PL.p(1.5, 0.36)).set_z_index(3)
    an = anchor_rule()
    self.add(ax, cv, reg, A, an)
    return ax, cv, reg, A, an


class S04PinDown(OX):
    def construct(self):
        w = self.w
        ax, cv = plot_parts()
        reg = slab(1, 2, TEAL, 0.42)
        qm = MathTex("?", font_size=72, color=CHALK).move_to(PL.p(1.5, 0.36))
        an = anchor_rule()
        self.add(ax, cv, reg, qm, an)

        # "First, pin the area down."
        self.go(w("pin the area"), FadeOut(qm, scale=0.7), FillPulse(reg[0], 0.25), rt=0.5)
        # "The rectangle under the curve has area one half."
        under = PL.rect(1, 2, 0, 0.5, stroke_color=TEAL, stroke_width=3, fill_color=TEAL_D, fill_opacity=0.55)
        r1 = slot(MathTex(r"1\times\tfrac12=\tfrac12", font_size=LANE_SIZE, color=CHALK), 1)
        self.go(w("The rectangle under"), GrowFromEdge(under, DOWN), rt=0.6)
        self.go(w("has area one half"), FadeIn(r1, shift=UP * 0.1), rt=0.4, sfx="n1", gain=FX_NOTE)
        # "The rectangle over it has area one."
        over = PL.rect(1, 2, 0, 1, stroke_color=CHALK, stroke_width=3)
        r2 = slot(MathTex(r"1\times1=1", font_size=LANE_SIZE, color=CHALK), 2)
        self.go(w("The rectangle over"), Create(over), rt=0.6)
        self.go(w("has area one", after=w("The rectangle over")), FadeIn(r2, shift=UP * 0.1), rt=0.4, sfx="n2",
                gain=FX_NOTE)
        # "So the area is somewhere in between. Call it A."
        r3 = slot(MathTex(r"\tfrac12", r"<", r"A", r"<", r"1", font_size=60, color=CHALK), 3)
        r3[2].set_color(TEAL)
        self.go(w("somewhere in between"), FadeIn(r3, shift=UP * 0.1), FillPulse(reg[0], 0.25), rt=0.5, sfx="n3",
                gain=FX_NOTE)
        A = MathTex("A", font_size=64, color=CHALK).move_to(PL.p(1.5, 0.36)).set_z_index(3)
        self.go(w("Call it A"), FadeIn(A, scale=1.4), pulse(r3[2], 1.3), FadeOut(under), FadeOut(over), rt=0.45,
                sfx="bell1", gain=FX_KEY)                      # the A motif
        self.retire_all(keep=(ax, cv, reg, A, an))
        self.finish()


# ---------------------------------------------------------------- the squash
class S05Squash(OX):
    def construct(self):
        w = self.w
        ax, cv, reg, A, an = base_A(self)

        # "Now do something strange to that region."
        cp = slab(1, 2, TEAL, 0.42).set_z_index(2)
        lift = cp.copy().shift(UP * 0.12)
        lift[0].set_fill(opacity=0.62)
        cp[0].set_fill(opacity=0)
        cp[1].set_stroke(opacity=0)
        self.add(cp)
        self.go(w("something strange"), Transform(cp, lift), rt=0.6)
        # "Stretch it to twice the width, then squash it to half the height."
        wide = scale_about_axis(slab(1, 2, TEAL, 0.42), 2, 1).set_z_index(2)
        flat = scale_about_axis(slab(1, 2, TEAL_D, 0.5), 2, 0.5).set_z_index(2)
        r1 = slot(MathTex(r"\text{width}\times 2", font_size=LANE_SIZE, color=CHALK), 1)
        r2 = slot(MathTex(r"\text{height}\times\tfrac12", font_size=LANE_SIZE, color=CHALK), 2)
        self.go(w("Stretch it"), Transform(cp, wide), FadeIn(r1, shift=UP * 0.1), rt=1.0, sfx="swish",
                gain=FX_MOVE)
        self.go(w("squash it"), Transform(cp, flat), FadeIn(r2, shift=UP * 0.1), rt=1.0, sfx="swish",
                gain=FX_MOVE)
        # "Twice as wide and half as tall, the area hasn't changed."
        r3 = slot(MathTex(r"2\times\tfrac12", r"=", r"1", font_size=LANE_SIZE, color=CHALK), 3)
        r3[2].set_color(TEAL)
        self.go(w("Twice as wide"), FadeIn(r3, shift=UP * 0.1), rt=0.4)
        A2 = mid_label(2, 4, "A", size=56, frac=0.5).set_z_index(3)
        self.go(w("area hasn't changed"), FadeIn(A2, scale=1.4), pulse(r3[2], 1.3), rt=0.45, sfx="bell1",
                gain=FX_KEY)
        # "And look where it lands. It sits on the curve exactly, from two to four."
        top = PL.curve(2, 4, color=TEAL, width=8).set_z_index(4)
        self.go(w("look where it lands"), Create(top), rt=0.7)
        self.go(w("on the curve exactly"), StrokePulse(top, CHALK, 1.6), rt=0.7, sfx="t3", gain=FX_TICK)
        self.go(w("from two to four"), ax.tick_labels[4].animate.set_color(TEAL).scale(1.3),
                pulse(ax.tick_labels[2], 1.25), rt=0.5)
        # "That's the special thing about one over x."
        self.go(w("special thing"), FadeOut(VGroup(r1, r2, r3)), FadeOut(top), rt=0.4)
        self.go(w("about one over x"), StrokePulse(cv[1], GOLD, 2.0), rt=0.8)
        # "Double x and the height halves, so the curve maps onto itself."
        eq = slot(MathTex(r"\left(x,\tfrac1x\right)", r"\;\to\;", r"\left(2x,\tfrac1{2x}\right)",
                          font_size=LANE_SIZE, color=CHALK), 1)
        eq[2].set_color(GOLD)
        dot = Dot(PL.p(1, 1), radius=0.09, color=GOLD).set_z_index(5)
        self.go(w("Double x"), FadeIn(eq, shift=UP * 0.1), FadeIn(dot, scale=1.6), rt=0.5)
        self.go(w("height halves"), dot.animate(path_arc=-PI / 3).move_to(PL.p(2, 0.5)), rt=0.8)
        ghost = PL.curve(0.53, 4.45).set_stroke(GOLD, 4, opacity=0.8).set_z_index(4)
        self.add(ghost)
        self.go(w("maps onto itself"), Transform(ghost, scale_about_axis(ghost.copy(), 2, 0.5)), rt=0.9,
                sfx="chime", gain=FX_KEY)
        self.retire_all(keep=(ax, cv, reg, A, cp, A2, an))
        self.finish()


# ---------------------------------------------------------------- the doublings
def base_two(self):
    ax, cv, reg, A, an = base_A(self)
    ax.tick_labels[4].set_color(TEAL).scale(1.3)
    s2 = slab(2, 4, TEAL_D, 0.5)
    A2 = mid_label(2, 4, "A", size=56, frac=0.5).set_z_index(3)
    self.add(s2, A2)
    return ax, cv, reg, A, s2, A2, an


class S06Doublings(OX):
    def construct(self):
        w = self.w
        ax, cv, reg, A, s2, A2, an = base_two(self)

        # "So do it again, four to eight. Then again, to sixteen."
        cp = slab(2, 4, TEAL_D, 0.5).set_z_index(2)
        cp[0].set_fill(opacity=0)
        cp[1].set_stroke(opacity=0)
        self.add(cp)
        tall = scale_about_axis(slab(2, 4, TEAL, 0.42), 2, 1).set_z_index(2)
        flat = slab(4, 8, TEAL, 0.42).set_z_index(2)
        self.go(w("do it again"), Transform(cp, tall), rt=0.7, sfx="swish", gain=FX_MOVE)
        self.go(w("four to eight"), Transform(cp, flat), ax.tick_labels[8].animate.set_color(TEAL).scale(1.3),
                rt=0.6)
        A3 = mid_label(4, 8, "A", size=52, frac=0.5).set_z_index(3)
        self.go(self.now, FadeIn(A3, scale=1.4), rt=0.3, sfx="bell1", gain=FX_KEY - 2)
        far = slab(8, 8.9, TEAL_D, 0.5).set_z_index(2)
        arrow = Arrow(PL.p(8.9, 0), PL.p(8.9, 0) + RIGHT * 0.95, buff=0, color=TEAL, stroke_width=4,
                      max_tip_length_to_length_ratio=0.3)
        c16 = MathTex("16", font_size=30, color=TEAL).next_to(arrow.get_end(), DOWN, buff=0.2)
        self.go(w("Then again"), FadeIn(far, shift=RIGHT * 0.2), rt=0.5)
        self.go(w("to sixteen"), GrowArrow(arrow), FadeIn(c16), rt=0.45)
        # "Every doubling adds the same area."
        t0 = w("Every doubling")
        for i, (s, lab) in enumerate(((reg, A), (s2, A2), (cp, A3))):
            self.go(t0 + i * 0.5, FillPulse(s[0], 0.3), pulse(lab, 1.3), rt=0.45, sfx=f"k{i + 1}", gain=FX_TICK)
        # "And from one to eight is three doublings, so three A."
        chain = MathTex("1", r"\xrightarrow{\times2}", "2", r"\xrightarrow{\times2}", "4", r"\xrightarrow{\times2}",
                        "8", font_size=LANE_SIZE, color=CHALK)
        for k in (1, 3, 5):
            chain[k].set_color(GOLD)
        slot(chain, 1)
        self.go(w("from one to eight"), FadeIn(chain, shift=UP * 0.1), rt=0.5)
        self.go(w("three doublings"), LaggedStart(*[pulse(chain[k], 1.3) for k in (1, 3, 5)], lag_ratio=0.4),
                rt=0.7)
        for i, t in enumerate(stagger(w("three doublings"), 3, 0.7, 0.4)):
            self.sfx(t, f"t{i + 1}", FX_TICK)
        three = slot(MathTex(r"\text{area}", "=", "3A", font_size=LANE_SIZE, color=CHALK), 2)
        three[2].set_color(TEAL)
        self.go(w("so three A"), FadeIn(three, shift=UP * 0.1), rt=0.45, sfx="bell2", gain=FX_KEY)
        # "This area isn't measuring how far you go. It counts how many times you double."
        far_t = slot(MathTex(r"8-1=7", font_size=LANE_SIZE, color=DIM), 3)
        ruler = Line(PL.p(1, 0) + UP * 0.03, PL.p(8, 0) + UP * 0.03, color=DIM, stroke_width=7)
        self.go(w("isn't measuring"), FadeIn(far_t, shift=UP * 0.1), rt=0.4)
        self.go(w("how far you go"), Create(ruler), rt=0.6)
        st = cross(far_t)
        self.go(self.now + 0.1, Create(st), FadeOut(ruler), rt=0.35, sfx="thud", gain=FX_BREAK)
        t2 = w("counts how many")
        for i, k in enumerate((1, 3, 5)):
            self.go(t2 + 0.33 * i, pulse(chain[k], 1.4), rt=0.3)
        # "And counting multiplications is exactly what a logarithm does."
        self.go(w("counting multiplications"), FadeOut(VGroup(far_t, st)), rt=0.35)
        self.go(w("is exactly"), FillPulse(VGroup(reg[0], s2[0], cp[0]), 0.2), pulse(three[2], 1.2), rt=0.6)
        lg = slot(MathTex(r"\log_2 8", "=", "3", font_size=LANE_SIZE, color=GOLD), 3)
        self.go(w("logarithm does") - 0.2, FadeIn(lg, shift=UP * 0.1), rt=0.5, sfx="chime", gain=FX_KEY)
        l4, l8 = ax.tick_labels[4], ax.tick_labels[8]
        self.retire_all(keep=(ax, cv, reg, A, an), extra=(l4.animate.set_color(DIM).scale(1 / 1.3),
                                                          l8.animate.set_color(DIM).scale(1 / 1.3)))
        self.finish()
