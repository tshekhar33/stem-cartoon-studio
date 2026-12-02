"""Accurate redraw of the owner's "4 PIECES = 1/4" thumbnail for the 4D power-rule film.

The tesseract [-1,1]^4 splits into 4 congruent pyramids {x_k is the biggest coordinate}. They share ONE tip,
the corner (-1,-1,-1,-1), and the long diagonal to (1,1,1,1). Each pyramid's base is one of the 4 cubes
(cells x_k = +1) that meet at the opposite corner. The owner's draft circles the centre; cones from the
centre give 8 pieces (one per cell), so the circle goes on the shared corner here.

    manim -s -r 3840,2160 --disable_caching thumbs.py ThumbA2
"""
from itertools import product
import os

import numpy as np
from manim import *

config.background_color = "#050608"

CYAN = "#5FE3FF"
AMBER = "#FFB21E"
YEL = "#FFE14A"
FONT = "Anton"

PULL = float(os.environ.get("PULL", "0.32"))     # how far the amber piece slides out (scene units)
FLIP = int(os.environ.get("FLIP", "0"))          # 1: the w = -1 cell is the outer cube, base = inner cube
SCALE = float(os.environ.get("SCALE", "2.2"))
BASEK = int(os.environ.get("BASEK", "0"))        # which coordinate is biggest in the shown piece


def rot(ax, a):
    c, s = np.cos(a), np.sin(a)
    if ax == "x":
        return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


R = rot("x", 0.36) @ rot("y", -0.62)


def proj(v, scale=None, D=3.0):
    """Schlegel-style projection: the w = +1 cell is the big outer cube, w = -1 the small inner one."""
    scale = SCALE if scale is None else scale
    v = np.asarray(v, float)
    w = -v[3] if FLIP else v[3]
    p = v[:3] / (D - w) * 2.0
    p = R @ p
    return np.array([p[0], p[1], 0.0]) * scale


V = [np.array(b, float) for b in product((-1, 1), repeat=4)]
EDGES = [(a, b) for i, a in enumerate(V) for b in V[i + 1:] if np.sum(a != b) == 1]


def glow_line(p, q, color, w, layers=4, base_op=0.9):
    g = VGroup()
    for i in range(layers, 0, -1):
        g.add(Line(p, q, stroke_color=color, stroke_width=w * (1 + 0.9 * i), stroke_opacity=0.09 * base_op))
    g.add(Line(p, q, stroke_color=color, stroke_width=w, stroke_opacity=base_op))
    g.add(Line(p, q, stroke_color=WHITE, stroke_width=w * 0.35, stroke_opacity=0.55 * base_op))
    for m in g:
        m.set_cap_style(CapStyleType.ROUND)
    return g


class ThumbA2(Scene):
    def construct(self):
        # soft radial light behind the shape
        for i, (r, op) in enumerate([(5.6, 0.05), (4.2, 0.05), (2.8, 0.05)]):
            self.add(Circle(radius=r, stroke_width=0, fill_color="#0F3C4C", fill_opacity=op).move_to([3.6, -0.1, 0]))

        shift = np.array([3.2, -0.08, 0])
        P = {tuple(v): proj(v) + shift for v in V}

        # tesseract wireframe
        frame = VGroup(*[glow_line(P[tuple(a)], P[tuple(b)], CYAN, 7.5) for a, b in EDGES])
        self.add(frame)

        # the 4 pyramids' shared long diagonal, faint
        tip = (-1.0, -1.0, -1.0, -1.0)
        far = (1.0, 1.0, 1.0, 1.0)
        self.add(DashedLine(P[tip], P[far], dash_length=0.09, stroke_color=CYAN, stroke_width=2.5,
                            stroke_opacity=0.45))

        # one pyramid: base = the cube x = +1, tip = (-1,-1,-1,-1)
        base = [v for v in V if v[BASEK] == 1]
        base_edges = [(a, b) for i, a in enumerate(base) for b in base[i + 1:] if np.sum(a != b) == 1]
        dirv = np.mean([P[tuple(b)] for b in base], axis=0) - P[tip]
        off = dirv / np.linalg.norm(dirv) * PULL
        Q = {k: v + off for k, v in P.items()}

        faces = VGroup()
        for fix, val in product([i for i in range(4) if i != BASEK], (-1, 1)):            # 6 square faces of the base cube
            quad = [b for b in base if b[fix] == val]
            pts = [Q[tuple(b)] for b in quad]
            c = np.mean(pts, axis=0)
            pts.sort(key=lambda p: np.arctan2(p[1] - c[1], p[0] - c[0]))
            faces.add(Polygon(*pts, stroke_width=0, fill_color=AMBER, fill_opacity=0.30))
        for a, b in base_edges:                                  # 12 triangles from the tip
            faces.add(Polygon(Q[tip], Q[tuple(a)], Q[tuple(b)], stroke_width=0, fill_color=AMBER,
                              fill_opacity=0.16))
        piece_edges = VGroup(*[glow_line(Q[tuple(a)], Q[tuple(b)], AMBER, 8.5) for a, b in base_edges])
        piece_edges.add(*[glow_line(Q[tip], Q[tuple(b)], AMBER, 6.0, base_op=0.85) for b in base])
        self.add(faces, piece_edges)

        # dashed circle on the shared tip corner
        ring = DashedVMobject(Circle(radius=0.78, stroke_color=YEL, stroke_width=15), num_dashes=14)
        ring.move_to(P[tip])
        dot = Dot(P[tip], radius=0.11, color=YEL)
        self.add(ring.copy().set_stroke(width=26, opacity=0.18), ring, dot)

        # headline
        l1 = Text("4 PIECES", font=FONT, font_size=170, color=WHITE)
        eq = Text("=", font=FONT, font_size=230, color=YEL)
        fr = Text("1/4", font=FONT, font_size=230, color=YEL)
        l2 = VGroup(eq, fr).arrange(RIGHT, buff=0.5)
        head = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        head.scale_to_fit_width(5.6).to_corner(UL, buff=0.55).shift(DOWN * 0.35)
        for t in (l1, eq, fr):
            sh = t.copy().set_color(BLACK).set_stroke(BLACK, 14).shift(DR * 0.06)
            self.add(sh)
        self.add(head)
