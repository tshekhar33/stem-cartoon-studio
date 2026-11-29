"""Thumbnail B for the one-operator film: the 36-key calculator with 34 keys knocked out, and only the two
keys left lit (the white 1 and the blue e^x - ln y bar).

    manim -s -r 3840,2160 --disable_caching thumbs.py ThumbB
"""
from manim import *
import numpy as np

from kit import CHALK, DIM, GOLD, TEAL, PINK, BG
from eml import BLUE, RED, KEYS, Calculator, key, eml_label

config.background_color = "#000000"


class ThumbB(Scene):
    def construct(self):
        cal = Calculator(ORIGIN, kw=0.78, kh=0.5, gap=0.09, screen_h=0.62, label_size=24)
        cal.remove(cal.keys["one"])
        cal.keygroup.remove(cal.keys["one"])
        crosses = VGroup()
        for n in KEYS:
            if n == "one":
                continue
            k = cal.keys[n]
            k.body.set_stroke("#3A2730", 2)
            k.lab.set_opacity(0.22)
            crosses.add(VGroup(Line(k.get_corner(UL) + DR * 0.08, k.get_corner(DR) + UL * 0.08),
                               Line(k.get_corner(UR) + DL * 0.08, k.get_corner(DL) + UR * 0.08)))
        crosses.set_stroke(PINK, 3, opacity=0.6)
        one = key("1", cal.kw, cal.kh, color=CHALK, size=30, width=5, r=0.07).move_to(cal.p("one"))
        bar = key(eml_label(34), cal.eml_slot.width, cal.eml_slot.height, color=BLUE, width=5, r=0.08)
        bar.move_to(cal.p("eml"))
        scr = MathTex(r"36 \to 2", font_size=64, color=CHALK).move_to(cal.screen)
        left = VGroup(cal, crosses, one, bar, scr)
        left.scale_to_fit_height(6.6).move_to([-3.5, 0, 0])
        self.add(left)

        big1 = key("1", 1.55, 2.1, color=CHALK, size=100, width=9, r=0.24)
        bigE = key(eml_label(78), 3.95, 2.1, color=BLUE, width=9, r=0.24)
        keys = VGroup(big1, bigE).arrange(RIGHT, buff=0.28)
        glow = VGroup(*[RoundedRectangle(width=bigE.width + 0.22 * i, height=bigE.height + 0.22 * i,
                                         corner_radius=0.24 + 0.1 * i, stroke_color=BLUE, stroke_width=10,
                                         stroke_opacity=0.12 - 0.025 * i).move_to(bigE) for i in range(1, 5)])
        head = Text("All 36 keys.", font="C059", weight=BOLD, slant=ITALIC, font_size=80, color=RED)
        sub = Text("Just these two.", font="C059", weight=BOLD, slant=ITALIC, font_size=80, color=CHALK)
        hg = VGroup(head, sub).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        right = VGroup(hg, VGroup(glow, keys)).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        right.scale_to_fit_width(6.3).move_to([3.35, 0, 0])
        self.add(right)
