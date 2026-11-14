"""Reusable, independently addressable components for the integration-by-parts film.

Every spoken referent is its own mobject (UNIVERSAL_LAYERING_STANDARD.md): the curve, the red
area, the grey area, the big and small rectangles, each strip, the corner, each label and
equation token, the guess buttons and Delta.
"""
import sys
import pathlib

from manim import *
import numpy as np

from theme import *

REPO = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))
from delta import DeltaCharacter  # noqa: E402  (studio's reusable guide)


# --------------------------------------------------------------------------
# Ambient layer: faint rectangles growing out of the lower-left corner (absolute time)
# --------------------------------------------------------------------------
class GrowingFrames(VGroup):
    """Nested 16:9 outlines that grow from the frame's lower-left corner and fade, like the
    radians film's ripples but in this film's shape. Driven by absolute time, so consecutive
    chapter renders join without a jump."""

    def __init__(self, t0, anchor=(-7.11, -4.0, 0), w0=1.2, w1=17.0, n=4, period=18.0,
                 peak=0.065, **kw):
        super().__init__(**kw)
        self.t = t0
        self.anchor = np.array(anchor, dtype=float)
        self.w0, self.w1, self.n, self.period, self.peak = w0, w1, n, period, peak
        self.frames = VGroup(*[Rectangle(width=1, height=9 / 16, stroke_color=INK, stroke_width=2.2)
                               for _ in range(n)])
        self.add(self.frames)
        self._apply()
        self.add_updater(lambda m, dt: m._tick(dt))
        self.set_z_index(-20)

    def _tick(self, dt):
        self.t += dt
        self._apply()

    def _apply(self):
        for i, fr in enumerate(self.frames):
            ph = (self.t / self.period + i / self.n) % 1.0
            w = self.w0 + (self.w1 - self.w0) * ph
            fr.set(width=w, height=w * 9 / 16)
            fr.move_to(self.anchor + np.array([w / 2, w * 9 / 32, 0]))
            fr.set_stroke(opacity=self.peak * np.sin(np.pi * ph) ** 1.5)


# --------------------------------------------------------------------------
# Delta, the studio's guide
# --------------------------------------------------------------------------
def delta(pos, scale=0.55, point=None, wave=None, walk=None, alpha=1.0, z=7):
    """Delta standing with feet at `pos`.

    point: a screen point Delta points at with the nearer arm.
    wave:  phase of a raised-hand wave (right arm).
    walk:  phase of a walking step (legs and arms swing).
    """
    d = DeltaCharacter()
    pos = np.array(pos, dtype=float)
    if walk is not None:
        s = 0.1 * np.sin(walk)
        d.legs[0].put_start_and_end_on(LEFT * .18 + DOWN * .35, LEFT * .22 + RIGHT * s + DOWN * .78)
        d.legs[1].put_start_and_end_on(RIGHT * .18 + DOWN * .35, RIGHT * .23 - RIGHT * s + DOWN * .78)
        d.shoes[0].move_to(LEFT * .22 + RIGHT * s + DOWN * .81)
        d.shoes[1].move_to(RIGHT * .24 - RIGHT * s + DOWN * .81)
        d.arms[0].rotate(-0.25 * np.sin(walk), about_point=LEFT * .35 + UP * .16)
        d.arms[1].rotate(0.25 * np.sin(walk), about_point=RIGHT * .35 + UP * .16)
    if point is not None:
        point = np.array(point, dtype=float)
        side = 1 if point[0] >= pos[0] else -1
        sh_local = np.array([0.35 * side, 0.16, 0])
        sh_screen = pos + scale * (sh_local + UP * 0.875)
        v = point - sh_screen
        ang = np.arctan2(v[1], v[0])
        arm = d.arms[1] if side == 1 else d.arms[0]
        arm.put_start_and_end_on(sh_local, sh_local + 0.36 * np.array([np.cos(ang), np.sin(ang), 0]))
    if wave is not None:
        sh = RIGHT * .35 + UP * .16
        ang = np.radians(62 + 22 * np.sin(wave))
        d.arms[1].put_start_and_end_on(sh, sh + 0.36 * np.array([np.cos(ang), np.sin(ang), 0]))
    for m in d.family_members_with_points():
        m.set_stroke(width=max(1.0, m.get_stroke_width() * scale * 1.35))
    d.shift(UP * 0.875)
    d.scale(scale, about_point=ORIGIN)
    d.shift(pos)
    if alpha < 0.999:
        d.fade(1 - max(0.0, alpha))
    d.set_z_index(z)
    return d


def delta_tracked(pos_fn, scale=0.55, point_fn=None, walk_fn=None, wave_fn=None, alpha=None, z=7):
    """Delta redrawn every frame from callables (positions, pointing target, phases)."""
    def build():
        a = 1.0 if alpha is None else alpha.get_value()
        return delta(pos_fn(), scale=scale, point=None if point_fn is None else point_fn(),
                     walk=None if walk_fn is None else walk_fn(),
                     wave=None if wave_fn is None else wave_fn(), alpha=a, z=z)
    return always_redraw(build)


def delta_rim(center, radius, theta, phase=0.0, scale=0.38, z=7):
    """Delta standing on a circle's rim at angle theta, head pointing away from the centre."""
    d = delta(ORIGIN, scale=scale, walk=phase, z=z)
    d.rotate(theta - PI / 2, about_point=ORIGIN)
    d.shift(np.array(center, dtype=float) + radius * np.array([np.cos(theta), np.sin(theta), 0]))
    return d


# --------------------------------------------------------------------------
# Areas, curves, rectangles
# --------------------------------------------------------------------------
def poly(points, color, opacity, stroke_color=None, stroke_width=0.0, z=0):
    m = VMobject(fill_color=color, fill_opacity=opacity,
                 stroke_color=stroke_color or color, stroke_width=stroke_width)
    m.set_points_as_corners(list(points) + [points[0]])
    m.set_z_index(z)
    return m


def red_style(m, opacity=0.8):
    return m.set_fill(RED, opacity).set_stroke(RED, 2.0)


def grey_fill(points, opacity=0.6, z=0):
    """Grey area: lighter fill and a dashed edge, so it differs from the red area by more than hue."""
    body = poly(points, GREY, opacity, stroke_width=0, z=z)
    edge = DashedVMobject(VMobject(stroke_color=GREY_TXT, stroke_width=2.2).set_points_as_corners(
        list(points) + [points[0]]), num_dashes=max(18, len(points) // 3), dashed_ratio=0.55)
    edge.set_z_index(z + 0.1)
    g = VGroup(body, edge)
    g.body, g.edge = body, edge
    return g


def region_under(pl, f, a, b, n=90, opacity=0.8, z=0):
    pts = [pl.p(a, 0)] + [pl.p(x, f(x)) for x in np.linspace(a, b, n)] + [pl.p(b, 0)]
    return red_style(poly(pts, RED, opacity, z=z), opacity)


def region_left(pl, g, ya, yb, n=90, opacity=0.6, z=0):
    pts = [pl.p(0, ya)] + [pl.p(g(y), y) for y in np.linspace(ya, yb, n)] + [pl.p(0, yb)]
    return grey_fill(pts, opacity, z=z)


def curve(pl, f, a, b, color=INK, width=5, n=120, z=3):
    m = VMobject(stroke_color=color, stroke_width=width)
    m.set_points_smoothly([pl.p(x, f(x)) for x in np.linspace(a, b, n)])
    m.set_fill(opacity=0)
    m.set_z_index(z)
    return m


def param_curve(pl, X, Y, t0, t1, color=INK, width=5, n=120, z=3):
    m = VMobject(stroke_color=color, stroke_width=width)
    m.set_points_smoothly([pl.p(X(t), Y(t)) for t in np.linspace(t0, t1, n)])
    m.set_fill(opacity=0)
    m.set_z_index(z)
    return m


def rect(pl, x0, y0, x1, y1, color=INK, width=4, fill=None, fill_opacity=0.0, z=2):
    a, b = pl.p(x0, y0), pl.p(x1, y1)
    m = Rectangle(width=abs(b[0] - a[0]), height=abs(b[1] - a[1]), stroke_color=color,
                  stroke_width=width, fill_color=fill or BG, fill_opacity=fill_opacity)
    m.move_to((a + b) / 2)
    m.set_z_index(z)
    return m


def axes(pl, x0, x1, y0, y1, width=2.5, z=1):
    h = Arrow(pl.p(x0, 0), pl.p(x1, 0), buff=0, color=CONTEXT, stroke_width=width,
              max_tip_length_to_length_ratio=0.03, tip_length=0.16)
    v = Arrow(pl.p(0, y0), pl.p(0, y1), buff=0, color=CONTEXT, stroke_width=width,
              max_tip_length_to_length_ratio=0.03, tip_length=0.16)
    g = VGroup(h, v)
    g.h, g.v = h, v
    g.set_z_index(z)
    return g


def tick(pl, x=None, y=None, label=None, size=38, color=CONTEXT):
    if x is not None:
        p = pl.p(x, 0)
        ln = Line(p + DOWN * 0.09, p + UP * 0.09, color=color, stroke_width=2.5)
        lab = tex(label, size=size, color=color).next_to(p, DOWN, 0.16) if label else VMobject()
    else:
        p = pl.p(0, y)
        ln = Line(p + LEFT * 0.09, p + RIGHT * 0.09, color=color, stroke_width=2.5)
        lab = tex(label, size=size, color=color).next_to(p, LEFT, 0.16) if label else VMobject()
    g = VGroup(ln, lab)
    g.line, g.label = ln, lab
    return g


def check_mark(at, size=0.32, color=ACTIVE, width=6):
    at = np.array(at, dtype=float)
    m = VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [at + size * np.array([-0.5, 0.0, 0]), at + size * np.array([-0.15, -0.38, 0]),
         at + size * np.array([0.55, 0.5, 0])])
    m.set_fill(opacity=0)
    return m


def cross_mark(at, size=0.3, color=INK, width=5):
    at = np.array(at, dtype=float)
    a = Line(at + size * np.array([-0.5, -0.5, 0]), at + size * np.array([0.5, 0.5, 0]),
             color=color, stroke_width=width)
    b = Line(at + size * np.array([-0.5, 0.5, 0]), at + size * np.array([0.5, -0.5, 0]),
             color=color, stroke_width=width)
    return VGroup(a, b)


def strike(m, color=INK, width=4, pad=0.08):
    return Line(m.get_corner(DL) + LEFT * pad, m.get_corner(UR) + RIGHT * pad, color=color,
                stroke_width=width).set_z_index(9)


# --------------------------------------------------------------------------
# Guess buttons and the countdown ring
# --------------------------------------------------------------------------
class Choice(VGroup):
    def __init__(self, label, width=1.3, height=0.8, size=40, is_tex=True, **kw):
        super().__init__(**kw)
        self.box = RoundedRectangle(width=width, height=height, corner_radius=0.16,
                                    stroke_color=CONTEXT, stroke_width=3, fill_color=PANEL,
                                    fill_opacity=1)
        self.label = (tex(label, size=size) if is_tex else txt(label, size)).move_to(self.box)
        self.add(self.box, self.label)

    def lit(self, color=ACTIVE):
        return [self.box.animate.set_stroke(color, 5).set_fill(color, 0.18),
                self.label.animate.set_color(color)]


def countdown_ring(center, tracker, radius=0.36, color=CORNER):
    """Ring that empties as tracker goes 0 -> 1."""
    def build():
        a = max(1e-3, 1 - tracker.get_value())
        m = Arc(radius=radius, start_angle=PI / 2, angle=-TAU * a, arc_center=np.array(center),
                color=color, stroke_width=6)
        m.set_fill(opacity=0)
        return m
    return always_redraw(build)


# --------------------------------------------------------------------------
# The promise cards (S02); the loop card comes back in S11
# --------------------------------------------------------------------------
def card_panel(width=1.6, height=1.25):
    return RoundedRectangle(width=width, height=height, corner_radius=0.16, stroke_color=CONTEXT,
                            stroke_width=2.5, fill_color=PANEL, fill_opacity=1)


def card_minus():
    p = card_panel()
    m = Line(LEFT * 0.38, RIGHT * 0.38, color=CORNER, stroke_width=12).move_to(p)
    g = VGroup(p, m)
    g.icon = m
    return g


def card_u():
    p = card_panel()
    t = tex(r"u", "=", r"\,?", size=46).move_to(p)
    t[0].set_color(U_COL)
    t[2].set_color(CORNER)
    g = VGroup(p, t)
    g.icon = t
    return g


def card_di():
    p = card_panel()
    hd = VGroup(tex("D", size=28, color=U_COL), tex("I", size=28, color=V_COL)).arrange(RIGHT, buff=0.5)
    rows = VGroup(*[VGroup(Line(LEFT * 0.18, RIGHT * 0.18, color=INK, stroke_width=3),
                           Line(LEFT * 0.18, RIGHT * 0.18, color=INK, stroke_width=3)).arrange(RIGHT, buff=0.42)
                    for _ in range(3)]).arrange(DOWN, buff=0.16)
    t = VGroup(hd, rows).arrange(DOWN, buff=0.14).move_to(p)
    sep = Line(t.get_top() + UP * 0.05, t.get_bottom() + DOWN * 0.05, color=CONTEXT, stroke_width=2)
    sep.move_to(t)
    g = VGroup(p, t, sep)
    g.icon = t
    return g


def loop_arrow(center, radius=0.42, color=INK, width=5):
    c = np.array(center, dtype=float)
    arc = Arc(radius=radius, start_angle=PI * 0.62, angle=-TAU * 0.86, arc_center=c, color=color,
              stroke_width=width)
    arc.set_fill(opacity=0)
    end = arc.get_end()
    ang = PI * 0.62 - TAU * 0.86 - PI / 2
    tip = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(0.11)
    tip.rotate(ang - PI / 2).move_to(end)
    return VGroup(arc, tip)


def card_loop(blur=True):
    p = card_panel(width=4.2, height=1.25)
    arr = loop_arrow(p.get_left() + RIGHT * 0.7)
    t = tex(r"\int e^{x}\sin x\,dx", size=40).next_to(arr, RIGHT, 0.3)
    VGroup(arr, t).move_to(p)
    g = VGroup(p, arr, t)
    g.panel, g.arrow, g.integral = p, arr, t
    if blur:
        frost = RoundedRectangle(width=4.2, height=1.25, corner_radius=0.16, stroke_width=0,
                                 fill_color=PANEL, fill_opacity=0.9).move_to(p)
        q = tex("?", size=64, color=CORNER).move_to(p)
        g.frost, g.q = frost, q
        g.add(frost, q)
    return g


# --------------------------------------------------------------------------
# The general picture (chapters 3 to 6)
# --------------------------------------------------------------------------
def gen_red(t0=0.0, t1=1.0, n=90, opacity=0.8, z=0):
    """Area under the general curve between parameters t0 and t1 (u dv strips)."""
    ts = np.linspace(t0, t1, n)
    pts = [GEN.p(V_of(t0), 0)] + [GEN.p(V_of(t), U_of(t)) for t in ts] + [GEN.p(V_of(t1), 0)]
    return red_style(poly(pts, RED, opacity, z=z), opacity)


def gen_grey(t0=0.0, t1=1.0, n=90, opacity=0.6, z=0):
    """Area beside the general curve between parameters t0 and t1 (v du strips)."""
    ts = np.linspace(t0, t1, n)
    pts = [GEN.p(0, U_of(t0))] + [GEN.p(V_of(t), U_of(t)) for t in ts] + [GEN.p(0, U_of(t1))]
    return grey_fill(pts, opacity, z=z)


def gen_curve(t0=0.0, t1=1.0, color=INK, width=5, z=3):
    return param_curve(GEN, V_of, U_of, t0, t1, color=color, width=width, z=z)


def mini_parts(center, scale=0.55, labels=True):
    """Small copy of the general picture (red under, grey beside, both rectangles)."""
    g = VGroup(gen_grey(), gen_red(), rect(GEN, 0, 0, V_of(1), U_of(1), width=3.5),
               rect(GEN, 0, 0, V_of(0), U_of(0), width=3.5, fill=BG, fill_opacity=1, z=2.5),
               gen_curve(width=4))
    g.grey, g.red, g.big, g.small, g.curve = g
    g.scale(scale).move_to(center)
    return g
