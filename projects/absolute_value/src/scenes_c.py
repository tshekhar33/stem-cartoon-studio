"""Chapters 6-8: 3 + 4i and the circle |z| = 5, the triangle inequality, and back to |-3| = 3 as a
ruler that ignores direction (2:04-3:40)."""
from manim import *
import numpy as np

from theme import *
from film import *
from components import FoldingLine, NumberLineMob, dot, ring, dim_bar, dir_arrow, delta_at
from scenes_a import flash, three_labels
from scenes_b import (grid_x_axis, grid_y_axis, grid_lines, legs, hyp, tri_fill, right_mark, leg_labels,
                      hyp_label, walk_anchor, pyth_row, not_seven_row)


# ---- the complex plane (S06) ------------------------------------------------------------------------
PX = 5.7


def plane_axes(fr=PLANE, ext=PX, opacity=1.0):
    x = Line(fr.p(-ext, 0), fr.p(ext, 0), color=INK, stroke_width=3, stroke_opacity=opacity)
    y = Line(fr.p(0, -5.0), fr.p(0, 5.6), color=INK, stroke_width=3, stroke_opacity=opacity)
    return VGroup(x, y)


def plane_names():
    re = tex(r"\mathrm{Re}", size=30, color=CONTEXT).move_to(PLANE.p(PX, 0) + DOWN * 0.36 + LEFT * 0.1)
    im = tex(r"\mathrm{Im}", size=30, color=CONTEXT).move_to(PLANE.p(0, 5.6) + RIGHT * 0.42 + DOWN * 0.05)
    return VGroup(re, im)


def z_dot():
    return dot(PLANE.p(3, 4), INK, 0.08, z=8)


def z_label():
    return tex("3+4i", size=38, color=INK).move_to(PLANE.p(3, 4) + np.array([0.95, 0.32, 0]))


def mag_anchor(full=True):
    parts = [r"|3+4i|"] + (["=", "5"] if full else [])
    m = anchor(*parts)
    if full:
        m[2].set_color(TEAL)
    return m


def five_ring_dots(n=36):
    a0 = np.arctan2(4, 3)
    return VGroup(*[dot(PLANE.p(5 * np.cos(a0 + TAU * k / n), 5 * np.sin(a0 + TAU * k / n)), TEAL_2, 0.05, z=5)
                    for k in range(1, n)])


def five_circle():
    return Circle(radius=5 * PLANE.u, stroke_color=TEAL, stroke_width=5).move_to(PLANE.o).set_z_index(1)


def circle_row(n=1):
    m = row(r"|z|", "=", "5", n=n)
    m[0].set_color(TEAL)
    return m


def recap_rows():
    r1 = row(r"|{-3}|", "=", "3", n=1)
    r2 = row("y", "=", r"|x|", n=2)
    r1[0].set_color(TEAL)
    r2[2].set_color(TEAL)
    return r1, r2


class S06Circle(Film):
    """2:04 The same distance is the magnitude of 3 + 4i; every point five away from zero makes the
    circle |z| = 5. Recap: folded line, V, circle."""

    def construct(self):
        w = self.w
        xa, ya, gl = grid_x_axis(), grid_y_axis(), grid_lines()
        lg, h, tf, rm = legs(), hyp(), tri_fill(), right_mark()
        ll, hl = leg_labels(), hyp_label()
        a7, pr, r7 = walk_anchor(), pyth_row(), not_seven_row()
        self.add(xa.axis, xa.tick_group, ya.ax, ya.ticks, gl, lg, h, tf, rm, ll, hl, a7, pr, r7)
        self.stand(GRID.p(3, 4))

        t0, rt, _, _ = move(3)
        pa = plane_axes()
        lg2, h2, tf2, rm2 = legs(PLANE), hyp(PLANE), tri_fill(PLANE), right_mark(PLANE)
        self.go(t0, *[FadeOut(m) for m in (gl, ll, hl, a7, pr, r7, self.guide, ya.ticks, xa.tick_group)],
                ReplacementTransform(xa.axis, pa[0]), ReplacementTransform(ya.ax, pa[1]),
                ReplacementTransform(lg, lg2), ReplacementTransform(h, h2), ReplacementTransform(tf, tf2),
                ReplacementTransform(rm, rm2), rt=rt, sfx="whoosh", gain=FX_MOVE)
        self.guide = None

        self.go(w("exact same distance"), StrokePulse(h2, TEAL, 1.9), rt=0.7)
        names = plane_names()
        self.go(w("magnitude of the"), FadeIn(names), rt=0.5)
        self.go(w("complex number."), StrokePulse(pa, None, 1.6), rt=0.6)
        zd, zl = z_dot(), z_label()
        self.go(w("three plus four i"), FadeIn(zd, scale=2), FadeIn(zl, shift=LEFT * 0.1), rt=0.5,
                sfx="n1", gain=FX_NOTE)
        self.go(w("three across"), StrokePulse(lg2[0], AMBER, 1.8), rt=0.5, sfx="t1", gain=FX_TICK)
        self.go(w("four up,"), StrokePulse(lg2[1], AMBER, 1.8), rt=0.5, sfx="t2", gain=FX_TICK)
        ma = mag_anchor()
        self.go(w("its magnitude"), FadeIn(ma[0], shift=DOWN * 0.12), rt=0.4, sfx="n2", gain=FX_NOTE)
        self.go(w("is five."), FadeIn(ma[1:], shift=LEFT * 0.1), StrokePulse(h2, TEAL, 1.8), rt=0.5,
                sfx="bell1", gain=FX_KEY)

        pts = five_ring_dots()
        self.go(w("every possible point"), LaggedStart(*[FadeIn(p, scale=2.0) for p in pts], lag_ratio=0.12),
                rt=3.2, sfx="sparkle", gain=FX_NOTE)
        self.go(w("What shape"), Indicate(pts, color=TEAL, scale_factor=1.15), rt=0.8)
        circ = five_circle()
        cr = circle_row(1)
        self.go(w("A circle."), Create(circ), FadeIn(cr, shift=UP * 0.12), rt=0.9, sfx="bell2", gain=FX_KEY)

        # recap: folded line, V, circle
        self.go(w("We've gone"), cr.animate.move_to(row_pos(3)), rt=0.4)
        r1, r2 = recap_rows()
        self.go(w("folded number line"), FadeIn(r1, shift=UP * 0.12), rt=0.4, sfx="n3", gain=FX_NOTE)
        self.go(w("V-shaped graph,"), FadeIn(r2, shift=UP * 0.12), rt=0.4, sfx="n4", gain=FX_NOTE)
        self.go(w("now to a circle."), pulse(cr, 1.1), StrokePulse(circ, TEAL, 1.6), rt=0.6, sfx="n5", gain=FX_NOTE)
        self.finish()


# ---- the triangle inequality (S07) ------------------------------------------------------------------
def tri_axes():
    x = Line(TRI.p(-0.6, 0), TRI.p(7.4, 0), color=CONTEXT, stroke_width=2.5, stroke_opacity=0.55)
    y = Line(TRI.p(0, -0.5), TRI.p(0, 4.5), color=CONTEXT, stroke_width=2.5, stroke_opacity=0.55)
    return VGroup(x, y).set_z_index(-4)


def b_tip(deg):
    a = np.radians(deg)
    return np.array([3 + 4 * np.cos(a), 4 * np.sin(a)])


def vec(p0, p1, color, width=6, z=4):
    return Arrow(p0, p1, buff=0, color=color, stroke_width=width, tip_length=0.22,
                 max_tip_length_to_length_ratio=0.2).set_z_index(z)


def labelled_vectors(deg):
    """a (3 across), b (length 4 at angle deg from the tip of a), a + b, and their labels."""
    tip = b_tip(deg)
    a = vec(TRI.p(0, 0), TRI.p(3, 0), AMBER)
    b = vec(TRI.p(3, 0), TRI.p(*tip), AMBER)
    s = vec(TRI.p(0, 0), TRI.p(*tip), TEAL, z=5)
    la = tex("a", size=38, color=AMBER).move_to(TRI.p(1.5, 0) + DOWN * 0.4)
    bd = np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg)), 0])
    nb = np.array([bd[1], -bd[0], 0])
    lb = tex("b", size=38, color=AMBER).move_to(TRI.p(3, 0) + TRI.u * 2 * bd + nb * 0.38)
    sd = np.array([tip[0], tip[1], 0]) / max(np.hypot(*tip), 1e-6)
    ns = np.array([-sd[1], sd[0], 0])
    ls = tex("a+b", size=36, color=TEAL).move_to(TRI.p(tip[0] / 2, tip[1] / 2) + ns * 0.48)
    return VGroup(a, b, s, la, lb, ls)


def sum_row():
    m = row(r"|a|+|b|", "=", "7", n=1)
    m[0].set_color(AMBER)
    return m


def tri_anchor():
    m = anchor(r"|a+b|", r"\le", r"|a|+|b|")
    m[0].set_color(TEAL)
    m[2].set_color(AMBER)
    return m


class S07Triangle(Film):
    """2:31 Seven steps, five straight: the straight path is never longer than the two movements, for
    any two movements. That is the triangle inequality, for numbers, complex numbers and vectors."""

    def construct(self):
        w = self.w
        pa, names = plane_axes(), plane_names()
        lg, h, tf, rm = legs(PLANE), hyp(PLANE), tri_fill(PLANE), right_mark(PLANE)
        zd, zl, ma = z_dot(), z_label(), mag_anchor()
        pts, circ = five_ring_dots(), five_circle()
        r1, r2 = recap_rows()
        cr = circle_row(3)
        self.add(pa, names, lg, h, tf, rm, zd, zl, ma, pts, circ, r1, r2, cr)

        t0, rt, _, _ = move(4)
        ta = tri_axes()
        lg2, h2, tf2, rm2 = legs(TRI), hyp(TRI), tri_fill(TRI), right_mark(TRI)
        self.go(t0, *[FadeOut(m) for m in (names, zd, zl, ma, pts, circ, r1, r2, cr)],
                ReplacementTransform(pa, ta), ReplacementTransform(lg, lg2), ReplacementTransform(h, h2),
                ReplacementTransform(tf, tf2), ReplacementTransform(rm, rm2), rt=rt, sfx="swish", gain=FX_MOVE)

        self.go(w("our triangle."), tf2.animate(rate_func=there_and_back).set_fill(opacity=0.4), rt=0.7)
        a7 = walk_anchor()
        self.go(w("seven units"), FadeIn(a7, shift=DOWN * 0.12), rt=0.4, sfx="n1", gain=FX_NOTE)
        self.go(w("moving right"), StrokePulse(lg2[0], AMBER, 1.8), rt=0.45)
        self.go(w("then up,"), StrokePulse(lg2[1], AMBER, 1.8), rt=0.45)
        q1 = row("5", "<", "7", n=1)
        q1[0].set_color(TEAL)
        q1[2].set_color(AMBER)
        self.go(w("only five."), StrokePulse(h2, TEAL, 1.9), FadeIn(q1, shift=UP * 0.12), rt=0.6, sfx="n2",
                gain=FX_NOTE)
        q2 = row(r"\text{straight}", ">", r"\text{right}+\text{up}", "?", n=2)
        q2[1].set_color(RED)
        q2[3].set_color(RED)
        self.go(w("ever be longer"), FadeIn(q2, shift=UP * 0.12), rt=0.5, sfx="t3", gain=FX_TICK)
        self.go(w("two movements combined?"), StrokePulse(lg2, AMBER, 1.8), rt=0.6)
        self.go(w("Think about it."), pulse(q2, 1.06), rt=0.5)

        # any other route is longer
        o, e = TRI.p(0, 0), TRI.p(3, 4)
        routes = VGroup(
            VMobject().set_points_smoothly([o, TRI.p(0.4, 1.6), TRI.p(1.2, 3.4), TRI.p(2.2, 4.4), e]),
            VMobject().set_points_smoothly([o, TRI.p(1.6, -0.3), TRI.p(2.4, 1.0), TRI.p(3.6, 2.2), e]),
            VMobject().set_points_smoothly([o, TRI.p(1.0, 0.4), TRI.p(0.9, 1.7), TRI.p(2.1, 2.1), TRI.p(1.9, 3.3), e]),
        ).set_stroke(GHOST, 4).set_fill(opacity=0).set_z_index(2)
        q2b = row(r"\text{straight}", r"\le", r"\text{right}+\text{up}", n=2)
        q2b[1].set_color(ACTIVE)
        self.go(w("shortest route"), LaggedStart(*[Create(r) for r in routes], lag_ratio=0.25), rt=0.8,
                sfx="swish", gain=FX_MOVE - 3)
        self.go(w("between two points."), FadeOut(routes), StrokePulse(h2, TEAL, 1.8),
                ReplacementTransform(q2, q2b), rt=0.6, sfx="chime", gain=FX_KEY - 3)

        # any two movements: b turns about the tip of a
        deg = ValueTracker(90.0)
        vecs = always_redraw(lambda: labelled_vectors(deg.get_value()))
        v0 = labelled_vectors(90.0)
        sr = sum_row()
        live = row(r"|a+b|", "=", r"0.00", n=2)
        live[0].set_color(TEAL)
        num = DecimalNumber(5.0, num_decimal_places=2, font_size=ROW_SIZE, color=INK).move_to(live[2])
        num.add_updater(lambda m: m.set_value(np.hypot(*b_tip(deg.get_value()))).move_to(live[2], aligned_edge=LEFT))
        tgt = VGroup(v0[0], v0[1], v0[2])
        self.go(w("So no matter"), FadeOut(a7), FadeOut(q1), FadeOut(q2b), FadeOut(tf2), FadeOut(rm2),
                ReplacementTransform(VGroup(lg2[0], lg2[1], h2), tgt), FadeIn(v0[3:]), rt=0.5, sfx="n3",
                gain=FX_NOTE)
        self.snap(self.now, deg, vecs, remove=[tgt, *v0])
        self.go(self.now + 0.05, FadeIn(sr, shift=UP * 0.12), FadeIn(live[:2], shift=UP * 0.12),
                FadeIn(num, shift=UP * 0.12), rt=0.4)
        self.go(self.now, deg.animate.set_value(150.0), rt=1.4, rate_func=smooth, sfx="swish", gain=FX_MOVE - 4)
        an = tri_anchor()
        self.go(w("can never be longer"), deg.animate.set_value(0.0), FadeIn(an, shift=DOWN * 0.12), rt=2.6,
                rate_func=smooth, sfx="n4", gain=FX_NOTE)
        self.go(self.now, pulse(an, 1.08), pulse(VGroup(live[:2], num), 1.1), rt=0.5, sfx="chime", gain=FX_KEY - 2)
        self.go(self.now + 0.1, deg.animate.set_value(60.0), rt=1.0, rate_func=smooth)

        t_ineq = w("triangle inequality,")
        lab = text_row("triangle inequality", n=1, size=34)
        self.go(t_ineq, FadeOut(sr), FadeIn(lab), FadeOut(live[:2]), FadeOut(num), rt=0.5,
                sfx="bell1", gain=FX_KEY)
        self.go(w("most important"), pulse(an, 1.08), rt=0.6)
        self.go(w("in geometry."), pulse(lab, 1.08), rt=0.5)
        e1 = row(r"|{-3}+5|", r"\le", r"|{-3}|+|5|", n=2)
        self.go(w("ordinary numbers,"), FadeIn(e1, shift=UP * 0.12), rt=0.4, sfx="n5", gain=FX_NOTE)
        e2 = row(r"|z+w|", r"\le", r"|z|+|w|", n=3)
        self.go(w("complex numbers"), FadeIn(e2, shift=UP * 0.12), rt=0.4, sfx="n6", gain=FX_NOTE)
        self.go(w("vectors."), StrokePulse(vecs, None, 1.6), rt=0.6)
        self.finish()


# ---- back to the number line: a ruler (S08) ---------------------------------------------------------
def ruler_ticks(x1, step=0.25):
    """Ruler marks hanging from the bar over 0..x1 (x1 may be negative): long at integers."""
    g = VGroup()
    sgn = 1 if x1 > 0 else -1
    k = 0
    while k * step <= abs(x1) + 1e-6:
        x = sgn * k * step
        L = 0.22 if abs(x - round(x)) < 1e-6 else (0.15 if abs(2 * x - round(2 * x)) < 1e-6 else 0.09)
        top = LINE.p(x) + UP * 0.75
        g.add(Line(top, top + DOWN * L, color=TEAL, stroke_width=3))
        k += 1
    return g


def end_formula(full=True):
    parts = ["|", "{-3}", "|"] + (["=", "3"] if full else [])
    m = bars(*parts)
    m[1].set_color(RUST)
    if full:
        m[4].set_color(TEAL)
    return m


class S08Ruler(Film):
    """3:05 Back to |-3| = 3: -3 never moved; we stopped asking which way and asked how far. A ruler
    that ignores direction."""

    def construct(self):
        w = self.w
        ta = tri_axes()
        deg = 60.0
        vecs = labelled_vectors(deg)
        an = tri_anchor()
        lab = text_row("triangle inequality", n=1, size=34)
        e1 = row(r"|{-3}+5|", r"\le", r"|{-3}|+|5|", n=2)
        e2 = row(r"|z+w|", r"\le", r"|z|+|w|", n=3)
        self.add(ta, vecs, an, lab, e1, e2)

        t0, rt, _, _ = move(5)
        line = FoldingLine()
        self.go(t0, *[FadeOut(m) for m in (ta, vecs, an, lab, e1, e2)], rt=0.6, sfx="swish", gain=FX_MOVE)
        self.go(self.now, FadeIn(line), rt=0.6)
        self.go(w("surprisingly simple"), StrokePulse(line.pos.axis, None, 1.6), StrokePulse(line.neg_axis, None, 1.6),
                rt=0.6)

        top = end_formula()
        self.go(w("why does the"), FadeIn(top[:3], shift=DOWN * 0.12), rt=0.4, sfx="n1", gain=FX_NOTE)
        m3 = dot(LINE.p(-3), RUST, 0.1, z=8)
        self.go(w("negative three equal"), FadeIn(m3, scale=2), line.neg_labels[-3].animate.set_color(RUST).scale(1.25),
                rt=0.4)
        self.go(w("equal three?"), FadeIn(top[3:], shift=LEFT * 0.1), rt=0.4, sfx="n2", gain=FX_NOTE)
        self.go(w("never lost"), pulse(m3, 1.7), rt=0.6)
        self.flash(w("its position"), LINE.p(-3), color=RUST, sfx="t1", gain=FX_TICK)

        arr = dir_arrow(LINE, 0, -3)
        self.go(w("stopped asking"), GrowArrow(arr), rt=0.5, sfx="n3", gain=FX_NOTE)
        self.go(w("which direction it"), Indicate(arr.tip, color=AMBER, scale_factor=1.4), rt=0.5)
        self.go(w("it pointed"), Wiggle(arr, scale_value=1.05, rotation_angle=0.015 * TAU), rt=0.6)
        bar_l = dim_bar(LINE, 0, -3)
        th = three_labels()
        self.go(w("how far away"), ReplacementTransform(arr, bar_l), FadeIn(th[0], shift=UP * 0.1), rt=0.5,
                sfx="n4", gain=FX_NOTE)
        self.go(w("That's what absolute"), Indicate(VGroup(top[0], top[2]), color=TEAL, scale_factor=1.25), rt=0.5)
        self.go(w("really is:"), pulse(top, 1.06), rt=0.5)

        tl = ruler_ticks(-3)
        self.go(w("a ruler"), LaggedStart(*[Create(t) for t in tl], lag_ratio=0.12), rt=0.9, sfx="sparkle",
                gain=FX_NOTE - 2)
        bar_r = dim_bar(LINE, 0, 3)
        tr = ruler_ticks(3)
        self.go(w("without caring"), Create(bar_r), LaggedStart(*[Create(t) for t in tr], lag_ratio=0.12),
                FadeIn(th[1], shift=UP * 0.1), line.pos.labels[3].animate.set_color(TEAL).scale(1.25), rt=1.0,
                sfx="chime", gain=FX_KEY - 2)

        # end-screen tail: a point glides along the line; the ruler reads its distance from zero
        t_tail = w("direction.", end=True, after=w("without caring")) + 0.4
        self.feet = LINE.p(4.6)
        g = delta_at(self.feet)
        self.go(t_tail, FadeIn(g, shift=DOWN * 0.2), rt=0.5)
        self.guide = g
        self.wave(self.now + 0.1, 2.0)

        x = ValueTracker(3.0)
        clock = [0.0]
        x0 = self.now

        def glide(m, dt):
            clock[0] += dt
            m.set_value(3.0 * np.cos(TAU * clock[0] / 8.0))
        gd = always_redraw(lambda: dot(LINE.p(x.get_value()), TEAL, 0.1, z=9))
        gbar = always_redraw(lambda: dim_bar(LINE, 0, x.get_value() if abs(x.get_value()) > 0.02 else 0.02,
                                             lift=-0.0 + 0.75, color=TEAL_2, width=5))
        read = always_redraw(lambda: VGroup(tex(r"|x|=", size=34, color=TEAL),
                                            DecimalNumber(abs(x.get_value()), num_decimal_places=1, font_size=34,
                                                          color=TEAL)).arrange(RIGHT, buff=0.1)
                             .move_to(LINE.p(x.get_value() / 2) + UP * 1.55))
        self.go(self.now, FadeOut(bar_l), FadeOut(bar_r), FadeOut(tl), FadeOut(tr), FadeOut(th), rt=0.5)
        self.snap(self.now, x, gbar, gd, read)
        x.add_updater(glide)
        self.at(self.END - 3.2)
        self.wave(self.now, 2.2)
        self.finish()
