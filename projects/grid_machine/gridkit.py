"""The Grid Machine: series kit. A matrix warps a sheet of graph paper; basis arrows, the unit square's area
(the determinant), lines and their intersections. Reuses Odds That Lie's kit (Pip, captions, Facebook gates)."""
import sys
from pathlib import Path
import numpy as np
from manim import *

KIT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(KIT_DIR)); sys.path.insert(0, str(KIT_DIR.parent / 'odds_that_lie')); sys.path.insert(0, str(KIT_DIR.parent / 'chasing_pi'))
from oddskit import *  # noqa: E402,F403

SERIES = 'THE GRID MACHINE'
IHAT, JHAT, SHEET = CORAL, '#2E7FC1', '#5DA9C9'      # basis arrows and the warped sheet's lines


def grid_tag(n, total=7):
    t = Text(f'{SERIES}  ·  {n}/{total}', font='Inter', weight=BOLD, font_size=22, color=INK)
    box = RoundedRectangle(corner_radius=.16, width=t.width + .45, height=t.height + .28, stroke_width=0).set_fill(YELLOW, .9)
    return VGroup(box, t).move_to([3.15 - (t.width + .45) / 2, -3.72, 0])


def lerp_m(M, u):
    """Matrix at fraction u of the way from the identity to M (straight-line interpolation of entries)."""
    return np.eye(2) + (np.array(M, float) - np.eye(2)) * u


def sheet(M, origin=(0., 0.), unit=1., extent=14, color=SHEET, width=3., axis_w=6., clip=None):
    """The warped grid: every line x = k and y = k mapped by M (lines stay lines), around origin, `unit` scene units per grid step."""
    M = np.array(M, float); O = np.array(origin, float); g = VGroup()
    def P(x, y): v = M @ np.array([x, y]) * unit + O; return np.array([v[0], v[1], 0.])
    for k in range(-extent, extent + 1):
        ax = k == 0
        for a, b in (((k, -extent), (k, extent)), ((-extent, k), (extent, k))):
            g.add(Line(P(*a), P(*b), color=INK if ax else color, stroke_width=axis_w if ax else width).set_opacity(.9 if ax else .75))
    return g


def basis(M, origin=(0., 0.), unit=1., sw=9):
    M = np.array(M, float); O = np.array([*origin, 0.])
    i = M @ np.array([1., 0.]) * unit; j = M @ np.array([0., 1.]) * unit
    mk = lambda v, c: Arrow(O, O + np.array([*v, 0.]), buff=0, color=c, stroke_width=sw, max_tip_length_to_length_ratio=.25, max_stroke_width_to_length_ratio=20)
    return VGroup(mk(i, IHAT), mk(j, JHAT))


def unit_area(M, origin=(0., 0.), unit=1., color=YELLOW, op=.55):
    M = np.array(M, float); O = np.array(origin, float)
    pts = [M @ np.array(p, float) * unit + O for p in ((0, 0), (1, 0), (1, 1), (0, 1))]
    return Polygon(*[[x, y, 0] for x, y in pts], stroke_width=4, color='#B9861A').set_fill(color, op)


def det(M): M = np.array(M, float); return M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]


def matrix_tex(M, size=56, color=INK):
    fmt = lambda v: (str(int(v)) if float(v).is_integer() else f'{v:g}')
    rows = r' \\ '.join(' & '.join(fmt(v) for v in r) for r in np.array(M, float))
    return MathTex(r'\begin{bmatrix}' + rows + r'\end{bmatrix}', font_size=size, color=color)


class Machine:
    """The Grid Machine: a box with a matrix window and a lever. lever(t) in [0, 1]: 0 up, 1 pulled down."""
    def __init__(self, center=(-.9, -1.75), w=1.9, h=1.45):
        self.c, self.w, self.h = np.array([*center, 0.]), w, h

    def pivot(self): return self.c + np.array([-self.w / 2 - .05, self.h / 2 - .25, 0])     # the lever is on the left, Pip's side

    def knob(self, u):
        a = np.pi / 2 + .25 + u * 1.25; L = .9                       # up and slightly back, pulled down toward Pip
        return self.pivot() + L * np.array([np.cos(a), np.sin(a), 0])

    def mob(self, M, u=0., glow=0.):
        c, w, h = self.c, self.w, self.h
        body = RoundedRectangle(corner_radius=.18, width=w, height=h, color=INK, stroke_width=6).set_fill('#E6DFCF', 1).move_to(c)
        win = RoundedRectangle(corner_radius=.1, width=w - .36, height=h - .42, color=INK, stroke_width=4).set_fill('#FFFDF7', 1).move_to(c + DOWN * .06)
        mt = matrix_tex(M, 46)
        if mt.width > w - .5: mt.scale_to_fit_width(w - .5)
        if mt.height > h - .55: mt.scale_to_fit_height(h - .55)
        mt.move_to(win)
        bolts = VGroup(*[Dot(c + np.array([sx * (w / 2 - .12), sy * (h / 2 - .12), 0]), radius=.04, color=INK) for sx in (-1, 1) for sy in (-1, 1)])
        label = Text('GRID MACHINE', font='Inter', weight=BOLD, font_size=16, color=INK).move_to(c + UP * (h / 2 - .12))
        pv = self.pivot(); kb = self.knob(u)
        lever = VGroup(Line(pv, kb, color=INK, stroke_width=9), Circle(radius=.13, stroke_width=4, color=INK).set_fill(CORAL, 1).move_to(kb),
                       Dot(pv, radius=.07, color=INK))
        lamp = Circle(radius=.09, stroke_width=3, color=INK).set_fill(interpolate_color(ManimColor('#9FB3C8'), ManimColor(YELLOW), glow), 1).move_to(c + np.array([-w / 2 + .2, h / 2 - .12, 0]))
        return VGroup(body, win, mt, bolts, label, lamp, lever)
