"""Mock thumbnails in the structure of the owner's "WHY 270°?" reference (2026-10-25).

Structure kept: a black-on-yellow WHY bar, one giant white number with a yellow "?", one glowing
diagram lying on a dark matte floor, and the right ~40 % left for the owner's puzzled-face shot.
Unlike the reference (whose solid arc spans 180°, not 270°), the diagram here is exact: regular
hexagons of side a = 0.45 (diameter 0.9 < 1) coloured (q + 3r) mod 7, so two points 1 apart never
share a colour, because same-coloured hexagons are a·√7 ≈ 1.19 apart. The yellow stick is length 1.

    cd projects/plane_colouring/plan
    ~/.venv-manim/bin/manim -s -r 2560,1440 --disable_caching --media_dir /tmp/pc_thumbs thumb_mock.py MockA
    ~/.venv-manim/bin/manim -s -t -r 2560,1440 --disable_caching --media_dir /tmp/pc_thumbs thumb_mock.py LayerA
    ~/.venv-manim/bin/python export_mock.py /tmp/pc_thumbs OUT_DIR
"""
from manim import *
import numpy as np

FLOOR = "#0E0F11"
CHALK = "#F7F7F2"
YEL = "#FFE83A"
SANS = "IBM Plex Sans"
SEVEN = ["#FF4D4D", "#FF8A1F", "#3DDC84", "#2EC4E6", "#4C6FFF", "#A35CFF", "#FF4FA3"]

A = 0.45          # hexagon side, in units where the forbidden distance is 1
S = 1.5           # scene units per unit length (before perspective)


def glow(mob, color, widths=((40, 0.06), (24, 0.12), (12, 0.22))):
    g = VGroup()
    for w, op in widths:
        g.add(mob.copy().set_fill(opacity=0).set_stroke(color, width=w, opacity=op))
    return g


def floor_map(origin, tilt=60 * DEGREES, dist=9.0):
    """Perspective of the floor plane: x right, y away from the viewer."""
    c, s = np.cos(tilt), np.sin(tilt)

    def f(p):
        x, y = p[0] * S, p[1] * S
        k = dist / (dist + y * s)
        return np.array([origin[0] + x * k, origin[1] + y * c * k, 0])
    return f


def hex_centre(q, r):
    d = A * np.sqrt(3)
    return np.array([d * (q + r / 2), d * r * np.sqrt(3) / 2, 0])


def mosaic(origin, radius=2.25, rot=8 * DEGREES):
    f = floor_map(origin)
    R = np.array([[np.cos(rot), -np.sin(rot), 0], [np.sin(rot), np.cos(rot), 0], [0, 0, 1]])
    cells, glows = VGroup(), VGroup()
    for q in range(-9, 10):
        for r in range(-9, 10):
            c = hex_centre(q, r)
            dist = np.linalg.norm(c[:2])
            if dist > radius:
                continue
            fade = max(0.0, 1 - (dist / radius) ** 1.5)
            ang = np.radians(np.arange(6) * 60 + 30)
            pts = [R @ (c + A * 0.985 * np.array([np.cos(t), np.sin(t), 0])) for t in ang]
            col = SEVEN[(q + 3 * r) % 7]
            h = Polygon(*[f(p) for p in pts], stroke_color=col, stroke_width=7 * fade + 1,
                        stroke_opacity=0.95 * fade, fill_color=col, fill_opacity=0.5 * fade)
            cells.add(h)
            if fade > 0.35:
                glows.add(glow(h, col, ((30, 0.06 * fade), (16, 0.12 * fade))))
    # the unit stick: from inside the centre hexagon to its neighbour, length exactly 1
    p0 = np.array([-0.3, -0.1, 0])
    u = np.array([np.cos(12 * DEGREES), np.sin(12 * DEGREES), 0])
    p1 = p0 + u
    a0, a1 = f(R @ p0), f(R @ p1)
    stick = Line(a0, a1, color=YEL, stroke_width=20)
    dots = VGroup(Dot(a0, radius=0.17, color=YEL), Dot(a1, radius=0.17, color=YEL))
    one = Text("1", font=SANS, weight=BOLD, font_size=96, color=YEL).set_stroke(FLOOR, width=8, background=True)
    one.move_to((a0 + a1) / 2 + np.array([0, 0.55, 0]))
    hero = VGroup(glow(stick, YEL, ((48, 0.08), (30, 0.16), (18, 0.3))), stick, dots, one)
    return VGroup(glows, cells, hero)


def why_bar(size=150):
    t = Text("WHY", font=SANS, weight=BOLD, font_size=size, color=BLACK).set_stroke(BLACK, width=6)
    box = Rectangle(width=t.width + 0.55, height=t.height + 0.42, stroke_width=0,
                    fill_color=YEL, fill_opacity=1).move_to(t)
    return VGroup(box, t)


def big(main, size=250):
    a = Text(main, font=SANS, weight=BOLD, font_size=size, color=CHALK).set_stroke(CHALK, width=10)
    q = Text("?", font=SANS, weight=BOLD, font_size=size, color=YEL).set_stroke(YEL, width=10)
    return VGroup(a, q).arrange(RIGHT, buff=0.12, aligned_edge=DOWN)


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
    main = "7"
    slot = True

    def setup(self):
        self.camera.background_color = FLOOR

    def construct(self):
        # matte floor: a soft lighter pool behind the diagram
        if not self.camera.background_opacity < 1:
            for r, op in ((6.2, 0.05), (4.4, 0.06), (2.8, 0.07)):
                self.add(Ellipse(width=2.2 * r, height=0.95 * r, stroke_width=0, fill_color="#3A3D44",
                                 fill_opacity=op).move_to([-3.3, -2.3, 0]))
        self.add(mosaic(origin=np.array([-3.3, -2.45, 0])))
        bar = why_bar().to_corner(UL, buff=0.42)
        num = big(self.main).next_to(bar, DOWN, buff=0.18).align_to(bar, LEFT)
        self.add(bar, num)
        if self.slot:
            self.add(face_slot())


class MockA(_Thumb):
    """Recommended: WHY 7? Seven colours are enough; the film says why, and why fewer fail."""
    main = "7"


class LayerA(_Thumb):
    """MockA's text and diagram on a transparent ground, for compositing with the face shot."""
    main = "7"
    slot = False
