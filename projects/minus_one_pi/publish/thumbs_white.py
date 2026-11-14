"""White-card thumbnails A/B/C for the (-1)^pi film, in the DFulks Math pattern the owner sent (screenshots of
2026-10-31, re-sent 2026-11-01 with their own draft "(-1)^pi = ?"). The pattern: a white card, a heavy red italic
slab-serif headline that asks a question, one big black formula, an asterisk footnote, a picture where his face box
sits, and a channel watermark. The words, formulas and pictures are this film's own, and every picture is exact:

- the values of (-1)^pi are e^(i pi^2 (2k+1)); consecutive ones sit 2 pi^2 mod 2 pi = 50.97 degrees apart, never
  repeat, and none is real;
- the principal value (k = 0) is cos pi^2 + i sin pi^2 = -0.9027 - 0.4303i, at 205.49 degrees;
- ((-1)^pi)^(1/pi), taken with principal values, is e^(i(pi - 4)) = 0.654 - 0.757i, not -1.

Fonts as in projects/one_over_x/publish/thumbs_white.py (Rokkitt Black Italic, Montserrat ExtraBold, Google Fonts).

    cd projects/minus_one_pi/publish
    ~/.venv-manim/bin/manim -s -r 2560,1440 --disable_caching --media_dir /tmp/mop_thumbs thumbs_white.py ThumbA ThumbB ThumbC
"""
from manim import *
import numpy as np

RED = "#D23A2C"
BLACK = "#111111"
TEAL = "#246D78"
GREY = "#9AA3A8"
MINT = "#3FB3A2"
HEAD = "Rokkitt"
SANS = "Montserrat"
PP = PI ** 2


def headline(s, size=84, width=13.2):
    m = Text(s, font=HEAD, weight=HEAVY, slant=ITALIC, font_size=size, color=RED)
    if m.width > width:
        m.scale_to_fit_width(width)
    return m


def footnote(s, size=46):
    return Text(s, font=SANS, weight=ULTRABOLD, font_size=size, color=BLACK)


def heavy(f, w=2.2):
    return f.set_stroke(f.get_fill_color(), width=w, background=False)


def formula_left(f, width=7.0, y=0.45):
    heavy(f)
    if f.width > width:
        f.scale_to_fit_width(width)
    return f.move_to(np.array([-6.6 + f.width / 2, y, 0]))


def watermark():
    m = Text("Neutron and Numbers", font=HEAD, weight=HEAVY, slant=ITALIC, font_size=34, color=MINT)
    return m.to_corner(DR, buff=0.22)


class Plane:
    """The unit circle at centre c with radius r (frame units per unit), axes, and the -1 mark."""

    def __init__(self, c, r):
        self.c, self.r = np.array([c[0], c[1], 0.0]), r

    def p(self, z):
        return self.c + self.r * np.array([z.real, z.imag, 0])

    def base(self):
        c, r = self.c, self.r
        axes = VGroup(Line(c + LEFT * r * 1.22, c + RIGHT * r * 1.22, color=GREY, stroke_width=4),
                      Line(c + DOWN * r * 1.18, c + UP * r * 1.18, color=GREY, stroke_width=4))
        ring = Circle(radius=r, color=BLACK, stroke_width=7).move_to(c)
        m1 = Dot(self.p(-1), radius=0.1, color=BLACK)
        lab = MathTex("-1", font_size=50, color=BLACK).move_to(self.p(-1) + np.array([-0.5, 0.42, 0]))
        return VGroup(axes, ring, m1, lab)


class Card(Scene):
    def setup(self):
        self.camera.background_color = WHITE


def values_dots(pl, main=3, far=40):
    """k = -main..main-1 as clear dots (k = 3 is left out: at 358.4 degrees it would read as the real number 1) (k = 0, the principal value, in red), and up to |k| = far as small faint
    dots, to show the values crowding the circle without ever repeating."""
    g = VGroup()
    for k in range(-far, far):
        if -main <= k < main:
            continue
        z = np.exp(1j * PP * (2 * k + 1))
        g.add(Dot(pl.p(z), radius=0.05, color=TEAL).set_opacity(0.45))
    for k in range(-main, main):
        if k == 0:
            continue
        z = np.exp(1j * PP * (2 * k + 1))
        g.add(Dot(pl.p(z), radius=0.13, color=TEAL))
    g.add(Dot(pl.p(np.exp(1j * PP)), radius=0.19, color=RED))
    return g


class ThumbA(Card):
    """Recommended. One answer... or infinitely many?  (-1)^pi = ?  Picture: its values around the circle."""

    def construct(self):
        top = headline("One Answer...", size=96).to_edge(LEFT, buff=0.45).set_y(3.0)
        f = formula_left(MathTex(r"(-1)^{\pi}", "=", "?", font_size=180, color=BLACK), width=6.9, y=0.2)
        f[2].set_color(RED)
        bot = headline("...or Infinitely Many?", size=96, width=9.4).to_edge(LEFT, buff=0.45).set_y(-2.95)
        pl = Plane([3.85, 0.15], 2.15)
        self.add(top, f, bot, pl.base(), values_dots(pl), watermark())


class ThumbB(Card):
    """Where does this land?  (-1)^pi = ?  *not on the real line.  Picture: the principal value off the line."""

    def construct(self):
        h = headline("Where Does This Land?").move_to(UP * 3.0)
        f = formula_left(MathTex(r"(-1)^{\pi}", "=", "?", font_size=180, color=BLACK), width=6.9, y=0.55)
        f[2].set_color(RED)
        n = footnote("*not on the real line").next_to(f, DOWN, buff=0.7).align_to(f, LEFT)
        pl = Plane([3.85, -0.45], 2.3)
        z = np.exp(1j * PP)
        path = Line(pl.c, pl.p(z), color=RED, stroke_width=6, stroke_opacity=0.85)
        dot = Dot(pl.p(z), radius=0.2, color=RED)
        q = MathTex("?", font_size=90, color=RED).next_to(dot, DL, buff=0.05)
        self.add(h, f, n, pl.base(), path, dot, q, watermark())


class ThumbC(Card):
    """Why isn't this -1?  ((-1)^pi)^(1/pi)  *the power rule breaks.  Picture: -1 versus where it really lands."""

    def construct(self):
        h = headline("Why Isn’t This −1?").move_to(UP * 3.0)
        f = formula_left(MathTex(r"\left((-1)^{\pi}\right)^{1/\pi}", font_size=140, color=BLACK), width=6.6, y=0.55)
        n = footnote("*the power rule breaks").next_to(f, DOWN, buff=0.7).align_to(f, LEFT)
        pl = Plane([3.85, -0.45], 2.3)
        z = np.exp(1j * (PI - 4))
        ring_m1 = Circle(radius=0.26, color=TEAL, stroke_width=7).move_to(pl.p(-1))
        dot = Dot(pl.p(z), radius=0.2, color=RED)
        arrow = CurvedArrow(pl.p(-1) + DOWN * 0.35 + RIGHT * 0.1, pl.p(z) + LEFT * 0.3 + DOWN * 0.05,
                            angle=0.9, color=RED, stroke_width=7, tip_length=0.3)
        self.add(h, f, n, pl.base(), ring_m1, arrow, dot, watermark())
