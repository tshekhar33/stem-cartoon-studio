"""Three thumbnail variants for YouTube Test & Compare (plan stage, before the film exists).

The title promises one picture that solves board questions. The picture is the rectangle with
sides cosec θ + cot θ and cosec θ − cot θ, whose area is always 1. The thumbnails show that
rectangle (A), the board-question fraction it collapses (B), or the triangle and L-shape it comes
from (C).

    cd projects/trig_identity/plan
    ~/.venv-manim/bin/manim -s -r 2560,1440 --disable_caching --media_dir /tmp/ti_thumbs thumbnails.py ThumbA ThumbB ThumbC
    ~/.venv-manim/bin/python downsample.py /tmp/ti_thumbs .     # 1280x720 PNGs + feed-size check sheet
"""
from manim import *
import numpy as np

BG = "#E9F0EE"         # series substrate
INK = "#172B33"
NIGHT = "#13222A"      # dark ground so the image separates from the white feed
CHALK = "#F2F5F3"
TEAL = "#17777C"
TEAL_HI = "#3FC3C0"    # teal lightened for the dark ground
AMBER = "#E0A23A"      # the area-1 region, the one bright accent
AMBER_INK = "#9A6B1F"
GREEN_HI = "#5BC48C"
RED_HI = "#FF5A4E"
CONTEXT = "#526871"
SANS = "IBM Plex Sans"

CSC = r"\operatorname{cosec}\theta"
COT = r"\cot\theta"


def glow(mob, color, widths=((44, 0.07), (28, 0.13), (16, 0.22))):
    g = VGroup()
    for w, op in widths:
        g.add(mob.copy().set_fill(opacity=0).set_stroke(color, width=w, opacity=op))
    return g


def chip(s, fill, color=NIGHT, size=46):
    t = Text(s, font=SANS, weight=BOLD, font_size=size, color=color)
    box = RoundedRectangle(width=t.width + 0.5, height=t.height + 0.32, corner_radius=0.12,
                           stroke_width=0, fill_color=fill, fill_opacity=1).move_to(t)
    return VGroup(box, t)


class _Dark(Scene):
    def setup(self):
        self.camera.background_color = NIGHT


class _Light(Scene):
    def setup(self):
        self.camera.background_color = BG


class ThumbA(_Dark):
    """Recommended. The rectangle itself: long side cosec θ + cot θ, short side cosec θ − cot θ,
    and a huge 1 for its area."""

    def construct(self):
        x0, x1, y0, y1 = -6.55, 1.75, -3.3, -0.25
        rect = Polygon([x0, y0, 0], [x1, y0, 0], [x1, y1, 0], [x0, y1, 0], stroke_color=AMBER,
                       stroke_width=12, fill_color=AMBER, fill_opacity=0.9)
        one = MathTex("1", font_size=330, color=NIGHT).set_stroke(NIGHT, width=6).move_to(rect)
        top = MathTex(CSC, "+", COT, font_size=118, color=CHALK).set_stroke(CHALK, width=3)
        top.scale_to_fit_width(x1 - x0 - 0.2).next_to(rect, UP, buff=0.42).align_to(rect, LEFT)
        brace = Brace(rect, RIGHT, buff=0.22, color=CHALK, sharpness=0.9).set_stroke(CHALK, width=2)
        side = VGroup(MathTex(CSC, font_size=118, color=CHALK), MathTex("-", COT, font_size=118, color=CHALK))
        side.arrange(DOWN, buff=0.28, aligned_edge=RIGHT).set_stroke(CHALK, width=3)
        side.scale_to_fit_width(6.9 - (x1 + 0.75)).next_to(brace, RIGHT, buff=0.2)
        tag = chip("CLASS 10 BOARDS", GREEN_HI, size=50).move_to([0, 3.25, 0]).align_to(top, LEFT)
        self.add(glow(rect, AMBER), rect, one, top, brace, side, tag)


class ThumbB(_Dark):
    """The board-question fraction with its answer: 1/(cosec θ − cot θ) = cosec θ + cot θ."""

    def construct(self):
        frac = MathTex(r"\frac{1}{" + CSC + "-" + COT + "}", font_size=170, color=CHALK)
        frac.set_stroke(CHALK, width=4).scale_to_fit_width(8.6).move_to([-2.4, 1.55, 0])
        eq = MathTex("=", font_size=200, color=GREEN_HI).set_stroke(GREEN_HI, width=6)
        ans = MathTex(CSC, "+", COT, font_size=170, color=GREEN_HI).set_stroke(GREEN_HI, width=4)
        ans.scale_to_fit_width(8.6)
        row = VGroup(eq, ans).arrange(RIGHT, buff=0.4).move_to([-0.4, -1.75, 0])
        # the rectangle as a small icon: what makes the flip legal
        r = Rectangle(width=2.7, height=0.9, stroke_color=AMBER, stroke_width=8, fill_color=AMBER,
                      fill_opacity=0.9).move_to([5.0, 1.75, 0])
        one = MathTex("1", font_size=110, color=NIGHT).move_to(r)
        lines = chip("2 LINES", RED_HI, color=CHALK, size=64).move_to([5.0, 0.35, 0])
        self.add(frac, row, glow(r, AMBER, ((26, 0.08), (16, 0.15))), r, one, lines)


class ThumbC(_Light):
    """No words: the height-1 triangle, the cosec and cot squares, and the L-shaped region of
    area 1 lit in amber."""

    def construct(self):
        # triangle: angle θ at A, right angle at B, opposite side BC = 1 (θ = 55° keeps the L wide)
        u = 4.0
        th = 55 * DEGREES
        cot = 1 / np.tan(th)
        csc = 1 / np.sin(th)
        A0 = np.array([-6.4, -2.5, 0])   # shared corner of the two squares
        big = Square(side_length=csc * u, stroke_color=INK, stroke_width=9, fill_color=AMBER,
                     fill_opacity=0.95).move_to(A0 + np.array([csc * u / 2, csc * u / 2, 0]))
        small = Square(side_length=cot * u, stroke_color=INK, stroke_width=9, fill_color="#DCE7E4",
                       fill_opacity=1).move_to(A0 + np.array([cot * u / 2, cot * u / 2, 0]))
        mid = A0 + np.array([(cot + csc) / 2 * u, (cot + csc) / 2 * u, 0])
        one = MathTex("1", font_size=240, color=INK).move_to(mid)
        B = np.array([5.15, -2.5, 0])
        A = B + LEFT * cot * u
        C = B + UP * u
        tri = Polygon(A, B, C, stroke_color=INK, stroke_width=10, fill_color="#DCE7E4", fill_opacity=1)
        rt = VGroup(Line(B + LEFT * 0.36, B + LEFT * 0.36 + UP * 0.36, color=INK, stroke_width=7),
                    Line(B + LEFT * 0.36 + UP * 0.36, B + UP * 0.36, color=INK, stroke_width=7))
        side1 = Line(B, C, color=AMBER_INK, stroke_width=18)
        lab1 = MathTex("1", font_size=170, color=AMBER_INK).next_to(side1, RIGHT, buff=0.3)
        arc = Arc(radius=0.85, start_angle=0, angle=th, arc_center=A, color=TEAL, stroke_width=10)
        lab_t = MathTex(r"\theta", font_size=120, color=TEAL).move_to(A + np.array([1.3, 0.55, 0]))
        self.add(glow(big, AMBER, ((30, 0.06), (18, 0.12))), big, small, one, tri, rt, side1, lab1, arc, lab_t)
