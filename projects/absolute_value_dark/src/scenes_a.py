"""Chapters 1-3: two numbers with the same size, the fold, and the graph of y = |x| (0:00-1:02)."""
from manim import *
import numpy as np

from theme import *
from film import *
from components import (FoldingLine, NumberLineMob, fold_arc, dim_bar, dir_arrow, dot, ring, num_label)


# ---- the full-width number line (S01-S02) -----------------------------------------------------------
def hook_dots(line):
    """-3 rides the negative half (rust); 3 sits on the positive half (teal, a size larger so the
    landing -3 shows inside it)."""
    m3 = line.ride(-3, dot(ORIGIN, RUST, 0.075, z=8))
    p3 = dot(LINE.p(3), TEAL, 0.115, z=7)
    return m3, p3


def zero_pin():
    return ring(LINE.p(0), INK, 0.15, 3)


def fold_arcs(phi):
    return VGroup(*[fold_arc(LINE, a, phi) for a in (1, 2, 3)])


def flash(pt, color=TEAL):
    """A ring that widens and fades at pt."""
    c = ring(pt, color, 0.12, 4)
    return c, c.animate(rate_func=rush_from).scale(2.6).set_stroke(opacity=0)


def same_size_bars():
    return VGroup(dim_bar(LINE, 0, -3), dim_bar(LINE, 0, 3))


def top_formula():
    """|-3| = |3|, with the four bars as their own parts."""
    m = bars("|", "{-3}", "|", "=", "|", "3", "|")
    m[1].set_color(RUST)
    m[5].set_color(TEAL)
    return m


def three_labels():
    return VGroup(*[tex("3", size=36, color=TEAL).move_to(LINE.p(x) + UP * 1.12) for x in (-1.5, 1.5)])


def meaning_row():
    m = tex(r"|x|", "=", r"\text{distance from }0", size=46).move_to(TOP_ROW)
    m[0].set_color(TEAL)
    return m


class S01Hook(Film):
    """0:00 "How can two completely different numbers have exactly the same size? What happens when we
    fold the number line?" The hook shows only what the voice says: two numbers, their two equal
    sizes, and the fold."""

    def construct(self):
        w = self.w
        line = FoldingLine()
        m3, p3 = hook_dots(line)
        self.add(line)

        self.go(w("two completely"), FadeIn(m3, scale=2.2), FadeIn(p3, scale=2.2), rt=0.4, sfx="n1", gain=FX_NOTE)
        self.add(m3)
        self.go(w("numbers"), line.neg_labels[-3].animate.set_color(RUST).scale(1.25),
                line.pos.labels[3].animate.set_color(TEAL).scale(1.25), rt=0.4)
        sz = same_size_bars()
        self.go(w("same size"), Create(sz[0]), Create(sz[1]), rt=0.7, sfx="n2", gain=FX_NOTE)
        self.go(w("size?", end=True) + 0.35, StrokePulse(sz, TEAL, 1.7), rt=0.8)
        self.go(w("What happens"), FadeOut(sz), rt=0.4)

        # the fold: a small lift on "fold", then the whole negative half turns over zero
        phi = ValueTracker(0.0)
        line.add_updater(lambda m: m.set_phi(phi.get_value()))
        self.add(phi)
        self.go(w("fold the number"), phi.animate(rate_func=there_and_back).set_value(0.22), rt=0.9,
                sfx="swish", gain=FX_MOVE - 4)
        pin = zero_pin()
        self.go(w("Keep zero"), FadeIn(pin, scale=1.6), Indicate(line.pos.labels[0], color=INK), rt=0.5,
                sfx="t1", gain=FX_TICK)
        arcs = always_redraw(lambda: fold_arcs(phi.get_value()))
        self.add(arcs)
        self.go(w("slowly fold"), phi.animate.set_value(PI), rt=3.0, rate_func=smooth, sfx="whoosh",
                gain=FX_MOVE)
        self.finish()


class S02Fold(Film):
    """0:13 -1, -2 and -3 land on 1, 2 and 3: the bars measure how far from zero, not which way."""

    def construct(self):
        w = self.w
        line = FoldingLine(phi=PI)
        m3, p3 = hook_dots(line)
        line.neg_labels[-3].set_color(RUST).scale(1.25)
        line.pos.labels[3].set_color(TEAL).scale(1.25)
        pin = zero_pin()
        arcs = fold_arcs(PI)
        self.add(line, m3, p3, pin, arcs)

        for k, (phrase, cue) in enumerate((("Negative one lands", "lands on positive one"),
                                            ("Negative two lands", "lands on positive two"),
                                            ("negative three lands", "exactly on positive"))):
            n = k + 1
            if n == 3:
                self.go(w("And negative three"), pulse(m3, 1.8), pulse(line.neg_labels[-3], 1.2), rt=0.6)
            gain, kind = (FX_KEY, "bell1") if n == 3 else (FX_TICK, f"t{n}")
            self.flash(w(cue), LINE.p(n), pulse(line.neg_labels[-n], 1.3), pulse(line.pos.labels[n], 1.3),
                       StrokePulse(arcs[k], RUST, 1.8), sfx=kind, gain=gain)

        top = top_formula()
        self.go(w("Now you can see"), Write(top), rt=0.6, sfx="n1", gain=FX_NOTE)
        bar_glyphs = VGroup(top[0], top[2], top[4], top[6])
        self.go(w("bars"), Indicate(bar_glyphs, color=TEAL, scale_factor=1.25), rt=0.3)

        # unfold: the direction comes back
        phi = ValueTracker(PI)
        line.add_updater(lambda m: m.set_phi(phi.get_value()))
        self.add(phi)
        self.go(w("are not actually"), phi.animate.set_value(0.0), FadeOut(arcs), rt=0.9, sfx="swish",
                gain=FX_MOVE)
        line.clear_updaters()
        arrows = VGroup(dir_arrow(LINE, 0, -3), dir_arrow(LINE, 0, 3))
        self.go(w("direction."), GrowArrow(arrows[0]), GrowArrow(arrows[1]), rt=0.5, sfx="n2", gain=FX_NOTE)
        sz = same_size_bars()
        self.go(w("how far"), ReplacementTransform(arrows, sz), rt=0.5, sfx="n3", gain=FX_NOTE)
        threes = three_labels()
        self.go(w("from zero,"), FadeIn(threes, shift=UP * 0.1), rt=0.4)
        mr = meaning_row()
        self.go(w("the absolute value is."), AddTextLetterByLetter(mr[0]), AddTextLetterByLetter(mr[1]),
                AddTextLetterByLetter(mr[2]), Indicate(bar_glyphs, color=TEAL), rt=0.9, sfx="chime",
                gain=FX_KEY - 2)
        # chapter change in the reference style: everything fades to an empty canvas
        t_fade = max(self.now + 0.4, self.END - 0.65)
        if t_fade + 0.45 <= self.END:
            self.go(t_fade, *[FadeOut(m) for m in self.mobjects if m is not self.bg], rt=0.45)
        self.finish()


# ---- the graph (S03-S04) --------------------------------------------------------------------------
GR = 3.0   # the graph runs from -3 to 3


def graph_x_axis():
    return NumberLineMob(GRAPH, -3.6, 3.6, labelled=(-3, -2, -1, 1, 2, 3), size=28)


def graph_y_axis():
    ax = Line(GRAPH.p(0, -3.25), GRAPH.p(0, 3.25), color=INK, stroke_width=3)
    ticks = VGroup(*[Line(GRAPH.p(0, n) + LEFT * 0.09, GRAPH.p(0, n) + RIGHT * 0.09, color=INK, stroke_width=2.55)
                     for n in (-3, -2, -1, 1, 2, 3)])
    labels = VGroup(*[num_label(n, 28).next_to(GRAPH.p(0, n), LEFT, buff=0.18) for n in (-3, -2, -1, 1, 2, 3)])
    g = VGroup(ax, ticks, labels)
    g.ax, g.ticks, g.labels = g
    return g


def axis_names():
    x = tex("x", size=34, color=CONTEXT).move_to(GRAPH.p(3.6) + DOWN * 0.38 + RIGHT * 0.05)
    y = tex("y", size=34, color=CONTEXT).move_to(GRAPH.p(0, 3.25) + RIGHT * 0.32)
    return VGroup(x, y)


def right_half(color=INK):
    return Line(GRAPH.p(0, 0), GRAPH.p(GR, GR), color=color, stroke_width=6).set_z_index(3)


def left_half(theta=0.0, color=INK):
    """y = x for x in [-3, 0], flipped about the x-axis by theta (pi = flipped up: y = |x|)."""
    return Line(GRAPH.p(-GR, -GR * np.cos(theta)), GRAPH.p(0, 0), color=color, stroke_width=6).set_z_index(3)


STICK_X = (-3, -2, -1, 1, 2, 3)


def stick(x, theta=0.0, color=AMBER):
    y = x * (np.cos(theta) if x < 0 else 1.0)
    return Line(GRAPH.p(x, 0), GRAPH.p(x, y), color=color, stroke_width=4).set_z_index(2)


def v_graph():
    return VGroup(left_half(PI, TEAL), right_half(TEAL))


def graph_anchor_abs():
    m = anchor("y", "=", "|x|")
    m[2].set_color(TEAL)
    return m


class S03Graph(Film):
    """0:31 The line becomes the x-axis; y = x; take the absolute value of every output: the half
    above zero stays, the half below zero flips up, and the line becomes the V of y = |x|."""

    def construct(self):
        w = self.w
        line = FoldingLine()
        m3, p3 = hook_dots(line)
        line.neg_labels[-3].set_color(RUST).scale(1.25)
        line.pos.labels[3].set_color(TEAL).scale(1.25)
        pin = zero_pin()
        top = top_formula()
        sz = same_size_bars()
        threes = three_labels()
        mr = meaning_row()
        self.add(line, m3, p3, pin, top, sz, threes, mr)

        self.go(w("No, wait."), *[FadeOut(m) for m in (m3, p3, pin, top, sz, threes, mr)], rt=0.4)
        t0, rt, _, _ = move(0)
        xa = graph_x_axis()
        old_marks = VGroup(line.pos.tick_group, line.pos.label_group, *line.neg_ticks.values(),
                           *line.neg_labels.values())
        self.go(t0, ReplacementTransform(VGroup(line.pos.axis, line.neg_axis), xa.axis), FadeOut(old_marks),
                FadeIn(VGroup(xa.tick_group, xa.label_group), rate_func=squish_rate_func(smooth, 0.5, 1.0)),
                rt=rt, sfx="swish", gain=FX_MOVE)
        self.go(w("more interesting."), StrokePulse(xa.axis, TEAL, 1.8), rt=0.7)

        ya = graph_y_axis()
        names = axis_names()
        self.go(w("Come,"), Create(ya.ax), FadeIn(ya.ticks), FadeIn(ya.labels), FadeIn(names), rt=0.8)
        lr = VGroup(left_half(), right_half())
        self.go(w("Draw the graph"), Create(lr), rt=0.85, rate_func=linear, sfx="swish", gain=FX_MOVE - 2)
        a1 = anchor("y", "=", "x")
        self.go(w("y equals x."), FadeIn(a1, shift=DOWN * 0.12), rt=0.4, sfx="n1", gain=FX_NOTE)
        self.go(w("straight line passing"), StrokePulse(lr, TEAL, 1.6), rt=0.6)
        o = dot(GRAPH.p(0, 0), INK, 0.08)
        self.flash(w("through zero."), GRAPH.p(0, 0), FadeIn(o, scale=2), color=INK, rt=0.6, sfx="t1", gain=FX_TICK)
        self.go(w("watch carefully."), StrokePulse(lr, None, 1.6), rt=0.6)

        r1 = row(r"y", r"\;\to\;", r"|y|", n=1)
        r1[2].set_color(TEAL)
        self.go(w("absolute value of every"), FadeIn(r1, shift=UP * 0.12), rt=0.4, sfx="n2", gain=FX_NOTE)
        sticks = VGroup(*[stick(x) for x in STICK_X])
        self.go(w("every output."), LaggedStart(*[Create(s) for s in sticks], lag_ratio=0.15), rt=0.8)

        # the half above zero stays
        right = lr[1]
        rs = VGroup(*sticks[3:])
        self.go(w("this part of the line"), StrokePulse(right, None, 1.7), rt=0.6)
        self.go(w("above zero"), right.animate.set_color(TEAL), rs.animate.set_color(TEAL), rt=0.5,
                sfx="t2", gain=FX_TICK)
        self.go(w("stays exactly"), StrokePulse(VGroup(right, rs), TEAL, 1.6), rt=0.6)

        # the half below zero flips up
        th = ValueTracker(0.0)
        left = always_redraw(lambda: left_half(th.get_value(), RUST))
        ls = always_redraw(lambda: VGroup(*[stick(x, th.get_value(), RUST) for x in STICK_X[:3]]))
        self.go(w("below zero"), lr[0].animate.set_color(RUST), *[s.animate.set_color(RUST) for s in sticks[:3]],
                rt=0.4)
        self.snap(self.now, th, left, ls, remove=[lr[0], *sticks[:3]])
        self.go(w("flips upward,"), th.animate.set_value(PI), rt=1.0, rate_func=smooth, sfx="whoosh",
                gain=FX_MOVE)
        v = v_graph()
        self.snap(self.now, v[0], remove=[left, th])
        fixed_ls = VGroup(*[stick(x, PI, RUST) for x in STICK_X[:3]])
        self.snap(self.now, fixed_ls, remove=[ls])
        self.go(w("our straight line"), StrokePulse(VGroup(v[0], right), None, 1.6), rt=0.6)
        self.go(w("perfect V."), FadeOut(fixed_ls), FadeOut(rs), v[0].animate.set_color(TEAL), rt=0.4)
        self.remove(right)
        self.add(v)
        self.go(self.now, StrokePulse(v, TEAL, 1.7), rt=0.7, sfx="n3", gain=FX_NOTE)
        a2 = graph_anchor_abs()
        self.go(w("graph of y equals the"), Indicate(a1, color=TEAL, scale_factor=1.1), rt=0.5)
        self.go(w("absolute value of x."), ReplacementTransform(a1, a2), FadeOut(r1), rt=0.5,
                sfx="bell2", gain=FX_KEY)
        self.finish()
