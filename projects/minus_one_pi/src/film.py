"""Shared pieces of the (-1)^pi film: emphasis animations, the standing objects every chapter
rebuilds at its first frame, sound levels and the chapter base."""
from manim import *
import numpy as np

from theme import *
from chapter import Chapter
from components import (circle_mob, re_axis, im_axis, axis_labels, value_dot, rim_delta, rim_walker,
                        trail, k_angle)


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


def pulse(m, s=1.1):
    """Scale pulse that keeps every part's own colour."""
    return ScaleInPlace(m, s, rate_func=there_and_back)


def paint(m, color, *idx):
    """Colour glyphs of a MathTex: idx are (part, glyph) pairs, or (part, None) for a whole part."""
    for part, g in idx:
        (m[part] if g is None else m[part][g]).set_color(color)
    return m


# --------------------------------------------------------------------------
# sound levels (dB on top of tools/sfx.py's base levels; the 1/x master's calibration)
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


# --------------------------------------------------------------------------
# standing objects
# --------------------------------------------------------------------------
ANCHOR_SIZE = 50
ROW_SIZE = 44


def anchor():
    """(-1)^pi, docked at the top of the lane from 0:26 to the end."""
    return tex(r"(-1)^{\pi}", size=ANCHOR_SIZE).move_to(ANCHOR)


def minus_one_label():
    return tex("-1", size=32, color=INK).move_to(P(PI) + np.array([-0.42, 0.32, 0]))


def plane():
    """The complex plane: Re and Im axes, their labels, the unit circle, the point -1 and its label."""
    g = VGroup(re_axis(), im_axis(), axis_labels(), circle_mob(), value_dot(PI, INK, 0.075),
               minus_one_label())
    g.re, g.im, g.labels, g.circle, g.m1, g.m1_label = g
    return g


def row(*parts, n=1, size=ROW_SIZE, color=INK):
    m = tex(*parts, size=size, color=color).move_to(row_pos(n))
    assert m.width <= LANE_W, f"row {parts} is {m.width:.2f} wide"
    return m


def check_mark(size=40, color=ACTIVE):
    return tex(r"\checkmark", size=size, color=color)


def lap_trails(upto=3):
    """The walks from 1 to -1 by pi, 3 pi, 5 pi (laps k = 0, 1, 2), each a separate trail piece."""
    cols = [TEAL, TEAL_2, TEAL_2]
    out = VGroup(trail(0, PI, TEAL))
    for k in range(1, upto):
        out.add(trail((2 * k - 1) * PI, (2 * k + 1) * PI, cols[k], width=6 if k == 1 else 5))
    if upto >= 3:
        out[2].set_stroke(opacity=0.55)
    return out


def log_row(upto=3):
    """log(-1) = i pi, 3 i pi, 5 i pi, ... (parts revealed one lap at a time)."""
    m = row(r"\log(-1)", "=", r"i\pi", r",\ 3i\pi", r",\ 5i\pi", r",\ \dots", n=2)
    paint(m, TEAL, (2, None), (3, None), (4, None))
    paint(m, INK, (3, 0), (4, 0))      # the commas stay ink
    return m


# --------------------------------------------------------------------------
# chapter base
# --------------------------------------------------------------------------
class Film(Chapter):
    """Delta stands on the rim from 0:31; self.th is its angle."""

    def setup(self):
        super().setup()
        self.guide = None
        self.th = 0.0

    def stand(self, theta=0.0, **kw):
        """Put Delta on the rim at theta (a chapter's opening frame)."""
        self.th = theta
        self.guide = rim_delta(theta, **kw)
        self.add(self.guide)
        return self.guide

    def walk_to(self, t, theta, rt, trail_from=None, color=TEAL, width=7, ticks=None, gain=FX_TICK,
                during=()):
        """Delta walks along the rim from its angle to theta in rt seconds, starting at t. With
        trail_from, a trail grows behind it from that angle. ticks: angles where a wood tick sounds as
        Delta passes. during: (time, [animations], run time) to play while Delta walks. Returns the
        trail (static once the walk ends)."""
        a0 = self.th
        tr = ValueTracker(a0)
        clock = [0.0]

        def advance(m, dt):
            clock[0] += dt
            m.set_value(a0 + (theta - a0) * smooth(min(1.0, clock[0] / rt)))
        walker = rim_walker(tr)
        mobs = [walker]
        if trail_from is not None:
            mobs.append(always_redraw(lambda: trail(trail_from, tr.get_value(), color, width)))
        self.snap(t, tr, *mobs, remove=[self.guide])
        tr.add_updater(advance)
        for i, a in enumerate(ticks or ()):
            u = (a - a0) / (theta - a0)
            self.sfx(t + rt * smooth_inverse(u), f"k{min(5, i + 1)}", gain)
        for tt, anims, art in during:
            self.go(tt, *anims, rt=art)
        self.at(t + rt)
        tr.clear_updaters()
        self.th = theta
        self.guide = rim_delta(theta)
        out = trail(trail_from, theta, color, width) if trail_from is not None else None
        self.snap(self.now, self.guide, *([out] if out is not None else []), remove=[tr, *mobs])
        return out

    def wave(self, t, rt, cycles=None):
        """Delta waves from the rim for rt seconds, ending with the hand still raised."""
        ph = ValueTracker(0.0)
        n = cycles or max(1, round(rt * 1.2))
        th = self.th
        waver = always_redraw(lambda: rim_delta(th, wave=ph.get_value() * n * TAU))
        self.add(ph)
        self.snap(t, waver, remove=[self.guide])
        self.go(t, ph.animate.set_value(1.0), rt=rt, rate_func=linear)
        self.guide = rim_delta(th, wave=0.0)
        self.snap(self.now, self.guide, remove=[waver])
        self.remove(ph)

    def retire(self, t, *mobs, rt=0.3):
        mobs = [m for m in mobs if m is not None]
        if mobs:
            self.go(t, *[FadeOut(m) for m in mobs], rt=rt)


def smooth_inverse(u, it=30):
    """The time fraction at which manim's `smooth` rate function reaches u (bisection)."""
    lo, hi = 0.0, 1.0
    for _ in range(it):
        mid = (lo + hi) / 2
        if smooth(mid) < u:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2
