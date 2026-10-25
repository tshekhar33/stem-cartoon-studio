"""Mock thumbnail for the Navier–Stokes long video, in the owner's "WHY 270°?" structure (2026-10-25).

Black-on-yellow WHY bar, a giant white "∞ km/h" with a yellow "?", one glowing diagram on a dark
matte floor, and the right ~40 % left for the owner's puzzled-face shot. The diagram is a line
vortex seen on the floor: circular streamlines, with the swirl speed on each ring drawn to scale
as v = Γ / (2πr), so halving the radius doubles the arrow. The arrows along the front radius are the swirl speed on each ring,
to scale; the yellow core is where it has no upper limit.

    cd projects/navier_stokes/plan
    ~/.venv-manim/bin/manim -s -r 2560,1440 --disable_caching --media_dir /tmp/ns_thumbs thumb_mock.py MockA
    ~/.venv-manim/bin/manim -s -t -r 2560,1440 --disable_caching --media_dir /tmp/ns_thumbs thumb_mock.py LayerA
    ~/.venv-manim/bin/python export_mock.py /tmp/ns_thumbs OUT_DIR
"""
from manim import *
import numpy as np

FLOOR = "#0E0F11"
CHALK = "#F7F7F2"
YEL = "#FFE83A"
WATER = "#5FD4FF"
SANS = "IBM Plex Sans"


def glow(mob, color, widths=((40, 0.06), (24, 0.12), (12, 0.22))):
    g = VGroup()
    for w, op in widths:
        g.add(mob.copy().set_fill(opacity=0).set_stroke(color, width=w, opacity=op))
    return g


def floor_map(origin, scale=1.2, tilt=62 * DEGREES, dist=9.0):
    c, s = np.cos(tilt), np.sin(tilt)

    def f(p):
        x, y = p[0] * scale, p[1] * scale
        k = dist / (dist + y * s)
        return np.array([origin[0] + x * k, origin[1] + y * c * k, 0])
    return f


def vortex(origin, gamma=1.1):
    """Circular streamlines, plus the swirl speed drawn to scale along the front radius:
    one tangential arrow per ring, of length Γ / (2πr) (scene units), so halving r doubles it."""
    f = floor_map(origin)
    out = VGroup()
    radii = [0.42, 0.7, 1.15, 1.85, 2.9]
    for i, r in enumerate(radii):
        heat = 1 - i / (len(radii) - 1)                 # 1 at the core ring, 0 at the rim
        col = interpolate_color(ManimColor(WATER), ManimColor(YEL), heat ** 1.5)
        ts = np.linspace(0, TAU, 200)
        ring = VMobject().set_points_smoothly([f([r * np.cos(t), r * np.sin(t), 0]) for t in ts])
        ring.set_stroke(col, width=2.5 + 3 * heat, opacity=0.35 + 0.5 * heat)
        out.add(glow(ring, col, ((24, 0.04 + 0.06 * heat), (11, 0.08 + 0.1 * heat))), ring)
        # the swirl speed on this ring, at the point nearest the viewer (0, -r), pointing along +x
        L = gamma / r                                    # v = Γ / (2πr), drawn ∝ 1/r
        a, b = f([-L / 2, -r, 0]), f([L / 2, -r, 0])
        arr = Arrow(a, b, buff=0, color=col, stroke_width=7 + 9 * heat,
                    max_tip_length_to_length_ratio=0.22, max_stroke_width_to_length_ratio=40)
        halo = glow(Line(a, b), col, ((30, 0.05 + 0.1 * heat), (16, 0.1 + 0.15 * heat)))
        for h in halo:
            h.set_cap_style(CapStyleType.ROUND)
        out.add(halo, arr)
    core = Dot(f([0, 0, 0]), radius=0.11, color=YEL)
    out.add(glow(Circle(radius=0.12).move_to(core), YEL, ((50, 0.1), (30, 0.2), (14, 0.4))), core)
    return out


def why_bar(size=150):
    t = Text("WHY", font=SANS, weight=BOLD, font_size=size, color=BLACK).set_stroke(BLACK, width=6)
    box = Rectangle(width=t.width + 0.55, height=t.height + 0.42, stroke_width=0,
                    fill_color=YEL, fill_opacity=1).move_to(t)
    return VGroup(box, t)


def big(size=230):
    inf = MathTex(r"\infty", font_size=size * 1.55, color=CHALK).set_stroke(CHALK, width=8)
    kmh = Text("km/h", font=SANS, weight=BOLD, font_size=size * 0.62, color=CHALK).set_stroke(CHALK, width=6)
    q = Text("?", font=SANS, weight=BOLD, font_size=size, color=YEL).set_stroke(YEL, width=10)
    row = VGroup(inf, kmh, q).arrange(RIGHT, buff=0.16, aligned_edge=DOWN)
    inf.shift(DOWN * 0.08)
    return row.scale_to_fit_width(7.3)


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

    def setup(self):
        self.camera.background_color = FLOOR

    def construct(self):
        if self.slot:
            for r, op in ((6.2, 0.05), (4.4, 0.06), (2.8, 0.07)):
                self.add(Ellipse(width=2.2 * r, height=0.95 * r, stroke_width=0, fill_color="#3A3D44",
                                 fill_opacity=op).move_to([-3.0, -2.4, 0]))
        self.add(vortex(origin=np.array([-3.1, -2.2, 0])))
        bar = why_bar().to_corner(UL, buff=0.42)
        num = big().next_to(bar, DOWN, buff=0.22).align_to(bar, LEFT)
        self.add(bar, num)
        if self.slot:
            self.add(face_slot())


class MockA(_Thumb):
    pass


class LayerA(_Thumb):
    """Text and diagram on a transparent ground, for compositing with the face shot."""
    slot = False
