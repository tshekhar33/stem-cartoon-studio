"""Visual system for the 1/x re-upload (identity: one curve, one area, one missing constant).

The owner asked for a black theme (2026-10-25). The frame is pure black. The maths is drawn in
chalk-white Computer Modern and the labels in IBM Plex Sans. Each idea keeps one colour all the
way through:
- teal is the area A under 1/x;
- gold is the logarithm (ln, e, the second region in A(ab) = A(a) + A(b));
- red is what breaks (the zero denominator, infinity, strikes);
- violet is the power n and anything it drives;
- green marks a check.

One plot mapping (Plot) is shared by every chapter that shows the curve, so the curve, its
regions and its labels sit at the same place across every cut. design/VISUAL-SYSTEM.md is the
contract.
"""
from manim import *
import numpy as np

FPS = 30

BG = "#000000"
CHALK = "#EDEDE8"       # maths, the curve, main labels
DIM = "#8B96A0"         # secondary labels, guides
AXIS = "#5B6670"        # axes and ticks
FAINT = "#2A3138"       # ambient rings, ghosts
TEAL = "#2EC4B6"        # the area A
TEAL_D = "#1D8C83"      # second shade for neighbouring slabs
GOLD = "#F2C14E"        # the logarithm, e, ln x
RED = "#FF5A5F"         # what breaks: zero, infinity, strikes
VIOLET = "#A78BFA"      # the power n
GREEN = "#5DD39E"       # checks
YEL = "#FFE83A"         # highlighter (the thumbnail's yellow)
PANEL = "#0E1216"       # card interiors

SANS = "IBM Plex Sans"

SAFE_BOTTOM = -3.4      # bottom strip stays clear for platform UI


class Plot:
    """Screen mapping for the 1/x plot: plot point (x, y) -> screen origin + (x*ux, y*uy)."""

    def __init__(self, origin=(-5.9, -2.85), ux=1.25, uy=3.6):
        self.o = np.array([origin[0], origin[1], 0.0])
        self.ux, self.uy = ux, uy

    def p(self, x, y=0.0):
        return self.o + np.array([x * self.ux, y * self.uy, 0.0])

    def curve_points(self, a, b, f=lambda x: 1 / x, n=160):
        xs = np.geomspace(a, b, n) if a > 0 else np.linspace(a, b, n)
        return [self.p(x, f(x)) for x in xs]

    def curve(self, a=0.56, b=8.9, f=lambda x: 1 / x, color=CHALK, width=5, n=160):
        return VMobject().set_points_smoothly(self.curve_points(a, b, f, n)).set_stroke(color, width)

    def region(self, a, b, color=TEAL, opacity=0.5, f=lambda x: 1 / x, n=90):
        xs = np.geomspace(a, b, n)
        pts = [self.p(a, 0)] + [self.p(x, f(x)) for x in xs] + [self.p(b, 0)]
        return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=opacity)

    def rect(self, x0, x1, y0, y1, **kw):
        a, b = self.p(x0, y0), self.p(x1, y1)
        return Rectangle(width=b[0] - a[0], height=b[1] - a[1], **kw).move_to((a + b) / 2)


PLOT = Plot()

LANE_X = 3.6            # centre of the right-hand text lane (above the curve's tail)
LANE_TOP = 3.25


def txt(s, size=30, color=CHALK, weight=NORMAL):
    return Text(s, font=SANS, font_size=size, color=color, weight=weight)


def tex(*parts, size=56, color=CHALK):
    return MathTex(*parts, font_size=size, color=color)


def glow(mob, color, widths=((22, 0.05), (12, 0.1), (7, 0.18))):
    """Soft halo: wide, faint copies of a stroke under it."""
    g = VGroup()
    for wd, op in widths:
        c = mob.copy().set_fill(opacity=0).set_stroke(color, width=wd, opacity=op)
        g.add(c)
    return g
