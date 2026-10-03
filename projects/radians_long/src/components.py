"""Reusable, independently addressable components for the radians film.

Every spoken referent is its own mobject (UNIVERSAL_LAYERING_STANDARD.md):
the calculator's switch, knob, keys and display lines; the circle, radius,
walked arc, sine and cosine legs; the walker; tick slices; inset parts.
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
# Ambient layer: phase ripples leaving the rim (subordinate, absolute time)
# --------------------------------------------------------------------------
class PhaseRipples(VGroup):
    """Concentric wavefronts leaving the unit circle. Driven by absolute time,
    so consecutive chapter renders join without a jump."""

    def __init__(self, t0, center=C, r0=R + 0.25, r1=R + 2.6, n=4, period=14.0,
                 peak=0.10, **kw):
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
# Calculator
# --------------------------------------------------------------------------
KEY_LABELS = [["sin", "cos", "tan", "("],
              ["7", "8", "9", ")"],
              ["4", "5", "6", "÷"],
              ["1", "2", "3", "×"],
              ["0", ".", "−", "="]]


class Calculator(VGroup):
    def __init__(self, mode="RAD", **kw):
        super().__init__(**kw)
        self.body = RoundedRectangle(width=3.1, height=4.9, corner_radius=0.32,
                                     fill_color=INK, fill_opacity=1, stroke_width=0)
        self.display = RoundedRectangle(width=2.66, height=1.3, corner_radius=0.12,
                                        fill_color=PANEL, fill_opacity=1,
                                        stroke_color=CONTEXT, stroke_width=1.5)
        self.display.move_to(self.body.get_top() + DOWN * 0.95)
        sw_y = self.display.get_bottom()[1] - 0.42
        self.track = RoundedRectangle(width=0.86, height=0.34, corner_radius=0.17,
                                      fill_color="#33505B", fill_opacity=1, stroke_width=0)
        self.track.move_to([0, sw_y, 0])
        self.lbl_deg = txt("DEG", 19, color="#8FA6AC", weight=MEDIUM).next_to(self.track, LEFT, 0.16)
        self.lbl_rad = txt("RAD", 19, color="#8FA6AC", weight=MEDIUM).next_to(self.track, RIGHT, 0.16)
        self.knob = Circle(radius=0.125, fill_color=BG, fill_opacity=1, stroke_width=0)
        self.switch = VGroup(self.track, self.lbl_deg, self.lbl_rad, self.knob)
        self.keys = {}
        key_group = VGroup()
        kw_, kh, gx, gy = 0.56, 0.4, 0.1, 0.1
        top = sw_y - 0.42
        for r, row in enumerate(KEY_LABELS):
            for c, lab in enumerate(row):
                x = (c - 1.5) * (kw_ + gx)
                y = top - r * (kh + gy) - kh / 2
                bg = RoundedRectangle(width=kw_, height=kh, corner_radius=0.08,
                                      fill_color="#2C4651", fill_opacity=1, stroke_width=0)
                bg.move_to([x, y, 0])
                lt = txt(lab, 17 if len(lab) > 1 else 20, color="#C9D7D9").move_to(bg)
                key = VGroup(bg, lt)
                key.bg, key.label = bg, lt
                self.keys[lab] = key
                key_group.add(key)
        self.key_group = key_group
        self.input = VGroup()
        self.result = VGroup()
        self.add(self.body, self.display, self.switch, self.key_group, self.input, self.result)
        self._place_mode(mode)

    # --- state helpers -----------------------------------------------------
    def knob_target(self, mode):
        tr = self.track
        return tr.get_right() + LEFT * 0.17 if mode == "RAD" else tr.get_left() + RIGHT * 0.17

    def _place_mode(self, mode):
        self.mode = mode
        self.knob.move_to(self.knob_target(mode))
        self.lbl_rad.set_color(BG if mode == "RAD" else "#6F878D")
        self.lbl_deg.set_color(BG if mode == "DEG" else "#6F878D")
        self.track.set_fill("#2F7480" if mode == "RAD" else "#6B5A80")

    def mode_anims(self, mode):
        self.mode = mode
        return [self.knob.animate.move_to(self.knob_target(mode)),
                self.lbl_rad.animate.set_color(BG if mode == "RAD" else "#6F878D"),
                self.lbl_deg.animate.set_color(BG if mode == "DEG" else "#6F878D"),
                self.track.animate.set_fill("#2F7480" if mode == "RAD" else "#6B5A80")]

    def make_input(self, s):
        t = txt(s, 24, color=CONTEXT, font=MONO)
        t.next_to(self.display.get_corner(UL), DR, buff=0.0).shift(RIGHT * 0.16 + DOWN * 0.14)
        return t

    def make_result(self, s, color=INK, size=30):
        t = txt(s, size, color=color, font=MONO)
        t.move_to(self.display.get_center() + DOWN * 0.25)
        t.align_to(self.display.get_right() + LEFT * 0.16, RIGHT)
        return t


# --------------------------------------------------------------------------
# Unit-circle world
# --------------------------------------------------------------------------
def circle_mob(width=4.5, color=INK):
    return Circle(radius=R, stroke_color=color, stroke_width=width).move_to(C)


def axis_mob():
    return DashedLine(C + LEFT * (R + 0.55), C + RIGHT * (R + 0.55), color=CONTEXT,
                      stroke_width=2, dash_length=0.09, stroke_opacity=0.65)


def center_dot():
    return Dot(C, radius=0.05, color=INK)


def radius_line(theta=0.0, color=INK, width=4):
    return Line(C, P(theta), color=color, stroke_width=width)


def arc_mob(a0, a1, color=PRIMARY, width=10, r=R):
    if abs(a1 - a0) < 1e-4:
        a1 = a0 + 1e-4
    m = Arc(radius=r, start_angle=a0, angle=a1 - a0, arc_center=C, color=color,
            stroke_width=width)
    m.set_fill(opacity=0)
    return m


def sine_seg(theta, width=6):
    return Line(C + RIGHT * R * np.cos(theta), P(theta), color=SECONDARY, stroke_width=width)


def cos_seg(theta, width=5):
    return DashedLine(C, C + RIGHT * R * np.cos(theta), color=MEASURE, stroke_width=width,
                      dash_length=0.12)


def walker_dot(theta):
    return Dot(P(theta), radius=0.075, color=INK, stroke_color=BG, stroke_width=2).set_z_index(6)


def angle_marker(theta, r=0.55, color=PRIMARY, width=4):
    return arc_mob(0, theta, color=color, width=width, r=r)


def ticks(n=360, opacity=0.85, color=QUESTION, major_every=None):
    g = VGroup()
    for k in range(n):
        a = TAU * k / n
        major = major_every is not None and k % major_every == 0
        ln = 0.24 if major else 0.12
        g.add(Line(P(a, R + 0.03), P(a, R + 0.03 + ln), stroke_width=2.2 if major else 1.4,
                   color=color, stroke_opacity=opacity))
    return g


def delta_walker(theta, phase=0.0, scale=0.34):
    """The studio's Delta standing on the rim at `theta` (feet on the circle,
    head pointing away from the centre), legs swinging with `phase`."""
    d = DeltaCharacter()
    s = 0.1 * np.sin(phase)
    d.legs[0].put_start_and_end_on(LEFT * .18 + DOWN * .35, LEFT * .22 + RIGHT * s + DOWN * .78)
    d.legs[1].put_start_and_end_on(RIGHT * .18 + DOWN * .35, RIGHT * .23 - RIGHT * s + DOWN * .78)
    d.shoes[0].move_to(LEFT * .22 + RIGHT * s + DOWN * .81)
    d.shoes[1].move_to(RIGHT * .24 - RIGHT * s + DOWN * .81)
    d.arms[0].rotate(-0.25 * np.sin(phase), about_point=LEFT * .35 + UP * .16)
    d.arms[1].rotate(0.25 * np.sin(phase), about_point=RIGHT * .35 + UP * .16)
    for m in d.family_members_with_points():
        m.set_stroke(width=max(1.0, m.get_stroke_width() * scale * 1.35))
    d.shift(UP * 0.875)
    d.scale(scale, about_point=ORIGIN)
    d.rotate(theta - PI / 2, about_point=ORIGIN)
    d.shift(P(theta))
    d.set_z_index(5)
    return d


def walker_group(theta_tracker, alpha=None, scale=0.34):
    """Delta redrawn from a ValueTracker (optionally faded by an alpha tracker)."""
    def build():
        th = theta_tracker.get_value()
        d = delta_walker(th, phase=th * R / 0.16, scale=scale)
        if alpha is not None and alpha.get_value() < 0.999:
            d.fade(1 - max(0.0, alpha.get_value()))
        return d
    return always_redraw(build)


def dot_follow(theta_tracker):
    return always_redraw(lambda: walker_dot(theta_tracker.get_value()))


def velocity_arrow(theta, length=R, color=INK, width=6):
    p = P(theta)
    v = length * np.array([-np.sin(theta), np.cos(theta), 0])
    a = Arrow(p, p + v, buff=0, color=color, stroke_width=width,
              max_tip_length_to_length_ratio=0.12, max_stroke_width_to_length_ratio=10)
    a.set_z_index(4)
    return a


def right_angle_mark(theta, size=0.22, color=INK):
    p = P(theta)
    u = -np.array([np.cos(theta), np.sin(theta), 0])   # toward centre
    v = np.array([-np.sin(theta), np.cos(theta), 0])   # along velocity
    return VMobject(color=color, stroke_width=2.5).set_points_as_corners(
        [p + u * size, p + u * size + v * size, p + v * size])


def bent_radius(kappa_frac, length=R, start=None):
    """A segment of fixed length `length` that starts at the start point going
    straight up and bends with curvature kappa_frac / R. kappa_frac=1 lies
    exactly on the circle (exact constant-curvature bending, length preserved)."""
    start = P(0) if start is None else start
    pts = []
    for s in np.linspace(0, length, 60):
        if kappa_frac < 1e-4:
            pts.append(start + UP * s)
        else:
            r = R / kappa_frac
            ang = s / r
            pts.append(start + np.array([r * (np.cos(ang) - 1), r * np.sin(ang), 0]))
    m = VMobject(color=PRIMARY, stroke_width=10).set_points_smoothly(pts)
    m.set_fill(opacity=0)
    return m


# --------------------------------------------------------------------------
# Magnifier inset (computed geometry, not a scaled screenshot)
# --------------------------------------------------------------------------
class ZoomInset(VGroup):
    """Shows unit-circle coordinates near the start point (1, 0) magnified by k."""

    def __init__(self, center=np.array([LANE_X, -0.05, 0]), width=5.0, height=5.5, k=320.0,
                 origin_offset=DOWN * 1.9, **kw):
        super().__init__(**kw)
        self.k = k
        self.frame = Rectangle(width=width, height=height, stroke_color=CONTEXT, stroke_width=2,
                               fill_color=BG, fill_opacity=1).move_to(center)
        self.q0 = center + origin_offset
        self.add(self.frame)
        self.set_z_index(8)

    def q(self, u, v):
        """Map unit-circle coordinates (u, v) to screen."""
        return self.q0 + np.array([(u - 1.0) * self.k, v * self.k, 0])

    def rim(self, t0=-0.0026, t1=0.0141, color=INK, width=4):
        pts = [self.q(np.cos(t), np.sin(t)) for t in np.linspace(t0, t1, 40)]
        return VMobject(color=color, stroke_width=width).set_points_smoothly(pts).set_z_index(9)

    def arc(self, t1, color=PRIMARY, width=16):
        t1 = max(t1, 1e-6)
        pts = [self.q(np.cos(t), np.sin(t)) for t in np.linspace(0, t1, 30)]
        return VMobject(color=color, stroke_width=width).set_points_smoothly(pts).set_z_index(10)

    def sine(self, t, color=SECONDARY, width=5):
        return Line(self.q(np.cos(t), 0), self.q(np.cos(t), np.sin(t)), color=color,
                    stroke_width=width).set_z_index(11)

    def axis(self):
        w = self.frame.width
        return DashedLine(self.q0 + LEFT * (w / 2 - 0.2), self.q0 + RIGHT * (w / 2 - 0.2),
                          color=CONTEXT, stroke_width=2, dash_length=0.09).set_z_index(9)

    def dot(self, t):
        return Dot(self.q(np.cos(t), np.sin(t)), radius=0.08, color=INK, stroke_color=BG,
                   stroke_width=2).set_z_index(12)


# --------------------------------------------------------------------------
# Small props
# --------------------------------------------------------------------------
def student_icon(color=CONTEXT):
    head = Circle(radius=0.17, fill_color=color, fill_opacity=1, stroke_width=0)
    body = Arc(radius=0.3, start_angle=0, angle=PI, color=color, stroke_width=0)
    body = VMobject(fill_color=color, fill_opacity=1, stroke_width=0).set_points_as_corners(
        [LEFT * 0.3, LEFT * 0.3 + UP * 0.12, LEFT * 0.18 + UP * 0.32, RIGHT * 0.18 + UP * 0.32,
         RIGHT * 0.3 + UP * 0.12, RIGHT * 0.3, LEFT * 0.3])
    head.next_to(body, UP, buff=0.05)
    return VGroup(body, head)


class Pendulum(VGroup):
    """Simple pendulum. theta(t) = amp * cos(2 pi t / period); absolute time via dt."""

    def __init__(self, pivot, length, amp, period=2.6, t0=0.0, color=INK, bob_r=0.16, **kw):
        super().__init__(**kw)
        self.pivot, self.length, self.amp, self.period = np.array(pivot), length, amp, period
        self.t = t0
        self.running = True
        self.mount = Line(self.pivot + LEFT * 0.5, self.pivot + RIGHT * 0.5, color=INK,
                          stroke_width=5)
        self.rod = Line(self.pivot, self.pivot + DOWN * length, color=color, stroke_width=4)
        self.bob = Circle(radius=bob_r, fill_color=INK, fill_opacity=1, stroke_width=0)
        self.add(self.mount, self.rod, self.bob)
        self.theta = amp
        self._apply()
        self.add_updater(lambda m, dt: m._tick(dt))

    def bob_point(self, th=None):
        th = self.theta if th is None else th
        return self.pivot + self.length * np.array([np.sin(th), -np.cos(th), 0])

    def _tick(self, dt):
        if self.running:
            self.t += dt
            self.theta = self.amp * np.cos(TAU * self.t / self.period)
        self._apply()

    def _apply(self):
        b = self.bob_point()
        self.rod.put_start_and_end_on(self.pivot, b)
        self.bob.move_to(b)


class Wheel(VGroup):
    def __init__(self, center, radius, omega=1.2, spokes=6, color=INK, **kw):
        super().__init__(**kw)
        self.omega = omega
        self.angle = 0.0
        self.center_pt = np.array(center)
        self.rim = Circle(radius=radius, stroke_color=color, stroke_width=5).move_to(center)
        self.spokes = VGroup(*[Line(center, np.array(center) + radius * np.array(
            [np.cos(TAU * k / spokes), np.sin(TAU * k / spokes), 0]), color=color,
            stroke_width=3) for k in range(spokes)])
        self.marker = Dot(np.array(center) + RIGHT * radius, radius=0.08, color=SECONDARY)
        self.hub = Dot(center, radius=0.07, color=color)
        self.add(self.rim, self.spokes, self.marker, self.hub)
        self.add_updater(lambda m, dt: m._tick(dt))

    def _tick(self, dt):
        d = self.omega * dt
        self.angle += d
        self.spokes.rotate(d, about_point=self.center_pt)
        self.marker.rotate(d, about_point=self.center_pt)


def compass_icon(center, color=INK):
    c = np.array(center)
    ring = Circle(radius=0.75, stroke_color=color, stroke_width=4).move_to(c)
    north = Line(c, c + UP * 0.75, color=CONTEXT, stroke_width=2.5)
    a = 40 * DEGREES
    needle = Line(c, c + 0.75 * np.array([np.sin(a), np.cos(a), 0]), color=SECONDARY,
                  stroke_width=5)
    arc = Arc(radius=0.4, start_angle=PI / 2, angle=-a, arc_center=c, color=QUESTION,
              stroke_width=3)
    n = txt("N", 22, color=CONTEXT).next_to(c + UP * 0.75, UP, 0.08)
    lab = txt("40°", 24, color=QUESTION).move_to(c + np.array([0.78, 0.8, 0]))   # outside the ring
    return VGroup(ring, north, needle, arc, n, lab)


def building_icon(center, color=INK):
    c = np.array(center)
    wall = Rectangle(width=1.3, height=1.1, stroke_color=color, stroke_width=4).move_to(c + DOWN * 0.2)
    roof = Polygon(wall.get_corner(UL), wall.get_corner(UR), wall.get_top() + UP * 0.55,
                   stroke_color=color, stroke_width=4)
    corner = wall.get_corner(DL)
    mark = VMobject(color=QUESTION, stroke_width=3).set_points_as_corners(
        [corner + UP * 0.22, corner + UP * 0.22 + RIGHT * 0.22, corner + RIGHT * 0.22])
    lab = txt("90°", 24, color=QUESTION).next_to(mark, UR, 0.06)
    return VGroup(wall, roof, mark, lab)


def setsquare_icon(center, color=INK):
    c = np.array(center)
    a, b = 1.6, 1.6 * np.tan(30 * DEGREES)
    tri = Polygon(c + np.array([-a / 2, -0.45, 0]), c + np.array([a / 2, -0.45, 0]),
                  c + np.array([-a / 2, -0.45 + b, 0]), stroke_color=color, stroke_width=4)
    v0 = tri.get_vertices()
    corner = v0[1]
    ang = np.arctan2(v0[2][1] - corner[1], v0[2][0] - corner[0])
    arc = Arc(radius=0.42, start_angle=PI, angle=-(PI - ang), arc_center=corner, color=QUESTION,
              stroke_width=3)
    lab = txt("30°", 24, color=QUESTION).next_to(corner, RIGHT, 0.12).shift(UP * 0.14)   # outside the tip
    return VGroup(tri, arc, lab)
