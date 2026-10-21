"""Reusable, independently addressable components for the Riemann + AI film.

Every spoken referent is its own mobject (UNIVERSAL_LAYERING_STANDARD.md): the staircase, Gauss's
curve, each zero, the 1/2 line, each wall, each paper, each label and equation token, the bet
cards and Delta. Delta and the shared helpers come from the integration-by-parts film unchanged.
"""
import json
import sys
import pathlib

from manim import *
import numpy as np

from theme import *

REPO = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO))
from delta import DeltaCharacter  # noqa: E402  (studio's reusable guide)


# --------------------------------------------------------------------------
# Ambient layer: faint waves drifting along the bottom band (absolute time)
# --------------------------------------------------------------------------
class AmbientWaves(VGroup):
    """Three faint sine waves sliding along the platform-UI band, this film's version of the
    radians film's ripples. Driven by absolute time, so consecutive chapter renders join without
    a jump."""

    def __init__(self, t0, y=-3.42, n=3, peak=0.075, **kw):
        super().__init__(**kw)
        self.t = t0
        self.y, self.peak = y, peak
        self.waves = VGroup(*[VMobject(stroke_color=TEAL, stroke_width=2.4) for _ in range(n)])
        for wv in self.waves:
            wv.set_fill(opacity=0)
        self.add(self.waves)
        self.xs = np.linspace(-7.4, 7.4, 80)
        self._apply()
        self.add_updater(lambda m, dt: m._tick(dt))
        self.set_z_index(-20)

    def _tick(self, dt):
        self.t += dt
        self._apply()

    def _apply(self):
        for i, wv in enumerate(self.waves):
            k = TAU / (5.0 + 1.7 * i)
            ph = self.t * (0.45 + 0.17 * i)
            amp = 0.16 + 0.05 * i
            wv.set_points_smoothly([[x, self.y + amp * np.sin(k * x - ph), 0] for x in self.xs])
            wv.set_stroke(opacity=self.peak * (0.75 + 0.25 * np.sin(self.t * 0.3 + i * 2.1)))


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


def countdown_ring(center, tracker, radius=0.36, color=PURPLE):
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




# --------------------------------------------------------------------------
# Saved mathematics (tools/compute_data.py) and the primes up to a million
# --------------------------------------------------------------------------
DATA = json.loads((pathlib.Path(__file__).resolve().parents[1] / "analysis" / "riemann_data.json").read_text())
ZEROS = np.array(DATA["zeros"])


def _sieve(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


PRIMES = _sieve(10 ** 6)
_LI = np.array(DATA["li_grid"])


def prime_pi(x):
    return np.searchsorted(PRIMES, np.asarray(x), side="right")


def li(x):
    """Gauss's logarithmic integral from the saved grid (2 <= x <= 10^6), interpolated in log x."""
    return np.interp(np.log10(np.asarray(x, dtype=float)), _LI[:, 0], _LI[:, 1])


# --------------------------------------------------------------------------
# Plain axes with a linear map
# --------------------------------------------------------------------------
class Plane:
    """p(x, y) = origin + (x * sx, y * sy)."""

    def __init__(self, origin, sx, sy=None):
        self.o = np.array(origin, dtype=float)
        self.sx = sx
        self.sy = sx if sy is None else sy

    def p(self, x, y):
        return self.o + np.array([x * self.sx, y * self.sy, 0.0])


def axes2(o, w, h, width=2.5, z=1, color=CONTEXT):
    """An L of two arrows from screen point o, w across and h up."""
    o = np.array(o, dtype=float)
    a = Arrow(o, o + RIGHT * w, buff=0, color=color, stroke_width=width,
              max_tip_length_to_length_ratio=0.04, tip_length=0.16)
    b = Arrow(o, o + UP * h, buff=0, color=color, stroke_width=width,
              max_tip_length_to_length_ratio=0.04, tip_length=0.16)
    g = VGroup(a, b)
    g.h, g.v = a, b
    g.set_z_index(z)
    return g


def polyline(points, color=INK, width=4, z=3, smooth=False):
    m = VMobject(stroke_color=color, stroke_width=width)
    if smooth:
        m.set_points_smoothly(points)
    else:
        m.set_points_as_corners(points)
    m.set_fill(opacity=0)
    m.set_z_index(z)
    return m


# --------------------------------------------------------------------------
# The critical strip
# --------------------------------------------------------------------------
def hatch(x0, y0, x1, y1, spacing=0.22, color=RED, width=2.0, opacity=0.55):
    """45-degree hatching clipped to the screen rectangle [x0, x1] x [y0, y1]."""
    lines = VGroup()
    if x1 - x0 < 1e-3 or y1 - y0 < 1e-3:
        return lines
    c = y0 - x1
    while c < y1 - x0:
        # the line y = x + c inside the rectangle
        xa, xb = max(x0, y0 - c), min(x1, y1 - c)
        if xb - xa > 1e-3:
            lines.add(Line([xa, xa + c, 0], [xb, xb + c, 0], color=color, stroke_width=width,
                           stroke_opacity=opacity))
        c += spacing
    return lines


class Strip:
    """The critical strip, real part horizontal and imaginary part t up the page.

    p(s, t): s is the real part (the 1/2 line sits at x = cx), t runs from 0 at the bottom edge
    of the panel to T at its top.
    """

    def __init__(self, cx=-3.2, y0=-2.45, unit=2.6, height=5.15, T=32.0):
        self.cx, self.y0, self.unit, self.height, self.T = cx, y0, unit, height, T

    def p(self, s, t):
        return np.array([self.cx + (s - 0.5) * self.unit, self.y0 + t / self.T * self.height, 0.0])

    @property
    def top(self):
        return self.y0 + self.height

    def interior(self, z=-2):
        a, b = self.p(0, 0), self.p(1, self.T)
        m = Rectangle(width=b[0] - a[0], height=b[1] - a[1], stroke_width=0, fill_color=PANEL,
                      fill_opacity=1).move_to((a + b) / 2)
        m.set_z_index(z)
        return m

    def edge(self, s, color=CONTEXT, width=3.0, z=1):
        return Line(self.p(s, 0), self.p(s, self.T), color=color, stroke_width=width).set_z_index(z)

    def half_line(self, width=4.5, z=2):
        m = DashedLine(self.p(0.5, 0), self.p(0.5, self.T), color=TEAL, stroke_width=width,
                       dash_length=0.12, dashed_ratio=0.6)
        m.set_z_index(z)
        return m

    def base(self, z=1):
        return Line(self.p(-0.32, 0), self.p(1.32, 0), color=CONTEXT, stroke_width=2.5).set_z_index(z)

    def labels(self, size=36):
        g = VGroup(tex("0", size=size, color=CONTEXT).next_to(self.p(0, 0), DOWN, 0.16),
                   tex(r"\tfrac12", size=size, color=TEAL).next_to(self.p(0.5, 0), DOWN, 0.12),
                   tex("1", size=size, color=CONTEXT).next_to(self.p(1, 0), DOWN, 0.16))
        g.zero, g.half, g.one = g
        return g

    def build(self):
        g = VGroup()
        g.inside = self.interior()
        g.e0, g.e1 = self.edge(0), self.edge(1)
        g.half = self.half_line()
        g.base = self.base()
        g.labs = self.labels()
        g.add(g.inside, g.e0, g.e1, g.half, g.base, g.labs)
        return g

    def zero_dot(self, t, r=0.075, color=INK, z=6):
        return Dot(self.p(0.5, t), radius=r, color=color).set_z_index(z)

    def zeros(self, tmax=None, r=0.075):
        tmax = self.T if tmax is None else tmax
        return VGroup(*[self.zero_dot(t, r) for t in ZEROS if t <= tmax])

    def wall(self, s, dashed=False, width=7.0, z=5):
        if dashed:
            m = DashedLine(self.p(s, 0), self.p(s, self.T), color=RED, stroke_width=width - 1.5,
                           dash_length=0.16, dashed_ratio=0.55)
        else:
            m = Line(self.p(s, 0), self.p(s, self.T), color=RED, stroke_width=width)
        m.set_z_index(z)
        return m

    def ruled_out(self, s0, s1, opacity=0.13, z=0, spacing=0.22):
        """A red hatched zone between real parts s0 < s1 (the full height of the strip)."""
        a, b = self.p(s0, 0), self.p(s1, self.T)
        body = Rectangle(width=max(1e-3, b[0] - a[0]), height=b[1] - a[1], stroke_width=0,
                         fill_color=RED, fill_opacity=opacity).move_to((a + b) / 2)
        g = VGroup(body, hatch(a[0], a[1], b[0], b[1], spacing=spacing))
        g.set_z_index(z)
        return g

    def gap(self, s0, s1, opacity=0.22, z=0):
        a, b = self.p(s0, 0), self.p(s1, self.T)
        m = Rectangle(width=b[0] - a[0], height=b[1] - a[1], stroke_width=0, fill_color=PURPLE,
                      fill_opacity=opacity).move_to((a + b) / 2)
        m.set_z_index(z)
        return m

    def maybe_zero(self, s, t, r=0.1, z=6):
        """A hypothetical zero off the line: a hollow purple ring."""
        return Circle(radius=r, color=PURPLE, stroke_width=5).move_to(self.p(s, t)).set_z_index(z)


# --------------------------------------------------------------------------
# Papers, stacks and quote cards
# --------------------------------------------------------------------------
def page_icon(w=0.15, h=0.2, color=CONTEXT, fill=BG, width=1.4):
    return Rectangle(width=w, height=h, stroke_color=color, stroke_width=width, fill_color=fill,
                     fill_opacity=1)


def page_grid(n=722, cols=38, w=0.15, h=0.19, gx=0.04, gy=0.05, center=ORIGIN):
    g = VGroup(*[page_icon(w, h) for _ in range(n)])
    for i, m in enumerate(g):
        r, c = divmod(i, cols)
        m.move_to([c * (w + gx), -r * (h + gy), 0])
    g.move_to(center)
    return g


def page_stack(pages, per=0.0115, width=1.0, color=INK, edge=CONTEXT):
    """A stack of paper whose height is proportional to its page count, a line every 10 pages."""
    hgt = pages * per
    body = Rectangle(width=width, height=hgt, stroke_color=edge, stroke_width=2.2, fill_color=BG,
                     fill_opacity=1)
    lines = VGroup(*[Line(LEFT * width / 2, RIGHT * width / 2, color=edge, stroke_width=1.0,
                          stroke_opacity=0.6).shift(DOWN * hgt / 2 + UP * k * 10 * per)
                     for k in range(1, int(pages // 10) + 1) if k * 10 < pages])
    g = VGroup(body, lines)
    g.body = body
    return g


def quote_card(text, who, width=6.2, size=28, who_size=22, line_width=None):
    q = Text(text, font=SANS, font_size=size, color=INK, slant=ITALIC, line_spacing=0.9)
    if q.width > width - 0.6:
        q.scale_to_fit_width(width - 0.6)
    a = txt(who, who_size, CONTEXT)
    body = VGroup(q, a).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
    panel = RoundedRectangle(width=width, height=body.height + 0.55, corner_radius=0.16,
                             stroke_width=0, fill_color=PANEL, fill_opacity=1)
    bar = Line(panel.get_corner(UL) + DOWN * 0.18 + RIGHT * 0.12,
               panel.get_corner(DL) + UP * 0.18 + RIGHT * 0.12, color=TEAL, stroke_width=6)
    body.move_to(panel).shift(RIGHT * 0.12)
    g = VGroup(panel, bar, body)
    g.panel, g.quote, g.who = panel, q, a
    return g


# --------------------------------------------------------------------------
# Arrows of the zeta sum
# --------------------------------------------------------------------------
def cplx_arrow(a, b, color=AMBER, width=5, tip=0.16, z=4):
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    L = np.linalg.norm(b - a)
    if L < 1e-4:
        return VGroup()
    m = Arrow(a, b, buff=0, color=color, stroke_width=width, tip_length=min(tip, 0.45 * L),
              max_tip_length_to_length_ratio=0.45, max_stroke_width_to_length_ratio=40)
    m.set_z_index(z)
    return m
