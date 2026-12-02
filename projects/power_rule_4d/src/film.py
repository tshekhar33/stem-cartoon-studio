"""Shared pieces of the 4D power-rule film (engine from the one-operator, 0^0 and Koch films, dark reference style).

Colour = meaning for the whole film:
    CYAN   the whole cube / tesseract (the thumbnail's frame)
    AMBER  the piece we follow: the stack of x^n slices (the thumbnail's pulled-out piece)
    GREEN, VIOLET, ROSE  the other identical pieces
    GREEN  also: checked answers
    PINK   anything that breaks (1/x, divide by zero)
    CHALK  structure, DIM context
"""
from manim import *
import numpy as np

from kit import (BG, CHALK, DIM, TEAL, GOLD, COPPER, GREEN, PINK, FLOOR, HAND, Nu, POSES, pose_mix,
                 stage_floor, light_cone, dust, lower_third, tracked)
from chapter import Chapter, FPS

FX_KEY = -6
FX_NOTE = -8
FX_TICK = -8
FX_MOVE = -7
FX_BREAK = -8

ANCHOR_AT = np.array([-6.05, 3.42, 0])
FLOOR_Y = -2.2


def H(s, size=40, color=CHALK):
    return Text(s, font=HAND, font_size=size, color=color)


def pw(b, e, size=56, color=CHALK, ecolor=None):
    """base with a raised exponent in the hand font (Text has no superscripts)."""
    B = H(b, size, color)
    E = H(e, int(size * 0.6), ecolor or color)
    E.next_to(B, RIGHT, buff=0.03 * size / 56)
    E.align_to(B, UP).shift(UP * size / 56 * 0.2)
    g = VGroup(B, E)
    g.base = B
    return g


def line(*items, buff=0.2):
    """Lay items left to right; bases of powers and plain text share one centre line."""
    g = VGroup(*items).arrange(RIGHT, buff=buff)
    y = g.get_y()
    for it in items:
        ref = getattr(it, "base", it)
        it.shift(UP * (y - ref.get_y()))
    return g


def eq(lhs, rhs, size=52, color=CHALK, rcolor=CHALK):
    """lhs = rhs where either side may be a string or a mobject."""
    L = H(lhs, size, color) if isinstance(lhs, str) else lhs
    R = H(rhs, size, rcolor) if isinstance(rhs, str) else rhs
    return line(L, H("=", size, color), R)


def fitw(m, w=5.4):
    """Scale m down so it fits a lane of width w."""
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def zz(size=56, color=CHALK):
    return pw("0", "0", size, color)


def tear(at, s=0.35, color=PINK):
    pts = [np.array(at) + s * np.array(p + (0,)) for p in
           [(-0.9, 0.9), (-0.35, 0.25), (-0.6, 0.05), (0.0, -0.3), (-0.2, -0.45), (0.55, -0.95)]]
    m = VMobject(stroke_color=color, stroke_width=5).set_points_as_corners(pts)
    return m


def ring(pt, color, r=0.15, w=4):
    return Circle(radius=r, stroke_color=color, stroke_width=w).move_to(pt)


def calculator(at, scale=1.0):
    body = RoundedRectangle(width=1.5, height=2.2, corner_radius=0.14, stroke_color="#5B6670", stroke_width=3,
                            fill_color="#111418", fill_opacity=1)
    screen = RoundedRectangle(width=1.2, height=0.5, corner_radius=0.05, stroke_color="#3A434C",
                              stroke_width=2, fill_color="#1A2026", fill_opacity=1).move_to(body.get_top() + DOWN * 0.42)
    keys = VGroup(*[RoundedRectangle(width=0.24, height=0.18, corner_radius=0.03, stroke_width=1.5,
                                     stroke_color="#3A434C", fill_color="#15191F", fill_opacity=1)
                    for _ in range(12)]).arrange_in_grid(4, 3, buff=(0.14, 0.12)).move_to(body.get_center() + DOWN * 0.32)
    g = VGroup(body, screen, keys).scale(scale).move_to(at)
    g.screen = screen
    return g


def book(at, scale=1.0, title="textbook"):
    cover = Polygon([-0.9, -0.6, 0], [0.9, -0.6, 0], [0.9, 0.6, 0], [-0.9, 0.6, 0], stroke_color="#5B6670",
                    stroke_width=3, fill_color="#14181D", fill_opacity=1)
    spine = Line([-0.75, -0.6, 0], [-0.75, 0.6, 0], stroke_color="#3A434C", stroke_width=3)
    pages = Line([-0.9, -0.68, 0], [0.9, -0.68, 0], stroke_color="#8A949A", stroke_width=2)
    t = H(title, 26, DIM).move_to([0.1, 0.25, 0])
    g = VGroup(cover, spine, pages, t).scale(scale).move_to(at)
    return g


def fill_tray(colors, cell=0.34, gap=0.08, stroke=CHALK):
    """One arrangement: a row of boxes, each filled with its colour (None = empty box)."""
    g = VGroup()
    for c in colors:
        sq = Square(cell, stroke_color=stroke, stroke_width=2.5)
        if c is not None:
            sq.set_fill(c, 0.95)
        g.add(sq)
    return g.arrange(RIGHT, buff=gap)


def paint_pot(color, at, r=0.3):
    glow = VGroup(*[Circle(radius=r * (1.25 + 0.3 * i), stroke_width=0, fill_color=color,
                           fill_opacity=0.1 - 0.025 * i) for i in range(3)])
    face = Circle(radius=r, stroke_color=CHALK, stroke_width=2, fill_color=color, fill_opacity=1)
    return VGroup(glow, face).move_to(at)


class StrokePulse(Animation):
    def __init__(self, m, color=None, factor=2.0, max_add=6.0, **kw):
        super().__init__(m, rate_func=there_and_back, **kw)
        self.color = None if color is None else ManimColor(color)
        self.factor, self.max_add = factor, max_add

    def begin(self):
        self.fam = self.mobject.family_members_with_points()
        self.w0 = [sm.get_stroke_width() for sm in self.fam]
        self.c0 = [sm.get_stroke_color() for sm in self.fam]
        super().begin()

    def interpolate_mobject(self, alpha):
        a = self.rate_func(alpha)
        for sm, w0, c0 in zip(self.fam, self.w0, self.c0):
            sm.set_stroke(width=w0 + min(max(w0, 1.0) * (self.factor - 1), self.max_add) * a, family=False)
            if self.color is not None:
                sm.set_stroke(color=interpolate_color(c0, self.color, a), family=False)


def pulse(m, s=1.12):
    return ScaleInPlace(m, s, rate_func=there_and_back)


def dock_icon():
    """Docked anchor, top-left: the rule the film explains."""
    m = MathTex(r"\int_0^t x^n\,dx=\frac{t^{n+1}}{n+1}", font_size=30, color=CHALK)
    m[0][-3:].set_color("#FFB21E")
    return m.move_to(ANCHOR_AT + RIGHT * 0.75 + DOWN * 0.05)


class Film(Chapter):
    """Adds the docked anchor (the thumbnail's 0^0, top-left), the host Nu and the chapter-change fade."""

    def setup(self):
        super().setup()
        self.nu = None
        self.anchor = None

    def dock(self):
        self.anchor = dock_icon()
        self.add(self.anchor)
        return self.anchor

    # ---- the host --------------------------------------------------------
    def place_nu(self, pose, at, facing=1, scale=0.72, **kw):
        if self.nu is not None:
            self.remove(self.nu)
        self.nu_kw = dict(at=np.array(at), facing=facing, scale=scale, **kw)
        self.nu_pose = pose
        self.nu = Nu(pose, **self.nu_kw)
        self.add(self.nu)
        return self.nu

    def nu_to(self, t, pose, rt=0.5, at=None, facing=None, sfx=None, gain=FX_MOVE):
        """Tween Nu into a new pose (optionally sliding to a new spot) starting at t."""
        a, b = self.nu_pose, pose
        kw0 = dict(self.nu_kw)
        kw1 = dict(self.nu_kw)
        if at is not None:
            kw1["at"] = np.array(at)
        if facing is not None:
            kw1["facing"] = facing
        tr = ValueTracker(0)

        def build():
            s = smooth(tr.get_value())
            kw = dict(kw1)
            kw["at"] = kw0["at"] + (kw1["at"] - kw0["at"]) * s
            kw["facing"] = kw1["facing"] if s > 0.5 else kw0["facing"]
            return Nu(pose_mix(a, b, s), **kw)

        fig = always_redraw(build)
        self.snap(t, tr, fig, remove=[self.nu])
        self.go(t, tr.animate.set_value(1), rt=rt, rate_func=linear, sfx=sfx, gain=gain)
        self.remove(fig, tr)
        self.nu_kw, self.nu_pose = kw1, b
        self.nu = Nu(b, **kw1)
        self.add(self.nu)
        return self.nu

    def nu_hop(self, t, to, rt=0.55, h=0.6, sfx="k2", gain=FX_TICK):
        """Nu hops (in its current pose) from where it stands to `to` (feet point)."""
        p0 = np.array(self.nu_kw["at"])
        p1 = np.array(to)
        tr = ValueTracker(0)
        kw = dict(self.nu_kw)

        def build():
            s = smooth(tr.get_value())
            p = p0 + (p1 - p0) * s + UP * h * 4 * s * (1 - s)
            k = dict(kw)
            k["at"] = p
            return Nu(self.nu_pose, **k)

        fig = always_redraw(build)
        self.snap(t, tr, fig, remove=[self.nu])
        self.go(t, tr.animate.set_value(1), rt=rt, rate_func=linear)
        self.sfx(self.now - 0.03, sfx, gain)
        self.remove(fig, tr)
        self.nu_kw["at"] = p1
        self.nu = Nu(self.nu_pose, **self.nu_kw)
        self.add(self.nu)

    # ---- chapter change ----------------------------------------------------
    def clear_out(self, t, keep=(), rt=0.45):
        keep_fam = set()
        for k in keep:
            if k is not None:
                keep_fam.update(k.get_family())
        mobs = [m for m in self.mobjects if m not in keep_fam and not isinstance(m, ValueTracker)]
        if mobs:
            self.go(t, *[FadeOut(m) for m in mobs], rt=rt)
        self.nu = None

    def end_chapter(self, keep_anchor=True, rt=0.45, keep=()):
        self.clear_out(self.END - rt - 0.25, keep=([self.anchor] if keep_anchor else []) + list(keep), rt=rt)
        self.finish()


