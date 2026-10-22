"""Three thumbnail variants for YouTube Test & Compare, drawn from the film's own objects.

The film's last image is the strip with the Lean-checked walls at 1/8 and 7/8, every zero lined up
on the 1/2 line, and the gap between 7/8 and 1/2 that nobody has crossed. The thumbnails show that
image, darkened so it holds at feed size, and state the film's verdict: the wall at 7/8 is proved,
the 1/2 line is not.

    cd projects/riemann_ai/packaging
    ~/.venv-manim/bin/manim -s -r 2560,1440 --disable_caching --media_dir /tmp/thumbs thumbnails.py ThumbA ThumbB ThumbC
    ~/.venv-manim/bin/python downsample.py /tmp/thumbs .     # 1280x720 PNGs + feed-size check sheet

Rendering at twice the size and downsampling keeps the hatching and glows clean.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from manim import *  # noqa: E402
import numpy as np  # noqa: E402
from theme import *  # noqa: E402
from components import ZEROS, hatch, check_mark  # noqa: E402

DARK = "#121F26"          # the strip's interior, darkened from the film's ink for contrast
ZONE = "#3A1E22"          # ruled-out zones on the dark strip
ALERT = "#E0443A"         # the film's red, brightened so the walls survive at 160 px
GAP = "#9C83B8"           # the film's purple, lightened to read on the dark strip
TEAL_HI = "#3FC3C0"       # the 1/2 line, lightened on dark
CHECK = "#3E9A6E"         # the film's green, a little brighter
SERIF = "IBM Plex Serif"


class StripArt:
    """The critical strip as one big object: Re 0..1 across x0..x1, heights tmin..tmax up y0..y1."""

    def __init__(self, x0, x1, y0=-3.55, y1=3.55, tmin=10.0, tmax=53.0):
        self.x0, self.x1, self.y0, self.y1, self.tmin, self.tmax = x0, x1, y0, y1, tmin, tmax

    def p(self, s, t):
        return np.array([self.x0 + s * (self.x1 - self.x0),
                         self.y0 + (t - self.tmin) / (self.tmax - self.tmin) * (self.y1 - self.y0), 0.0])

    def x(self, s):
        return self.x0 + s * (self.x1 - self.x0)

    def build(self, lo=1 / 8, hi=7 / 8, gap=True, arrows=True):
        g = VGroup()
        for k in range(6):     # soft shadow so the strip lifts off the page
            g.add(Rectangle(width=self.x1 - self.x0 + 0.06 * k, height=self.y1 - self.y0 + 0.06 * k, stroke_width=0,
                            fill_color=BLACK, fill_opacity=0.045).move_to([(self.x0 + self.x1) / 2 + 0.06,
                                                                          (self.y0 + self.y1) / 2 - 0.08, 0]))
        body = Rectangle(width=self.x1 - self.x0, height=self.y1 - self.y0, stroke_width=0,
                         fill_color=DARK, fill_opacity=1).move_to([(self.x0 + self.x1) / 2, (self.y0 + self.y1) / 2, 0])
        g.add(body)
        for a, b in ((0, lo), (hi, 1)):
            z = Rectangle(width=self.x(b) - self.x(a), height=self.y1 - self.y0, stroke_width=0,
                          fill_color=ZONE, fill_opacity=1).move_to([(self.x(a) + self.x(b)) / 2, (self.y0 + self.y1) / 2, 0])
            g.add(z, hatch(self.x(a), self.y0, self.x(b), self.y1, spacing=0.3, color=ALERT, width=3.0, opacity=0.55))
        if gap:
            g.add(Rectangle(width=self.x(hi) - self.x(0.5), height=self.y1 - self.y0, stroke_width=0,
                            fill_color=GAP, fill_opacity=0.24).move_to([(self.x(0.5) + self.x(hi)) / 2, (self.y0 + self.y1) / 2, 0]))
        # the 1/2 line: dashed teal with a soft glow
        for wdt, op in ((26, 0.07), (16, 0.12), (9, 0.2)):
            g.add(Line(self.p(0.5, self.tmin), self.p(0.5, self.tmax), color=TEAL_HI, stroke_width=wdt, stroke_opacity=op))
        g.add(DashedLine(self.p(0.5, self.tmin), self.p(0.5, self.tmax), color=TEAL_HI, stroke_width=7,
                         dash_length=0.2, dashed_ratio=0.62))
        # walls: solid (machine-checked), glowing
        for s in (lo, hi):
            for wdt, op in ((48, 0.08), (32, 0.14), (20, 0.25)):
                g.add(Line(self.p(s, self.tmin), self.p(s, self.tmax), color=ALERT, stroke_width=wdt, stroke_opacity=op))
            g.add(Line(self.p(s, self.tmin), self.p(s, self.tmax), color=ALERT, stroke_width=13))
        if arrows:     # the walls were pushed in from the old edges
            for t in (17.5, 30.5, 43.5):
                for a, b in ((0.0, lo), (1.0, hi)):
                    sgn = 1 if b > a else -1
                    st = self.p(a, t) + RIGHT * sgn * 0.08
                    en = self.p(b, t) - RIGHT * sgn * 0.2
                    g.add(Arrow(st, en, buff=0, color=ALERT, stroke_width=9, tip_length=0.26,
                                max_tip_length_to_length_ratio=0.6, max_stroke_width_to_length_ratio=20))
        # the zeros: every one on the 1/2 line (heights of the first ten, to scale)
        for t in ZEROS[:10]:
            c = self.p(0.5, t)
            g.add(Dot(c, radius=0.27, color=WHITE, fill_opacity=0.12), Dot(c, radius=0.19, color=WHITE, fill_opacity=0.28),
                  Dot(c, radius=0.13, color=WHITE))
        g.add(Rectangle(width=self.x1 - self.x0, height=self.y1 - self.y0, stroke_color=INK, stroke_width=6,
                        fill_opacity=0).move_to(body))
        return g


def frac(num, den, color, size=200, slash=True):
    """A big fraction set as text (slashed reads best at feed size)."""
    return Text(f"{num}/{den}", font=SERIF, weight=BOLD, color=color, font_size=size)


def gap_mark(S, size=230):
    return Text("?", font=SERIF, weight=BOLD, color=GAP, font_size=size).move_to(S.p(0.69, 30.5))


def fit(col, width=5.6, height=6.9, x=3.95):
    """Scale the text column into the space right of the strip."""
    k = min(width / col.width, height / col.height, 1.0)
    return col.scale(k).move_to([x, 0.0, 0])


class _Thumb(Scene):
    def setup(self):
        self.camera.background_color = BG


class ThumbA(_Thumb):
    """The film's verdict: the wall at 7/8 is proved, the 1/2 line is still open."""

    def construct(self):
        S = StripArt(-6.75, 0.35)
        self.add(S.build())
        top = frac(7, 8, ALERT, 270)
        ck = check_mark(ORIGIN, size=1.0, color=CHECK, width=34)
        row1 = VGroup(top, ck).arrange(RIGHT, buff=0.35)
        half = frac(1, 2, TEAL, 230)
        q = Text("?", font=SERIF, weight=BOLD, color=PURPLE, font_size=230)
        row2 = VGroup(half, q).arrange(RIGHT, buff=0.3, aligned_edge=DOWN)
        col = VGroup(row1, row2).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        self.add(fit(col))


class ThumbB(_Thumb):
    """The headline the film corrects, struck out, and what was actually proved."""

    def construct(self):
        S = StripArt(-6.75, 0.35)
        self.add(S.build(), gap_mark(S))
        word = Text("SOLVED", font=SANS, weight=BOLD, color=INK, font_size=150)
        strike = Line(word.get_left() + LEFT * 0.15 + DOWN * 0.05, word.get_right() + RIGHT * 0.15 + UP * 0.05,
                      color=PURPLE, stroke_width=26)
        top = VGroup(word, strike)
        num = frac(7, 8, ALERT, 270)
        ck = check_mark(ORIGIN, size=1.0, color=CHECK, width=34)
        row2 = VGroup(num, ck).arrange(RIGHT, buff=0.35)
        col = VGroup(top, row2).arrange(DOWN, buff=0.6)
        self.add(fit(col))


class ThumbC(_Thumb):
    """No text: the strip alone, large."""

    def construct(self):
        S = StripArt(-4.6, 4.6)
        self.add(S.build(), gap_mark(S, 300))
