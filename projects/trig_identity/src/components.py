"""Reusable, independently addressable components for the trig identities film.

Every spoken referent is its own mobject (UNIVERSAL_LAYERING_STANDARD.md): each side of the
triangle and its label, each square, the L-shaped region, the two pieces of the cut, the rectangle
and each of its side labels, every board-question card and every line of working. Delta and the
marks come from the earlier films unchanged.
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
# The ratios
# --------------------------------------------------------------------------
TH0 = 50 * DEGREES      # the film's working angle


def csc(th):
    return 1.0 / np.sin(th)


def cot(th):
    return np.cos(th) / np.sin(th)


def sec(th):
    return 1.0 / np.cos(th)


def tan(th):
    return np.tan(th)


# --------------------------------------------------------------------------
# The triangle: angle θ at A, right angle at B, BC = 1 (or AB = 1 for the sec / tan twin)
# --------------------------------------------------------------------------
def tri_points(th, B, u, base_one=False):
    B = np.asarray(B, dtype=float)
    if base_one:                       # adjacent = 1: hypotenuse sec θ, opposite tan θ
        return B + LEFT * u, B, B + UP * tan(th) * u
    return B + LEFT * cot(th) * u, B, B + UP * u     # opposite = 1: hypotenuse cosec θ, base cot θ


def right_mark(B, size=0.24, width=3.5, color=INK):
    B = np.asarray(B, dtype=float)
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [B + LEFT * size, B + LEFT * size + UP * size, B + UP * size])


def triangle(th, B, u, base_one=False, unit_w=11, side_w=6):
    """The triangle as separate parts: fill, hypotenuse (teal), free leg (purple), unit side (amber),
    right-angle mark, θ arc. `.A .B .C` are its corners."""
    A, B, C = tri_points(th, B, u, base_one)
    fill = Polygon(A, B, C, stroke_width=0, fill_color=PANEL, fill_opacity=1)
    hyp = Line(A, C, color=TEAL, stroke_width=side_w)
    if base_one:
        unit, leg = Line(A, B, color=AMBER, stroke_width=unit_w), Line(B, C, color=PURPLE, stroke_width=side_w)
    else:
        leg, unit = Line(A, B, color=PURPLE, stroke_width=side_w), Line(B, C, color=AMBER, stroke_width=unit_w)
    rm = right_mark(B)
    r = min(0.62, 0.32 * np.linalg.norm(B - A))
    arc = Arc(radius=r, start_angle=0, angle=th, arc_center=A, color=INK, stroke_width=4)
    g = VGroup(fill, leg, unit, hyp, rm, arc)
    g.fill, g.hyp, g.leg, g.unit, g.rm, g.arc = fill, hyp, leg, unit, rm, arc
    g.A, g.B, g.C = A, B, C
    g.th, g.u, g.base_one = th, u, base_one
    return g


def theta_label(t, s=r"\theta", size=40, color=INK):
    r = min(0.62, 0.32 * np.linalg.norm(t.B - t.A))
    d = np.array([np.cos(t.th / 2), np.sin(t.th / 2), 0])
    return tex(s, size=size, color=color).move_to(t.A + d * (r + 0.32))


def side_labels(t, hyp=r"\cosec\theta", leg=r"\cot\theta", unit="1", size=40):
    """Labels outside each side, coloured by role."""
    A, B, C = t.A, t.B, t.C
    def outside(p, q, other, m):
        mid = (p + q) / 2
        d = q - p
        n = np.array([-d[1], d[0], 0]) / np.linalg.norm(d)
        if np.dot(n, mid - other) < 0:
            n = -n
        return m.move_to(mid + n * (0.12 + 0.5 * max(m.width * abs(n[0]), m.height * abs(n[1])) + 0.1))
    lh = outside(A, C, B, tex(hyp, size=size, color=TEAL))
    if t.base_one:
        lu = outside(A, B, C, tex(unit, size=size, color=AMBER))
        ll = outside(B, C, A, tex(leg, size=size, color=PURPLE))
    else:
        ll = outside(A, B, C, tex(leg, size=size, color=PURPLE))
        lu = outside(B, C, A, tex(unit, size=size, color=AMBER))
    g = VGroup(lh, ll, lu)
    g.hyp, g.leg, g.unit = lh, ll, lu
    return g


# --------------------------------------------------------------------------
# Pythagoras as areas: the cosec square, the cot square in its corner, and the L of area 1
# --------------------------------------------------------------------------
def squares(th, corner, u, big_color=TEAL, small_color=PURPLE):
    o = np.asarray(corner, dtype=float)
    C, c = csc(th) * u, cot(th) * u
    big = Polygon(o, o + RIGHT * C, o + RIGHT * C + UP * C, o + UP * C, stroke_color=big_color,
                  stroke_width=5, fill_color=PAPER, fill_opacity=1)
    small = Polygon(o, o + RIGHT * c, o + RIGHT * c + UP * c, o + UP * c, stroke_color=small_color,
                    stroke_width=5, fill_color=PANEL, fill_opacity=1)
    L = Polygon(o + RIGHT * c, o + RIGHT * C, o + RIGHT * C + UP * C, o + UP * C, o + UP * c,
                o + RIGHT * c + UP * c, stroke_width=0, fill_color=AREA, fill_opacity=0.9)
    g = VGroup(big, L, small)
    g.big, g.small, g.L = big, small, L
    g.o, g.Cs, g.cs = o, C, c
    return g


def L_pieces(th, corner, u):
    """The L cut in two: the strip along the top (cosec by cosec − cot) and the piece down the
    side (cosec − cot by cot)."""
    o = np.asarray(corner, dtype=float)
    C, c = csc(th) * u, cot(th) * u
    top = Polygon(o + UP * c, o + RIGHT * C + UP * c, o + RIGHT * C + UP * C, o + UP * C,
                  stroke_color=INK, stroke_width=3, fill_color=AREA, fill_opacity=0.9)
    side = Polygon(o + RIGHT * c, o + RIGHT * C, o + RIGHT * C + UP * c, o + RIGHT * c + UP * c,
                   stroke_color=INK, stroke_width=3, fill_color=AREA, fill_opacity=0.9)
    return top, side


def area_rect(th, u, center=ORIGIN, base_one=False, stroke=INK):
    """The rectangle of area 1: long side cosec θ + cot θ (or sec θ + tan θ), short side the
    difference, both times the unit u."""
    if base_one:
        a, b = sec(th), tan(th)
    else:
        a, b = csc(th), cot(th)
    r = Rectangle(width=(a + b) * u, height=max((a - b) * u, 1e-3), stroke_color=stroke, stroke_width=4,
                  fill_color=AREA, fill_opacity=0.9)
    return r.move_to(center)


def rect_labels(r, long_s, short_s, size=38, long_color=INK, short_color=INK, below=False):
    """Brace labels: the long side above (or below) the rectangle, the short side to its right."""
    bl = Brace(r, DOWN if below else UP, buff=0.1, color=CONTEXT, sharpness=1.2)
    ll = tex(long_s, size=size, color=long_color).next_to(bl, DOWN if below else UP, buff=0.12)
    bs = Brace(r, RIGHT, buff=0.1, color=CONTEXT, sharpness=1.2)
    ls = tex(short_s, size=size, color=short_color).next_to(bs, RIGHT, buff=0.12)
    g = VGroup(bl, ll, bs, ls)
    g.bl, g.ll, g.bs, g.ls = bl, ll, bs, ls
    return g


def one_in(r, size=60, color=INK):
    s = min(size, 0.85 * r.height / 0.6 * 44) if r.height < 1.0 else size
    return tex("1", size=max(28, s), color=color).move_to(r)


# --------------------------------------------------------------------------
# The rule card that stays in the corner through the board questions
# --------------------------------------------------------------------------
def rule_card(pos=(-6.85, 3.72, 0), which="cosec", size=22):
    """The rule as a small card, its top-left corner at pos."""
    if which == "sec":
        f = tex(r"(\sec\theta+\tan\theta)", r"(\sec\theta-\tan\theta)", "=1", size=size)
    else:
        f = tex(r"(\cosec\theta+\cot\theta)", r"(\cosec\theta-\cot\theta)", "=1", size=size)
    icon = Rectangle(width=0.95, height=0.3, stroke_color=INK, stroke_width=2.5, fill_color=AREA,
                     fill_opacity=0.9)
    one = tex("1", size=22).move_to(icon)
    g = VGroup(VGroup(icon, one), f).arrange(RIGHT, buff=0.22)
    box = SurroundingRectangle(g, buff=0.16, corner_radius=0.12, stroke_color=CONTEXT, stroke_width=2,
                               fill_color=PAPER, fill_opacity=1)
    card = VGroup(box, g)
    card.move_to(np.array(pos), aligned_edge=UL)
    card.box, card.icon, card.f = box, g[0], f
    return card


def board_card(tag, *question, width=12.6, y=2.75, size=40, prefix="Prove"):
    """A board question: the paper as a tag, then the statement."""
    chip_t = txt(tag, 22, PAPER, weight=BOLD)
    chip = VGroup(RoundedRectangle(width=chip_t.width + 0.34, height=chip_t.height + 0.22, corner_radius=0.08,
                                   stroke_width=0, fill_color=INK, fill_opacity=1).move_to(chip_t), chip_t)
    q = tex(*question, size=size)
    head = txt(prefix, 28, CONTEXT, weight=MEDIUM) if prefix else VMobject()
    row = VGroup(chip, head, q).arrange(RIGHT, buff=0.3) if prefix else VGroup(chip, q).arrange(RIGHT, buff=0.3)
    if row.width > width:
        row.scale_to_fit_width(width)
    box = SurroundingRectangle(row, buff=0.2, corner_radius=0.14, stroke_color=CONTEXT, stroke_width=2,
                               fill_color=PANEL, fill_opacity=1)
    card = VGroup(box, row).move_to([0, y, 0])
    card.box, card.chip, card.q = box, chip, q
    return card


def frac(num, den, size=44, color=INK, buff=0.1):
    """A fraction built from two separate formulas, so either side can be highlighted or swapped.
    num and den are a string or a list of parts."""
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
    """Items left to right on one maths axis (fraction bars and the middle of '=' line up).
    A string becomes a formula."""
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


def place_card(c, y=2.95, max_w=8.4):
    """Board-question cards sit right-aligned at the top, clear of the rule cards on the left."""
    if c.width > max_w:
        c.scale_to_fit_width(max_w)
    return c.move_to([6.85, y, 0], aligned_edge=RIGHT)


def work_line(*parts, size=44, x=-5.6, y=0.0, color=INK):
    """One line of working, left-aligned at x."""
    m = tex(*parts, size=size, color=color)
    m.move_to([x, y, 0], aligned_edge=LEFT)
    return m


def countdown_ring(center, r=0.55):
    ring = Circle(radius=r, stroke_color=CONTEXT, stroke_width=6).move_to(center)
    return ring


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
# Ambient layer: curves of equal area sweeping across the frame (absolute time)
# --------------------------------------------------------------------------
class IsoAreaField(VGroup):
    """Faint curves x·y = k measured from a point just off the bottom-left corner: every point on one
    curve is the far corner of a rectangle with the same area, the film's idea as a background. Four
    curves leave the corner one after another, sweep out to the top-right and fade, one cycle every
    `period` seconds (this film's version of the radians ripples). Driven by absolute film time, so
    consecutive chapter renders join without a jump."""

    def __init__(self, t0, origin=(-7.55, -4.35, 0), n=4, period=16.0, kmin=0.45, kmax=125.0, peak=0.09,
                 **kw):
        super().__init__(**kw)
        self.t = t0
        self.o = np.array(origin, dtype=float)
        self.n, self.period, self.kmin, self.kmax, self.peak = n, period, kmin, kmax, peak
        self.parts = VGroup(*[VMobject(stroke_color=INK, stroke_width=2.4) for _ in range(n)])
        self.add(self.parts)
        self._apply()
        self.add_updater(lambda m, dt: m._tick(dt))
        self.set_z_index(-20)

    def _tick(self, dt):
        self.t += dt
        self._apply()

    def _apply(self):
        for i, m in enumerate(self.parts):
            ph = (self.t / self.period + i / self.n) % 1.0
            k = self.kmin * (self.kmax / self.kmin) ** ph
            xs = np.geomspace(k / 9.0, 15.5, 72)
            m.set_points_smoothly([self.o + np.array([x, k / x, 0]) for x in xs])
            m.set_stroke(opacity=self.peak * np.sin(np.pi * ph) ** 1.5)


# --------------------------------------------------------------------------
# The rule as an instrument: the rectangle itself, docked in the top-left corner and reused
# --------------------------------------------------------------------------
DOCK_UL = np.array([-6.85, 3.78, 0])


def rule_rect(which="cosec", u=1.05, var=r"\theta", size=32, ul=DOCK_UL, labels=None):
    """The area-1 rectangle with its two side labels. Docked (the default) it replaces the rule card;
    at a larger u it is the working rectangle. Parts: .rect .one .lab (.bl .ll .bs .ls)."""
    a, b = (sec(TH0), tan(TH0)) if which == "sec" else (csc(TH0), cot(TH0))
    f, g = (r"\sec", r"\tan") if which == "sec" else (r"\cosec", r"\cot")
    long_s, short_s = labels or (f"{f} {var}+{g} {var}", f"{f} {var}-{g} {var}")
    r = Rectangle(width=(a + b) * u, height=(a - b) * u, stroke_color=INK, stroke_width=3.5, fill_color=AREA,
                  fill_opacity=0.9)
    one = tex("1", size=size + 4).move_to(r)
    lab = rect_labels(r, long_s, short_s, size=size)
    gp = VGroup(r, one, lab)
    gp.move_to(np.array(ul), aligned_edge=UL)
    gp.rect, gp.one, gp.lab, gp.ll, gp.ls = r, one, lab, lab.ll, lab.ls
    gp.which = which
    return gp


def land_box(m, color=AREA, buff=0.08):
    """Where a flying rectangle lands on a formula: a soft amber box behind the part."""
    r = SurroundingRectangle(m, buff=buff, corner_radius=0.06, stroke_color=AMBER, stroke_width=2.5,
                             fill_color=color, fill_opacity=0.32)
    r.set_z_index(-1)
    return r


# --------------------------------------------------------------------------
# Measured readouts: live values beside the geometry they measure
# --------------------------------------------------------------------------
def product_readout(a, b, size=40, colors=(INK, INK, AMBER), op=r"\times", center=None, digits=3):
    """'a × b = 1.000' (or 'a − b = …' with op='-') from two live values, every number a DecimalNumber."""
    va = DecimalNumber(a, num_decimal_places=digits, font_size=size, color=colors[0])
    vb = DecimalNumber(b, num_decimal_places=digits, font_size=size, color=colors[1])
    res = a * b if op == r"\times" else a - b
    vr = DecimalNumber(res, num_decimal_places=digits, font_size=size, color=colors[2])
    g = VGroup(va, tex(op, size=size, color=CONTEXT), vb, tex("=", size=size, color=CONTEXT), vr)
    g.arrange(RIGHT, buff=0.18)
    if center is not None:
        g.move_to(np.array(center, dtype=float))
    g.a, g.b, g.res = va, vb, vr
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
    return m


def strike(m, color=RED, width=5, pad=0.06):
    return Line(m.get_corner(DL) + (LEFT + DOWN) * pad, m.get_corner(UR) + (RIGHT + UP) * pad, color=color,
                stroke_width=width).set_z_index(9)


def result_box(m, color=ACTIVE, buff=0.16):
    r = SurroundingRectangle(m, color=color, buff=buff, corner_radius=0.12, stroke_width=4)
    r.set_fill(color, opacity=0.08)
    return r


def chip(s, color=ACTIVE, size=24, text_color=PAPER):
    t = txt(s, size, text_color, weight=BOLD)
    box = RoundedRectangle(width=t.width + 0.32, height=t.height + 0.2, corner_radius=0.08, stroke_width=0,
                           fill_color=color, fill_opacity=1).move_to(t)
    return VGroup(box, t)
