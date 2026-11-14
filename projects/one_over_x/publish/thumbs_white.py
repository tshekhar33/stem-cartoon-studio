"""White-card thumbnails A/B/C for the 1/x re-upload, in the pattern of DFulks Math's channel (the
owner's screenshots of 2026-10-31 and 2026-11-01). The pattern is a white card, a heavy red italic
slab-serif headline that asks a question, one big black formula, an asterisk footnote, a picture
where his face box sits, and a channel watermark. The words, formulas and pictures are this film's
own. His "Beauty out of Nonsense" thumbnail (the power rule giving x^0/0) is on the same topic, so
none of these reuse its formula or its "This is wrong... or is it?" lines.

Fonts (Google Fonts, SIL Open Font License), installed to ~/.fonts:
    curl -s "https://fonts.googleapis.com/css2?family=Rokkitt:ital,wght@1,900"   -> Rokkitt Black Italic
    curl -s "https://fonts.googleapis.com/css2?family=Montserrat:wght@800"        -> Montserrat ExtraBold
(each CSS file names one fonts.gstatic.com .ttf; download it into ~/.fonts and run fc-cache -f)

    ~/.venv-manim/bin/manim -s -r 1280,720 --disable_caching thumbs_white.py ThumbA ThumbB ThumbC
"""
from manim import *
import numpy as np

RED = "#D23A2C"
BLACK = "#111111"
TEAL = "#246D78"
AMBER = "#8A682F"
MINT = "#3FB3A2"
HEAD = "Rokkitt"
SANS = "Montserrat"


def headline(s, size=84):
    m = Text(s, font=HEAD, weight=HEAVY, slant=ITALIC, font_size=size, color=RED)
    if m.width > 13.2:
        m.scale_to_fit_width(13.2)
    return m


def footnote(s, size=46):
    return Text(s, font=SANS, weight=ULTRABOLD, font_size=size, color=BLACK)


def heavy(f, w=2.2):
    """Thicken LaTeX glyphs a little so the formula survives the phone-size feed."""
    return f.set_stroke(f.get_fill_color(), width=w, background=False)


def formula_left(f, width=7.4, y=0.45):
    """Fit a formula into the left zone (x from -6.6 to 0.8) and centre it there vertically at y."""
    heavy(f)
    if f.width > width:
        f.scale_to_fit_width(width)
    return f.move_to(np.array([-6.6 + f.width / 2, y, 0]))


def watermark():
    m = Text("Neutron and Numbers", font=HEAD, weight=HEAVY, slant=ITALIC, font_size=34, color=MINT)
    return m.to_corner(DR, buff=0.22)


class Plot:
    """A small x-y plot of y = 1/x: origin o, x scale ux, y scale uy (frame units per unit)."""

    def __init__(self, o, ux, uy):
        self.o, self.ux, self.uy = np.array(o, dtype=float), ux, uy

    def p(self, x, y):
        return self.o + np.array([x * self.ux, y * self.uy, 0])

    def axes(self, xmax, ymax):
        return VGroup(Line(self.p(0, 0), self.p(xmax, 0), color=BLACK, stroke_width=5),
                      Line(self.p(0, 0), self.p(0, ymax), color=BLACK, stroke_width=5))

    def curve(self, x0, x1, color=BLACK, width=8):
        xs = np.geomspace(x0, x1, 200)
        return VMobject().set_points_smoothly([self.p(x, 1 / x) for x in xs]).set_stroke(color, width)

    def area(self, a, b, color, opacity=0.35):
        xs = np.geomspace(a, b, 120)
        pts = [self.p(a, 0)] + [self.p(x, 1 / x) for x in xs] + [self.p(b, 0)]
        return Polygon(*pts, stroke_width=0).set_fill(color, opacity)

    def edge(self, x, color, width=5):
        return Line(self.p(x, 0), self.p(x, 1 / x), color=color, stroke_width=width)

    def tick(self, x, label, color=BLACK, size=52):
        t = Line(self.p(x, 0) + DOWN * 0.12, self.p(x, 0) + UP * 0.12, color=BLACK, stroke_width=5)
        lab = MathTex(label, font_size=size, color=color).next_to(self.p(x, 0), DOWN, buff=0.2)
        return VGroup(t, lab)


class Card(Scene):
    def setup(self):
        self.camera.background_color = WHITE


class ThumbA(Card):
    """What's hiding at n = -1?  The power rule  *except n = -1  (picture: the area under 1/x, ?)"""

    def construct(self):
        h = headline("What’s Hiding at n = −1?").move_to(UP * 3.0)
        f = formula_left(MathTex(r"\int x^n\,dx", "=", r"\frac{x^{n+1}}{n+1}", "+C", font_size=118, color=BLACK))
        n = footnote("*except n = −1").next_to(f, DOWN, buff=0.7).align_to(f, LEFT)
        pl = Plot([1.75, -2.45, 0], 1.3, 1.9)
        ax = pl.axes(3.75, 2.0)
        ar = pl.area(1, 2, TEAL, 0.38)
        edges = VGroup(pl.edge(1, TEAL), pl.edge(2, TEAL))
        cu = pl.curve(0.55, 3.7)
        q = MathTex("?", font_size=92, color=RED).move_to(pl.p(1.5, 0.42))
        ticks = VGroup(pl.tick(1, "1"), pl.tick(2, "2"))
        lab = MathTex(r"y=\tfrac{1}{x}", font_size=58, color=BLACK).move_to(pl.p(2.75, 0.85))
        self.add(h, f, n, ar, edges, ax, cu, q, ticks, lab, watermark())


class ThumbB(Card):
    """Where does ln x come from?  int 1/x dx = ln|x| + C  *with one picture  (picture: area 1 to e is 1)"""

    def construct(self):
        h = headline("Where Does ln x Come From?").move_to(UP * 3.0)
        f = formula_left(MathTex(r"\int \frac{1}{x}\,dx", "=", r"\ln|x|", "+C", font_size=128, color=BLACK))
        n = footnote("*with one picture").next_to(f, DOWN, buff=0.7).align_to(f, LEFT)
        e = np.e
        pl = Plot([1.75, -2.45, 0], 1.3, 1.9)
        ax = pl.axes(3.75, 2.15)
        ar = pl.area(1, e, TEAL, 0.38)
        edges = VGroup(pl.edge(1, TEAL), pl.edge(e, TEAL))
        cu = pl.curve(0.5, 3.7)
        one = MathTex("1", font_size=86, color=TEAL).move_to(pl.p(1.78, 0.27))
        ticks = VGroup(pl.tick(1, "1"), pl.tick(e, "e", color=RED, size=64))
        self.add(h, f, n, ar, edges, ax, cu, one, ticks, watermark())


class ThumbC(Card):
    """Why are these equal?  int_1^2 = int_2^4 = int_4^8 of dx/x  *without integrating  (three slabs)"""

    def construct(self):
        h = headline("Why Are These Equal?").move_to(UP * 3.0)
        f = MathTex(r"\int_1^2 \frac{dx}{x}", "=", r"\int_2^4 \frac{dx}{x}", "=", r"\int_4^8 \frac{dx}{x}",
                    font_size=104, color=BLACK)
        heavy(f).scale_to_fit_width(10.6).move_to(UP * 1.3)
        pl = Plot([-6.35, -2.75, 0], 1.12, 2.15)
        ax = pl.axes(8.7, 1.3)
        slabs = VGroup(pl.area(1, 2, TEAL, 0.42), pl.area(2, 4, AMBER, 0.42), pl.area(4, 8, TEAL, 0.42))
        edges = VGroup(*[pl.edge(x, BLACK, 3) for x in (1, 2, 4, 8)])
        cu = pl.curve(0.9, 8.7)
        ticks = VGroup(*[pl.tick(x, str(x), size=48) for x in (1, 2, 4, 8)])
        n = footnote("*without integrating", 44).move_to(RIGHT * 3.35 + DOWN * 0.95)
        self.add(h, f, slabs, edges, ax, cu, ticks, n, watermark())
