"""Chalk layer for the 1/x photo thumbnail (2026-11-05): replaces the reference board's garbled formulas with
exact ones. Positions are in photo pixels of the 1280x720 reference.

Left board: y = 1/x with the slabs [1, 2] and [2, 4] hatched and the note "same area?" (true: both are ln 2,
the film's stretch-and-squash idea).
Right board: n != -1 ?  (the exception everyone memorises; the film asks what sits in the gap).

    ~/.venv-manim/bin/manim -s -t -r 1280,720 --disable_caching --media_dir MEDIA chalk.py ChalkLayer
"""
from manim import *
import numpy as np

CHALK = "#E9EFEC"
YCHALK = "#EBD27C"


def P(x, y):
    return np.array([(x - 640) / 90, (360 - y) / 90, 0])


def G(x, y, o=(45, 345), ux=48, uy=70):
    return P(o[0] + ux * x, o[1] - uy * y)


def hatch(a, b, step=0.16, slope=1.0):
    """Diagonal hatch lines clipped to {a <= x <= b, 0 <= y <= 1/x} (graph units, drawn in pixel space)."""
    lines = VGroup()
    xs = np.linspace(a, b, 400)
    for c in np.arange(a - 2.2, b + 2.2, step):
        # line in pixel space: y_px rises 1 px per x_px * slope; express in graph units
        ys = (xs - c) * slope * 48 / 70
        inside = (ys >= 0) & (ys <= 1 / xs)
        if inside.sum() < 2:
            continue
        i0, i1 = np.where(inside)[0][[0, -1]]
        lines.add(Line(G(xs[i0], ys[i0]), G(xs[i1], ys[i1]), color=CHALK, stroke_width=2.6, stroke_opacity=0.85))
    return lines


class ChalkLayer(Scene):
    def construct(self):
        ax = VGroup(Arrow(G(-0.25, 0), G(4.45, 0), buff=0, color=CHALK, stroke_width=4, tip_length=0.12),
                    Arrow(G(0, -0.25), G(0, 2.2), buff=0, color=CHALK, stroke_width=4, tip_length=0.12))
        curve = VMobject().set_points_smoothly([G(x, 1 / x) for x in np.geomspace(0.47, 4.35, 60)]).set_stroke(CHALK, 4.5)
        edges = VGroup(*[Line(G(x, 0), G(x, 1 / x), color=CHALK, stroke_width=3.2) for x in (1, 2, 4)])
        labs = VGroup(*[MathTex(t, color=CHALK).scale_to_fit_height(0.19).move_to(G(x, 0) + DOWN * 0.24)
                        for t, x in (("1", 1), ("2", 2), ("4", 4))])
        xl = MathTex("x", color=CHALK).scale_to_fit_height(0.14).next_to(G(4.45, 0), DOWN, buff=0.1)
        yl = MathTex("y", color=CHALK).scale_to_fit_height(0.17).next_to(G(0, 2.2), RIGHT, buff=0.08)
        f = Text("same area?", font="Patrick Hand", color=YCHALK).scale_to_fit_height(26 / 90).move_to(P(196, 226))
        fa = CurvedArrow(P(172, 244), P(160, 300), angle=0.6, color=YCHALK, stroke_width=3.5, tip_length=0.1)
        g = MathTex(r"n \neq -1", r"\;?", color=CHALK)
        g[1].set_color(YCHALK)
        g.scale_to_fit_height(44 / 90).move_to(P(1150, 228))
        self.add(hatch(1, 2), hatch(2, 4, slope=-1.0), edges, ax, curve, labs, xl, yl, f, fa, g)
