"""Chalk layer for the speedometer-calculus photo thumbnail (2026-11-07), on the same vidIQ plate as the 1/x one.
Positions are in photo pixels of the 1280x720 plate.

Left board: the film's distance curve s = t^2/4, the tangent at t = 40 s (slope 20 m/s, through 400 m), and the
note "speed = slope?".
Right board: the film's shrinking windows (20.25, 20.025, 20.0025 m/s for 1 s, 0.1 s, 0.01 s after t = 40 s), and
a boxed v = lim ds/dt in place of the plate's d/dx(ln x) box.

    ~/.venv-manim/bin/manim -s -t -r 1280,720 --disable_caching --media_dir MEDIA chalk.py ChalkLayer
"""
from manim import *
import numpy as np

CHALK = "#E9EFEC"
YCHALK = "#EBD27C"


def P(x, y):
    return np.array([(x - 640) / 90, (360 - y) / 90, 0])


def G(t, s, o=(45, 345), ut=4.2, us=0.24):
    """Graph units (seconds, metres) to the board: 0..50 s is 210 px, 0..600 m is 144 px."""
    return P(o[0] + ut * t, o[1] - us * s)


class ChalkLayer(Scene):
    def construct(self):
        ax = VGroup(Arrow(G(-2, 0), G(53, 0), buff=0, color=CHALK, stroke_width=4, tip_length=0.12),
                    Arrow(G(0, -40), G(0, 640), buff=0, color=CHALK, stroke_width=4, tip_length=0.12))
        curve = VMobject().set_points_smoothly([G(t, t * t / 4) for t in np.linspace(0, 48.5, 50)]).set_stroke(CHALK, 4.5)
        tangent = Line(G(27, 400 + 20 * (27 - 40)), G(50, 400 + 20 * 10), color=YCHALK, stroke_width=4)
        pt = Dot(G(40, 400), radius=0.05, color=YCHALK)
        guides = VGroup(DashedLine(G(40, 0), G(40, 400), dash_length=0.06, color=CHALK, stroke_width=2.6),
                        DashedLine(G(0, 400), G(40, 400), dash_length=0.06, color=CHALK, stroke_width=2.6))
        t40 = MathTex("40", color=CHALK).scale_to_fit_height(0.16).move_to(G(40, 0) + DOWN * 0.22)
        tl = MathTex("t", color=CHALK).scale_to_fit_height(0.15).next_to(G(53, 0), DOWN, buff=0.1)
        sl = MathTex("s", color=CHALK).scale_to_fit_height(0.12).next_to(G(0, 640), RIGHT, buff=0.08)
        eq = MathTex(r"s=\tfrac{t^2}{4}", color=CHALK).scale_to_fit_height(0.4).move_to(P(97, 284))
        note = Text("speed = slope?", font="Patrick Hand", color=YCHALK).scale_to_fit_height(25 / 90).move_to(P(112, 222))
        na = CurvedArrow(P(168, 236), P(203, 262), angle=-0.7, color=YCHALK, stroke_width=3.5, tip_length=0.1)

        seq = MathTex(r"20.25,\;20.025,\;20.0025,\;\dots", color=CHALK).scale_to_fit_width(232 / 90).move_to(P(1150, 222))
        lim = MathTex(r"v=\lim_{\Delta t\to 0}\frac{\Delta s}{\Delta t}", color=YCHALK).scale_to_fit_height(78 / 90)
        lim.move_to(P(1160, 322))
        box = SurroundingRectangle(lim, buff=0.14, color=YCHALK, stroke_width=3.5)
        self.add(ax, curve, guides, tangent, pt, t40, tl, sl, eq, note, na, seq, lim, box)
