"""Mock thumbnails for the trig-table long video, in the owner's "WHY 270°?" structure (2026-10-25).

Black-on-yellow WHY bar, one giant value with a yellow "?", one glowing diagram on a dark matte
floor, and the right ~40 % left for the owner's puzzled-face shot. The diagram is exact: a circle
of diameter 1 (A to B), a point P with angle PAB = 30°, so the central angle POB is 60°, triangle
POB is equilateral and the chord PB equals the radius, ½. That chord is sin 30°. The ticks cut
the diameter into four equal parts (the film's method). The faint lines are the other two
chords of length ½ (half a hexagon), and the tinted triangle POB is equilateral. The diagram is
flat so every angle on screen is its true size.

    cd projects/trig_table/plan
Mock C (added after the owner's vidIQ review, 2026-10-25) follows vidIQ's "dark glowing" concept:
TRIG TABLE / ONE LINE over the film's opening picture. The diameter is cut into four equal parts;
the perpendiculars at the cuts meet the circle where the chords from A make exactly 60°, 45° and 30°
with the diameter (AF = cos²θ = ¼, ½, ¾). It has no face slot.

    cd projects/trig_table/plan
    ~/.venv-manim/bin/manim -s -r 2560,1440 --disable_caching --media_dir /tmp/tt_thumbs thumb_mock.py MockA MockB MockC
    ~/.venv-manim/bin/manim -s -t -r 2560,1440 --disable_caching --media_dir /tmp/tt_thumbs thumb_mock.py LayerA LayerB LayerC
    ~/.venv-manim/bin/python export_mock.py /tmp/tt_thumbs OUT_DIR KEYS FEED_NAME
"""
from manim import *
import numpy as np

FLOOR = "#0E0F11"
CHALK = "#F7F7F2"
YEL = "#FFE83A"
LINE = "#9FB3BD"
SANS = "IBM Plex Sans"


def glow(mob, color, widths=((40, 0.06), (24, 0.12), (12, 0.22))):
    g = VGroup()
    for w, op in widths:
        c = mob.copy().set_fill(opacity=0).set_stroke(color, width=w, opacity=op)
        c.set_cap_style(CapStyleType.ROUND)
        g.add(c)
    return g


def diagram(base, R=2.05):
    """Flat, so every angle and length on screen is the true one. base = the centre O."""
    O = np.array(base)
    A, B = O + LEFT * R, O + RIGHT * R
    P = O + R * np.array([np.cos(PI / 3), np.sin(PI / 3), 0])          # angle PAB = 30°, POB = 60°
    Q = O + R * np.array([np.cos(2 * PI / 3), np.sin(2 * PI / 3), 0])
    semi = Arc(radius=R, start_angle=0, angle=PI, arc_center=O).set_stroke(LINE, width=5, opacity=0.85)
    hexa = VGroup(Line(P, Q), Line(Q, A)).set_stroke(YEL, width=4, opacity=0.25)   # the other two ½ chords
    tri = Polygon(O, P, B, stroke_width=0, fill_color=YEL, fill_opacity=0.13)       # equilateral POB
    op = DashedLine(O, P, dash_length=0.12, color=YEL, stroke_width=4, stroke_opacity=0.6)
    dia = Line(A, B, color=CHALK, stroke_width=6)
    ticks = VGroup(*[Line(A + RIGHT * (2 * R * i / 4) + DOWN * 0.14, A + RIGHT * (2 * R * i / 4) + UP * 0.14,
                          color=CHALK, stroke_width=5) for i in range(1, 4)])
    ap = Line(A, P, color=CHALK, stroke_width=6)
    pb = Line(P, B, color=YEL, stroke_width=15)
    ang = Arc(radius=1.05, start_angle=0, angle=PI / 6, arc_center=A).set_stroke(YEL, width=7)
    dots = VGroup(*[Dot(X, radius=0.09, color=CHALK) for X in (A, B, P)])
    half = Text("½", font=SANS, weight=BOLD, font_size=112, color=YEL)
    half.move_to(O + (R + 0.78) * np.array([np.cos(PI / 6), np.sin(PI / 6), 0]))   # outside the arc, beside PB
    deg = Text("30°", font=SANS, weight=BOLD, font_size=46, color=YEL).move_to(A + 1.78 * np.array([np.cos(PI / 12), np.sin(PI / 12), 0]))
    one = Text("1", font=SANS, weight=BOLD, font_size=60, color=CHALK).move_to(O + DOWN * 0.48)
    floor = VGroup(*[Ellipse(width=2.4 * r, height=0.55 * r, stroke_width=0, fill_color="#3A3D44",
                             fill_opacity=op).move_to(O + DOWN * 0.05) for r, op in ((3.2, 0.06), (2.3, 0.07))])
    return VGroup(floor, tri, glow(semi, LINE, ((22, 0.05), (10, 0.1))), semi, hexa, op, dia, ticks, ap,
                  glow(pb, YEL, ((54, 0.08), (32, 0.16), (18, 0.32))), pb, glow(ang, YEL), ang, dots, half, deg, one)


def why_bar(size=150):
    t = Text("WHY", font=SANS, weight=BOLD, font_size=size, color=BLACK).set_stroke(BLACK, width=6)
    box = Rectangle(width=t.width + 0.55, height=t.height + 0.42, stroke_width=0,
                    fill_color=YEL, fill_opacity=1).move_to(t)
    return VGroup(box, t)


def big_half(size=215):
    h = Text("½", font=SANS, weight=BOLD, font_size=size, color=CHALK).set_stroke(CHALK, width=10)
    q = Text("?", font=SANS, weight=BOLD, font_size=size, color=YEL).set_stroke(YEL, width=10)
    return VGroup(h, q).arrange(RIGHT, buff=0.12, aligned_edge=DOWN)


def big_sin(size=170):
    s = Text("sin 30° =", font=SANS, weight=BOLD, font_size=size, color=CHALK).set_stroke(CHALK, width=7)
    h = Text("½", font=SANS, weight=BOLD, font_size=size * 1.45, color=CHALK).set_stroke(CHALK, width=8)
    q = Text("?", font=SANS, weight=BOLD, font_size=size, color=YEL).set_stroke(YEL, width=8)
    row = VGroup(s, h, q).arrange(RIGHT, buff=0.16, aligned_edge=DOWN)
    h.shift(RIGHT * 0.34)
    q.shift(RIGHT * 0.4)
    return row.scale_to_fit_width(7.6)


def face_slot():
    """Placeholder for the owner's puzzled-face shot (right ~40 %). Not part of the final image."""
    head = Circle(radius=1.15, stroke_color="#4A4D55", stroke_width=5).move_to([4.6, 1.45, 0])
    body = Arc(radius=2.6, start_angle=10 * DEGREES, angle=160 * DEGREES, stroke_color="#4A4D55",
               stroke_width=5).move_to([4.6, -2.75, 0])
    hand = Circle(radius=0.42, stroke_color="#4A4D55", stroke_width=5).move_to([3.45, 0.3, 0])
    lab = Text("your puzzled-face shot", font=SANS, font_size=30, color="#7A7E88").move_to([4.6, -3.7, 0])
    return VGroup(DashedVMobject(head, num_dashes=30), DashedVMobject(body, num_dashes=40),
                  DashedVMobject(hand, num_dashes=14), lab)


class _Thumb(Scene):
    slot = True
    words = staticmethod(big_half)

    def setup(self):
        self.camera.background_color = FLOOR

    def construct(self):
        self.add(diagram(base=[-3.55, -3.1, 0]))
        bar = why_bar().to_corner(UL, buff=0.42)
        num = self.words().next_to(bar, DOWN, buff=0.2).align_to(bar, LEFT)
        self.add(bar, num)
        if self.slot:
            self.add(face_slot())


class MockA(_Thumb):
    """WHY ½? — the shortest version of the reference's structure."""


class MockB(_Thumb):
    """WHY sin 30° = ½? — the phrase students search for."""
    words = staticmethod(big_sin)


class LayerA(MockA):
    slot = False


class LayerB(MockB):
    slot = False


def cuts_diagram(O, R):
    """The opening picture: quarter cuts, perpendiculars to the circle, chords from A at 60°, 45°, 30°."""
    O = np.array(O)
    A, B = O + LEFT * R, O + RIGHT * R
    D = 2 * R
    semi = Arc(radius=R, start_angle=0, angle=PI, arc_center=O).set_stroke(LINE, width=6, opacity=0.9)
    dia = Line(A, B, color=CHALK, stroke_width=7)
    parts = VGroup()
    pts, chords, ups, labels = [], VGroup(), VGroup(), VGroup()
    for k, deg in ((1, 60), (2, 45), (3, 30)):
        F = A + RIGHT * D * k / 4
        th = deg * DEGREES
        P = A + D * np.cos(th) * np.array([np.cos(th), np.sin(th), 0])   # AP = cos θ, so AF = cos²θ = k/4
        assert abs(P[0] - F[0]) < 1e-9
        pts.append(P)
        ups.add(DashedLine(F, P, dash_length=0.13, color=CHALK, stroke_width=5, stroke_opacity=0.8))
        chords.add(Line(A, P, color=YEL, stroke_width=11))
        lab = Text(f"{deg}°", font=SANS, weight=BOLD, font_size=60, color=YEL)
        labels.add(lab.move_to(P + 0.62 * np.array([np.cos(th), np.sin(th), 0])))
    ticks = VGroup(*[Line(A + RIGHT * D * k / 4 + DOWN * 0.17, A + RIGHT * D * k / 4 + UP * 0.17,
                          color=CHALK, stroke_width=6) for k in range(1, 4)])
    fr = VGroup(*[Text(t, font=SANS, weight=BOLD, font_size=40, color="#B9BEC7").move_to(A + RIGHT * D * k / 4 + DOWN * 0.5)
                  for k, t in enumerate(("0", "¼", "½", "¾", "1"))])
    dots = VGroup(*[Dot(X, radius=0.1, color=CHALK) for X in [A, B] + pts])
    floor = VGroup(*[Ellipse(width=2.4 * r, height=0.55 * r, stroke_width=0, fill_color="#3A3D44",
                             fill_opacity=op).move_to(O + DOWN * 0.05) for r, op in ((4.0, 0.06), (2.9, 0.07))])
    return VGroup(floor, glow(semi, LINE, ((24, 0.05), (12, 0.1))), semi, ups, dia, ticks, fr,
                  glow(chords, YEL, ((48, 0.07), (28, 0.14), (16, 0.28))), chords, dots, labels)


def two_lines(size=150):
    a = Text("TRIG TABLE", font=SANS, weight=BOLD, font_size=size, color=CHALK).set_stroke(CHALK, width=7)
    b = Text("ONE LINE", font=SANS, weight=BOLD, font_size=size, color=YEL).set_stroke(YEL, width=7)
    return VGroup(a, b).arrange(DOWN, buff=0.22, aligned_edge=LEFT)


class MockC(Scene):
    """TRIG TABLE / ONE LINE: vidIQ's dark concept, drawn from the film's opening frame."""

    def setup(self):
        self.camera.background_color = FLOOR

    def construct(self):
        self.add(cuts_diagram(O=[1.7, -2.95, 0], R=2.95))
        self.add(two_lines(size=125).to_corner(UL, buff=0.45))


class LayerC(MockC):
    pass
