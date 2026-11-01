"""Dark thumbnails D and E for the e^i film, made after the owner's vidIQ review (2026-11-01, 16:09 UTC).

vidIQ read the channel's winning look as dark chalk-textured ground, lit 3D symbols and one or two huge
yellow or white words, and asked for one focal e^i with one payoff word, 57.3°, in yellow. That agrees
with the owner's own picks (the "WHY 270°?" reference of 2026-10-25, the dark Riemann and trig thumbnails).

The diagram is exact: the unit circle, the point e^i at 1 radian (57.2958°), the yellow radius and
1-radian arc, and the film's own 4-step path (1 + i/4)^k, which overshoots the circle (length 1.129 at
56.1°) the way the film shows before the steps shrink.

D (recommended): giant e^i, giant yellow "57.3°?", the circle on the right.
E: the owner's WHY structure: black-on-yellow WHY bar, giant "57.3°" with a yellow "?", the circle with e^i at its point.

    cd projects/e_to_the_i/plan
    ~/.venv-manim/bin/manim -s -r 2560,1440 --disable_caching --media_dir /tmp/ei_dark thumbs_dark.py ThumbD ThumbE
"""
from manim import *
import numpy as np

CHALK = "#F7F7F2"
YEL = "#FFE83A"
AMB = "#B88A1A"
MINT = "#3FD0B8"
LINE = "#9FB3BD"
SANS = "IBM Plex Sans"


def chalk_ground(seed=7, w=1280, h=720):
    """Dark slate with fine grain, soft blotches and a vignette, as an image filling the frame."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:h, 0:w]
    base = np.full((h, w), 22.0)
    def smooth(cell, amp):
        b = rng.normal(0, 1, (h // cell + 2, w // cell + 2))
        b = np.kron(b, np.ones((cell, cell)))[:h, :w]
        k = np.ones(cell + 1) / (cell + 1)
        for axis in (0, 1):
            b = np.apply_along_axis(lambda m: np.convolve(m, k, mode="same"), axis, b)
        return amp * b
    blot = smooth(90, 1.0) + smooth(24, 0.45)
    grain = rng.normal(0, 2.4, (h, w))
    r = np.hypot((x - w * 0.42) / w, (y - h * 0.45) / h)
    vig = 1 - 0.55 * np.clip(r * 1.25, 0, 1) ** 2
    lum = (base + 7 * blot + grain) * vig
    rgb = np.stack([lum * 0.96, lum * 1.0, lum * 1.06], axis=-1)
    img = ImageMobject(np.clip(rgb, 0, 255).astype(np.uint8))
    img.stretch_to_fit_width(config.frame_width).stretch_to_fit_height(config.frame_height)
    return img


def glow(mob, color, widths=((40, 0.06), (24, 0.12), (12, 0.22))):
    g = VGroup()
    for wd, op in widths:
        c = mob.copy().set_fill(opacity=0).set_stroke(color, width=wd, opacity=op)
        g.add(c)
    return g


def lit_3d(mob, face, side, depth=12, step=(0.022, -0.026), halo=None, weight=3):
    """Fake extrusion: darker copies stepped down-right behind a bright face, plus a soft halo."""
    layers = VGroup()
    for k in range(depth, 0, -1):
        layers.add(mob.copy().set_fill(side, opacity=1).set_stroke(side, width=weight).shift(np.array([step[0] * k, step[1] * k, 0])))
    front = mob.copy().set_fill(face, opacity=1).set_stroke(face, width=weight)
    halo_g = glow(front, halo or face, ((46, 0.05), (26, 0.09), (12, 0.16)))
    return VGroup(halo_g, layers, front)


def circle_diagram(c, r, arc_end=PI / 2 + 0.12, label=False):
    c = np.array([c[0], c[1], 0.0])
    P = lambda z: c + r * np.array([z.real, z.imag, 0])
    axes = VGroup(Line(c + LEFT * 0.6, c + RIGHT * r * 1.32, color=LINE, stroke_width=5, stroke_opacity=0.6),
                  Line(c + DOWN * 0.6, c + UP * r * 1.08, color=LINE, stroke_width=5, stroke_opacity=0.6))
    ring = Arc(radius=r, start_angle=-0.04, angle=arc_end + 0.04, arc_center=c).set_stroke(CHALK, width=8)
    pts = [(1 + 0.25j) ** k for k in range(5)]
    path = VGroup(*[Line(P(a), P(b)).set_stroke(MINT, width=9) for a, b in zip(pts, pts[1:])])
    knots = VGroup(*[Dot(P(z), radius=0.09, color=MINT) for z in pts[1:]])
    e = P(np.exp(1j))
    rad = Line(c, e).set_stroke(YEL, width=13)
    arc = Arc(radius=r * 0.3, start_angle=0, angle=1, arc_center=c).set_stroke(YEL, width=11)
    core = Dot(e, radius=0.2, color=WHITE)
    bloom = VGroup(*[Dot(e, radius=rr, color=YEL).set_opacity(op) for rr, op in ((0.75, 0.08), (0.52, 0.14), (0.34, 0.3))])
    g = VGroup(axes, glow(ring, CHALK, ((26, 0.05), (12, 0.1))), ring, glow(path, MINT, ((26, 0.06), (14, 0.14))), path, knots,
               glow(rad, YEL, ((50, 0.07), (30, 0.14), (18, 0.28))), rad, glow(arc, YEL), arc, bloom, core)
    if label:
        lab = lit_3d(MathTex(r"e^{\,i}", font_size=150), CHALK, "#2A2E33", depth=8, step=(0.018, -0.02))
        lab.move_to(e + np.array([0.1, 1.38, 0]))
        g.add(lab)
    return g


class _Dark(Scene):
    def setup(self):
        self.camera.background_color = "#121416"
        self.add(chalk_ground())


class ThumbD(_Dark):
    """Recommended. One focal formula, one payoff word: e^i and 57.3°?, with the exact picture."""

    def construct(self):
        self.add(circle_diagram(c=[1.55, -3.45], r=4.75))
        f = lit_3d(MathTex(r"e^{\,i}", font_size=330), CHALK, "#2A2E33", halo="#CFE8FF", weight=7)
        f.move_to([-4.0, 1.6, 0])
        num = Text("57.3°", font=SANS, weight=BOLD, font_size=170)
        q = Text("?", font=SANS, weight=BOLD, font_size=170)
        row = VGroup(num, q).arrange(RIGHT, buff=0.08, aligned_edge=DOWN)
        word = VGroup(lit_3d(num, YEL, AMB, depth=9, step=(0.018, -0.022)), lit_3d(q, YEL, AMB, depth=9, step=(0.018, -0.022)))
        word.move_to(row).to_edge(LEFT, buff=0.5).set_y(-2.35)
        self.add(f, word)


class ThumbE(_Dark):
    """The owner's WHY structure: WHY bar, giant 57.3° with a yellow ?, the circle with e^i at its point."""

    def construct(self):
        self.add(circle_diagram(c=[1.95, -3.6], r=4.3, arc_end=PI / 2 - 0.02, label=True))
        t = Text("WHY", font=SANS, weight=BOLD, font_size=150, color=BLACK).set_stroke(BLACK, width=6)
        box = Rectangle(width=t.width + 0.55, height=t.height + 0.42, stroke_width=0, fill_color=YEL, fill_opacity=1).move_to(t)
        bar = VGroup(box, t).to_corner(UL, buff=0.42)
        num = Text("57.3°", font=SANS, weight=BOLD, font_size=190)
        q = Text("?", font=SANS, weight=BOLD, font_size=190)
        VGroup(num, q).arrange(RIGHT, buff=0.08, aligned_edge=DOWN)
        word = VGroup(lit_3d(num, CHALK, "#2A2E33", depth=9, step=(0.018, -0.022)), lit_3d(q, YEL, AMB, depth=9, step=(0.018, -0.022)))
        word.next_to(bar, DOWN, buff=0.2).align_to(bar, LEFT)
        self.add(bar, word)
