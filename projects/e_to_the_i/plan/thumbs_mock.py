"""Thumbnail mocks A (white card) and B (black) for the e^i film plan (2026-11-01).

Both show e^i = ?, the unit circle, the 2-step path (1 + i/2)^k (bold) and the 4-step path (faint), and the dot at e^i,
1 radian (57.3 degrees) around the circle. Fonts as in projects/one_over_x/publish/thumbs_white.py
(Rokkitt Black Italic, Montserrat ExtraBold, from Google Fonts).

    ~/.venv-manim/bin/manim -s -r 1280,720 --disable_caching thumbs_mock.py ThumbA ThumbB
"""
from manim import *
import numpy as np

RED, BLACK, TEAL, AMBER, MINT, YELLOW_3B = "#D23A2C", "#111111", "#246D78", "#B0791F", "#3FB3A2", "#F2C14E"


def heavy(m, w=2.2):
    return m.set_stroke(m.get_fill_color(), width=w, background=False)


def circle_picture(c, r, ring, path_col, dot_col, label_col, n=4):
    """Unit circle at centre c, radius r; the n-step path of (1 + i/n)^k; the dot at e^i; 57.3 deg arc."""
    def path(m):
        return [c + r * np.array([z.real, z.imag, 0]) for z in [(1 + 1j / m) ** k for k in range(m + 1)]]
    g = VGroup()
    g.add(Line(c + LEFT * r * 1.25, c + RIGHT * r * 1.6, color=ring, stroke_width=3, stroke_opacity=0.55))
    g.add(Line(c + DOWN * r * 0.35, c + UP * r * 1.35, color=ring, stroke_width=3, stroke_opacity=0.55))
    g.add(Circle(radius=r, color=ring, stroke_width=5).move_to(c))
    for m, w, op in ((2, 9, 1.0), (4, 5, 0.55)):
        pts = path(m)
        for a, b in zip(pts, pts[1:]):
            g.add(Arrow(a, b, buff=0, color=path_col, stroke_width=w, stroke_opacity=op, tip_length=0.26,
                        max_tip_length_to_length_ratio=0.3).set_fill(opacity=op))
    e = c + r * np.array([np.cos(1), np.sin(1), 0])
    g.add(Line(c, e, color=dot_col, stroke_width=4, stroke_opacity=0.8))
    g.add(Arc(radius=r * 0.32, start_angle=0, angle=1, arc_center=c, color=label_col, stroke_width=5))
    lab = MathTex(r"57.3^\circ", font_size=50, color=label_col).move_to(c + r * 0.62 * np.array([np.cos(0.33), np.sin(0.33), 0]))
    g.add(lab, Dot(e, radius=0.14, color=dot_col))
    return g


class ThumbA(Scene):
    """White card: Can You Compute This?  e^i = ?  *hint: 57.3 deg"""

    def construct(self):
        self.camera.background_color = WHITE
        h = Text("Can You Compute This?", font="Rokkitt", weight=HEAVY, slant=ITALIC, font_size=92, color=RED).move_to(UP * 3.0)
        f = heavy(MathTex(r"e^{\,i}", "=", "?", font_size=190, color=BLACK))
        f[2].set_color(RED)
        f.move_to(LEFT * 3.6 + UP * 0.35)
        n = Text("*hint: 57.3°", font="Montserrat", weight=ULTRABOLD, font_size=50, color=BLACK).next_to(f, DOWN, buff=0.6).align_to(f, LEFT)
        pic = circle_picture(np.array([1.9, -1.55, 0]), 2.2, BLACK, TEAL, RED, AMBER)
        self.add(h, f, n, pic)


class ThumbB(Scene):
    """Black, DE5-like: e^i = ? and the circle, no headline."""

    def construct(self):
        self.camera.background_color = "#000000"
        f = heavy(MathTex(r"e^{\,i}", "=", "?", font_size=230, color=WHITE))
        f[2].set_color(YELLOW_3B)
        f.move_to(LEFT * 3.7 + UP * 0.9)
        n = Text("a viewer asked", font="Rokkitt", weight=HEAVY, slant=ITALIC, font_size=54, color=MINT).next_to(f, DOWN, buff=0.55).align_to(f, LEFT)
        pic = circle_picture(np.array([1.9, -1.55, 0]), 2.25, "#5CC8E8", YELLOW_3B, "#FFFFFF", YELLOW_3B)
        self.add(f, n, pic)
