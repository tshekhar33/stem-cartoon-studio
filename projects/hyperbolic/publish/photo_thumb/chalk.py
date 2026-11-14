"""Chalk layer for the hyperbolic-functions photo thumbnail (2026-11-12), on the same vidIQ plate as the 1/x and
speedometer ones. Positions are in photo pixels of the 1280x720 plate.

Left board: e^x and e^-x and, halfway between them, cosh x (the film's "halfway trick"), with the note "the average?".
Right board: cosh^2 a - sinh^2 a = 1 (the film's hyperbola identity) and a boxed cos x = cosh(ix) (its last turn).

    ~/.venv-manim/bin/manim -s -t -r 1280,720 --disable_caching --media_dir MEDIA chalk.py ChalkLayer
"""
from manim import *
import numpy as np

CHALK = "#E9EFEC"
YCHALK = "#EBD27C"
BCHALK = "#A9CFEA"


def P(x, y):
    return np.array([(x - 640) / 90, (360 - y) / 90, 0])


def G(x, y, o=(140, 415), u=50):
    return P(o[0] + u * x, o[1] - u * y)


def curve(f, x0, x1, color, width=4.2, ymax=3.45):
    xs = [x for x in np.linspace(x0, x1, 120) if f(x) <= ymax]
    return VMobject().set_points_smoothly([G(x, f(x)) for x in xs]).set_stroke(color, width)


class ChalkLayer(Scene):
    def construct(self):
        ax = VGroup(Arrow(G(-2.2, 0), G(2.3, 0), buff=0, color=CHALK, stroke_width=4, tip_length=0.12),
                    Arrow(G(0, -0.15), G(0, 3.6), buff=0, color=CHALK, stroke_width=4, tip_length=0.12))
        ep = curve(np.exp, -2.2, 2.2, CHALK, 3.4)
        em = curve(lambda x: np.exp(-x), -2.2, 2.2, CHALK, 3.4)
        ch = curve(np.cosh, -2.2, 2.2, YCHALK, 5.0)
        lp = MathTex("e^{x}", color=CHALK).scale_to_fit_height(0.2).move_to(G(1.62, 2.95))
        lm = MathTex("e^{-x}", color=CHALK).scale_to_fit_height(0.2).move_to(G(-1.72, 2.95))
        note = Text("the average?", font="Patrick Hand", color=YCHALK).scale_to_fit_height(25 / 90).move_to(P(140, 222))
        na = CurvedArrow(P(150, 240), G(0.25, 1.1), angle=0.5, color=YCHALK, stroke_width=3.5, tip_length=0.1)

        idt = MathTex(r"\cosh^2 a-\sinh^2 a=1", color=CHALK).scale_to_fit_width(232 / 90).move_to(P(1150, 224))
        box_f = MathTex(r"\cos x=\cosh(ix)", color=YCHALK).scale_to_fit_width(205 / 90).move_to(P(1160, 322))
        box = SurroundingRectangle(box_f, buff=0.16, color=YCHALK, stroke_width=3.5)
        self.add(ax, ep, em, ch, lp, lm, note, na, idt, box_f, box)
