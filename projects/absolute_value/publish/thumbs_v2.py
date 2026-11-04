"""Thumbnails v2 for the absolute-value film (2026-11-04), after the owner's A/B test: thumbnail A v1 with the
title "Absolute Value in Calculus: An elegant way to use |x|" won on CTR and AVD, but CTR is 2.5 %.

What v1 does wrong at feed size (the owner's Studio screenshot, 355 px wide):
- the picture answers its own question: a right triangle labelled 3 and 4 says "5" to anyone who knows
  Pythagoras, so the "?" has no pull;
- the duration badge (3:35) covers the "3" label in the bottom-right corner;
- the thin serif headline and the "*it's not 7" footnote are small, and about 40 % of the card is empty.

Both v2 cards keep v1's promise, |3 + 4i| and "not 7", which the film pays off (3 right + 4 up = 7 walked,
5 straight), so AVD should hold. The picture is now the complex plane: the walk (3 across, 4 up, dashed, no
numbers) and the straight arrow to 3 + 4i marked "?". Nothing sits in the badge corner (x > 4.4, y < -2.75).

A2: v1's words, redrawn. E: the "not 7" teaser promoted to the headline.

Fonts as in projects/one_over_x/publish/thumbs_white.py (Rokkitt Black Italic, Montserrat ExtraBold).

    cd projects/absolute_value/publish
    ~/.venv-manim/bin/manim -s -r 2560,1440 --disable_caching --media_dir /tmp/av_thumbs_v2 thumbs_v2.py ThumbA2 ThumbE
"""
from manim import *
import numpy as np

RED = "#D23A2C"
BLACK = "#111111"
TEAL = "#246D78"
GRID = "#E2E6E8"
WALK = "#8A9399"
MINT = "#3FB3A2"
HEAD = "Rokkitt"
SANS = "Montserrat"


def headline(s, size=88, width=13.2):
    m = Text(s, font=HEAD, weight=HEAVY, slant=ITALIC, font_size=size, color=RED)
    if m.width > width:
        m.scale_to_fit_width(width)
    return m


def footnote(s, size=60):
    return Text(s, font=SANS, weight=ULTRABOLD, font_size=size, color=BLACK)


def heavy(f, w=2.4):
    return f.set_stroke(f.get_fill_color(), width=w, background=False)


def formula_left(f, width=7.2, y=0.55):
    heavy(f)
    if f.width > width:
        f.scale_to_fit_width(width)
    return f.move_to(np.array([-6.6 + f.width / 2, y, 0]))


def watermark():
    m = Text("Neutron and Numbers", font=HEAD, weight=HEAVY, slant=ITALIC, font_size=34, color=MINT)
    return m.to_corner(DR, buff=0.22)


def plane_picture(o=(1.3, -2.35), u=0.97):
    """Complex plane: faint grid, axes, the walk 3 across then 4 up (dashed), the arrow 0 -> 3 + 4i, a red ?."""
    o = np.array([o[0], o[1], 0.0])
    P = lambda x, y: o + u * np.array([x, y, 0])
    grid = VGroup(*[Line(P(x, -0.3), P(x, 4.6), color=GRID, stroke_width=3) for x in range(1, 5)],
                  *[Line(P(-0.3, y), P(4.9, y), color=GRID, stroke_width=3) for y in range(1, 5)])
    axes = VGroup(Line(P(-0.4, 0), P(5.0, 0), color=BLACK, stroke_width=5),
                  Line(P(0, -0.4), P(0, 4.75), color=BLACK, stroke_width=5))
    walk = VGroup(DashedLine(P(0, 0), P(3, 0), dash_length=0.2, color=WALK, stroke_width=9),
                  DashedLine(P(3, 0), P(3, 4), dash_length=0.2, color=WALK, stroke_width=9))
    arrow = Arrow(P(0, 0), P(3, 4), buff=0, color=TEAL, stroke_width=16, tip_length=0.42,
                  max_tip_length_to_length_ratio=0.15)
    dot = Dot(P(3, 4), radius=0.14, color=BLACK)
    lab = heavy(MathTex("3+4i", font_size=78, color=BLACK), 1.6).next_to(P(3, 4), RIGHT, buff=0.22).shift(UP * 0.12)
    q = heavy(MathTex("?", font_size=120, color=RED), 2.0).move_to(P(1.5, 2.0) + np.array([-0.62, 0.48, 0]))
    return VGroup(grid, axes, walk, arrow, dot, lab, q)


class Card(Scene):
    def setup(self):
        self.camera.background_color = WHITE


class ThumbA2(Card):
    """v1's words, redrawn: What Does |x| Really Measure?  |3 + 4i| = ?  *it's not 7"""

    def construct(self):
        h = headline("What Does |x| Really Measure?").move_to(UP * 3.05)
        f = formula_left(MathTex(r"|3+4i|", "=", "?", font_size=190, color=BLACK), width=6.8)
        f[2].set_color(RED)
        n = footnote("*it’s not 7").next_to(f, DOWN, buff=0.6).align_to(f, LEFT)
        self.add(h, plane_picture(), f, n, watermark())


class ThumbE(Card):
    """The teaser as the question: Why Isn't This 7?  |3 + 4i|  *3 + 4 = 7, right?"""

    def construct(self):
        h = headline("Why Isn’t This 7?", size=100).move_to(UP * 3.0)
        f = formula_left(MathTex(r"|3+4i|", font_size=220, color=BLACK), width=6.4, y=0.6)
        n = footnote("*3 + 4 = 7, right?").next_to(f, DOWN, buff=0.6).align_to(f, LEFT)
        self.add(h, plane_picture(), f, n, watermark())
