"""A small After-Effects-style layer engine on top of Manim, for the radians Short.

Every visible thing is a `Node`: one static Manim mobject plus a function of absolute time T
(seconds on the Short's clock) that returns its transform, opacity and tint for that frame,
like a layer with keyframes. The scene evaluates the whole tree once per frame, so the picture is
frame-exact at any resolution and never depends on Manim's animation lifecycle (studio rule 19).

Three roots carry the "camera":
    world  : zoom, pan and shake (calculator, graph, circle)
    stage  : a quarter of the camera move, for parallax (background grid and glyphs)
    screen : shake only (keywords, results board, call to action), so a push-in can never push
             text into YouTube's buttons or caption area.

`FXCamera` adds two things Manim's Cairo camera lacks: radial-gradient fills (soft glows,
flashes and light pools without bitmaps) and skipping of fully transparent layers.
"""
import numpy as np
import cairo
from manim import *
from manim.mobject.types.image_mobject import AbstractImageMobject


# ------------------------------------------------------------------ easing
def clamp01(x):
    return 0.0 if x <= 0 else 1.0 if x >= 1 else float(x)


def prog(T, t0, t1):
    if t1 <= t0:
        return float(T >= t0)
    return clamp01((T - t0) / (t1 - t0))


def lin(x): return x
def out_cubic(x): return 1 - (1 - x) ** 3
def in_cubic(x): return x ** 3
def inout_cubic(x): return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2
def out_quint(x): return 1 - (1 - x) ** 5
def out_expo(x): return 1.0 if x >= 1 else 1 - 2 ** (-10 * x)
def in_expo(x): return 0.0 if x <= 0 else 2 ** (10 * x - 10)
def inout_sine(x): return -(np.cos(np.pi * x) - 1) / 2


def inout_expo(x):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    return 2 ** (20 * x - 10) / 2 if x < 0.5 else (2 - 2 ** (-20 * x + 10)) / 2


def out_back(x, s=1.70158):
    c3 = s + 1
    return 1 + c3 * (x - 1) ** 3 + s * (x - 1) ** 2


def out_elastic(x, period=0.32):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    return 2 ** (-10 * x) * np.sin((x - period / 4) * TAU / period) + 1


def ease(T, t0, t1, f=inout_cubic):
    return f(prog(T, t0, t1))


def window(T, t_in, t_out, fi=0.12, fo=0.15):
    """Opacity envelope: 0 before t_in, up over fi, held, down over fo from t_out."""
    if T < t_in or T > t_out + fo:
        return 0.0
    a = prog(T, t_in, t_in + fi) if fi > 0 else 1.0
    b = 1.0 - prog(T, t_out, t_out + fo) if fo > 0 else float(T <= t_out)
    return min(a, b)


def pulse(T, t0, rise=0.03, decay=0.22):
    """A one-shot hit: 0 before t0, 1 at t0 + rise, back toward 0 with time constant `decay`."""
    if T < t0:
        return 0.0
    if T < t0 + rise:
        return (T - t0) / rise
    return float(np.exp(-(T - t0 - rise) / decay))


class Track:
    """Keyframes [(t, value[, easing into this key])]; values may be numbers or arrays."""

    def __init__(self, *keys):
        self.keys = [(k[0], np.array(k[1], float), k[2] if len(k) > 2 else inout_cubic)
                     for k in keys]

    def __call__(self, T):
        ks = self.keys
        if T <= ks[0][0]:
            return ks[0][1]
        for (t0, v0, _), (t1, v1, f) in zip(ks, ks[1:]):
            if T < t1:
                return v0 + (v1 - v0) * f(prog(T, t0, t1))
        return ks[-1][1]


# ------------------------------------------------------------------ colour
def rgb(hexstr):
    return np.array(ManimColor(hexstr).to_rgb(), float)


def mix(a, b, u):
    return np.asarray(a) * (1 - u) + np.asarray(b) * u


# ------------------------------------------------------------------ transforms
def affine(x=0.0, y=0.0, s=1.0, sx=1.0, sy=1.0, rot=0.0, px=0.0, py=0.0):
    """3x3 matrix: scale (s*sx, s*sy) and rotate about the pivot, then translate by (x, y)."""
    c, si = np.cos(rot), np.sin(rot)
    A = np.array([[c * s * sx, -si * s * sy], [si * s * sx, c * s * sy]])
    p = np.array([px, py])
    M = np.eye(3)
    M[:2, :2] = A
    M[:2, 2] = p + np.array([x, y]) - A @ p
    return M


IDENTITY = np.eye(3)


class Node:
    """A layer. `fn(T)` returns a dict with any of x, y, s, sx, sy, rot, op, tint=(rgb, amount),
    sw (stroke multiplier); missing keys mean no change. Children inherit transform, opacity and tint.
    """

    def __init__(self, mob=None, fn=None, z=None, pivot=None, children=()):
        self.mob, self.fn = mob, fn
        self.children = list(children)
        if pivot is None:
            pivot = mob.get_center()[:2] if mob is not None else (0.0, 0.0)
        self.pivot = np.array(pivot[:2], float)
        if mob is not None:
            if z is not None:
                mob.set_z_index(z)
            mob.hidden = False
            self.capture()

    def capture(self):
        """Record the mobject's geometry and colours as this layer's rest state."""
        self.family = self.mob.get_family()
        self._hidden = None
        self.parts = []
        for m in self.mob.get_family():
            if not m.has_points():
                continue
            r = {"m": m, "p": m.points[:, :2].copy()}
            if isinstance(m, VMobject):
                r["fill"] = np.array(m.get_fill_rgbas(), float).copy()
                r["stroke"] = np.array(m.get_stroke_rgbas(), float).copy()
                r["bstroke"] = np.array(m.get_stroke_rgbas(background=True), float).copy()
                r["sw"] = float(m.get_stroke_width())
                r["bsw"] = float(m.get_stroke_width(background=True))
            self.parts.append(r)
        self._img_op = None

    def add(self, *nodes):
        self.children.extend(nodes)
        return self

    def mobjects(self):
        if self.mob is not None:
            yield self.mob
        for c in self.children:
            yield from c.mobjects()

    def state(self, T):
        return self.fn(T) if self.fn is not None else None

    def evaluate(self, T, M=IDENTITY, op=1.0, tint=None, sw=1.0):
        st = self.state(T)
        if st:
            if any(k in st for k in ("x", "y", "s", "sx", "sy", "rot")):
                M = M @ affine(st.get("x", 0.0), st.get("y", 0.0), st.get("s", 1.0),
                               st.get("sx", 1.0), st.get("sy", 1.0), st.get("rot", 0.0),
                               *self.pivot)
            op = op * st.get("op", 1.0)
            if "tint" in st and st["tint"] is not None:
                tint = st["tint"]
            sw = sw * st.get("sw", 1.0)
        if self.mob is not None:
            self.apply(T, M, op, tint, sw)
        for c in self.children:
            c.evaluate(T, M, op, tint, sw)

    def geometry(self, T):
        """Dynamic layers override this to rebuild their rest geometry for frame T."""
        return None

    def set_hidden(self, flag):
        # Manim hands the camera a flattened family list, so every member carries the flag.
        if flag != self._hidden:
            for m in self.family:
                m.hidden = flag
            self._hidden = flag

    def apply(self, T, M, op, tint, sw):
        if op < 0.004:
            self.set_hidden(True)
            return
        g = self.geometry(T)
        if g is False:
            self.set_hidden(True)
            return
        self.set_hidden(False)
        A, t = M[:2, :2], M[:2, 2]
        k = float(np.sqrt(abs(np.linalg.det(A)))) * sw
        for r in self.parts:
            m = r["m"]
            m.points[:, :2] = r["p"] @ A.T + t
            if "fill" in r:
                f, s, b = r["fill"].copy(), r["stroke"].copy(), r["bstroke"].copy()
                if tint is not None:
                    col, amt = tint
                    f[:, :3] = mix(f[:, :3], col, amt)
                    s[:, :3] = mix(s[:, :3], col, amt)
                f[:, 3] *= op
                s[:, 3] *= op
                b[:, 3] *= op
                m.fill_rgbas, m.stroke_rgbas, m.background_stroke_rgbas = f, s, b
                m.stroke_width = r["sw"] * k
                m.background_stroke_width = r["bsw"] * k
            elif isinstance(m, AbstractImageMobject):
                if self._img_op is None or abs(self._img_op - op) > 1e-3:
                    m.set_opacity(op)
                    self._img_op = op


class DynNode(Node):
    """A layer whose rest geometry changes every frame (rings, curves, particles).

    Subclasses implement `build(T)`: set the points of the parts (same family every frame) in rest
    coordinates, and return False to hide the layer this frame. Per-part opacity or stroke changes
    go through `self.parts[i]["alpha"]` (multiplier) and `self.parts[i]["sw"]`, never through the
    mobject's own colours, which the engine overwrites every frame.
    """

    def build(self, T):
        return None

    def geometry(self, T):
        if self.build(T) is False:
            return False
        for r in self.parts:
            r["p"] = r["m"].points[:, :2].copy()
        return None

    def apply(self, T, M, op, tint, sw):
        super().apply(T, M, op, tint, sw)
        if self._hidden:
            return
        for r in self.parts:
            a = r.get("alpha")
            if a is not None and "fill" in r:
                m = r["m"]
                m.fill_rgbas[:, 3] *= a
                m.stroke_rgbas[:, 3] *= a


def set_path(m, pts, closed=False):
    """Replace a VMobject's points by a polyline through pts (N x 2 or N x 3)."""
    pts = np.asarray(pts, float)
    if pts.shape[1] == 2:
        pts = np.hstack([pts, np.zeros((len(pts), 1))])
    if closed:
        pts = np.vstack([pts, pts[:1]])
    m.set_points_as_corners(pts)


def set_smooth(m, pts):
    pts = np.asarray(pts, float)
    if pts.shape[1] == 2:
        pts = np.hstack([pts, np.zeros((len(pts), 1))])
    m.set_points_smoothly(pts)


# ------------------------------------------------------------------ camera
class FXCamera(Camera):
    """Cairo camera with radial-gradient fills and hidden-layer culling."""

    def get_mobjects_to_display(self, mobjects, include_submobjects=True, excluded_mobjects=None):
        out, seen = [], set()

        def walk(m):
            if getattr(m, "hidden", False) or id(m) in seen:
                return
            seen.add(id(m))
            if m.has_points():
                out.append(m)
            for sm in m.submobjects:
                walk(sm)

        for m in mobjects:
            walk(m)
        out.sort(key=lambda m: m.z_index)
        return out

    def apply_fill(self, ctx, vmobject):
        stops = getattr(vmobject, "radial", None)
        if stops is None:
            return super().apply_fill(ctx, vmobject)
        a = float(vmobject.get_fill_rgbas()[0][3])
        if a <= 0.002:
            return self
        col = vmobject.get_fill_rgbas()[0][:3]
        pts = vmobject.points
        lo, hi = pts.min(0), pts.max(0)
        c = (lo + hi) / 2
        r = max((hi - lo)[0] / 2, 1e-6)
        pat = cairo.RadialGradient(c[0], c[1], 0.0, c[0], c[1], r)
        for off, al, white in stops:
            cc = mix(col, (1, 1, 1), white)
            pat.add_color_stop_rgba(off, cc[2], cc[1], cc[0], al * a)   # Cairo surface is BGRA
        ctx.set_source(pat)
        ctx.fill_preserve()
        return self


def glow_disc(center, radius, color, peak=1.0, core_white=0.0, falloff=2.2):
    """A soft radial light: Gaussian-like alpha falloff, optional white-hot core."""
    m = Circle(radius=radius, stroke_width=0, fill_color=color, fill_opacity=peak)
    m.move_to([center[0], center[1], 0])
    offs = np.linspace(0, 1, 9)
    m.radial = [(o, float(np.exp(-falloff * (o * 1.6) ** 2)) * (1 - o ** 6),
                 core_white * float(np.exp(-12 * o ** 2))) for o in offs]
    return m


def set_dashed(m, pts, dash=0.14, gap=0.1):
    """Replace a VMobject's points by a dashed polyline along pts (dashes measured by arc length)."""
    pts = np.asarray(pts, float)[:, :2]
    seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    s = np.concatenate([[0.0], np.cumsum(seg)])
    total = s[-1]
    m.clear_points()
    if total < 1e-4:
        return False
    a = 0.0
    while a < total:
        b = min(a + dash, total)
        xs = np.concatenate([[a], s[(s > a) & (s < b)], [b]])
        P = np.stack([np.interp(xs, s, pts[:, 0]), np.interp(xs, s, pts[:, 1]), np.zeros(len(xs))], 1)
        if len(P) >= 2 and np.linalg.norm(P[-1] - P[0]) > 1e-5:
            m.start_new_path(P[0])
            m.add_points_as_corners(P[1:])
        a += dash + gap
    return m.has_points()
