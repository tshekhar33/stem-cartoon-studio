"""Stick actors (from the is-10-even film). Actor wraps one Nu figure on a Film scene: to/walk/hop/jump."""
from manim import *
import numpy as np

from kit import Nu, pose_mix, CHALK, DIM, TEAL, GOLD, GREEN, PINK, COPPER, BG
from film import H, FX_MOVE, FX_TICK, FX_NOTE

WALK = ("walk_a", "walk_b")


class Actor:
    def __init__(self, scene, pose, at, facing=1, scale=0.72, color=CHALK, add=True):
        self.s = scene
        self.pose = pose
        self.kw = dict(at=np.array(at, float), facing=facing, scale=scale, color=color)
        self.fig = Nu(pose, **self.kw)
        if add:
            scene.add(self.fig)

    @property
    def at(self):
        return self.kw["at"]

    def _swap(self, new):
        self.s.remove(self.fig)
        self.fig = new
        self.s.add(new)

    def appear(self, t, rt=0.4, shift=DOWN * 0.25):
        self.s.remove(self.fig)
        self.s.go(t, FadeIn(self.fig, shift=shift), rt=rt)

    def to(self, t, pose, *anims, rt=0.35, at=None, facing=None, sfx=None, gain=FX_MOVE):
        a, b = self.pose, pose
        k0, k1 = dict(self.kw), dict(self.kw)
        if at is not None:
            k1["at"] = np.array(at, float)
        if facing is not None:
            k1["facing"] = facing
        tr = ValueTracker(0)

        def build():
            s = tr.get_value()
            k = dict(k1)
            k["at"] = k0["at"] + (k1["at"] - k0["at"]) * s
            k["facing"] = k1["facing"] if s > 0.5 else k0["facing"]
            return Nu(pose_mix(a, b, s), **k)

        fig = always_redraw(build)
        self.s.snap(t, tr, fig, remove=[self.fig])
        self.s.go(t, tr.animate.set_value(1), *anims, rt=rt, sfx=sfx, gain=gain)
        self.s.remove(fig, tr)
        self.kw, self.pose = k1, b
        self.fig = Nu(b, **k1)
        self.s.add(self.fig)

    def walk(self, t, to, rt=None, end_pose="stand", speed=2.2, sfx=True, extra=()):
        """Walk along the floor to `to` (feet point), stepping, then settle into end_pose."""
        p0, p1 = np.array(self.kw["at"]), np.array(to, float)
        dist = np.linalg.norm(p1 - p0)
        rt = rt or max(0.5, dist / speed)
        facing = 1 if p1[0] >= p0[0] else -1
        steps = max(2, int(round(dist / 0.45)))
        tr = ValueTracker(0)
        k = dict(self.kw)
        k["facing"] = facing

        def build():
            s = tr.get_value()
            ph = (np.sin(s * steps * PI) + 1) / 2
            kk = dict(k)
            kk["at"] = p0 + (p1 - p0) * s + UP * 0.03 * abs(np.sin(s * steps * PI))
            return Nu(pose_mix("walk_a", "walk_b", ph), **kk)

        fig = always_redraw(build)
        self.s.snap(t, tr, fig, remove=[self.fig])
        if sfx:
            for i in range(steps):
                self.s.sfx(t + rt * (i + 0.5) / steps, "k1", FX_TICK - 6)
        self.s.go(t, tr.animate.set_value(1), *extra, rt=rt, rate_func=linear)
        self.s.remove(fig, tr)
        self.kw = k
        self.kw["at"] = p1
        self.pose = end_pose
        self.fig = Nu(end_pose, **self.kw)
        self.s.add(self.fig)

    def hop(self, t, h=0.35, rt=0.4):
        p0 = np.array(self.kw["at"])
        tr = ValueTracker(0)

        def build():
            s = tr.get_value()
            kk = dict(self.kw)
            kk["at"] = p0 + UP * h * 4 * s * (1 - s)
            return Nu(self.pose, **kk)

        fig = always_redraw(build)
        self.s.snap(t, tr, fig, remove=[self.fig])
        self.s.go(t, tr.animate.set_value(1), rt=rt, rate_func=linear)
        self.s.remove(fig, tr)
        self.fig = Nu(self.pose, **self.kw)
        self.s.add(self.fig)

    def jump(self, t, to, h=0.45, rt=0.35, sfx="k2", gain=FX_TICK - 4, pose=None, extra=()):
        """Hop from where it stands to `to` (feet point) in its current pose (or tweening into `pose`)."""
        p0, p1 = np.array(self.kw["at"]), np.array(to, float)
        a, b = self.pose, pose or self.pose
        tr = ValueTracker(0)
        k = dict(self.kw)
        if p1[0] != p0[0]:
            k["facing"] = 1 if p1[0] > p0[0] else -1

        def build():
            s = tr.get_value()
            kk = dict(k)
            kk["at"] = p0 + (p1 - p0) * s + UP * h * 4 * s * (1 - s)
            return Nu(pose_mix(a, b, s), **kk)

        fig = always_redraw(build)
        self.s.snap(t, tr, fig, remove=[self.fig])
        self.s.go(t, tr.animate.set_value(1), *extra, rt=rt, rate_func=linear)
        if sfx:
            self.s.sfx(self.s.now - 0.03, sfx, gain)
        self.s.remove(fig, tr)
        self.kw = k
        self.kw["at"] = p1
        self.pose = b
        self.fig = Nu(b, **self.kw)
        self.s.add(self.fig)

    def hand(self, pose=None, at=None, facing=None):
        """Where the front hand is (for a pose / place the figure is about to take)."""
        k = dict(self.kw)
        if at is not None:
            k["at"] = np.array(at, float)
        if facing is not None:
            k["facing"] = facing
        f = Nu(pose or self.pose, **k)
        return f.parts["front"][1].get_points()[-1]

    def fade(self, t, rt=0.35):
        self.s.go(t, FadeOut(self.fig), rt=rt)


# ------------------------------------------------------------------ balls
def ball(at=ORIGIN, color=GOLD, r=0.16):
    glow = VGroup(*[Circle(radius=r * (1.35 + 0.35 * i), stroke_width=0, fill_color=color,
                           fill_opacity=0.12 - 0.035 * i) for i in range(3)])
    face = Circle(radius=r, stroke_color=CHALK, stroke_width=1.5, fill_color=color, fill_opacity=1)
    shine = Dot(ORIGIN + UL * r * 0.35, radius=r * 0.22, color=WHITE).set_opacity(0.5)
    return VGroup(glow, face, shine).move_to(at)


def grid_spots(n, center, cols=5, dx=0.48, dy=0.48):
    rows = (n + cols - 1) // cols
    pts = []
    for i in range(n):
        r, c = divmod(i, cols)
        pts.append(np.array(center, float) + np.array([(c - (cols - 1) / 2) * dx, ((rows - 1) / 2 - r) * dy, 0]))
    return pts


def pair_spots(n, center, dx=0.62, dy=0.42):
    """Pairs as vertical dominoes left to right; a leftover ball (odd n) sits at the end, level."""
    k = n // 2
    cols = k + (n % 2)
    pts = []
    for j in range(k):
        x = (j - (cols - 1) / 2) * dx
        pts += [np.array(center, float) + np.array([x, dy / 2, 0]), np.array(center, float) + np.array([x, -dy / 2, 0])]
    if n % 2:
        pts.append(np.array(center, float) + np.array([(k - (cols - 1) / 2) * dx, 0, 0]))
    return pts


def pair_ring(p, q, color=GREEN, r=0.16):
    c = (p + q) / 2
    h = abs(p[1] - q[1]) + 2 * r + 0.14
    return RoundedRectangle(width=2 * r + 0.16, height=h, corner_radius=r + 0.07, stroke_color=color,
                            stroke_width=3).move_to(c)


# ------------------------------------------------------------------ the counting machine
class Machine(VGroup):
    """A counter on legs: `places` digit windows, a big button on the side, a chute to the floor."""

    def __init__(self, at, places=2, color="#5B6670", button_side=LEFT, tag=None, **kw):
        super().__init__(**kw)
        w = 0.9 * places + 0.6
        body = RoundedRectangle(width=w, height=1.5, corner_radius=0.16, stroke_color=color, stroke_width=3,
                                fill_color="#111418", fill_opacity=1)
        self.wins = []
        for i in range(places):
            win = RoundedRectangle(width=0.74, height=0.98, corner_radius=0.08, stroke_color="#3A434C", stroke_width=2,
                                   fill_color="#07080A", fill_opacity=1)
            win.move_to(body.get_center() + RIGHT * (i - (places - 1) / 2) * 0.9)
            self.wins.append(win)
        btn_base = body.get_edge_center(button_side) + button_side * 0.22
        btn = VGroup(Rectangle(width=0.28, height=0.12, stroke_width=0, fill_color=color, fill_opacity=1)
                     .rotate(PI / 2).move_to(btn_base - button_side * 0.08),
                     Circle(radius=0.17, stroke_color=CHALK, stroke_width=2, fill_color=PINK, fill_opacity=1)
                     .move_to(btn_base + button_side * 0.05))
        legs = VGroup(Line(body.get_corner(DL) + RIGHT * 0.25, body.get_corner(DL) + RIGHT * 0.25 + DOWN * 0.7,
                           stroke_color=color, stroke_width=4),
                      Line(body.get_corner(DR) + LEFT * 0.25, body.get_corner(DR) + LEFT * 0.25 + DOWN * 0.7,
                           stroke_color=color, stroke_width=4))
        self.add(legs, body, *self.wins, btn)
        self.body, self.btn = body, btn
        if tag:
            self.tagm = H(tag, 26, DIM).next_to(body, UP, buff=0.15)
            self.add(self.tagm)
        self.move_to(at)

    def digit(self, i, s, color=CHALK):
        return H(s, 64, color).move_to(self.wins[i])
