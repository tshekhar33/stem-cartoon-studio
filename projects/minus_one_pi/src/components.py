"""Reusable, independently addressable parts for the (-1)^pi film.

Every spoken referent is its own mobject (UNIVERSAL_LAYERING_STANDARD.md): each axis, the circle,
the point -1, each lap of a walk, each value of (-1)^pi, Delta. Delta and the phase ripples come
from the radians film unchanged; the rim pose gains the wave of the later films.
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
    """Concentric wavefronts leaving the unit circle. Driven by absolute time, so consecutive
    chapter renders join without a jump."""

    def __init__(self, t0, center=C, r0=R + 0.25, r1=R + 2.6, n=4, period=14.0, peak=0.10, **kw):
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
# The complex plane
# --------------------------------------------------------------------------
def circle_mob(width=4.5, color=INK):
    return Circle(radius=R, stroke_color=color, stroke_width=width).move_to(C)


def re_axis():
    return DashedLine(C + LEFT * (R + 0.55), C + RIGHT * (R + 0.55), color=CONTEXT, stroke_width=2,
                      dash_length=0.09, stroke_opacity=0.65)


def im_axis():
    return DashedLine(C + DOWN * (R + 0.4), C + UP * (R + 0.4), color=CONTEXT, stroke_width=2,
                      dash_length=0.09, stroke_opacity=0.65)


def axis_labels():
    # below the axis end, clear of Delta, who stands on the rim at 1 for the first minute and a half
    re = tex(r"\mathrm{Re}", size=30, color=CONTEXT).move_to(C + RIGHT * (R + 0.72) + DOWN * 0.42)
    im = tex(r"\mathrm{Im}", size=30, color=CONTEXT).move_to(C + UP * (R + 0.62) + RIGHT * 0.42)
    return VGroup(re, im)


def unit_ticks():
    """Ticks and labels at -1, 0 and 1 on the real axis."""
    g = VGroup()
    for x, s in ((-1, "-1"), (0, "0"), (1, "1")):
        p = C + RIGHT * R * x
        g.add(Line(p + DOWN * 0.1, p + UP * 0.1, color=CONTEXT, stroke_width=2.5))
        g.add(tex(s, size=30, color=CONTEXT).next_to(p, DOWN, 0.18))
    return g


def value_dot(theta, color=TEAL, r=0.085, z=6):
    return Dot(P(theta), radius=r, color=color, stroke_color=BG, stroke_width=2).set_z_index(z)


def k_angle(k):
    """The angle of e^(i pi^2 (2k+1)), the k-th value of (-1)^pi, in [0, 2 pi)."""
    return ((2 * k + 1) * PI2) % TAU


# --------------------------------------------------------------------------
# A walk around the circle, drawn as a slowly inward spiral so laps never overlap
# --------------------------------------------------------------------------
DR_TURN = 0.2   # the trail moves this far inward per full turn


def trail_r(theta):
    return R - 0.06 - DR_TURN * abs(theta) / TAU


def trail(a0, a1, color=TEAL, width=7, n_per_turn=120):
    """The walked path from angle a0 to a1 (radians, either direction)."""
    if abs(a1 - a0) < 1e-4:
        a1 = a0 + 1e-4
    n = max(8, int(abs(a1 - a0) / TAU * n_per_turn))
    th = np.linspace(a0, a1, n)
    pts = [C + trail_r(t) * np.array([np.cos(t), np.sin(t), 0]) for t in th]
    m = VMobject().set_points_smoothly(pts).set_stroke(color, width).set_fill(opacity=0)
    m.set_z_index(2)
    return m


def arc_mob(a0, a1, color=TEAL, width=10, r=R):
    if abs(a1 - a0) < 1e-4:
        a1 = a0 + 1e-4
    m = Arc(radius=r, start_angle=a0, angle=a1 - a0, arc_center=C, color=color, stroke_width=width)
    m.set_fill(opacity=0)
    return m


def growing_trail(tracker, a0=0.0, color=TEAL, width=7):
    """A trail from a0 that follows a ValueTracker holding the walker's angle."""
    return always_redraw(lambda: trail(a0, tracker.get_value(), color, width))


# --------------------------------------------------------------------------
# Delta on the rim (feet on the circle, head away from the centre)
# --------------------------------------------------------------------------
def rim_delta(theta, phase=None, wave=None, scale=0.34, z=7):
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
    d.rotate(theta - PI / 2, about_point=ORIGIN)
    d.shift(P(theta))
    d.set_z_index(z)
    return d


def rim_walker(theta_tracker, scale=0.34):
    """Delta redrawn each frame from the angle tracker, legs swinging with the distance walked."""
    return always_redraw(lambda: rim_delta(theta_tracker.get_value(),
                                           phase=theta_tracker.get_value() * R / 0.16, scale=scale))
