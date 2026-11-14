"""Motion-graphics layers for the Short: shockwaves, bursts, sparks, shards, trim-path outlines,
light sweeps, speed streaks and kinetic type. Every one is a function of absolute time."""
import numpy as np
from manim import *

from engine import (DynNode, Node, Track, affine, ease, in_cubic, inout_cubic, lin, mix, out_back,
                    out_cubic, out_expo, out_quint, prog, pulse, rgb, set_path, window)
from short_theme import *

UNIT_CIRCLE = np.array([[np.cos(a), np.sin(a)] for a in np.linspace(0, TAU, 65)])


class Ring(DynNode):
    """Shockwave: a ring that expands from r0 to r1 and thins out."""

    def __init__(self, t0, center, r0=0.1, r1=2.5, dur=0.5, color=WHITE_HI, width=10, z=60,
                 f=out_expo, fade=1.4):
        self.t0, self.c, self.r0, self.r1, self.dur, self.f, self.fade = t0, np.array(center[:2]), r0, r1, dur, f, fade
        self.width = width
        m = VMobject(stroke_color=color, stroke_width=width, fill_opacity=0)
        set_path(m, self.c + UNIT_CIRCLE * r0)
        super().__init__(m, z=z)

    def build(self, T):
        u = prog(T, self.t0, self.t0 + self.dur)
        if T < self.t0 or u >= 1:
            return False
        e = self.f(u)
        set_path(self.mob, self.c + UNIT_CIRCLE * (self.r0 + (self.r1 - self.r0) * e))
        self.parts[0]["sw"] = self.width * (1 - 0.75 * e)
        self.parts[0]["alpha"] = (1 - u) ** self.fade


class Burst(DynNode):
    """Radial speed lines that shoot out and retract (a trim-path burst)."""

    def __init__(self, t0, center, n=12, r0=0.3, r1=2.0, dur=0.38, color=WHITE_HI, width=6, z=61,
                 rot=0.0, jitter=0.0, seed=1):
        rng = np.random.default_rng(seed)
        self.t0, self.c, self.r0, self.r1, self.dur, self.width = t0, np.array(center[:2]), r0, r1, dur, width
        self.ang = rot + TAU * np.arange(n) / n + jitter * rng.uniform(-1, 1, n)
        self.len = 1 + 0.25 * rng.uniform(-1, 1, n)
        g = VGroup(*[Line(ORIGIN, RIGHT, stroke_color=color, stroke_width=width) for _ in range(n)])
        super().__init__(g, z=z)

    def build(self, T):
        u = prog(T, self.t0, self.t0 + self.dur)
        if T < self.t0 or u >= 1:
            return False
        head = out_expo(u)
        tail = out_cubic(prog(u, 0.18, 1.0))
        for i, line in enumerate(self.mob.submobjects):
            d = np.array([np.cos(self.ang[i]), np.sin(self.ang[i])])
            a = self.c + d * (self.r0 + (self.r1 - self.r0) * tail * self.len[i])
            b = self.c + d * (self.r0 + (self.r1 - self.r0) * head * self.len[i])
            if np.linalg.norm(b - a) < 1e-3:
                b = a + d * 1e-3
            line.put_start_and_end_on([*a, 0], [*b, 0])
        for r in self.parts:
            r["sw"] = self.width * (1 - 0.6 * u)


class Sparks(DynNode):
    """Particles thrown from a point with drag and gravity; they shrink and fade."""

    def __init__(self, t0, center, n=22, speed=4.0, dur=0.8, colors=(WHITE_HI,), size=0.045,
                 gravity=-3.0, drag=4.0, spread=TAU, direction=0.0, z=62, seed=2):
        rng = np.random.default_rng(seed)
        self.t0, self.c, self.dur, self.g, self.k = t0, np.array(center[:2]), dur, gravity, drag
        a = direction + spread * (rng.uniform(0, 1, n) - 0.5) if spread < TAU else rng.uniform(0, TAU, n)
        sp = speed * rng.uniform(0.45, 1.0, n)
        self.v = np.stack([np.cos(a) * sp, np.sin(a) * sp], 1)
        self.life = dur * rng.uniform(0.55, 1.0, n)
        self.size = size * rng.uniform(0.6, 1.3, n)
        dots = VGroup(*[Circle(radius=1, stroke_width=0, fill_color=colors[i % len(colors)],
                               fill_opacity=1) for i in range(n)])
        self.unit = [d.points[:, :2].copy() for d in dots]
        super().__init__(dots, z=z)

    def build(self, T):
        t = T - self.t0
        if t < 0 or t > self.dur:
            return False
        for i, (d, r) in enumerate(zip(self.mob.submobjects, self.parts)):
            u = min(t / self.life[i], 1.0)
            pos = self.c + self.v[i] * (1 - np.exp(-self.k * t)) / self.k + np.array([0, 0.5 * self.g * t * t])
            rad = self.size[i] * (1 - 0.7 * u) + 1e-4
            d.points[:, :2] = self.unit[i] * rad + pos
            r["alpha"] = (1 - u) ** 2


class Shards(DynNode):
    """Breaks the filled outline of `mob` into small quads that fly apart and spin."""

    def __init__(self, t0, mob, pieces=4, speed=3.0, dur=0.7, color=WHITE_HI, z=63, seed=3,
                 gravity=-6.0):
        rng = np.random.default_rng(seed)
        self.t0, self.dur, self.g = t0, dur, gravity
        polys, self.cent, self.v, self.w = [], [], [], []
        boxes = []
        for part in mob.family_members_with_points():
            for sp in part.get_subpaths():
                boxes.append((sp[:, 0].min(), sp[:, 1].min(), sp[:, 0].max(), sp[:, 1].max()))
        for x0, y0, x1, y1 in boxes:
            cuts = np.sort(np.concatenate([[x0, x1], rng.uniform(x0, x1, pieces - 1)]))
            for a, b in zip(cuts, cuts[1:]):
                sk = rng.uniform(-0.04, 0.04, 2)
                quad = np.array([[a + sk[0], y0], [b, y0], [b - sk[1], y1], [a, y1]])
                c = quad.mean(0)
                polys.append(quad - c)
                self.cent.append(c)
                ang = rng.uniform(0.15 * PI, 0.85 * PI) if c[1] >= mob.get_center()[1] else rng.uniform(-0.85 * PI, -0.15 * PI)
                ang += rng.uniform(-0.3, 0.3)
                s = speed * rng.uniform(0.5, 1.0)
                self.v.append([np.cos(ang) * s + (c[0] - mob.get_center()[0]) * 2.0, np.sin(ang) * s])
                self.w.append(rng.uniform(-14, 14))
        self.polys, self.cent, self.v, self.w = polys, np.array(self.cent), np.array(self.v), np.array(self.w)
        g = VGroup()
        for q in polys:
            p = VMobject(stroke_width=0, fill_color=color, fill_opacity=1)
            set_path(p, q, closed=True)
            g.add(p)
        super().__init__(g, z=z)

    def build(self, T):
        t = T - self.t0
        if t < 0 or t > self.dur:
            return False
        u = t / self.dur
        for i, (p, r) in enumerate(zip(self.mob.submobjects, self.parts)):
            c, s = np.cos(self.w[i] * t), np.sin(self.w[i] * t)
            R = np.array([[c, -s], [s, c]])
            pos = self.cent[i] + self.v[i] * t + np.array([0, 0.5 * self.g * t * t])
            set_path(p, self.polys[i] @ R.T * (1 - 0.4 * u) + pos, closed=True)
            r["alpha"] = (1 - u) ** 1.5


class Trim(DynNode):
    """Draws any path progressively (After Effects' Trim Paths) between t_in and t_in + d_in,
    holds, then un-draws from the start at t_out."""

    def __init__(self, path, t_in, d_in=0.3, t_out=None, d_out=0.25, z=40, f=out_cubic):
        self.template = path.copy()
        self.t_in, self.d_in, self.t_out, self.d_out, self.f = t_in, d_in, t_out, d_out, f
        super().__init__(path, z=z)

    def build(self, T):
        a = self.f(prog(T, self.t_in, self.t_in + self.d_in))
        b = 0.0 if self.t_out is None else in_cubic(prog(T, self.t_out, self.t_out + self.d_out))
        if a <= 0.002 or b >= 0.998:
            return False
        for m, tpl in zip(self.mob.family_members_with_points(), self.template.family_members_with_points()):
            m.pointwise_become_partial(tpl, b, max(a, b + 1e-3))


class Sweep(DynNode):
    """A diagonal band of light that crosses a rectangle (clipped to it), like a glint on glass."""

    def __init__(self, t0, rect, dur=0.55, width=0.5, angle=PI / 3, color=WHITE_HI, peak=0.35, z=45):
        (x0, y0), (x1, y1) = rect
        self.box = np.array([[x0, y0], [x1, y0], [x1, y1], [x0, y1]])
        self.t0, self.dur, self.w, self.peak = t0, dur, width, peak
        self.n = np.array([np.cos(angle), np.sin(angle)])
        proj = self.box @ self.n
        self.d0, self.d1 = proj.min() - width, proj.max() + width
        m = VMobject(stroke_width=0, fill_color=color, fill_opacity=1)
        set_path(m, self.box, closed=True)
        super().__init__(m, z=z)

    @staticmethod
    def _clip(poly, n, c, keep_greater):
        out = []
        for i in range(len(poly)):
            p, q = poly[i], poly[(i + 1) % len(poly)]
            dp, dq = p @ n - c, q @ n - c
            if not keep_greater:
                dp, dq = -dp, -dq
            if dp >= 0:
                out.append(p)
            if (dp >= 0) != (dq >= 0):
                out.append(p + (q - p) * (dp / (dp - dq)))
        return np.array(out)

    def build(self, T):
        u = prog(T, self.t0, self.t0 + self.dur)
        if T < self.t0 or u >= 1:
            return False
        d = self.d0 + (self.d1 - self.d0) * inout_cubic(u)
        poly = self._clip(self.box, self.n, d - self.w / 2, True)
        if len(poly) >= 3:
            poly = self._clip(poly, self.n, d + self.w / 2, False)
        if len(poly) < 3:
            return False
        set_path(self.mob, poly, closed=True)
        self.parts[0]["alpha"] = self.peak * np.sin(np.pi * u)


class Streaks(DynNode):
    """Horizontal speed lines for a whip pan (screen space)."""

    def __init__(self, t0, dur=0.32, n=16, direction=-1, color=WHITE_HI, z=300, seed=5):
        rng = np.random.default_rng(seed)
        self.t0, self.dur, self.dir = t0, dur, direction
        self.y = rng.uniform(-5.5, 6.5, n)
        self.len = rng.uniform(1.5, 5.0, n)
        self.off = rng.uniform(0, 1, n)
        self.wd = rng.uniform(2, 7, n)
        g = VGroup(*[Line(ORIGIN, RIGHT, stroke_color=color, stroke_width=w) for w in self.wd])
        super().__init__(g, z=z)

    def build(self, T):
        u = prog(T, self.t0, self.t0 + self.dur)
        if T < self.t0 or u >= 1:
            return False
        for i, (ln, r) in enumerate(zip(self.mob.submobjects, self.parts)):
            x = (9 - 18 * ((u * 1.6 + self.off[i]) % 1.0)) * -self.dir
            ln.put_start_and_end_on([x, self.y[i], 0], [x + self.len[i] * -self.dir, self.y[i], 0])
            r["alpha"] = 0.35 * np.sin(np.pi * u)


class LightHit(Node):
    """Full-frame light hits: [(t, peak, decay)]."""

    def __init__(self, hits, color=WHITE_HI, z=500):
        self.hits = hits
        m = Rectangle(width=9, height=16, stroke_width=0, fill_color=color, fill_opacity=1)
        super().__init__(m, fn=lambda T: {"op": min(1.0, sum(p * pulse(T, t, 0.035, d) for t, p, d in self.hits))}, z=z)


# ------------------------------------------------------------------ kinetic type
def kinetic(s, center, times, t_out, size=88, color=WHITE_HI, colors=None, stagger=0.022,
            rise=0.42, d_in=0.34, d_out=0.16, z=150, font=None, underline=None, out_dir=UP,
            custom=None, max_width=6.3):
    """A line of bold type whose letters rise in with a stagger, word by word at `times`
    (one per word, or one for the whole line), then leave together at t_out.

    Returns (nodes, text_mobject). `colors` maps word index -> colour; `underline` is a colour for
    an accent bar that sweeps in under the line; `custom` maps word index -> fn(T) used for that
    word's glyphs instead of the rise.
    """
    t = Text(s, font=font or HEAD, font_size=size, color=color, weight=BOLD)
    if t.width > max_width:
        t.scale(max_width / t.width)
    t.move_to([center[0], center[1], 0])
    words = s.split()
    glyphs = t.submobjects
    assert len(glyphs) == sum(len(w) for w in words), (s, len(glyphs))
    if not isinstance(times, (list, tuple)):
        times = [times + 0.06 * i for i in range(len(words))]
    nodes, gi = [], 0
    for wi, w in enumerate(words):
        col = (colors or {}).get(wi)
        for j in range(len(w)):
            g = glyphs[gi]
            if col is not None:
                g.set_color(col)
            t0 = times[wi] + j * stagger

            def fn(T, t0=t0):
                u = prog(T, t0, t0 + d_in)
                v = prog(T, t_out, t_out + d_out) if t_out is not None else 0.0
                if u <= 0 or v >= 1:
                    return {"op": 0.0}
                e = out_back(u, 2.4)
                return {"y": (1 - e) * -rise + 0.25 * in_cubic(v) * out_dir[1],
                        "x": 0.25 * in_cubic(v) * out_dir[0],
                        "s": 0.55 + 0.45 * e, "op": min(1.0, u * 2.5) * (1 - v)}
            if custom and wi in custom:
                fn = custom[wi]
            nodes.append(Node(g, fn=fn, z=z, pivot=g.get_center()[:2]))
            gi += 1
    if underline is not None:
        bar = Rectangle(width=t.width, height=0.07, stroke_width=0, fill_color=underline,
                        fill_opacity=1).next_to(t, DOWN, buff=0.12)
        t_u = times[0] + 0.12

        def fbar(T):
            u = out_expo(prog(T, t_u, t_u + 0.4))
            v = prog(T, t_out, t_out + d_out) if t_out is not None else 0.0
            return {"sx": max(u, 1e-3), "op": (1 - v) if u > 0 else 0.0}
        nodes.append(Node(bar, fn=fbar, z=z, pivot=bar.get_left()[:2]))
    return nodes, t


def stamp(mob, t0, t_out=None, z=160, s0=2.2, d=0.2, d_out=0.2, out_scale=0.8):
    """A slam-in: big and transparent to full size with overshoot, as if stamped onto the frame."""
    def fn(T):
        u = prog(T, t0, t0 + d)
        v = prog(T, t_out, t_out + d_out) if t_out is not None else 0.0
        if u <= 0 or v >= 1:
            return {"op": 0.0}
        e = out_back(u, 1.6)
        return {"s": (s0 + (1 - s0) * e) * (1 - (1 - out_scale) * v), "op": min(1.0, u * 3) * (1 - v)}
    return Node(mob, fn=fn, z=z)
