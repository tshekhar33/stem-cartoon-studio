"""Shared pieces for the 1/x film: the plot, the formulas, emphasis animations and the chapter base.

Every plot piece is built on theme.PLOT, so a region or label made in one chapter sits exactly on
the same pixels as its twin in the next chapter.
"""
from manim import *
import numpy as np

from theme import *
from chapter import Chapter


# --------------------------------------------------------------------------
# emphasis
# --------------------------------------------------------------------------
class StrokePulse(Animation):
    """Thicken a line and tint it toward `color`, then return to the original stroke."""

    def __init__(self, m, color=None, factor=1.9, max_add=8.0, **kw):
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


class FillPulse(Animation):
    """Raise a region's fill opacity and return (keeps its colour)."""

    def __init__(self, m, add=0.3, **kw):
        super().__init__(m, rate_func=there_and_back, **kw)
        self.add_ = add

    def begin(self):
        self.fam = self.mobject.family_members_with_points()
        self.o0 = [sm.get_fill_opacity() for sm in self.fam]
        super().begin()

    def interpolate_mobject(self, alpha):
        a = self.rate_func(alpha)
        for sm, o0 in zip(self.fam, self.o0):
            if o0 > 0:
                sm.set_fill(opacity=min(1.0, o0 + self.add_ * a), family=False)


def pulse(m, s=1.1):
    """Scale pulse that keeps every part's own colour."""
    return ScaleInPlace(m, s, rate_func=there_and_back)


def paint(m, color, *idx):
    """Colour glyphs of a MathTex: idx are (part, glyph) pairs, or (part, None) for a whole part."""
    for part, g in idx:
        (m[part] if g is None else m[part][g]).set_color(color)
    return m


# --------------------------------------------------------------------------
# the plot
# --------------------------------------------------------------------------
def axes(xmax=8.9, ticks=(1, 2, 4, 8), ytop=1.95, ylabels=True, pl=PLOT):
    xa = Line(pl.p(0, 0), pl.p(xmax, 0), color=AXIS, stroke_width=3)
    ya = Line(pl.p(0, 0), pl.p(0, ytop), color=AXIS, stroke_width=3)
    g = VGroup(xa, ya)
    g.tick_marks = VGroup()
    g.tick_labels = {}
    for x in ticks:
        tm = Line(pl.p(x, 0) + DOWN * 0.08, pl.p(x, 0) + UP * 0.08, color=AXIS, stroke_width=3)
        lab = txt(str(x), 26, DIM).next_to(pl.p(x, 0), DOWN, buff=0.16)
        g.tick_marks.add(tm)
        g.tick_labels[x] = lab
        g.add(tm, lab)
    if ylabels:
        for y, s in ((1, "1"), (0.5, "½")):
            tm = Line(pl.p(0, y) + LEFT * 0.08, pl.p(0, y) + RIGHT * 0.08, color=AXIS, stroke_width=3)
            lab = txt(s, 26, DIM).next_to(pl.p(0, y), LEFT, buff=0.14)
            g.add(tm, lab)
    return g


def tick(x, pl=PLOT, color=DIM, size=26):
    """An extra x-axis tick with its label (for 3, 6, e ...)."""
    tm = Line(pl.p(x, 0) + DOWN * 0.08, pl.p(x, 0) + UP * 0.08, color=AXIS, stroke_width=3)
    lab = txt(str(x), size, color).next_to(pl.p(x, 0), DOWN, buff=0.16)
    return VGroup(tm, lab)


def hyper(a=0.56, b=8.9, pl=PLOT, width=5):
    c = pl.curve(a, b, width=width)
    return VGroup(glow(c, CHALK, ((16, 0.05), (9, 0.09))), c)


def region(a, b, color=TEAL, opacity=0.5, pl=PLOT):
    return pl.region(a, b, color, opacity)


def edges(a, b, color=TEAL, pl=PLOT, width=3):
    return VGroup(Line(pl.p(a, 0), pl.p(a, 1 / a)), Line(pl.p(b, 0), pl.p(b, 1 / b))).set_stroke(color, width)


def slab(a, b, color=TEAL, opacity=0.5, pl=PLOT):
    """A region with its two side edges."""
    return VGroup(region(a, b, color, opacity, pl), edges(a, b, color, pl))


def mid_label(a, b, s, pl=PLOT, size=52, color=CHALK, frac=0.42):
    """A label inside the region a..b, at the geometric middle and partway up."""
    xm = np.sqrt(a * b)
    m = MathTex(s, font_size=size, color=color)
    return m.move_to(pl.p(xm, frac / xm))


def scale_about_axis(m, kx, ky, pl=PLOT):
    """x -> kx * x and y -> ky * y in plot coordinates (stretch about the y axis, squash onto the x axis)."""
    return m.apply_function(lambda q: pl.o + np.array([(q[0] - pl.o[0]) * kx, (q[1] - pl.o[1]) * ky, 0]))


# --------------------------------------------------------------------------
# formulas
# --------------------------------------------------------------------------
def rule(size=60, plus_c=False):
    """∫ x^n dx = x^(n+1)/(n+1) [+ C], with n in violet."""
    parts = [r"\int x^{n}\,dx", r"=", r"\frac{x^{n+1}}{n+1}"] + ([r"+\,C"] if plus_c else [])
    m = tex(*parts, size=size)
    paint(m, VIOLET, (0, 2), (2, 1), (2, 2), (2, 3), (2, 5), (2, 6), (2, 7))
    return m


def row(n, res, size=54):
    """∫ x^n dx = res, with the power in violet."""
    m = tex(r"\int x^{" + n + r"}\,dx", r"=", res, size=size)
    k = len(m[0])
    for i in range(2, k - 2):
        m[0][i].set_color(VIOLET)
    return m


def check(size=40):
    return tex(r"\checkmark", size=size, color=GREEN)


def cross(m, color=RED, width=6):
    return Line(m.get_corner(DL) + LEFT * 0.06, m.get_corner(UR) + RIGHT * 0.06, color=color, stroke_width=width)


def box(m, color=GOLD, buff=0.14, width=3):
    return SurroundingRectangle(m, color=color, buff=buff, stroke_width=width, corner_radius=0.08)


def chip(s, color, size=26, fill=None):
    t = txt(s, size, BLACK if fill else color, weight=BOLD)
    r = RoundedRectangle(width=t.width + 0.36, height=t.height + 0.22, corner_radius=0.12,
                         stroke_color=color, stroke_width=2.5,
                         fill_color=fill or BG, fill_opacity=1).move_to(t)
    return VGroup(r, t)


# --------------------------------------------------------------------------
# chapter base
# --------------------------------------------------------------------------
class OX(Chapter):
    def retire(self, t, *mobs, rt=0.3):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.go(t, *[FadeOut(m) for m in mobs], rt=rt)

    def retire_all(self, rt=0.3, keep=(), extra=()):
        """Fade every foreground object except `keep`, ending just before the cut."""
        keep = set(id(x) for k in keep for x in k.get_family())

        def gone(m):
            if id(m) in keep:
                return []
            if any(id(x) in keep for x in m.get_family()[1:]):
                return [y for sm in m.submobjects for y in gone(sm)]
            return [m]
        mobs = [y for m in self.mobjects if m is not self.bg and not isinstance(m, ValueTracker)
                for y in gone(m)]
        t = self.END - rt - 2 / FPS
        if mobs or extra:
            self.go(t, *[FadeOut(m) for m in mobs], *extra, rt=rt)

    def fly(self, t, src, dst, rt=0.8, arc=-PI / 3, land="pop", gain=0.0, copy=True):
        """A copy of src travels along an arc and becomes dst; a soft sound when it lands."""
        m = src.copy() if copy else src
        m.clear_updaters()
        self.go(t, ReplacementTransform(m, dst, path_arc=arc), rt=rt)
        if land:
            self.sfx(t + rt - 0.03, land, gain)
        return dst

    def notes(self, t0, n, step, base=1, gain=0.0, kind="n"):
        """n rising pentatonic plucks, `step` seconds apart."""
        for i in range(n):
            self.sfx(t0 + i * step, f"{kind}{base + i}", gain)

    def plot_base(self, xmax=8.9, ticks=(1, 2, 4, 8)):
        """The axes and the curve, already on screen (the previous chapter's last frame)."""
        self.ax = axes(xmax, ticks)
        self.cv = hyper()
        self.add(self.ax, self.cv)
        return self.ax, self.cv


# --------------------------------------------------------------------------
# the lane (v2): a small anchor formula at the top and three fixed rows under it
# --------------------------------------------------------------------------
ANCHOR = np.array([LANE_X, 3.12, 0])
SLOT_Y = {1: 1.8, 2: 0.7, 3: -0.4}
LANE_SIZE = 50
ANCHOR_SIZE = 44


def slot(m, k, x=LANE_X):
    """Put m on lane row k (1-3), centred on the lane."""
    return m.move_to([x, SLOT_Y[k], 0])


def anchor_rule(plus_c=False):
    m = rule(ANCHOR_SIZE, plus_c=plus_c).move_to(ANCHOR)
    if plus_c:
        m[3].set_color(GOLD)
    return m


# --------------------------------------------------------------------------
# sound (v3): effect levels in dB against the trig-table film's levels (tools/sfx.py LEVEL).
# v2 used -10 for everything and the owner heard nothing ("the sfx completely vanished"); v1's
# 116 cues at -3 to -8 under a loud bed were too much. One sound per meaningful event, soft.
# --------------------------------------------------------------------------
FX_KEY = -6      # a result lands: bells and chimes
FX_NOTE = -8     # a row or a value appears: marimba plucks
FX_TICK = -8     # small marks and counts: wood and glass ticks
FX_MOVE = -6     # something moves: swish and whoosh
FX_BREAK = -9    # something breaks: a soft low thud


def stagger(t0, n, rt, lag):
    """Start times of the n parts of a LaggedStart(lag_ratio=lag) that runs rt seconds from t0."""
    each = rt / (1 + lag * (n - 1))
    return [t0 + i * lag * each for i in range(n)]
