"""Reusable, independently addressable components for the linear geometry film.

Every spoken referent is its own mobject (UNIVERSAL_LAYERING_STANDARD.md): each command arrow, the
printer head, each target, the printed pattern, the line, the reachable fill, the grid of recipes
and each row of the commands panel. Delta and the marks come from the earlier films unchanged.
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
# The plane: the printer's home, its commands and the window we see it through
# --------------------------------------------------------------------------
O = np.array([-2.2, -0.3, 0.0])        # the printer's home (origin)
U = np.array([1.1, 0.0, 0.0])          # first command
V = np.array([0.65, 1.1, 0.0])         # second command, tilted
V2 = 2 * U                             # second command turned onto the first (S01-S05)
W3 = U + V                             # third arrow (S08-S09)
WIN = (-6.95, -2.95, 2.6, 3.78)        # x0, y0, x1, y1 of the window (the printer's sheet)


def P(a, b, v=V):
    """The point the recipe a·u + b·v reaches."""
    return O + a * U + b * np.asarray(v, dtype=float)


def recipe(p, v=V):
    """(a, b) with a·u + b·v = p - O (u and v independent)."""
    m = np.array([[U[0], v[0]], [U[1], v[1]]])
    return np.linalg.solve(m, (np.asarray(p, dtype=float) - O)[:2])


def v_turn(lam, a0=None, a1=0.0, l0=None, l1=None):
    """The second command while it turns: angle and length interpolated (lam 0 -> 1).
    Defaults: from the tilted V to 2U."""
    a0 = np.arctan2(V[1], V[0]) if a0 is None else a0
    l0 = np.linalg.norm(V) if l0 is None else l0
    l1 = np.linalg.norm(V2) if l1 is None else l1
    th = a0 + (a1 - a0) * lam
    L = l0 + (l1 - l0) * lam
    return np.array([L * np.cos(th), L * np.sin(th), 0.0])


ANG_V = float(np.arctan2(V[1], V[0]))
LEN_V = float(np.linalg.norm(V))
LEN_V2 = float(np.linalg.norm(V2))


def clip(p, d, box=WIN):
    """The part of the infinite line p + t·d inside box, or None."""
    x0, y0, x1, y1 = box
    t0, t1 = -1e9, 1e9
    for pc, dc, lo, hi in ((p[0], d[0], x0, x1), (p[1], d[1], y0, y1)):
        if abs(dc) < 1e-9:
            if pc < lo or pc > hi:
                return None
        else:
            a, b = (lo - pc) / dc, (hi - pc) / dc
            t0, t1 = max(t0, min(a, b)), min(t1, max(a, b))
    if t1 - t0 < 1e-6:
        return None
    return p + t0 * np.asarray(d), p + t1 * np.asarray(d)


def paper():
    """The window onto the plane: a sheet slightly lighter than the substrate."""
    x0, y0, x1, y1 = WIN
    m = RoundedRectangle(width=x1 - x0, height=y1 - y0, corner_radius=0.18, stroke_color=CONTEXT,
                         stroke_width=2, stroke_opacity=0.45, fill_color=PAPER, fill_opacity=1)
    m.move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    m.set_z_index(-10)
    return m


def window_rect(**kw):
    x0, y0, x1, y1 = WIN
    return RoundedRectangle(width=x1 - x0, height=y1 - y0, corner_radius=0.18, **kw).move_to(
        [(x0 + x1) / 2, (y0 + y1) / 2, 0])


def span_fill(opacity=0.13, r=None):
    """Everything reachable, tinted green inside the window; r < full gives a disc grown from home."""
    if r is None:
        x0, y0, x1, y1 = WIN
        m = RoundedRectangle(width=x1 - x0, height=y1 - y0, corner_radius=0.18, stroke_width=0,
                             fill_color=ACTIVE, fill_opacity=opacity).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    else:
        disc = Circle(radius=max(r, 1e-3)).move_to(O)
        m = Intersection(disc, window_rect(), fill_color=ACTIVE, fill_opacity=opacity, stroke_width=0)
    m.set_z_index(-8)
    return m


def base_line(color=CONTEXT, width=2.5, opacity=0.55, d=U):
    """The line through home along d, across the whole window."""
    a, b = clip(O, d)
    m = Line(a, b, color=color, stroke_width=width, stroke_opacity=opacity)
    m.set_z_index(-5)
    return m


def fabric(v, n=9, opacity=0.2, width=1.5):
    """The grid of whole-number recipes: lines along u through k·v and along v through k·u."""
    g = VGroup()
    for k in range(-n, n + 1):
        for p, d in ((O + k * np.asarray(v), U), (O + k * U, v)):
            seg = clip(p, d)
            if seg is not None:
                g.add(Line(*seg, color=CONTEXT, stroke_width=width, stroke_opacity=opacity))
    g.set_z_index(-6)
    return g


# --------------------------------------------------------------------------
# The printed pattern: an 8-petal hypotrochoid, stored as recipes so it can be reprinted with any v
# --------------------------------------------------------------------------
def _pattern_recipes(n=1600, R=8, r=3, d=5, radius=2.25):
    t = np.linspace(0, 2 * np.pi * r, n)
    x = (R - r) * np.cos(t) + d * np.cos((R - r) / r * t)
    y = (R - r) * np.sin(t) - d * np.sin((R - r) / r * t)
    s = radius / np.max(np.hypot(x, y))
    pts = np.stack([x * s, y * s, 0 * x], axis=1) + O
    m = np.array([[U[0], V[0]], [U[1], V[1]]])
    return np.linalg.solve(m, (pts - O)[:, :2].T).T


PATTERN_AB = _pattern_recipes()


def pattern_points(v=V, frac=1.0):
    k = max(2, int(round(len(PATTERN_AB) * frac)))
    ab = PATTERN_AB[:k]
    return O + np.outer(ab[:, 0], U) + np.outer(ab[:, 1], np.asarray(v, dtype=float))


def pattern(v=V, frac=1.0, color=INK, width=3.0, opacity=0.85):
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    m.set_points_as_corners(pattern_points(v, frac))
    m.set_fill(opacity=0)
    m.set_z_index(-2)
    return m


# --------------------------------------------------------------------------
# Arrows, the printer head, targets
# --------------------------------------------------------------------------
def arrow(p0, p1, color, width=7, tip=0.26, z=5, opacity=1.0):
    """Shaft plus a filled triangular tip that ends exactly at p1 (safe for any length)."""
    p0, p1 = np.asarray(p0, dtype=float), np.asarray(p1, dtype=float)
    d = p1 - p0
    L = float(np.linalg.norm(d))
    if L < 1e-3:
        m = VGroup(VMobject().set_points_as_corners([p0, p0]).set_stroke(opacity=0))
        return m
    u = d / L
    n = np.array([-u[1], u[0], 0.0])
    t = min(tip, 0.55 * L)
    base = p1 - u * t
    shaft = Line(p0, base + u * 0.03, color=color, stroke_width=width, stroke_opacity=opacity)
    head = Polygon(p1, base + n * t * 0.52, base - n * t * 0.52, fill_color=color, fill_opacity=opacity,
                   stroke_color=color, stroke_width=1.5, stroke_opacity=opacity)
    g = VGroup(shaft, head)
    g.set_z_index(z)
    return g


def vec(v, color, start=O, **kw):
    return arrow(start, np.asarray(start) + np.asarray(v), color, **kw)


def vec_label(name, start, v, color, side=1, size=46, off=0.32, frac=0.5):
    """Bold label beside the arrow from start along v (side +1 = left of the direction).
    name is a letter ("u") or raw TeX ("-\\mathbf{v}")."""
    v = np.asarray(v, dtype=float)
    L = np.linalg.norm(v)
    n = np.array([-v[1], v[0], 0.0]) / max(L, 1e-6)
    lab = tex(name if len(name) > 1 else r"\mathbf{" + name + "}", size=size, color=color)
    lab.move_to(np.asarray(start) + v * frac + side * n * off)
    lab.set_z_index(6)
    return lab


def head(pos, z=8):
    """The printer head seen from above: an ink carriage with its nozzle at the point it prints."""
    pos = np.asarray(pos, dtype=float)
    body = RoundedRectangle(width=0.34, height=0.34, corner_radius=0.07, stroke_color=INK, stroke_width=2,
                            fill_color=INK, fill_opacity=1)
    nib = Dot(radius=0.06, color=PAPER)
    g = VGroup(body, nib).move_to(pos)
    g.set_z_index(z)
    return g


def target(pos, color=PURPLE, z=7):
    pos = np.asarray(pos, dtype=float)
    c = DashedVMobject(Circle(radius=0.24, stroke_color=color, stroke_width=4), num_dashes=10)
    cross = VGroup(Line(LEFT * 0.13, RIGHT * 0.13, color=color, stroke_width=4),
                   Line(DOWN * 0.13, UP * 0.13, color=color, stroke_width=4))
    g = VGroup(c, cross).move_to(pos)
    g.set_z_index(z)
    return g


def hop(p0, p1, color, lift=0.0, **kw):
    """An arrow from p0 to p1 drawn `lift` above the line they sit on (to show stacked journeys)."""
    off = UP * lift
    return arrow(np.asarray(p0) + off, np.asarray(p1) + off, color, **kw)


# --------------------------------------------------------------------------
# The commands panel at the top of the lane
# --------------------------------------------------------------------------
PANEL_Y = {"title": 3.45, "u": 2.9, "v": 2.3, "w": 1.7}
ICON_X = 3.25
NAME_X = 4.2
STATUS_X = 4.75


def cmd_icon(v, color, y, length=0.62):
    v = np.asarray(v, dtype=float)
    d = v / np.linalg.norm(v)
    c = np.array([ICON_X + 0.25, y, 0])
    return arrow(c - d * length / 2, c + d * length / 2, color, width=6, tip=0.2, z=5)


def cmd_row(name, v, color, label=None):
    y = PANEL_Y[name]
    icon = cmd_icon(v, color, y)
    lab = tex(label or r"\mathbf{" + name + "}", size=44, color=color).move_to([NAME_X, y, 0])
    g = VGroup(icon, lab)
    g.icon, g.lab = icon, lab
    return g


def cmd_title():
    return txt("COMMANDS", 22, CONTEXT, weight=MEDIUM).move_to([ICON_X + 0.55, PANEL_Y["title"], 0])


def status(m, name):
    """Place a status mobject to the right of a command row."""
    m.move_to([STATUS_X, PANEL_Y[name], 0], aligned_edge=LEFT)
    return m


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
# Ambient layer: small arrows that slowly turn along the bottom band (absolute time)
# --------------------------------------------------------------------------
class AmbientArrows(VGroup):
    """Faint short arrows in the platform-UI band, each slowly turning and breathing: this film's
    version of the radians ripples and the product-rule corners. Driven by absolute time, so
    consecutive chapter renders join without a jump."""

    def __init__(self, t0, y=-3.62, n=9, peak=0.11, **kw):
        super().__init__(**kw)
        self.t = t0
        self.y, self.peak = y, peak
        self.xs = np.linspace(-6.6, 6.5, n)
        self.parts = VGroup(*[VGroup(VMobject(stroke_color=INK, stroke_width=2.2),
                                     VMobject(stroke_color=INK, stroke_width=2.2)) for _ in range(n)])
        self.add(self.parts)
        self._apply()
        self.add_updater(lambda m, dt: m._tick(dt))
        self.set_z_index(-20)

    def _tick(self, dt):
        self.t += dt
        self._apply()

    def _apply(self):
        for i, (g, x) in enumerate(zip(self.parts, self.xs)):
            ang = 0.9 * np.sin(self.t * (0.17 + 0.023 * (i % 5)) + i * 1.3) + (0.5 if i % 2 else -0.4)
            a = 0.5 + 0.5 * np.sin(self.t * (0.29 + 0.031 * (i % 3)) + i * 2.1)
            L = 0.16 + 0.2 * a
            d = np.array([np.cos(ang), np.sin(ang), 0])
            n = np.array([-d[1], d[0], 0])
            c = np.array([x, self.y, 0])
            p0, p1 = c - d * L / 2, c + d * L / 2
            g[0].set_points_as_corners([p0, p1])
            g[1].set_points_as_corners([p1 - d * 0.09 + n * 0.06, p1, p1 - d * 0.09 - n * 0.06])
            for s in g:
                s.set_stroke(opacity=self.peak * (0.35 + 0.65 * a))


# --------------------------------------------------------------------------
# Marks and panels
# --------------------------------------------------------------------------
def check_mark(at, size=0.32, color=ACTIVE, width=6):
    at = np.array(at, dtype=float)
    m = VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [at + size * np.array([-0.5, 0.0, 0]), at + size * np.array([-0.15, -0.38, 0]),
         at + size * np.array([0.55, 0.5, 0])])
    m.set_fill(opacity=0)
    return m


def cross_mark(at, size=0.3, color=RED, width=5):
    at = np.array(at, dtype=float)
    a = Line(at + size * np.array([-0.5, -0.5, 0]), at + size * np.array([0.5, 0.5, 0]),
             color=color, stroke_width=width)
    b = Line(at + size * np.array([-0.5, 0.5, 0]), at + size * np.array([0.5, -0.5, 0]),
             color=color, stroke_width=width)
    return VGroup(a, b)


def strike(m, color=INK, width=4, pad=0.08):
    return Line(m.get_left() + LEFT * pad, m.get_right() + RIGHT * pad, color=color,
                stroke_width=width).set_z_index(9)


def card_panel(width=1.6, height=1.25, stroke=CONTEXT):
    return RoundedRectangle(width=width, height=height, corner_radius=0.16, stroke_color=stroke,
                            stroke_width=2.5, fill_color=PANEL, fill_opacity=1)


def result_box(m, color=ACTIVE, buff=0.2):
    r = SurroundingRectangle(m, color=color, buff=buff, corner_radius=0.12, stroke_width=4)
    r.set_fill(color, opacity=0.08)
    return r


def term_card(word, color, size=38, sub=None):
    """A vocabulary term as it is first named: the word in its colour in an outlined card."""
    t = txt(word, size, color, weight=MEDIUM)
    g = VGroup(t)
    if sub is not None:
        g.add(sub.next_to(t, DOWN, 0.16))
    box = SurroundingRectangle(g, color=color, buff=0.2, corner_radius=0.12, stroke_width=3.5)
    box.set_fill(color, opacity=0.08)
    card = VGroup(box, g)
    card.box, card.word = box, t
    return card
