"""Thumbnails A/B/C for the absolute-value film, in the pattern of DFulks Math's channel (the video
the owner remade): a white card, a red italic slab-serif headline that asks or claims, one big
black formula, an asterisk footnote that sets a constraint, and one picture on the right where his
face box sits. The words, formulas and pictures are this film's own.

    ~/.venv-manim/bin/manim -s -r 1280,720 --disable_caching thumbs.py ThumbA ThumbB ThumbC
"""
from manim import *
import numpy as np

WHITE_BG = "#FFFFFF"
RED = "#D23A2C"
BLACK = "#111111"
TEAL = "#246D78"
AMBER = "#8A682F"
SERIF = "IBM Plex Serif"
SANS = "IBM Plex Sans"


def headline(s, size=78):
    m = Text(s, font=SERIF, weight=BOLD, slant=ITALIC, font_size=size, color=RED)
    if m.width > 12.9:
        m.scale_to_fit_width(12.9)
    return m


def footnote(s, size=44):
    return Text(s, font=SANS, weight=BOLD, font_size=size, color=BLACK)


class Card(Scene):
    def setup(self):
        self.camera.background_color = WHITE_BG


class ThumbA(Card):
    """What does |x| really measure? |3+4i| = ?  *it's not 7"""

    def construct(self):
        h = headline("What does |x| really measure?").move_to(UP * 3.05)
        f = MathTex(r"|3+4i|", "=", r"\,?", font_size=150, color=BLACK).move_to(LEFT * 2.6 + UP * 0.35)
        f[2].set_color(RED)
        n = footnote("*it's not 7").next_to(f, DOWN, buff=0.75).align_to(f, LEFT)
        o = np.array([2.4, -2.1, 0])
        u = 0.95
        a, b, c = o, o + RIGHT * 3 * u, o + RIGHT * 3 * u + UP * 4 * u
        tri = VGroup(Line(a, b, color=AMBER, stroke_width=12), Line(b, c, color=AMBER, stroke_width=12),
                     Line(c, a, color=TEAL, stroke_width=12))
        sq = VMobject().set_points_as_corners([b + LEFT * 0.3, b + LEFT * 0.3 + UP * 0.3, b + UP * 0.3]).set_stroke(BLACK, 4)
        l3 = MathTex("3", font_size=80, color=AMBER).next_to(Line(a, b), DOWN, buff=0.2)
        l4 = MathTex("4", font_size=80, color=AMBER).next_to(Line(b, c), RIGHT, buff=0.25)
        lq = MathTex("?", font_size=96, color=TEAL).move_to((a + c) / 2 + np.array([-0.55, 0.42, 0]))
        dot = Dot(c, radius=0.13, color=BLACK)
        self.add(h, f, n, tri, sq, l3, l4, lq, dot)


class ThumbB(Card):
    """Solve it without algebra: |x-2| = 3  *no cases"""

    def construct(self):
        h = headline("Solve It Without Algebra").move_to(UP * 3.05)
        f = MathTex(r"|x-2|", "=", "3", font_size=170, color=BLACK).move_to(UP * 0.85)
        n = footnote("*no cases, no squaring").move_to(DOWN * 3.05 + LEFT * 2.9)
        u = 1.25
        o = np.array([-1.6 * u - 0.8, -1.35, 0])
        line = Line(o + LEFT * 1.4 * u, o + RIGHT * 6.6 * u, color=BLACK, stroke_width=6)
        ticks = VGroup(*[Line(o + RIGHT * k * u + DOWN * 0.13, o + RIGHT * k * u + UP * 0.13, color=BLACK, stroke_width=5)
                         for k in range(-1, 7)])
        labs = VGroup(*[MathTex(str(k).replace("-", "{-}"), font_size=48, color=BLACK).next_to(o + RIGHT * k * u, DOWN, 0.18)
                        for k in range(-1, 7)])
        p2 = Dot(o + RIGHT * 2 * u, radius=0.16, color=BLACK)
        arcs = VGroup()
        for k0, k1 in ((2, 5), (2, -1)):
            p0, p1 = o + RIGHT * k0 * u, o + RIGHT * k1 * u
            arcs.add(DashedVMobject(ArcBetweenPoints(p0, p1, angle=-PI / 2.2 if k1 > k0 else PI / 2.2),
                                    num_dashes=14).set_stroke(TEAL, 7))
        qs = VGroup(*[MathTex("?", font_size=90, color=RED).move_to(o + RIGHT * k * u + UP * 0.62) for k in (-1, 5)])
        self.add(h, f, n, line, ticks, labs, p2, arcs, qs)


class ThumbC(Card):
    """Why is this always true?  |a+b| <= |a|+|b|  *one picture"""

    def construct(self):
        h = headline("Why Is This Always True?").move_to(UP * 3.05)
        f = MathTex(r"|a+b|", r"\le", r"|a|+|b|", font_size=132, color=BLACK).move_to(UP * 0.95)
        n = footnote("*one picture proves it").move_to(DOWN * 3.05 + LEFT * 3.0)
        o = np.array([0.6, -2.55, 0])
        u = 0.62
        a, b, c = o, o + RIGHT * 6 * u, o + RIGHT * 6 * u + np.array([-1.5, 2.3, 0]) * u * 1.1
        va = Arrow(a, b, buff=0, color=AMBER, stroke_width=12, tip_length=0.35)
        vb = Arrow(b, c, buff=0, color=AMBER, stroke_width=12, tip_length=0.35)
        vs = Arrow(a, c, buff=0, color=TEAL, stroke_width=12, tip_length=0.35)
        la = MathTex("a", font_size=72, color=AMBER).next_to(Line(a, b), DOWN, 0.12)
        lb = MathTex("b", font_size=72, color=AMBER).move_to((b + c) / 2 + RIGHT * 0.45)
        ls = MathTex("a+b", font_size=64, color=TEAL).move_to((a + c) / 2 + np.array([-0.75, 0.62, 0]))
        self.add(h, f, n, va, vb, vs, la, lb, ls)
