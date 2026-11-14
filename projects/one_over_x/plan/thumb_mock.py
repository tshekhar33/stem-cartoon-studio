"""Mock thumbnails for the re-upload of the owner's 1/x video (2026-10-25), on a black floor.

The live upload, "Why Does Calculus Break on an Area That Clearly Exists", held viewers well (69% at
0:30, 50% average viewed) but few people clicked it. The mocks name what students already know and
search for (the integral of 1/x, ln x) and show the film's own picture, drawn exactly: the curve
y = 1/x with the area under it.

    A  "WHY" bar + "ln x?" over the area from 1 to x, with room for the owner's puzzled-face shot
       (the structure the owner liked on 25 Oct).
    B  The fact students search for, "∫ 1/x dx = ln x", with a "WHY?" tag, over the same area.
    C  "SAME AREA": the slabs from 1 to 2, 2 to 4 and 4 to 8 under 1/x, which really are equal
       (each is ln 2). This is the film's key picture and needs no face.

    cd projects/one_over_x/plan
    ~/.venv-manim/bin/manim -s -r 2560,1440 --disable_caching --media_dir /tmp/ox_thumbs thumb_mock.py MockA MockB MockC
    ~/.venv-manim/bin/manim -s -t -r 2560,1440 --disable_caching --media_dir /tmp/ox_thumbs thumb_mock.py LayerA LayerB LayerC
    ~/.venv-manim/bin/python export_mock.py /tmp/ox_thumbs OUT_DIR ABC ox_thumb_feed_check_v1.png
"""
from manim import *
import numpy as np

FLOOR = "#000000"
CHALK = "#F7F7F2"
YEL = "#FFE83A"
TEAL = "#2EC4B6"
TEAL_D = "#1C7F78"
LINE = "#9FB3BD"
SANS = "IBM Plex Sans"


def glow(mob, color, widths=((40, 0.06), (24, 0.12), (12, 0.22))):
    g = VGroup()
    for w, op in widths:
        c = mob.copy().set_fill(opacity=0).set_stroke(color, width=w, opacity=op)
        c.set_cap_style(CapStyleType.ROUND)
        g.add(c)
    return g


class Plot:
    """y = 1/x drawn exactly: x runs from x0 to x1 over the given screen box (ux, uy units per 1)."""

    def __init__(self, origin, ux, uy):
        self.o, self.ux, self.uy = np.array(origin, dtype=float), ux, uy

    def p(self, x, y):
        return self.o + np.array([x * self.ux, y * self.uy, 0])

    def curve(self, a, b, n=200):
        xs = np.geomspace(a, b, n)
        return VMobject().set_points_smoothly([self.p(x, 1 / x) for x in xs])

    def area(self, a, b, color, opacity):
        xs = np.geomspace(a, b, 120)
        pts = [self.p(a, 0)] + [self.p(x, 1 / x) for x in xs] + [self.p(b, 0)]
        return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=opacity)

    def axis(self, x1, width=5, opacity=0.7):
        return Line(self.p(0, 0), self.p(x1, 0), color=LINE, stroke_width=width, stroke_opacity=opacity)


def why_bar(text="WHY", size=150):
    t = Text(text, font=SANS, weight=BOLD, font_size=size, color=BLACK).set_stroke(BLACK, width=6)
    box = Rectangle(width=t.width + 0.55, height=t.height + 0.42, stroke_width=0,
                    fill_color=YEL, fill_opacity=1).move_to(t)
    return VGroup(box, t)


def face_slot():
    """Placeholder for the owner's puzzled-face shot (right ~40 %). Not part of the final image."""
    head = Circle(radius=1.15, stroke_color="#4A4D55", stroke_width=5).move_to([4.6, 1.45, 0])
    body = Arc(radius=2.6, start_angle=10 * DEGREES, angle=160 * DEGREES, stroke_color="#4A4D55",
               stroke_width=5).move_to([4.6, -2.75, 0])
    hand = Circle(radius=0.42, stroke_color="#4A4D55", stroke_width=5).move_to([3.45, 0.3, 0])
    lab = Text("your puzzled-face shot", font=SANS, font_size=30, color="#7A7E88").move_to([4.6, -3.7, 0])
    return VGroup(DashedVMobject(head, num_dashes=30), DashedVMobject(body, num_dashes=40),
                  DashedVMobject(hand, num_dashes=14), lab)


def area_scene(origin, ux, uy, x_end=3.2, x_max=7.4, x_min=0.30, label=True):
    """The curve with the area from 1 to x_end glowing, the 1 and x marks on the axis."""
    pl = Plot(origin, ux, uy)
    curve = pl.curve(x_min, x_max).set_stroke(CHALK, width=9)
    reg = pl.area(1, x_end, TEAL, 0.55)
    edge = VGroup(Line(pl.p(1, 0), pl.p(1, 1)), Line(pl.p(x_end, 0), pl.p(x_end, 1 / x_end))
                  ).set_stroke(TEAL, width=6)
    ax = pl.axis(x_max + 0.2)
    marks = VGroup(
        Text("1", font=SANS, weight=BOLD, font_size=56, color=CHALK).next_to(pl.p(1, 0), DOWN, buff=0.18),
        MathTex("x", font_size=78, color=CHALK).next_to(pl.p(x_end, 0), DOWN, buff=0.14))
    out = VGroup(glow(reg.copy().set_stroke(TEAL, 0), TEAL, ((46, 0.07), (26, 0.12))), reg, edge, ax,
                 glow(curve, CHALK, ((30, 0.05), (16, 0.1))), curve, marks)
    if label:
        lab = MathTex(r"y = \tfrac{1}{x}", font_size=84, color=CHALK).next_to(pl.p(1.45, 1 / 1.45), UR, buff=0.25)
        out.add(lab)
    return out, pl


class _Thumb(Scene):
    slot = True

    def setup(self):
        self.camera.background_color = FLOOR


class MockA(_Thumb):
    """WHY + ln x? over the area, face slot on the right."""

    def construct(self):
        scene, pl = area_scene(origin=[-6.6, -3.0, 0], ux=1.2, uy=3.45, x_end=3.0, x_max=5.4, x_min=0.74)
        lnx = MathTex(r"\ln x", font_size=150, color=YEL).move_to(pl.p(1.95, 0.24))
        bar = why_bar().to_corner(UL, buff=0.42)
        big = VGroup(MathTex(r"\ln x", font_size=250, color=CHALK).set_stroke(CHALK, width=4),
                     Text("?", font=SANS, weight=BOLD, font_size=215, color=YEL).set_stroke(YEL, width=10)
                     ).arrange(RIGHT, buff=0.18, aligned_edge=DOWN)
        big.next_to(bar, RIGHT, buff=0.45).align_to(bar, UP).shift(DOWN * 0.05)
        self.add(scene, lnx.scale(0.62), bar, big)
        if self.slot:
            self.add(face_slot())


class MockB(_Thumb):
    """∫ 1/x dx = ln x, WHY? over the area. No face slot."""

    def construct(self):
        scene, pl = area_scene(origin=[-5.6, -3.0, 0], ux=1.3, uy=3.2, x_end=3.0, x_max=9.0, x_min=0.97)
        scene.add(MathTex(r"\ln x", font_size=110, color=YEL).move_to(pl.p(1.95, 0.24)))
        eq = MathTex(r"\int \frac{1}{x}\,dx", r"=", r"\ln x", font_size=128, color=CHALK)
        eq[2].set_color(YEL)
        eq.set_stroke(width=3, family=True)
        eq.to_corner(UL, buff=0.45)
        tag = why_bar("WHY?", size=104).next_to(eq, RIGHT, buff=0.4)
        self.add(scene, eq, tag)


class MockC(_Thumb):
    """SAME AREA: the doubling slabs 1–2, 2–4, 4–8 under 1/x, each exactly ln 2."""

    def construct(self):
        pl = Plot(origin=[-6.45, -3.0, 0], ux=1.53, uy=4.3)
        curve = pl.curve(0.36, 8.55).set_stroke(CHALK, width=9)
        cols = (TEAL, "#25A99D", TEAL_D)
        slabs = VGroup(*[pl.area(a, b, c, 0.62) for (a, b), c in zip(((1, 2), (2, 4), (4, 8)), cols)])
        seps = VGroup(*[Line(pl.p(x, 0), pl.p(x, 1 / x)) for x in (1, 2, 4, 8)]).set_stroke(CHALK, width=5)
        As = VGroup(*[MathTex("A", font_size=fs, color=CHALK).move_to(pl.p(m, 0) + UP * h)
                      for m, fs, h in ((1.5, 118, 1.05), (3.0, 104, 0.62), (6.0, 90, 0.33))])
        xs = VGroup(*[Text(str(x), font=SANS, weight=BOLD, font_size=58, color=CHALK).next_to(pl.p(x, 0), DOWN, buff=0.16)
                      for x in (1, 2, 4, 8)])
        ax = pl.axis(8.75)
        words = VGroup(Text("SAME", font=SANS, weight=BOLD, font_size=165, color=CHALK).set_stroke(CHALK, width=7),
                       Text("AREA", font=SANS, weight=BOLD, font_size=165, color=YEL).set_stroke(YEL, width=7)
                       ).arrange(DOWN, buff=0.15, aligned_edge=LEFT).to_corner(UR, buff=0.5)
        self.add(glow(slabs.copy().set_stroke(TEAL, 0), TEAL, ((46, 0.06), (26, 0.1))), slabs, seps, ax,
                 glow(curve, CHALK, ((30, 0.05), (16, 0.1))), curve, As, xs, words)


class LayerA(MockA):
    slot = False


class LayerB(MockB):
    pass


class LayerC(MockC):
    pass
