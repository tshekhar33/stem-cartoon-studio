"""Stairs, steps and the props of the stair-calculus film.

A stair is a solid CYAN block standing on the floor; its height is a value (a term of a sum).
A step is the AMBER part of a stair that rises above the stair before it: how much each stair
grows. Nu stands on the tops (Stairs.top) and climbs with Actor.jump.
"""
from manim import *
import numpy as np

from kit import BG, CHALK, DIM, GOLD, GREEN, PINK, COPPER, FLOOR, FLOOR_EDGE, tracked
from film import H, SUM_COLORS

CYAN = "#33BFD8"
CYAN_EDGE = "#B5F1FB"
CYAN_SIDE = "#1D8197"
AMBER = "#FFB21E"
AMBER_EDGE = "#FFE6AE"
AMBER_SIDE = "#B9770A"
CORAL = "#FF8A5B"
VIOLET = "#B99BFF"
GHOST = "#5B6670"
NU_K = 0.46            # Nu's scale in front of stairs (about 1.1 units tall)


def fmt(n):
    return f"{int(n):,}"


def ease(T, t0, t1, f=smooth):
    """Progress 0..1 of the window [t0, t1] at film time T (for updater-driven motion)."""
    if t1 <= t0:
        return 1.0 if T >= t1 else 0.0
    return f(float(np.clip((T - t0) / (t1 - t0), 0, 1)))


def block(x, y0, w, h, color=CYAN, edge=CYAN_EDGE, side=CYAN_SIDE, sw=2.0):
    """A solid block (centre x, bottom y0, width w, height h) with a darker right face for depth."""
    h = max(h, 0.006)
    face = Rectangle(width=w, height=h, fill_color=color, fill_opacity=1, stroke_width=0)
    face.move_to([x, y0 + h / 2, 0])
    sd = Rectangle(width=w * 0.16, height=h, fill_color=side, fill_opacity=1, stroke_width=0)
    sd.align_to(face, RIGHT).align_to(face, DOWN)
    out = Rectangle(width=w, height=h, stroke_color=edge, stroke_width=sw, fill_opacity=0).move_to(face)
    return VGroup(face, sd, out)


def cyan(x, y0, w, h, sw=2.0):
    return block(x, y0, w, h, CYAN, CYAN_EDGE, CYAN_SIDE, sw)


def amber(x, y0, w, h, sw=2.0):
    return block(x, y0, w, h, AMBER, AMBER_EDGE, AMBER_SIDE, sw)


def tint(x, y0, w, h, color, sw=2.0):
    side = interpolate_color(ManimColor(color), ManimColor(BG), 0.35)
    edge = interpolate_color(ManimColor(color), ManimColor(WHITE), 0.55)
    return block(x, y0, w, h, color, edge, side, sw)


def outline(x, y0, w, h, color=AMBER, sw=3.0, dash=False):
    r = Rectangle(width=w, height=max(h, 0.006), stroke_color=color, stroke_width=sw).move_to([x, y0 + h / 2, 0])
    return DashedVMobject(r, num_dashes=max(8, int((w + h) * 7))) if dash else r


class Stairs:
    """Geometry of a staircase: values v[i], stair i centred at x(i), floor at base, unit per value."""

    def __init__(self, values, x0, base, w, unit, gap=0.0):
        self.v = list(values)
        self.x0, self.base, self.w, self.unit, self.gap = x0, base, w, unit, gap

    def x(self, i):
        return self.x0 + i * (self.w + self.gap) + self.w / 2

    def h(self, i):
        return self.v[i] * self.unit

    def top(self, i, dx=0.0):
        return np.array([self.x(i) + dx, self.base + self.h(i), 0])

    def stair(self, i, split=True, sw=2.0):
        """Stair i: cyan up to the previous stair's height, amber above it (the step), if split."""
        hv = self.h(i)
        prev = self.h(i - 1) if (split and i > 0) else hv
        lo = min(prev, hv)
        g = VGroup(cyan(self.x(i), self.base, self.w, lo, sw))
        if hv - lo > 1e-6:
            g.add(amber(self.x(i), self.base + lo, self.w, hv - lo, sw))
        return g

    def all(self, split=True, upto=None):
        n = len(self.v) if upto is None else upto
        return VGroup(*[self.stair(i, split) for i in range(n)])

    def label(self, i, s=None, size=30, color=CHALK, buff=0.1, dx=None):
        """Value label on the left half of the stair's top (Nu stands on the right half: Stairs.nu)."""
        m = H(s if s is not None else fmt(self.v[i]), size, color)
        dx = -0.24 * self.w if dx is None else dx
        m.next_to(self.top(i, dx), UP, buff=buff)
        return m

    def nu(self, i):
        return self.top(i, 0.22 * self.w)


def floor(y, x0=-8.0, x1=8.0):
    f = Polygon([x0, y, 0], [x1, y, 0], [x1, y - 2.0, 0], [x0, y - 2.0, 0], stroke_width=0, fill_color=FLOOR,
                fill_opacity=1)
    edge = Line([x0, y, 0], [x1, y, 0], stroke_color=FLOOR_EDGE, stroke_width=2)
    return VGroup(f, edge)


def chip(text, color=CHALK, size=26, fill="#12171C", stroke=None, pad=0.16):
    t = H(text, size, color)
    box = RoundedRectangle(width=t.width + 2 * pad + 0.1, height=t.height + 2 * pad * 0.8, corner_radius=0.1,
                           stroke_color=stroke or color, stroke_width=2, fill_color=fill, fill_opacity=1)
    t.move_to(box)
    g = VGroup(box, t)
    g.txt = t
    return g


def stamp(text, color=PINK, size=40, angle=0.12):
    t = Text(text, font="Montserrat", weight=BOLD, font_size=size, color=color)
    box = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.3, corner_radius=0.08, stroke_color=color,
                           stroke_width=4)
    return VGroup(box, t.move_to(box)).rotate(angle)


def tick(at, s=1.0, color=GREEN, w=5):
    m = VMobject(stroke_color=color, stroke_width=w).set_points_as_corners(
        [[-0.16, 0.0, 0], [-0.04, -0.13, 0], [0.2, 0.16, 0]])
    return m.scale(s).move_to(at)


def cross(at, s=1.0, color=PINK, w=5):
    a = Line([-0.15, -0.15, 0], [0.15, 0.15, 0], stroke_color=color, stroke_width=w)
    b = Line([-0.15, 0.15, 0], [0.15, -0.15, 0], stroke_color=color, stroke_width=w)
    return VGroup(a, b).scale(s).move_to(at)


def strike(m, color=PINK, w=5):
    return Line(m.get_left() + LEFT * 0.06, m.get_right() + RIGHT * 0.06, stroke_color=color, stroke_width=w)


def hop_arc(p, q, color=VIOLET, h=0.45, w=3, tip=True):
    a = ArcBetweenPoints(np.array(p), np.array(q), angle=-PI / 2.2 if q[0] > p[0] else PI / 2.2,
                         stroke_color=color, stroke_width=w)
    if tip:
        a.add_tip(tip_length=0.14, tip_width=0.12)
        a.get_tip().set_color(color)
    return a


# ----------------------------------------------------------------- the hook's props
def countdown(T, t0, at, r=0.46, secs=5):
    """A ring that empties over `secs` seconds from film time t0, with the whole seconds left inside."""
    def build():
        e = float(np.clip(T.get_value() - t0, 0, secs))
        left = secs - e
        col = PINK if left <= 0.02 else (GOLD if left < 1.5 else CHALK)
        base = Circle(radius=r, stroke_color="#2A323B", stroke_width=7)
        arc = Arc(radius=r, start_angle=PI / 2, angle=TAU * left / secs, stroke_color=col, stroke_width=7) \
            if left > 0.01 else VMobject()
        d = H(str(int(np.ceil(left - 1e-6))), 46, col)
        return VGroup(base, arc, d.move_to(ORIGIN)).move_to(at)
    return always_redraw(build)


def ticker(text, y, T, t0, t1, size=40, color=CHALK, x_end=6.6):
    """A long sum that streams in from the right edge and stops with its last term at x_end (film times)."""
    s = H(text, size, color)
    x_start = 7.4 + s.width / 2
    x_stop = x_end - s.width / 2
    s.move_to([x_start, y, 0])

    def upd(m):
        k = ease(T.get_value(), t0, t1, rate_functions.ease_out_cubic)
        m.set_x(x_start + (x_stop - x_start) * k)
    s.add_updater(upd)
    return s


def paper(at, w=2.6, h=2.9):
    sheet = Polygon([-w / 2, -h / 2, 0], [w / 2, -h / 2, 0], [w / 2, h / 2 - 0.3, 0], [w / 2 - 0.3, h / 2, 0],
                    [-w / 2, h / 2, 0], fill_color="#E9DFC8", fill_opacity=1, stroke_color="#FFF6E0", stroke_width=1.5)
    lines = VGroup(*[Line([-w / 2 + 0.15, y, 0], [w / 2 - 0.15, y, 0], stroke_color="#B7C6D6", stroke_width=1)
                     for y in np.arange(h / 2 - 0.45, -h / 2 + 0.1, -0.26)])
    return VGroup(sheet, lines).move_to(at)


def scribble_rows(T, t0, t1, at, rows=9, w=2.2, seed=4):
    """Column addition being written: rows of digits appear one by one between t0 and t1."""
    rng = np.random.default_rng(seed)
    nums = [f"{int(rng.integers(10 ** (k % 5 + 2), 10 ** (k % 5 + 3))):,}" for k in range(rows)]
    items = [H(("+ " if k else "  ") + n, 22, "#2B3440") for k, n in enumerate(nums)]
    col = VGroup(*items).arrange(DOWN, aligned_edge=RIGHT, buff=0.04).move_to(at)
    if col.height > 2.4:
        col.scale_to_fit_height(2.4)
    for k, m in enumerate(col):
        tk = t0 + (t1 - t0) * k / rows
        m.add_updater(lambda mm, tk=tk: mm.set_opacity(1.0 if T.get_value() >= tk else 0.0))
    return col


class Panel(VGroup):
    """A game-style GRAPHICS SETTINGS panel with two quality sliders (INTEGRAL, DERIVATIVE)."""
    LEVELS = ["ULTRA", "HIGH", "MED", "LOW"]

    def __init__(self, at, width=4.2):
        super().__init__()
        W = width
        box = RoundedRectangle(width=W, height=3.3, corner_radius=0.14, stroke_color="#3E4A55", stroke_width=3,
                               fill_color="#0F1318", fill_opacity=0.97)
        head = Rectangle(width=W, height=0.55, stroke_width=0, fill_color="#1A2129", fill_opacity=1)
        head.align_to(box, UP)
        gear = self._gear().scale(0.2).move_to(head.get_left() + RIGHT * 0.38)
        title = tracked("graphics settings", 15, CHALK).next_to(gear, RIGHT, buff=0.18)
        self.add(box, head, gear, title)
        self.box, self.gear = box, gear
        self.tracks, self.knobs, self.values, self.names = [], [], [], []
        for k, name in enumerate(["integral", "derivative"]):
            y = box.get_top()[1] - 1.15 - k * 1.2
            nm = tracked(name, 13, DIM).move_to([box.get_left()[0] + 0.3, y + 0.32, 0], aligned_edge=LEFT)
            x0, x1 = box.get_left()[0] + 0.35, box.get_right()[0] - 1.35
            tr = Line([x0, y - 0.05, 0], [x1, y - 0.05, 0], stroke_color="#3A434C", stroke_width=6)
            notches = VGroup(*[Line([x, y - 0.17, 0], [x, y + 0.07, 0], stroke_color="#56626D", stroke_width=2)
                               for x in np.linspace(x0, x1, 4)])
            fill = Line([x0, y - 0.05, 0], [x1, y - 0.05, 0], stroke_color=CYAN if k == 0 else AMBER, stroke_width=6)
            knob = Circle(radius=0.13, stroke_color=CHALK, stroke_width=2, fill_color=CYAN if k == 0 else AMBER,
                          fill_opacity=1).move_to([x1, y - 0.05, 0])
            val = H("ULTRA", 28, CYAN if k == 0 else AMBER).move_to([box.get_right()[0] - 0.68, y - 0.03, 0])
            self.add(nm, tr, notches, fill, knob, val)
            self.tracks.append((tr, fill))
            self.knobs.append(knob)
            self.values.append(val)
            self.names.append(nm)
        self.move_to(at)

    @staticmethod
    def _gear():
        teeth = VGroup(*[Rectangle(width=0.5, height=0.5, fill_color=DIM, fill_opacity=1, stroke_width=0)
                         .move_to(rotate_vector(RIGHT * 0.95, a)).rotate(a) for a in np.linspace(0, TAU, 8, endpoint=False)])
        body = Circle(radius=0.95, fill_color=DIM, fill_opacity=1, stroke_width=0)
        hole = Circle(radius=0.38, fill_color="#1A2129", fill_opacity=1, stroke_width=0)
        return VGroup(teeth, body, hole)

    def knob_at(self, k, level):
        """Point of the knob of slider k at level 0 (ULTRA, right end) .. 3 (LOW, left end)."""
        tr = self.tracks[k][0]
        a, b = tr.get_start(), tr.get_end()
        return b + (a - b) * level / 3

    def live_fill(self, k):
        """Keep slider k's coloured fill running from the track's left end to its knob."""
        tr, fill = self.tracks[k]
        kn = self.knobs[k]
        fill.add_updater(lambda m: m.put_start_and_end_on(tr.get_start(), kn.get_center() + RIGHT * 0.01))

    def value_text(self, k, level):
        return H(self.LEVELS[level], 28, CYAN if k == 0 else AMBER).move_to(self.values[k])
