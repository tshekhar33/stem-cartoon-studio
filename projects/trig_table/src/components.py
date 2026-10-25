"""Reusable, independently addressable parts for the trig-table film.

Every spoken referent is its own mobject (UNIVERSAL_LAYERING_STANDARD.md): the diameter, the half
circle, each quarter mark, the point P, the sides AP and PB, the drop, each shadow, every table
cell. All the geometry hangs off one Rig: an angle tracker (degrees) moves P, and a placement
tracker carries the whole instrument between its home on the left and the small copy that sits
under the table during the board questions, so anything drawn from the rig follows both.
Delta and the marks come from the earlier films unchanged.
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
# Ambient layer: the radians film's phase ripples, centred on the circle
# --------------------------------------------------------------------------
class PhaseRipples(VGroup):
    """Concentric wavefronts leaving the circle. Driven by absolute time, so consecutive chapter
    renders join without a jump."""

    def __init__(self, t0, center=O, r0=R + 0.25, r1=R + 2.6, n=4, period=14.0, peak=0.10, **kw):
        super().__init__(**kw)
        self.t = t0
        self.center_pt = np.array(center)
        self.r0, self.r1, self.n, self.period, self.peak = r0, r1, n, period, peak
        self.rings = VGroup(*[Circle(radius=1, stroke_color=INK, stroke_width=2.2).move_to(center)
                              for _ in range(n)])
        self.add(self.rings)
        self._apply()
        self.add_updater(lambda m, dt: m._tick(dt))
        self.set_z_index(-20)

    def _tick(self, dt):
        self.t += dt
        self._apply()

    def _apply(self):
        for i, ring in enumerate(self.rings):
            ph = (self.t / self.period + i / self.n) % 1.0
            r = self.r0 + (self.r1 - self.r0) * ph
            ring.set(width=2 * r).move_to(self.center_pt)
            ring.set_stroke(opacity=self.peak * np.sin(np.pi * ph) ** 1.5)


# --------------------------------------------------------------------------
# Delta, the studio's guide (unchanged from the earlier films)
# --------------------------------------------------------------------------
def delta(pos, scale=0.55, point=None, wave=None, walk=None, alpha=1.0, z=7):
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
    def build():
        a = 1.0 if alpha is None else alpha.get_value()
        return delta(pos_fn(), scale=scale, point=None if point_fn is None else point_fn(),
                     walk=None if walk_fn is None else walk_fn(),
                     wave=None if wave_fn is None else wave_fn(), alpha=a, z=z)
    return always_redraw(build)


# --------------------------------------------------------------------------
# The instrument: one rig drives every piece of geometry
# --------------------------------------------------------------------------
MINI_K = 0.6                              # the small copy under the table (board questions)
MINI_C = np.array([3.55, -1.95, 0.0])     # its centre


def _unit(v):
    n = np.linalg.norm(v)
    return v / n if n > 1e-9 else RIGHT


class Rig:
    """th: the angle at A in degrees. z: 0 = instrument at home, 1 = the small copy under the table.
    Every part below is a mobject whose updater re-reads both trackers each frame."""

    def __init__(self, deg=30.0, z=0.0):
        self.th = ValueTracker(deg)
        self.z = ValueTracker(z)

    # ---- placement --------------------------------------------------------
    def k(self):
        return 1 + (MINI_K - 1) * self.z.get_value()

    def c(self):
        return O + (MINI_C - O) * self.z.get_value()

    def m(self, pt):
        """Map a point of the home drawing to the screen."""
        return self.c() + (np.array(pt, dtype=float) - O) * self.k()

    def sw(self, width):
        return width * (0.55 + 0.45 * self.k())

    def t(self):
        return self.th.get_value() * DEGREES

    def P(self):
        return self.m(P(self.t()))

    def F(self):
        return self.m(F(self.t()))

    def A(self):
        return self.m(A)

    def B(self):
        return self.m(B)

    def O(self):
        return self.m(O)

    def X(self, frac):
        return self.m(X(frac))

    def trackers(self):
        return [self.th, self.z]

    # ---- generic followers ------------------------------------------------
    def seg(self, a_fn, b_fn, color=INK, width=5, z=0, opacity=1.0):
        def build():
            a, b = a_fn(), b_fn()
            if np.linalg.norm(b - a) < 2e-3:
                b = a + RIGHT * 2e-3
            return Line(a, b, color=color, stroke_width=self.sw(width), stroke_opacity=opacity)
        m = build().set_z_index(z)
        m.add_updater(lambda mob: mob.become(build()).set_z_index(z))
        return m

    def dashed(self, a_fn, b_fn, color=CONTEXT, width=3, z=0, dash=0.09):
        def build():
            a, b = a_fn(), b_fn()
            if np.linalg.norm(b - a) < 0.05:
                return Line(a, a + RIGHT * 1e-3, stroke_width=0)
            return DashedLine(a, b, color=color, stroke_width=self.sw(width), dash_length=dash * self.k())
        m = build().set_z_index(z)
        m.add_updater(lambda mob: mob.become(build()).set_z_index(z))
        return m

    def dot(self, p_fn, r=0.075, color=INK, z=5):
        m = Dot(p_fn(), radius=r, color=color).set_z_index(z)
        m.add_updater(lambda mob: mob.move_to(p_fn()))
        return m

    def follow(self, mob, p_fn):
        mob.move_to(p_fn())
        mob.add_updater(lambda x: x.move_to(p_fn()))
        return mob

    def poly(self, pts_fn, color, opacity, z=-2, stroke=0):
        def build():
            return Polygon(*pts_fn(), stroke_width=stroke, stroke_color=color, fill_color=color,
                           fill_opacity=opacity)
        m = build().set_z_index(z)
        m.add_updater(lambda mob: mob.become(build()).set_z_index(z))
        return m

    # ---- the fixed instrument -----------------------------------------------
    def diameter(self, color=INK, width=5):
        return self.seg(self.A, self.B, color, width, z=0)

    def semicircle(self, width=5, color=INK):
        def build():
            return Arc(radius=R * self.k(), start_angle=0, angle=PI, arc_center=self.O(), color=color,
                       stroke_width=self.sw(width))
        m = build().set_z_index(0)
        m.add_updater(lambda mob: mob.become(build()).set_z_index(0))
        return m

    def lower_half(self, dashed=True, width=4, color=INK):
        def build():
            a = Arc(radius=R * self.k(), start_angle=PI, angle=PI, arc_center=self.O(), color=color,
                    stroke_width=self.sw(width))
            if dashed:
                a = DashedVMobject(a, num_dashes=44, dashed_ratio=0.5).set_stroke(opacity=0.55)
            return a
        m = build().set_z_index(0)
        m.add_updater(lambda mob: mob.become(build()).set_z_index(0))
        return m

    def end_dots(self):
        return VGroup(self.dot(self.A, 0.07), self.dot(self.B, 0.07))

    def centre(self, color=TEAL):
        return self.dot(self.O, 0.065, color, z=5)

    def tick(self, frac, h=0.15, color=INK, width=3.5):
        return self.seg(lambda: self.X(frac) + DOWN * h * self.k(), lambda: self.X(frac) + UP * h * self.k(),
                        color, width, z=1)

    def ticks(self, fracs=(0.25, 0.5, 0.75), **kw):
        return VGroup(*[self.tick(f, **kw) for f in fracs])

    def piece(self, k, color=TEAL, width=12, z=1):
        """The k-th quarter of the diameter (k = 0..3), as a thick overlay."""
        return self.seg(lambda: self.X(k / 4), lambda: self.X((k + 1) / 4), color, width, z=z)

    def riser(self, frac, color=CONTEXT, width=3):
        """The perpendicular standing at a cut, up to the half circle."""
        def top():
            x = X(frac)[0] - O[0]
            return self.m(X(frac) + UP * np.sqrt(max(R * R - x * x, 0)))
        return self.dashed(lambda: self.X(frac), top, color, width, z=0)

    def circle_point(self, frac):
        x = X(frac)[0] - O[0]
        return self.m(X(frac) + UP * np.sqrt(max(R * R - x * x, 0)))

    # ---- the moving point and what hangs off it -----------------------------
    def ap(self, color=COS, width=7):
        return self.seg(self.A, self.P, color, width, z=2)

    def pb(self, color=SIN, width=7):
        return self.seg(self.P, self.B, color, width, z=2)

    def op(self, color=TEAL, width=6):
        return self.seg(self.O, self.P, color, width, z=2)

    def ob(self, color=TEAL, width=9):
        return self.seg(self.O, self.B, color, width, z=1)

    def pdot(self, r=0.085):
        return self.dot(self.P, r, INK, z=5)

    def drop(self):
        return self.dashed(self.P, self.F, CONTEXT, 3.5, z=1)

    def fdot(self):
        return self.dot(self.F, 0.065, INK, z=5)

    def shadow_af(self, width=12):
        return self.seg(self.A, self.F, COS, width, z=1)

    def shadow_fb(self, width=12):
        return self.seg(self.F, self.B, SIN, width, z=1)

    def theta_arc(self, r=0.62, color=INK, width=3.5):
        def build():
            ang = max(self.t(), 1e-3)
            return Arc(radius=r * self.k(), start_angle=0, angle=ang, arc_center=self.A(), color=color,
                       stroke_width=self.sw(width))
        m = build().set_z_index(3)
        m.add_updater(lambda mob: mob.become(build()).set_z_index(3))
        return m

    def theta_label(self, s=r"\theta", size=36, color=INK, r=0.98):
        lab = tex(s, size=size, color=color).set_z_index(6)
        return self.follow(lab, lambda: self.A() + r * self.k() * np.array(
            [np.cos(self.t() / 2), np.sin(self.t() / 2), 0]))

    def right_mark(self, size=0.24, color=INK, width=3):
        def build():
            p = self.P()
            u1, u2 = _unit(self.A() - p), _unit(self.B() - p)
            s = size * self.k()
            th = self.th.get_value()
            vis = 0.0 if th < 4 or th > 86 else 1.0
            return VMobject(stroke_color=color, stroke_width=self.sw(width), stroke_opacity=vis).set_points_as_corners(
                [p + u1 * s, p + (u1 + u2) * s, p + u2 * s])
        m = build().set_z_index(3)
        m.add_updater(lambda mob: mob.become(build()).set_z_index(3))
        return m

    def foot_mark(self, size=0.18, color=CONTEXT, width=2.5):
        def build():
            f = self.F()
            s = size * self.k()
            th = self.th.get_value()
            vis = 0.0 if th < 6 or th > 84 else 1.0
            return VMobject(stroke_color=color, stroke_width=self.sw(width), stroke_opacity=vis).set_points_as_corners(
                [f + RIGHT * s, f + (RIGHT + UP) * s, f + UP * s])
        m = build().set_z_index(1)
        m.add_updater(lambda mob: mob.become(build()).set_z_index(1))
        return m

    def side_label(self, s, which, size=34, color=None, gap=0.2):
        """A label riding beside AP ('ap') or PB ('pb') on the outside of the triangle."""
        color = color or (COS if which == "ap" else SIN)
        lab = tex(s, size=size, color=color).set_z_index(6)

        def pos():
            a, b = (self.A(), self.P()) if which == "ap" else (self.P(), self.B())
            d = _unit(b - a)
            n = np.array([-d[1], d[0], 0])
            reach = 0.5 * (abs(n[0]) * lab.width + abs(n[1]) * lab.height)
            return (a + b) / 2 + n * (gap + reach)
        return self.follow(lab, pos)

    def under_label(self, s, a_fn, b_fn, size=32, color=INK, dy=0.5):
        lab = tex(s, size=size, color=color).set_z_index(6)
        return self.follow(lab, lambda: (a_fn() + b_fn()) / 2 + DOWN * dy * self.k())

    def deg_readout(self, size=34, color=INK, places=1):
        """'θ = 30.0°' that tracks the angle."""
        lab = tex(r"\theta =", size=size, color=color)
        num = DecimalNumber(self.th.get_value(), num_decimal_places=places, font_size=size, color=color,
                            unit=r"^\circ")
        num.next_to(lab, RIGHT, buff=0.15)
        g = VGroup(lab, num)
        num.add_updater(lambda d: d.set_value(self.th.get_value()))
        g.num = num
        return g

    def ngon(self, n, color=TEAL, width=5, rot=0.0, z=2):
        """A regular n-gon inscribed in the full circle, one vertex at angle `rot` from OB."""
        def build():
            pts = [self.m(O + R * np.array([np.cos(rot + TAU * i / n), np.sin(rot + TAU * i / n), 0]))
                   for i in range(n)]
            return Polygon(*pts, color=color, stroke_width=self.sw(width))
        m = build().set_z_index(z)
        m.add_updater(lambda mob: mob.become(build()).set_z_index(z))
        return m


def static(m):
    """Freeze a rig part where it is (drop its updaters)."""
    m.clear_updaters()
    return m


def hexagon_vertices(rig=None, n=6, rot=0.0):
    f = rig.m if rig is not None else (lambda p: p)
    return [f(O + R * np.array([np.cos(rot + TAU * i / n), np.sin(rot + TAU * i / n), 0])) for i in range(n)]


# --------------------------------------------------------------------------
# The trig table, docked top right; it fills as the film derives it
# --------------------------------------------------------------------------
TABLE_UR = np.array([6.95, 3.78, 0])
LW, CW, HH, RH = 1.18, 1.05, 0.58, 0.8
DEGS = (0, 30, 45, 60, 90)
ROWS = ("sin", "cos", "tan")
ROW_COLOR = {"sin": SIN, "cos": COS, "tan": TAN}
VALUES = {
    "sin": ["0", r"\frac{1}{2}", r"\frac{1}{\sqrt{2}}", r"\frac{\sqrt{3}}{2}", "1"],
    "cos": ["1", r"\frac{\sqrt{3}}{2}", r"\frac{1}{\sqrt{2}}", r"\frac{1}{2}", "0"],
    "tan": ["0", r"\frac{1}{\sqrt{3}}", "1", r"\sqrt{3}", "ND"],
}
SQUARES = {
    "sin": ["0", r"\frac{1}{4}", r"\frac{2}{4}", r"\frac{3}{4}", "1"],
    "cos": ["1", r"\frac{3}{4}", r"\frac{2}{4}", r"\frac{1}{4}", "0"],
    "tan": ["0", r"\frac{1}{3}", "1", "3", "ND"],
}


class TrigTable(VGroup):
    """The frame (panel, grid, header and row labels). Values are separate mobjects made by
    value(); the scenes own them so each can fly in on its own."""

    def __init__(self, mode="v", ur=TABLE_UR, **kw):
        super().__init__(**kw)
        self.ur = np.array(ur, dtype=float)
        self.W = LW + 5 * CW
        self.H = HH + 3 * RH
        self.left = self.ur[0] - self.W
        self.top = self.ur[1]
        self.panel = RoundedRectangle(width=self.W + 0.1, height=self.H + 0.08, corner_radius=0.14,
                                      stroke_color=PANEL, stroke_width=2.5, fill_color=PAPER,
                                      fill_opacity=0.94).move_to(self.center_pt())
        grid = VGroup()
        for i in range(1, 4):
            y = self.top - HH - (i - 1) * RH
            grid.add(Line([self.left + 0.1, y, 0], [self.left + self.W - 0.1, y, 0], stroke_color=CONTEXT,
                          stroke_width=1.6 if i == 1 else 1.0, stroke_opacity=0.55 if i == 1 else 0.3))
        grid.add(Line([self.left + LW, self.top - 0.08, 0], [self.left + LW, self.top - self.H + 0.08, 0],
                      stroke_color=CONTEXT, stroke_width=1.6, stroke_opacity=0.55))
        self.grid = grid
        self.corner = tex(r"\theta", size=32, color=CONTEXT).move_to(self.label_pos(-1))
        self.heads = VGroup(*[tex(f"{d}^\\circ", size=30, color=CONTEXT).move_to(self.head_pos(c))
                              for c, d in enumerate(DEGS)])
        self.rlabels = VGroup(*[self.row_label(r, mode) for r in range(3)])
        self.add(self.panel, self.grid, self.corner, self.heads, self.rlabels)
        self.set_z_index(4)

    def center_pt(self):
        return np.array([self.left + self.W / 2, self.top - self.H / 2, 0])

    def head_pos(self, c):
        return np.array([self.left + LW + (c + 0.5) * CW, self.top - HH / 2, 0])

    def label_pos(self, r):
        y = self.top - HH / 2 if r < 0 else self.top - HH - (r + 0.5) * RH
        return np.array([self.left + LW / 2, y, 0])

    def cell(self, r, c):
        return np.array([self.left + LW + (c + 0.5) * CW, self.top - HH - (r + 0.5) * RH, 0])

    def row_label(self, r, mode="v"):
        name = ROWS[r]
        s = f"\\{name}^2\\theta" if mode == "sq" else f"\\{name}\\theta"
        return tex(s, size=32, color=ROW_COLOR[name]).move_to(self.label_pos(r)).set_z_index(5)

    def value(self, r, c, mode="v", color=None):
        name = ROWS[r]
        s = (SQUARES if mode == "sq" else VALUES)[name][c]
        if s == "ND":
            m = txt("n.d.", 22, RED, weight=MEDIUM)
        else:
            m = tex(s, size=28 if "frac" in s else 32, color=color or ROW_COLOR[name])
        return m.move_to(self.cell(r, c)).set_z_index(5)

    def values(self, cells, mode="v"):
        """cells: iterable of (r, c). Returns {(r, c): mobject}."""
        return {rc: self.value(*rc, mode=mode) for rc in cells}

    def cell_box(self, r, c, color=None, opacity=0.22):
        color = color or ROW_COLOR[ROWS[r]]
        return RoundedRectangle(width=CW - 0.1, height=RH - 0.1, corner_radius=0.08, stroke_width=0,
                                fill_color=color, fill_opacity=opacity).move_to(self.cell(r, c)).set_z_index(4.5)

    def row_box(self, r, color=None, opacity=0.16):
        color = color or ROW_COLOR[ROWS[r]]
        return RoundedRectangle(width=self.W - 0.16, height=RH - 0.1, corner_radius=0.08, stroke_width=0,
                                fill_color=color, fill_opacity=opacity).move_to(
            [self.left + self.W / 2, self.cell(r, 0)[1], 0]).set_z_index(4.5)


ALL_CELLS = [(r, c) for r in range(3) for c in range(5)]


# --------------------------------------------------------------------------
# Maths layout helpers
# --------------------------------------------------------------------------
def frac(num, den, size=44, color=INK, buff=0.1):
    """A fraction built from two separate formulas, so either side can be highlighted or swapped."""
    n = tex(*num, size=size, color=color) if isinstance(num, (list, tuple)) else tex(num, size=size, color=color)
    d = tex(*den, size=size, color=color) if isinstance(den, (list, tuple)) else tex(den, size=size, color=color)
    wd = max(n.width, d.width) + 0.16
    bar = Line(LEFT * wd / 2, RIGHT * wd / 2, stroke_width=size / 15, color=color)
    n.next_to(bar, UP, buff=buff)
    d.next_to(bar, DOWN, buff=buff)
    g = VGroup(n, bar, d)
    g.num, g.bar, g.den = n, bar, d
    g.axis = lambda: g.bar.get_center()[1]
    return g


def row(*items, buff=0.18, size=44, color=INK):
    """Items left to right on one maths axis (fraction bars and the middle of '=' line up)."""
    ms = []
    x = 0.0
    for it in items:
        m = tex(it, size=size, color=color) if isinstance(it, str) else it
        ax = m.axis() if hasattr(m, "axis") else m.get_center()[1]
        m.shift(np.array([x - m.get_left()[0], -ax, 0]))
        x = m.get_right()[0] + buff
        ms.append(m)
    g = VGroup(*ms)
    g.items = ms
    return g


# --------------------------------------------------------------------------
# Marks
# --------------------------------------------------------------------------
def check_mark(at, size=0.32, color=ACTIVE, width=6):
    at = np.array(at, dtype=float)
    m = VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [at + size * np.array([-0.5, 0.0, 0]), at + size * np.array([-0.15, -0.38, 0]),
         at + size * np.array([0.55, 0.5, 0])])
    m.set_fill(opacity=0)
    return m.set_z_index(6)


def strike(m, color=RED, width=5, pad=0.06):
    return Line(m.get_corner(DL) + (LEFT + DOWN) * pad, m.get_corner(UR) + (RIGHT + UP) * pad, color=color,
                stroke_width=width).set_z_index(9)


def result_box(m, color=ACTIVE, buff=0.16):
    r = SurroundingRectangle(m, color=color, buff=buff, corner_radius=0.12, stroke_width=4)
    r.set_fill(color, opacity=0.08)
    return r.set_z_index(-1)


def chip(s, color=ACTIVE, size=24, text_color=PAPER):
    t = txt(s, size, text_color, weight=BOLD)
    box = RoundedRectangle(width=t.width + 0.32, height=t.height + 0.2, corner_radius=0.08, stroke_width=0,
                           fill_color=color, fill_opacity=1).move_to(t)
    return VGroup(box, t)


def brace_between(p0, p1, label, color=INK, size=34, direction=DOWN, buff=0.08):
    b = BraceBetweenPoints(np.array(p0), np.array(p1), direction=direction, buff=buff, color=color)
    b.set_stroke(width=0).set_fill(color, opacity=0.85)
    lab = tex(label, size=size, color=color) if isinstance(label, str) else label
    lab.next_to(b, direction, buff=0.1)
    g = VGroup(b, lab)
    g.brace, g.label = b, lab
    return g


def board_card(tag, stmt, width=7.4, size=38):
    """A board question: the paper as a tag above the statement, on a panel."""
    tag_t = txt(tag, 20, PAPER, weight=BOLD)
    tg = VGroup(RoundedRectangle(width=tag_t.width + 0.3, height=tag_t.height + 0.2, corner_radius=0.08,
                                 stroke_width=0, fill_color=INK, fill_opacity=1).move_to(tag_t), tag_t)
    if stmt.width > width:
        stmt.scale_to_fit_width(width)
    g = VGroup(tg, stmt).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
    box = SurroundingRectangle(g, buff=0.2, corner_radius=0.14, stroke_color=CONTEXT, stroke_width=2,
                               fill_color=PANEL, fill_opacity=1)
    card = VGroup(box, g)
    card.box, card.tag, card.stmt = box, tg, stmt
    return card


def hex_token(pos=(-6.45, 3.3, 0), r=0.42):
    """The hexagon to remember: a small circle with its hexagon and a pi, parked in the corner."""
    pos = np.array(pos, dtype=float)
    c = Circle(radius=r, stroke_color=INK, stroke_width=2.5).move_to(pos)
    h = Polygon(*[pos + r * np.array([np.cos(TAU * i / 6), np.sin(TAU * i / 6), 0]) for i in range(6)],
                color=TEAL, stroke_width=3.5)
    p = tex(r"\pi", size=30, color=TEAL).move_to(pos)
    g = VGroup(c, h, p).set_z_index(6)
    g.circ, g.hexa, g.pi = c, h, p
    return g
