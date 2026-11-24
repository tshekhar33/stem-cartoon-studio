"""Chapters 4-5: |x - 2| = 3 by walking three steps from 2, then three right and four up, and the
3-4-5 triangle (1:02-2:04)."""
from manim import *
import numpy as np

from theme import *
from film import *
from components import NumberLineMob, dot, ring, hop_arc, delta_at
from scenes_a import (graph_x_axis, graph_y_axis, axis_names, v_graph, graph_anchor_abs, flash)


# ---- |x - 2| = 3 on the number line (S04-S05) -------------------------------------------------------
def shift_line():
    return NumberLineMob(SHIFT, -2.6, 6.6, labelled=range(-2, 7), size=30)


def shift_anchor():
    m = anchor(r"|x-2|", "=", "3")
    return m


def dist_row():
    m = row(r"\text{distance from }x\text{ to }2", "=", "3", n=1)
    m[0].set_color(TEAL)
    return m


def answer_row(both=True):
    if both:
        m = row("x=5", r"\quad\text{or}\quad", "x=-1", n=2)
        m[0].set_color(ACTIVE)
        m[2].set_color(ACTIVE)
    else:
        m = row("x=5", n=2, color=ACTIVE)
    return m


def hop_set(a, b):
    """The dashed hops from a to b, one integer at a time."""
    step = 1 if b > a else -1
    return VGroup(*[hop_arc(SHIFT.p(x), SHIFT.p(x + step)).set_z_index(3) for x in range(a, b, step)])


def answer_dot(x):
    return dot(SHIFT.p(x), ACTIVE, 0.1, z=8)


class S04Shift(Film):
    """1:02 |x - 2| = 3 without moving symbols: stand at 2 and walk three steps either way."""

    def construct(self):
        w = self.w
        xa = graph_x_axis()
        ya = graph_y_axis()
        names = axis_names()
        o = dot(GRAPH.p(0, 0), INK, 0.08)
        v = v_graph()
        a2 = graph_anchor_abs()
        self.add(xa, ya, names, o, v, a2)

        self.go(w("this V is"), pulse(a2, 1.1), rt=0.5)
        self.go(w("hiding something"), StrokePulse(v, TEAL, 1.8), rt=0.8)
        t0, rt, _, _ = move(1)
        sl = shift_line()
        self.go(t0, FadeOut(ya), FadeOut(names), FadeOut(o), FadeOut(v), FadeOut(a2), ReplacementTransform(xa, sl),
                rt=rt, sfx="swish", gain=FX_MOVE)

        an = shift_anchor()
        self.go(w("absolute value of x minus"), FadeIn(an[0], shift=DOWN * 0.12), rt=0.4, sfx="n1", gain=FX_NOTE)
        self.go(w("equals three."), FadeIn(an[1:], shift=LEFT * 0.1), rt=0.4, sfx="n2", gain=FX_NOTE)

        alg = VGroup(row("x-2=3", n=1, color=CONTEXT), row("x-2=-3", n=2, color=CONTEXT))
        self.go(w("solve that"), FadeIn(alg, shift=UP * 0.1), rt=0.5)
        self.go(w("moving symbols"), Wiggle(alg, scale_value=1.04, rotation_angle=0.02 * TAU), rt=0.7)
        self.go(w("don't need"), FadeOut(alg, shift=LEFT * 0.3), rt=0.4)

        p2 = dot(SHIFT.p(2), INK, 0.085)
        self.go(w("place a point"), FadeIn(p2, scale=2), Indicate(sl.labels[2], color=INK), rt=0.4,
                sfx="n3", gain=FX_NOTE)
        self.feet = SHIFT.p(2)
        self.guide = delta_at(self.feet)
        self.go(w("our number line."), FadeIn(self.guide, shift=DOWN * 0.2), rt=0.5)

        q0 = tex("?", size=40, color=AMBER).move_to(SHIFT.p(2) + UP * 0.85)
        self.go(w("one question:"), FadeIn(q0, scale=1.4), rt=0.4)
        self.go(w("which numbers"), LaggedStart(*[Indicate(sl.labels[n], color=AMBER, scale_factor=1.3)
                                                  for n in range(-2, 7)], lag_ratio=0.1), rt=1.0)
        r1 = dist_row()
        self.go(w("three units away"), FadeIn(r1, shift=UP * 0.12), rt=0.5, sfx="n4", gain=FX_NOTE)
        qs = VGroup(*[tex("?", size=44, color=AMBER).move_to(SHIFT.p(x) + UP * 0.95) for x in (0.5, 3.5)])
        self.go(w("away from two?", end=True) + 0.05, ReplacementTransform(VGroup(q0, q0.copy()), qs), rt=0.4)

        # three steps to the right
        self.go(w("Move three"), FadeOut(qs), rt=0.3)
        right = self.steps(w("steps to the right,") , [SHIFT.p(3), SHIFT.p(4), SHIFT.p(5)], 0.38,
                           trail_color=TEAL)
        d5 = answer_dot(5)
        r2 = answer_row(False)
        self.go(w("land on five."), FadeIn(d5, scale=2), sl.labels[5].animate.set_color(ACTIVE).scale(1.2),
                FadeIn(r2, shift=UP * 0.12), rt=0.5, sfx="bell1", gain=FX_KEY)

        # back to 2, three steps to the left
        self.steps(w("But move"), [SHIFT.p(2)], 0.4, slide=True)
        left = self.steps(w("steps to the left,"), [SHIFT.p(1), SHIFT.p(0), SHIFT.p(-1)], 0.38,
                          trail_color=TEAL)
        dm1 = answer_dot(-1)
        r2b = answer_row(True)
        self.go(w("negative one."), FadeIn(dm1, scale=2), sl.labels[-1].animate.set_color(ACTIVE).scale(1.2),
                ReplacementTransform(r2, r2b), rt=0.5, sfx="bell2", gain=FX_KEY)
        self.go(w("Two different"), pulse(d5, 1.6), pulse(dm1, 1.6), rt=0.6)
        self.go(w("simple idea:"), Indicate(r1, color=TEAL, scale_factor=1.06), rt=0.6)
        self.go(w("distance doesn't care"), StrokePulse(VGroup(right, left), TEAL, 1.9), pulse(r1, 1.06), rt=0.9,
                sfx="chime", gain=FX_KEY - 2)
        self.go(w("you traveled."), pulse(d5, 1.5), pulse(dm1, 1.5), rt=0.6)
        self.finish()


# ---- three right, four up (S05-S06) ---------------------------------------------------------------
GX = (-0.6, 4.6)


def grid_x_axis():
    return NumberLineMob(GRID, GX[0], GX[1], labelled=(1, 2, 3, 4), size=28)


def grid_y_axis():
    ax = Line(GRID.p(0, -0.45), GRID.p(0, 4.5), color=INK, stroke_width=3)
    ticks = VGroup(*[Line(GRID.p(0, n) + LEFT * 0.09, GRID.p(0, n) + RIGHT * 0.09, color=INK, stroke_width=2.55)
                     for n in (1, 2, 3, 4)])
    labels = VGroup(*[tex(str(n), size=28, color=CONTEXT).next_to(GRID.p(0, n), LEFT, buff=0.18) for n in (1, 2, 3, 4)])
    g = VGroup(ax, ticks, labels)
    g.ax, g.ticks, g.labels = g
    return g


def grid_lines():
    g = VGroup()
    for n in range(1, 5):
        g.add(Line(GRID.p(n, 0), GRID.p(n, 4.4), color=CONTEXT, stroke_width=1.5, stroke_opacity=0.35))
        g.add(Line(GRID.p(0, n), GRID.p(4.4, n), color=CONTEXT, stroke_width=1.5, stroke_opacity=0.35))
    return g.set_z_index(-5)


def legs(fr=GRID):
    a = Line(fr.p(0, 0), fr.p(3, 0), color=AMBER, stroke_width=6).set_z_index(3)
    b = Line(fr.p(3, 0), fr.p(3, 4), color=AMBER, stroke_width=6).set_z_index(3)
    return VGroup(a, b)


def hyp(fr=GRID):
    return Line(fr.p(3, 4), fr.p(0, 0), color=TEAL, stroke_width=6).set_z_index(4)


def tri_fill(fr=GRID):
    return Polygon(fr.p(0, 0), fr.p(3, 0), fr.p(3, 4), stroke_width=0, fill_color=TEAL_2,
                   fill_opacity=0.16).set_z_index(-2)


def right_mark(fr=GRID):
    s = 0.22
    c = fr.p(3, 0)
    return VMobject().set_points_as_corners([c + LEFT * s, c + LEFT * s + UP * s, c + UP * s]).set_stroke(
        INK, 2.5).set_z_index(3)


def leg_labels(fr=GRID):
    three = tex("3", size=36, color=AMBER).move_to(fr.p(1.5, 0) + DOWN * 0.42)
    four = tex("4", size=36, color=AMBER).move_to(fr.p(3, 2) + RIGHT * 0.4)
    return VGroup(three, four)


def hyp_label(fr=GRID):
    n = np.array([-4.0, 3.0, 0.0]) / 5
    return tex("5", size=38, color=TEAL).move_to(fr.p(1.5, 2) + n * 0.42)


def walk_anchor():
    m = anchor("3", "+", "4", "=", "7")
    m[0].set_color(AMBER)
    m[2].set_color(AMBER)
    return m


def pyth_row(full=True):
    parts = [r"\sqrt{3^2+4^2}"] + (["=", "5"] if full else [])
    m = row(*parts, n=1)
    if full:
        m[2].set_color(TEAL)
    return m


def not_seven_row():
    m = row("5", r"\neq", "7", n=2)
    m[0].set_color(TEAL)
    m[2].set_color(AMBER)
    return m


class S05Steps(Film):
    """1:36 Add a second direction: three right and four up is seven steps, but the straight way
    back is five (Pythagoras)."""

    def construct(self):
        w = self.w
        sl = shift_line()
        sl.labels[5].set_color(ACTIVE).scale(1.2)
        sl.labels[-1].set_color(ACTIVE).scale(1.2)
        p2 = dot(SHIFT.p(2), INK, 0.085)
        right, left = hop_set(2, 5), hop_set(2, -1)
        d5, dm1 = answer_dot(5), answer_dot(-1)
        an, r1, r2 = shift_anchor(), dist_row(), answer_row(True)
        self.add(sl, p2, right, left, d5, dm1, an, r1, r2)
        self.stand(SHIFT.p(-1))

        self.go(w("But so far"), StrokePulse(sl.axis, None, 1.7), rt=0.6)
        self.go(w("left and right."), StrokePulse(left, AMBER, 1.8), rt=0.38)
        self.go(w("right.", after=w("left and right.")), StrokePulse(right, AMBER, 1.8), rt=0.45)

        t0, rt, _, _ = move(2)
        xa = grid_x_axis()
        self.go(t0, *[FadeOut(m) for m in (p2, right, left, d5, dm1, an, r1, r2, self.guide)],
                ReplacementTransform(sl, xa), rt=rt, sfx="swish", gain=FX_MOVE)
        self.guide = None
        ya = grid_y_axis()
        self.go(w("up and down"), Create(ya.ax), FadeIn(ya.ticks), FadeIn(ya.labels), rt=0.7)
        gl = grid_lines()
        self.feet = GRID.p(0, 0)
        g = delta_at(self.feet)
        self.go(w("another direction."), LaggedStart(*[Create(m) for m in gl], lag_ratio=0.08),
                FadeIn(g, shift=DOWN * 0.2), rt=0.8, sfx="n1", gain=FX_NOTE)
        self.guide = g

        a_leg = self.steps(w("steps to the right"), [GRID.p(1, 0), GRID.p(2, 0), GRID.p(3, 0)], 0.34,
                           trail_color=AMBER, trail="line")
        b_leg = self.steps(w("four steps upward."), [GRID.p(3, 1), GRID.p(3, 2), GRID.p(3, 3), GRID.p(3, 4)],
                           0.3, trail_color=AMBER, trail="line")
        lg = legs()
        self.snap(self.now, lg, remove=[a_leg, b_leg])

        a7 = walk_anchor()
        self.go(w("seven units"), FadeIn(a7, shift=DOWN * 0.12), rt=0.45, sfx="n2", gain=FX_NOTE)
        self.go(w("in total."), StrokePulse(lg, AMBER, 1.7), rt=0.6)
        self.flash(w("ended up."), GRID.p(3, 4), sfx="t3", gain=FX_TICK)
        h = hyp()
        self.go(w("straight back"), Create(h), rt=1.0, sfx="swish", gain=FX_MOVE - 2)
        tf, rm = tri_fill(), right_mark()
        self.go(w("triangle appears."), FadeIn(tf), Create(rm), FadeOut(xa.label_group), FadeOut(ya.labels), rt=0.5,
                sfx="n3", gain=FX_NOTE)
        ll = leg_labels()
        self.go(w("is three,"), FadeIn(ll[0], scale=1.3), StrokePulse(lg[0], AMBER, 1.7), rt=0.5,
                sfx="t1", gain=FX_TICK)
        self.go(w("is four,"), FadeIn(ll[1], scale=1.3), StrokePulse(lg[1], AMBER, 1.7), rt=0.5,
                sfx="t2", gain=FX_TICK)
        pr = pyth_row()
        self.go(w("Pythagoras"), FadeIn(pr[0], shift=UP * 0.12), rt=0.5, sfx="n4", gain=FX_NOTE)
        hl = hyp_label()
        self.go(w("is five,"), FadeIn(pr[1:], shift=LEFT * 0.1), FadeIn(hl, scale=1.4), StrokePulse(h, TEAL, 1.8),
                rt=0.6, sfx="bell1", gain=FX_KEY)
        r7 = not_seven_row()
        self.go(w("not seven."), FadeIn(r7, shift=UP * 0.12), rt=0.5, sfx="n5", gain=FX_NOTE)
        self.finish()
