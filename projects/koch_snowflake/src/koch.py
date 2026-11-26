"""Koch geometry and the hand-drawn maths glyphs (the hand font has no ∞ × △ ÷ → glyphs, so they are drawn).

All snowflakes are built exactly: a counter-clockwise polygon, each edge a -> b replaced by a, p, tip, q where
p, q are the thirds and tip = p + rot(-60°)(q - p), i.e. an equilateral bump on the outside.
"""
from manim import *
import numpy as np

from film import H, CHALK, DIM, GOLD, TEAL, GREEN, PINK, BG

EDGE = GOLD      # the border / perimeter
FILL = TEAL      # the inside / area


def _rot(v, ang):
    c, s = np.cos(ang), np.sin(ang)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1], 0.0])


def tri_pts(c=ORIGIN, R=1.0, rot=PI / 2):
    """Equilateral triangle inscribed in radius R, counter-clockwise, first vertex at angle rot."""
    c = np.array(c, float)
    return [c + R * np.array([np.cos(rot + k * TAU / 3), np.sin(rot + k * TAU / 3), 0.0]) for k in range(3)]


def step(pts, closed=True, sign=-1, flat=False):
    """One Koch round. sign=-1 bumps to the right of travel (outside of a CCW polygon); +1 to the left.
    flat=True puts the tip on the segment (same point count, for morphing)."""
    out = []
    n = len(pts)
    m = n if closed else n - 1
    for i in range(m):
        a, b = np.array(pts[i]), np.array(pts[(i + 1) % n])
        d = (b - a) / 3
        p, q = a + d, a + 2 * d
        tip = (p + q) / 2 if flat else p + _rot(d, sign * PI / 3)
        out += [a, p, tip, q]
    if not closed:
        out.append(np.array(pts[-1]))
    return out


def flake_pts(n, c=ORIGIN, R=1.0, rot=PI / 2):
    pts = tri_pts(c, R, rot)
    for _ in range(n):
        pts = step(pts)
    return pts


def curve_pts(n, A, B, sign=1):
    pts = [np.array(A, float), np.array(B, float)]
    for _ in range(n):
        pts = step(pts, closed=False, sign=sign)
    return pts


def poly(pts, color=EDGE, width=4, fill=None, fill_opacity=0.0, closed=True, z=0):
    m = VMobject(stroke_color=color, stroke_width=width)
    pts = [np.array(p, float) for p in pts]
    m.set_points_as_corners(pts + ([pts[0]] if closed else []))
    m.joint_type = LineJointType.ROUND
    if fill is not None:
        m.set_fill(fill, fill_opacity)
    m.set_z_index(z)
    return m


def flake(n, c=ORIGIN, R=1.0, color=EDGE, width=4, fill=None, fill_opacity=0.0, rot=PI / 2):
    return poly(flake_pts(n, c, R, rot), color, width, fill, fill_opacity)


def morph_pair(pts, closed=True, sign=-1):
    """(flat version, next round) with identical point counts, for a clean 'spikes grow out' Transform."""
    return step(pts, closed, sign, flat=True), step(pts, closed, sign)


def hexagon_pts(c=ORIGIN, R=1.0, rot=PI / 2):
    """Corners of the triangle and the tips of the first spikes: a regular hexagon of circumradius R."""
    c = np.array(c, float)
    return [c + R * np.array([np.cos(rot + k * TAU / 6), np.sin(rot + k * TAU / 6), 0.0]) for k in range(6)]


# ------------------------------------------------------------------ drawn glyphs
def inf_sym(size=0.5, color=GOLD, width=6):
    t = np.linspace(0, TAU, 160)
    a = size / 2
    pts = [np.array([a * np.cos(s) / (1 + np.sin(s) ** 2), 1.15 * a * np.sin(s) * np.cos(s) / (1 + np.sin(s) ** 2), 0])
           for s in t]
    m = VMobject(stroke_color=color, stroke_width=width).set_points_smoothly(pts)
    return m


def times_sym(size=0.22, color=CHALK, width=4):
    h = size / 2
    return VGroup(Line([-h, -h, 0], [h, h, 0], stroke_width=width, color=color),
                  Line([-h, h, 0], [h, -h, 0], stroke_width=width, color=color))


def div_sym(size=0.26, color=CHALK, width=4):
    h = size / 2
    return VGroup(Line([-h, 0, 0], [h, 0, 0], stroke_width=width, color=color),
                  Dot([0, h * 0.75, 0], radius=width * 0.008, color=color),
                  Dot([0, -h * 0.75, 0], radius=width * 0.008, color=color))


def tri_sym(size=0.32, color=TEAL, width=3.5, fill_opacity=0.35):
    return Polygon(*tri_pts(ORIGIN, size / 1.5, PI / 2), stroke_color=color, stroke_width=width,
                   fill_color=color, fill_opacity=fill_opacity)


def arrow_sym(length=0.5, color=CHALK, width=4):
    return Arrow(LEFT * length / 2, RIGHT * length / 2, buff=0, stroke_width=width, color=color,
                 tip_length=0.16, max_tip_length_to_length_ratio=0.5)


def fr(n, d, size=44, color=CHALK):
    """A stacked fraction in the hand font."""
    N, D = H(str(n), size, color), H(str(d), size, color)
    w = max(N.width, D.width) + 0.12
    bar = Line(LEFT * w / 2, RIGHT * w / 2, stroke_width=size / 14, color=color)
    N.next_to(bar, UP, buff=0.06)
    D.next_to(bar, DOWN, buff=0.06)
    g = VGroup(N, bar, D)
    g.base = bar
    return g


def row(*items, buff=0.18):
    """Strings become hand text; everything is laid left to right on one centre line."""
    ms = [H(x, 44) if isinstance(x, str) else x for x in items]
    g = VGroup(*ms).arrange(RIGHT, buff=buff)
    y = g.get_y()
    for m in ms:
        ref = getattr(m, "base", m)
        m.shift(UP * (y - ref.get_y()))
    return g


def clipped(pts, center, radius):
    """Split a polyline into the runs that lie inside a circle (for the zoom lens)."""
    runs, cur = [], []
    c = np.array(center, float)
    for p in pts:
        if np.linalg.norm(np.array(p) - c) <= radius:
            cur.append(np.array(p))
        elif cur:
            runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    return [r for r in runs if len(r) > 1]


def densify(pts, max_len):
    out = []
    for a, b in zip(pts[:-1], pts[1:]):
        a, b = np.array(a), np.array(b)
        k = max(1, int(np.ceil(np.linalg.norm(b - a) / max_len)))
        for j in range(k):
            out.append(a + (b - a) * j / k)
    out.append(np.array(pts[-1]))
    return out


def globe(at, r=1.3):
    """A plain globe: circle, a few meridians and parallels (no map, nothing to get wrong)."""
    g = VGroup(Circle(radius=r, stroke_color="#5FA8C8", stroke_width=3, fill_color="#0E2230", fill_opacity=1))
    for k in (-0.6, 0.0, 0.6):
        y = k * r
        w = 2 * np.sqrt(max(r * r - y * y, 0))
        g.add(Ellipse(width=w, height=w * 0.18, stroke_color="#2E5B70", stroke_width=1.6).move_to([0, y, 0]))
    for k in (0.35, 0.75):
        g.add(Ellipse(width=2 * r * k, height=2 * r, stroke_color="#2E5B70", stroke_width=1.6))
    g.add(Line([0, -r, 0], [0, r, 0], stroke_color="#2E5B70", stroke_width=1.6))
    return g.move_to(at)


def atom(at, r=0.9, color=CHALK):
    nuc = Dot(ORIGIN, radius=0.09, color=PINK)
    orbs = VGroup(*[Ellipse(width=2 * r, height=0.7 * r, stroke_color=color, stroke_width=2, stroke_opacity=0.7)
                    .rotate(a) for a in (0, PI / 3, -PI / 3)])
    es = VGroup(*[Dot(o.point_from_proportion(f), radius=0.04, color=TEAL) for o, f in zip(orbs, (0.1, 0.45, 0.8))])
    return VGroup(orbs, nuc, es).move_to(at)
