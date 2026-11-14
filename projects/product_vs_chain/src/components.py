"""Reusable, independently addressable components for the product rule vs chain rule film.

Every spoken referent is its own mobject (UNIVERSAL_LAYERING_STANDARD.md): each term of the exact
change, each table cell, the rectangle's base, both strips and the corner, each number line and
each nudge. Delta and the shared helpers come from the integration-by-parts film unchanged.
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
# Ambient layer: small corners that grow and vanish along the bottom band (absolute time)
# --------------------------------------------------------------------------
class AmbientCorners(VGroup):
    """Faint squares along the platform-UI band, each growing out of its lower-left point and
    shrinking back to nothing: this film's version of the radians ripples and the Riemann waves.
    Driven by absolute time, so consecutive chapter renders join without a jump."""

    def __init__(self, t0, y=-3.62, n=9, smax=0.34, peak=0.10, **kw):
        super().__init__(**kw)
        self.t = t0
        self.y, self.smax, self.peak = y, smax, peak
        self.xs = np.linspace(-6.7, 6.4, n)
        self.sq = VGroup(*[VMobject(stroke_color=INK, stroke_width=2.0) for _ in range(n)])
        for s in self.sq:
            s.set_fill(RED, opacity=0)
        self.add(self.sq)
        self._apply()
        self.add_updater(lambda m, dt: m._tick(dt))
        self.set_z_index(-20)

    def _tick(self, dt):
        self.t += dt
        self._apply()

    def _apply(self):
        for i, (s, x) in enumerate(zip(self.sq, self.xs)):
            ph = np.sin(self.t * (0.31 + 0.037 * (i % 4)) + i * 1.9)
            a = max(0.0, ph) ** 1.6
            side = max(1e-3, self.smax * a)
            p = np.array([x, self.y, 0])
            s.set_points_as_corners([p, p + RIGHT * side, p + RIGHT * side + UP * side, p + UP * side, p])
            s.set_stroke(opacity=self.peak * a)
            s.set_fill(RED, opacity=0.06 * a)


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


# --------------------------------------------------------------------------
# Marks and panels
# --------------------------------------------------------------------------
def poly(points, color, opacity, stroke_color=None, stroke_width=0.0, z=0):
    m = VMobject(fill_color=color, fill_opacity=opacity,
                 stroke_color=stroke_color or color, stroke_width=stroke_width)
    m.set_points_as_corners(list(points) + [points[0]])
    m.set_z_index(z)
    return m


def box(x0, y0, x1, y1, color=INK, width=3.0, fill=None, fill_opacity=0.0, z=2):
    """Axis-aligned rectangle between screen corners (x0, y0) and (x1, y1)."""
    pts = [np.array([x0, y0, 0]), np.array([x1, y0, 0]), np.array([x1, y1, 0]), np.array([x0, y1, 0])]
    m = VMobject(stroke_color=color, stroke_width=width, fill_color=fill or color,
                 fill_opacity=fill_opacity if fill else 0.0)
    m.set_points_as_corners(pts + [pts[0]])
    m.set_z_index(z)
    return m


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


def card_panel(width=1.6, height=1.25, stroke=CONTEXT):
    return RoundedRectangle(width=width, height=height, corner_radius=0.16, stroke_color=stroke,
                            stroke_width=2.5, fill_color=PANEL, fill_opacity=1)


def result_box(m, color=ACTIVE, buff=0.2):
    r = SurroundingRectangle(m, color=color, buff=buff, corner_radius=0.12, stroke_width=4)
    r.set_fill(color, opacity=0.08)
    return r


def empty_slot(width=1.5, height=0.95, color=RED):
    """The dashed place where a third term would sit."""
    m = DashedVMobject(RoundedRectangle(width=width, height=height, corner_radius=0.12,
                                        stroke_color=color, stroke_width=3.5), num_dashes=22)
    return m


# --------------------------------------------------------------------------
# The exact change of a product, term by term (S01-S03 share one layout)
# --------------------------------------------------------------------------
IDENTITY = [r"\frac{\Delta(fg)}{\Delta x}", "=", r"g\,\frac{\Delta f}{\Delta x}", "+",
            r"f\,\frac{\Delta g}{\Delta x}", "+", r"\frac{\Delta f}{\Delta x}\,\frac{\Delta g}{\Delta x}",
            r"\,\Delta x"]
IDENTITY_COLORS = [INK, INK, TEAL, INK, AMBER, INK, RED, PURPLE]
ID_Y = 2.35          # the identity's row
ID_X = 0.75          # its centre (the step column sits to its left)


def identity(size=54):
    m = tex(*IDENTITY, size=size)
    for part, c in zip(m, IDENTITY_COLORS):
        part.set_color(c)
    m.move_to([ID_X, ID_Y, 0])
    m.lhs, m.eq, m.t1, m.p1, m.t2, m.p2, m.t3, m.dx = m
    return m


def id_columns(m):
    """Screen x of each table column: the step, the total (under the left side) and the terms."""
    return {"step": m.lhs.get_left()[0] - 1.05, "total": m.lhs.get_center()[0],
            "t1": m.t1.get_center()[0], "t2": m.t2.get_center()[0],
            "t3": VGroup(m.t3, m.dx).get_center()[0]}


ROW_Y = [0.3, -0.5, -1.3, -2.1]   # the four table rows (Δx = 0.1, 0.01, 0.001, -> 0)

# Every cell is computed from f = x^2, g = x^3 at x = 1, so the table cannot drift from the maths.
def table_values(h):
    df = ((1 + h) ** 2 - 1) / h
    dg = ((1 + h) ** 3 - 1) / h
    return df, dg, df * dg * h, ((1 + h) ** 5 - 1) / h


TABLE = [  # (step, slope of f, slope of g, third term, total) as printed
    (r"0.1", r"2.1", r"3.31", r"0.6951", r"6.1051"),
    (r"0.01", r"2.01", r"3.0301", r"0.0609", r"5.1010"),
    (r"0.001", r"2.001", r"3.0030", r"0.0060", r"5.0100"),
    (r"\to 0", r"2", r"3", r"0", r"5"),
]


def table_row(m, i, size=40):
    cols = id_columns(m)
    step, a, b, c, tot = TABLE[i]
    cells = VGroup(tex(step, size=size, color=PURPLE), tex(tot, size=size, color=INK),
                   tex(a, size=size, color=TEAL), tex(b, size=size, color=AMBER),
                   tex(c, size=size, color=RED_TXT))
    for cell, k in zip(cells, ("step", "total", "t1", "t2", "t3")):
        cell.move_to([cols[k], ROW_Y[i], 0])
    cells.step, cells.total, cells.c1, cells.c2, cells.c3 = cells
    return cells


def step_head(m, size=36):
    """'Δx' over the step column, level with the identity."""
    return tex(r"\Delta x", size=size, color=PURPLE).move_to([id_columns(m)["step"], ID_Y, 0])


def rule_line(m):
    """The thin line under the identity that turns it into a table header."""
    y = ID_Y - 0.78
    return Line([id_columns(m)["step"] - 0.6, y, 0], [m.get_right()[0] + 0.15, y, 0], color=CONTEXT,
                stroke_width=2, stroke_opacity=0.6)


# --------------------------------------------------------------------------
# The growing rectangle: base f x g, strips g·Δf and f·Δg, corner Δf·Δg
# --------------------------------------------------------------------------
class GrowRect:
    """All pieces driven by trackers: d (growth 0 -> 1), a_f, a_g, a_c (piece opacity) and
    c (the corner's own scale, 1 -> 0 when it dies)."""

    def __init__(self, origin=(-5.6, -2.1, 0), F=4.0, G=2.75, DF=1.15, DG=0.85, d0=0.0,
                 strip_op=0.55, corner_op=0.85):
        self.o = np.array(origin, dtype=float)
        self.F, self.G, self.DF, self.DG = F, G, DF, DG
        self.d = ValueTracker(d0)
        self.a_f, self.a_g, self.a_c = ValueTracker(0), ValueTracker(0), ValueTracker(0)
        self.c = ValueTracker(1.0)
        self.a_out = ValueTracker(0)
        d = self.d
        P = self.p
        self.base = box(*P(0, 0)[:2], *P(F, G)[:2], color=INK, width=3, fill=PANEL, fill_opacity=1, z=1)
        self.f_edge = Line(P(0, 0), P(F, 0), color=TEAL, stroke_width=8).set_z_index(4)
        self.g_edge = Line(P(0, 0), P(0, G), color=AMBER, stroke_width=8).set_z_index(4)
        self.f_lab = tex("f", size=50, color=TEAL).next_to(self.f_edge, DOWN, 0.18)
        self.g_lab = tex("g", size=50, color=AMBER).next_to(self.g_edge, LEFT, 0.2)
        self.fg = tex("fg", size=54).move_to((P(0, 0) + P(F, G)) / 2).set_z_index(5)
        self.strip_f = always_redraw(lambda: box(
            *P(F, 0)[:2], *P(F + DF * d.get_value(), G)[:2], color=TEAL, width=2.5 * self.a_f.get_value(),
            fill=TEAL, fill_opacity=strip_op * self.a_f.get_value(), z=2))
        self.strip_g = always_redraw(lambda: box(
            *P(0, G)[:2], *P(F, G + DG * d.get_value())[:2], color=AMBER, width=2.5 * self.a_g.get_value(),
            fill=AMBER, fill_opacity=strip_op * self.a_g.get_value(), z=2))
        self.corner = always_redraw(lambda: box(
            *P(F, G)[:2], *P(F + DF * d.get_value() * self.c.get_value(),
                             G + DG * d.get_value() * self.c.get_value())[:2],
            color=RED, width=2.5 * self.a_c.get_value() * min(1.0, 4 * self.c.get_value()),
            fill=RED, fill_opacity=corner_op * self.a_c.get_value(), z=3))
        self.outline = always_redraw(lambda: DashedVMobject(box(
            *P(0, 0)[:2], *P(F + DF * d.get_value(), G + DG * d.get_value())[:2], color=INK, width=2.5,
            z=3), num_dashes=60).set_stroke(opacity=self.a_out.get_value()))

    def p(self, x, y):
        return self.o + np.array([x, y, 0.0])

    # points that labels and pointers use (at full growth)
    def strip_f_c(self, d=1.0):
        return self.p(self.F + self.DF * d / 2, self.G / 2)

    def strip_g_c(self, d=1.0):
        return self.p(self.F / 2, self.G + self.DG * d / 2)

    def corner_c(self, d=1.0):
        return self.p(self.F + self.DF * d / 2, self.G + self.DG * d / 2)

    def trackers(self):
        return [self.d, self.a_f, self.a_g, self.a_c, self.c, self.a_out]

    def pieces(self):
        return [self.strip_f, self.strip_g, self.corner, self.outline]

    def brace_f(self, label=r"\Delta f", size=38):
        b = BraceBetweenPoints(self.p(self.F, 0), self.p(self.F + self.DF, 0), direction=DOWN,
                               color=TEAL, buff=0.06)
        lab = tex(label, size=size, color=TEAL).next_to(b, DOWN, 0.08)
        return b, lab

    def brace_g(self, label=r"\Delta g", size=38):
        b = BraceBetweenPoints(self.p(0, self.G), self.p(0, self.G + self.DG), direction=LEFT,
                               color=AMBER, buff=0.06)
        lab = tex(label, size=size, color=AMBER).next_to(b, LEFT, 0.08)
        return b, lab


# --------------------------------------------------------------------------
# Number lines for the chain: x -> u -> y
# --------------------------------------------------------------------------
NL_X0, NL_X1 = -6.3, -0.9
NL_Y = {"x": 2.05, "u": 0.45, "y": -1.15}
NUDGE_AT = {"x": -4.75, "u": -4.35, "y": -3.85}
STRETCH = {"x": 1.0, "u": 1.6, "y": 1.6 * 1.9}   # du/dx = 1.6, dy/du = 1.9
NUDGE_LEN = 0.5
CHAIN_COL = {"x": PURPLE, "u": TEAL, "y": AMBER}


def number_line(name, ticks=9):
    y = NL_Y[name]
    ln = Line([NL_X0, y, 0], [NL_X1, y, 0], color=CONTEXT, stroke_width=3).set_z_index(1)
    tk = VGroup(*[Line([x, y - 0.08, 0], [x, y + 0.08, 0], color=CONTEXT, stroke_width=2)
                  for x in np.linspace(NL_X0 + 0.25, NL_X1 - 0.25, ticks)])
    lab = tex(name, size=48, color=INK).next_to(ln, LEFT, 0.25)
    g = VGroup(ln, tk, lab)
    g.line, g.ticks, g.lab = ln, tk, lab
    return g


def nudge(name, s=1.0, width=9):
    """The image of the step on line `name`, scaled by tracker value s."""
    y = NL_Y[name]
    x0 = NUDGE_AT[name]
    L = NUDGE_LEN * STRETCH[name] * s
    m = Line([x0, y, 0], [x0 + max(L, 1e-3), y, 0], color=CHAIN_COL[name], stroke_width=width)
    m.set_z_index(4)
    return m


def nudge_links(s=1.0, opacity=0.7):
    """Dashed links carrying the ends of each nudge down to the next line."""
    g = VGroup()
    for a, b in (("x", "u"), ("u", "y")):
        for k in (0.0, 1.0):
            pa = np.array([NUDGE_AT[a] + k * NUDGE_LEN * STRETCH[a] * s, NL_Y[a] - 0.08, 0])
            pb = np.array([NUDGE_AT[b] + k * NUDGE_LEN * STRETCH[b] * s, NL_Y[b] + 0.08, 0])
            g.add(DashedLine(pa, pb, color=CONTEXT, stroke_width=2, dash_length=0.07,
                             stroke_opacity=opacity))
    g.set_z_index(2)
    return g


def map_arrow(a, b, label, color):
    """Curved arrow on the right of the lines from line a down to line b, with the function name."""
    pa = np.array([NL_X1 + 0.15, NL_Y[a] - 0.1, 0])
    pb = np.array([NL_X1 + 0.15, NL_Y[b] + 0.1, 0])
    arr = CurvedArrow(pa, pb, angle=-1.2, color=color, stroke_width=4, tip_length=0.18)
    lab = tex(label, size=38, color=color).next_to(arr, RIGHT, 0.1)
    g = VGroup(arr, lab)
    g.arrow, g.lab = arr, lab
    return g
