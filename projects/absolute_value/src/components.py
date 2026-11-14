"""Reusable, independently addressable parts for the absolute-value film.

Every spoken referent is its own mobject (UNIVERSAL_LAYERING_STANDARD.md): the axis, each tick and
label, each half of the number line, each step, each leg of the triangle, Delta. Delta and the
phase ripples come from the radians film; here the ripples leave the current zero, so the rings
are the film's idea drawn in the background: every ring is the set of points at one distance.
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
# Ambient layer: rings of equal distance leaving the current zero
# --------------------------------------------------------------------------
class PhaseRipples(VGroup):
    """Concentric wavefronts leaving the zero of whichever frame is on screen. Driven by absolute
    film time (the centre too, through `centre_at`), so consecutive chapter renders join without
    a jump."""

    def __init__(self, t0, centre_at, r0=0.35, r1=5.6, n=4, period=14.0, peak=0.10, **kw):
        super().__init__(**kw)
        self.t = t0
        self.centre_at = centre_at
        self.r0, self.r1, self.n, self.period, self.peak = r0, r1, n, period, peak
        self.rings = VGroup(*[Circle(radius=1, stroke_color=INK, stroke_width=2.2) for _ in range(n)])
        self.add(self.rings)
        self._apply()
        self.add_updater(lambda m, dt: m._tick(dt))
        self.set_z_index(-20)

    def _tick(self, dt):
        self.t += dt
        self._apply()

    def _apply(self):
        c = self.centre_at(self.t)
        for i, ring in enumerate(self.rings):
            ph = (self.t / self.period + i / self.n) % 1.0
            r = self.r0 + (self.r1 - self.r0) * ph
            ring.set(width=2 * r).move_to(c)
            ring.set_stroke(opacity=self.peak * np.sin(np.pi * ph) ** 1.5)


# --------------------------------------------------------------------------
# Number lines and axes
# --------------------------------------------------------------------------
TICK = 0.09


def num_label(n, size=32, color=CONTEXT):
    return tex(str(n).replace("-", "{-}"), size=size, color=color)


class NumberLineMob(VGroup):
    """A plain number line in a Frame: the axis from lo to hi, a tick at every integer, and labels
    below the ticks listed in `labelled`. Parts: .axis, .ticks[n], .labels[n]."""

    def __init__(self, fr, lo, hi, labelled=(), size=32, width=3.0, color=INK):
        super().__init__()
        self.fr = fr
        self.axis = Line(fr.p(lo), fr.p(hi), color=color, stroke_width=width)
        self.ticks, self.labels = {}, {}
        tk = VGroup()
        for n in range(int(np.ceil(lo)), int(np.floor(hi)) + 1):
            t = Line(fr.p(n) + DOWN * TICK, fr.p(n) + UP * TICK, color=color, stroke_width=width * 0.85)
            self.ticks[n] = t
            tk.add(t)
        lb = VGroup()
        for n in labelled:
            m = num_label(n, size).next_to(fr.p(n), DOWN, buff=0.2)
            self.labels[n] = m
            lb.add(m)
        self.tick_group, self.label_group = tk, lb
        self.add(self.axis, tk, lb)


class FoldingLine(VGroup):
    """The full-width number line in two halves. The negative half (axis, ticks, labels and any
    dots riding on it) turns about zero over the top by `phi` (0 = flat, pi = folded onto the
    positive half). Labels stay upright: they ride below their ticks, which after the fold is
    above. Parts: .pos (the fixed half, with its labels), .neg_axis, .neg_ticks[n], .neg_labels[n].
    """

    def __init__(self, fr=LINE, lo=-5.5, hi=5.5, size=34, phi=0.0):
        super().__init__()
        self.fr, self.lo, self.phi = fr, lo, phi
        self.pos = NumberLineMob(fr, 0, hi, labelled=range(0, int(hi) + 1), size=size)
        self.neg_axis = Line(fr.p(lo), fr.p(0), color=INK, stroke_width=3.0)
        self.neg_ticks, self.neg_labels = {}, {}
        for n in range(int(np.ceil(lo)), 0):
            self.neg_ticks[n] = Line(ORIGIN, UP, color=INK, stroke_width=2.55)
            self.neg_labels[n] = num_label(n, size)
        self.riders = []
        self.add(self.pos, self.neg_axis, *self.neg_ticks.values(), *self.neg_labels.values())
        self.set_phi(phi)

    def turned(self, x, off=ORIGIN):
        """Screen point of x <= 0 on the turned half, plus an offset that turns with it."""
        c, s = np.cos(-self.phi), np.sin(-self.phi)
        v = np.array([self.fr.u * x, 0.0, 0.0]) + off
        return self.fr.o + np.array([c * v[0] - s * v[1], s * v[0] + c * v[1], 0.0])

    def set_phi(self, phi):
        self.phi = phi
        self.neg_axis.put_start_and_end_on(self.turned(self.lo), self.turned(-1e-3))
        for n, t in self.neg_ticks.items():
            t.put_start_and_end_on(self.turned(n, DOWN * TICK), self.turned(n, UP * TICK))
        for n, m in self.neg_labels.items():
            m.move_to(self.turned(n, DOWN * 0.42))
        for x, m in self.riders:
            m.move_to(self.turned(x))
        return self

    def ride(self, x, m):
        """Carry mobject m at x on the negative half."""
        self.riders.append((x, m))
        m.move_to(self.turned(x))
        return m


def fold_arc(fr, a, phi, color=RUST, width=3):
    """The path of the point -a while the negative half turns by phi (a dashed semicircle)."""
    if phi < 1e-3:
        return VMobject()
    m = DashedVMobject(Arc(radius=fr.u * a, start_angle=PI, angle=-phi, arc_center=fr.o),
                       num_dashes=max(4, int(7 * a * phi / PI)), dashed_ratio=0.55)
    return m.set_stroke(color, width, opacity=0.7).set_fill(opacity=0)


def dim_bar(fr, x0, x1, lift=0.75, color=TEAL, width=6):
    """A dimension bar above the line from x0 to x1, with end stops: a distance, no direction."""
    a, b = fr.p(x0) + UP * lift, fr.p(x1) + UP * lift
    g = VGroup(Line(a, b, color=color, stroke_width=width),
               Line(a + DOWN * 0.13, a + UP * 0.13, color=color, stroke_width=width * 0.7),
               Line(b + DOWN * 0.13, b + UP * 0.13, color=color, stroke_width=width * 0.7))
    return g


def dir_arrow(fr, x0, x1, lift=0.75, color=AMBER, width=6):
    """An arrow above the line from x0 to x1: a movement with a direction."""
    return Arrow(fr.p(x0) + UP * lift, fr.p(x1) + UP * lift, buff=0, color=color, stroke_width=width,
                 max_tip_length_to_length_ratio=0.18, tip_length=0.24)


def dot(pt, color=INK, r=0.085, z=6):
    return Dot(pt, radius=r, color=color, stroke_color=BG, stroke_width=2).set_z_index(z)


def ring(pt, color=TEAL, r=0.2, width=4):
    return Circle(radius=r, stroke_color=color, stroke_width=width).move_to(pt).set_z_index(5)


def hop_arc(p0, p1, h=0.32, color=TEAL, width=3.5):
    """A dashed hop from p0 to p1, bulging up by h."""
    mid = (p0 + p1) / 2 + UP * h
    m = VMobject().set_points_smoothly([p0, (p0 + mid) / 2 + UP * h * 0.35, mid, (mid + p1) / 2 + UP * h * 0.35, p1])
    return DashedVMobject(m, num_dashes=7, dashed_ratio=0.55).set_stroke(color, width).set_fill(opacity=0)


def hop_point(p0, p1, s, h=0.32):
    """Where a hop from p0 to p1 is at fraction s (a parabola of height h)."""
    return p0 + (p1 - p0) * s + UP * 4 * h * s * (1 - s)


# --------------------------------------------------------------------------
# Delta standing upright with its feet at a point
# --------------------------------------------------------------------------
def delta_at(pt, phase=None, wave=None, scale=0.3, z=7):
    d = DeltaCharacter()
    if phase is not None:
        s = 0.1 * np.sin(phase)
        d.legs[0].put_start_and_end_on(LEFT * .18 + DOWN * .35, LEFT * .22 + RIGHT * s + DOWN * .78)
        d.legs[1].put_start_and_end_on(RIGHT * .18 + DOWN * .35, RIGHT * .23 - RIGHT * s + DOWN * .78)
        d.shoes[0].move_to(LEFT * .22 + RIGHT * s + DOWN * .81)
        d.shoes[1].move_to(RIGHT * .24 - RIGHT * s + DOWN * .81)
        d.arms[0].rotate(-0.25 * np.sin(phase), about_point=LEFT * .35 + UP * .16)
        d.arms[1].rotate(0.25 * np.sin(phase), about_point=RIGHT * .35 + UP * .16)
    if wave is not None:
        sh = RIGHT * .35 + UP * .16
        ang = np.radians(62 + 22 * np.sin(wave))
        d.arms[1].put_start_and_end_on(sh, sh + 0.36 * np.array([np.cos(ang), np.sin(ang), 0]))
    for m in d.family_members_with_points():
        m.set_stroke(width=max(1.0, m.get_stroke_width() * scale * 1.35))
    d.shift(UP * 0.875)
    d.scale(scale, about_point=ORIGIN)
    d.shift(pt)
    d.set_z_index(z)
    return d
