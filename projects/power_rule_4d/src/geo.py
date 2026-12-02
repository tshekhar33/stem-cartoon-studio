"""3D and 4D drawing for the power-rule film: a hand-rolled projection on a plain 2D Manim scene.

Unit cubes live in [0,1]^d. The piece "k" is {x_k is the biggest coordinate}: tip at the origin corner, base = the
facet x_k = 1. Those d pieces fill the cube and are identical (swapping coordinates is a mirror).

4D -> 3D is a Schlegel-style perspective along w: the cell w = 1 is the small inner cube, w = 0 the big outer cube,
so the tip (0,0,0,0) sits on an outer corner and the far corner (1,1,1,1) on the inner cube.
"""
from itertools import product

import numpy as np
from manim import *

CYAN = "#5FE3FF"
AMBER = "#FFB21E"
GREEN = "#3FCCA4"
VIOLET = "#A98BFF"
ROSE = "#F27BB0"
YEL = "#FFE14A"
PIECE = [GREEN, VIOLET, ROSE, AMBER]          # piece k = biggest coordinate k (x, y, z, w); w = AMBER, the one we follow
PIECE3 = [GREEN, VIOLET, AMBER]               # in 3D the followed pyramid is "z biggest" (stacked square slices)


# ------------------------------------------------------------------------------------------ camera
class View:
    """3D points (X right, Y depth, Z up) -> scene points. yaw/pitch in radians; size = scene units per unit."""

    def __init__(self, c=ORIGIN, size=2.2, yaw=-0.62, pitch=0.40, persp=0.10):
        self.c = np.array(c, float)
        self.size, self.yaw, self.pitch, self.persp = size, yaw, pitch, persp

    def _rot(self, p):
        X, Y, Z = p
        cy, sy = np.cos(self.yaw), np.sin(self.yaw)
        cp, sp = np.cos(self.pitch), np.sin(self.pitch)
        x1 = X * cy - Y * sy
        y1 = X * sy + Y * cy
        return x1, Z * cp + y1 * sp, y1 * cp - Z * sp

    def __call__(self, p):
        x, y, d = self._rot(np.asarray(p, float))
        f = 1.0 / (1.0 + self.persp * d)
        return self.c + self.size * f * np.array([x, y, 0.0])

    def depth(self, p):
        return self._rot(np.asarray(p, float))[2]


def rot_axis(p, axis, ang, origin=(0, 0, 0)):
    """Rodrigues rotation of a 3D point about the line through origin along axis."""
    o = np.asarray(origin, float)
    k = np.asarray(axis, float)
    k = k / np.linalg.norm(k)
    v = np.asarray(p, float) - o
    c, s = np.cos(ang), np.sin(ang)
    return o + v * c + np.cross(k, v) * s + k * np.dot(k, v) * (1 - c)


def p4(v, D=1.5, plane=(0, 3), ang=0.0, k=1.0):
    """4D unit-cube point -> 3D point in [-0.5,0.5]^3-ish (centred), optional rotation in a coordinate plane."""
    c = np.asarray(v, float) - 0.5
    if ang:
        i, j = plane
        a, b = c[i], c[j]
        c[i], c[j] = a * np.cos(ang) - b * np.sin(ang), a * np.sin(ang) + b * np.cos(ang)
    s = k * D / (D + c[3])
    return c[:3] * s * 2.0             # x2 so the outer cube spans about [-1.5, 1.5]


# ------------------------------------------------------------------------------------------ strokes
def glow_line(p, q, color, w=3.0, layers=3, op=1.0, glow=True):
    g = VGroup()
    if glow:
        for i in range(layers, 0, -1):
            g.add(Line(p, q, stroke_color=color, stroke_width=w * (1 + 1.1 * i), stroke_opacity=0.10 * op))
    g.add(Line(p, q, stroke_color=color, stroke_width=w, stroke_opacity=op))
    if glow:
        g.add(Line(p, q, stroke_color=WHITE, stroke_width=w * 0.3, stroke_opacity=0.45 * op))
    for m in g:
        m.set_cap_style(CapStyleType.ROUND)
    return g


def poly(pts, color, op):
    return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=op)


# ------------------------------------------------------------------------------------------ cube combinatorics
def verts(d):
    return [np.array(b, float) for b in product((0, 1), repeat=d)]


def edges(d):
    V = verts(d)
    return [(a, b) for i, a in enumerate(V) for b in V[i + 1:] if np.sum(a != b) == 1]


def facet_squares(d, k):
    """The square 2-faces of the facet x_k = 1 of the d-cube (each as 4 vertices in cyclic order)."""
    others = [i for i in range(d) if i != k]
    out = []
    for i in range(len(others)):
        for j in range(i + 1, len(others)):
            a, b = others[i], others[j]
            rest = [r for r in others if r not in (a, b)]
            for fix in product((0, 1), repeat=len(rest)):
                quad = []
                for u, w in ((0, 0), (1, 0), (1, 1), (0, 1)):
                    v = np.zeros(d)
                    v[k] = 1
                    v[a], v[b] = u, w
                    for r, f in zip(rest, fix):
                        v[r] = f
                    quad.append(v)
                out.append(quad)
    return out


def facet_edges(d, k):
    return [(a, b) for a, b in edges(d) if a[k] == 1 and b[k] == 1]


# ------------------------------------------------------------------------------------------ 3D pieces
def cube3(view, color=CYAN, w=3.0, op=1.0, glow=True, s=1.0):
    return VGroup(*[glow_line(view(a * s), view(b * s), color, w, op=op, glow=glow) for a, b in edges(3)])


def pyramid3(view, k, color, fill=0.22, w=3.0, op=1.0, s=1.0, xf=None, glow=True):
    """Pyramid {x_k biggest} of the cube [0,s]^3; xf maps 3D points (e.g. a rotation) before projecting."""
    xf = xf or (lambda p: p)
    P = lambda v: view(xf(np.asarray(v, float) * s))
    tip = np.zeros(3)
    base = facet_squares(3, k)[0]
    faces = [base] + [[tip, base[i], base[(i + 1) % 4]] for i in range(4)]
    D = lambda f: np.mean([view.depth(xf(np.asarray(v) * s)) for v in f])
    faces.sort(key=D, reverse=True)
    g = VGroup(*[poly([P(v) for v in f], color, fill) for f in faces])
    e = [(base[i], base[(i + 1) % 4]) for i in range(4)] + [(tip, b) for b in base]
    g.add(*[glow_line(P(a), P(b), color, w, op=op, glow=glow) for a, b in e])
    return g


def slice3(view, z, color, fill=0.35, w=2.0, k=2):
    """Square slice {x_k = z, others in [0, z]} of the k-pyramid."""
    quad = []
    for u, v in ((0, 0), (1, 0), (1, 1), (0, 1)):
        p = np.zeros(3)
        others = [i for i in range(3) if i != k]
        p[k] = z
        p[others[0]], p[others[1]] = u * z, v * z
        quad.append(view(p))
    return Polygon(*quad, stroke_color=color, stroke_width=w, fill_color=color, fill_opacity=fill)


# ------------------------------------------------------------------------------------------ 4D pieces
class T4:
    """A projected tesseract: view (3D camera) + 4D->3D options. Call .pt(v4) for a scene point."""

    def __init__(self, view, D=1.5, plane=(0, 3), ang=0.0, scale=1.0):
        self.view, self.D, self.plane, self.ang, self.scale = view, D, plane, ang, scale

    def p3(self, v):
        return p4(v, self.D, self.plane, self.ang) * self.scale

    def pt(self, v):
        return self.view(self.p3(v))

    def dep(self, v):
        return self.view.depth(self.p3(v))

    def wire(self, color=CYAN, w=3.0, op=1.0, glow=True, which=None):
        E = edges(4) if which is None else which
        return VGroup(*[glow_line(self.pt(a), self.pt(b), color, w, op=op, glow=glow) for a, b in E])

    def piece(self, k, color, fill=0.13, w=3.2, op=1.0, off=ORIGIN, rays=True, glow=True):
        """Hyper-pyramid {x_k biggest}: base = cell x_k = 1 (6 squares), 8 rays to the tip at the origin corner."""
        tip = np.zeros(4)
        sq = facet_squares(4, k)
        tris = [[tip, a, b] for a, b in facet_edges(4, k)]
        faces = sq + tris
        faces.sort(key=lambda f: np.mean([self.dep(v) for v in f]), reverse=True)
        g = VGroup(*[poly([self.pt(v) + off for v in f], color, fill * (1.0 if len(f) == 4 else 0.6)) for f in faces])
        g.add(*[glow_line(self.pt(a) + off, self.pt(b) + off, color, w, op=op, glow=glow) for a, b in facet_edges(4, k)])
        if rays:
            base = [v for v in verts(4) if v[k] == 1]
            g.add(*[glow_line(self.pt(tip) + off, self.pt(b) + off, color, w * 0.7, op=op * 0.85, glow=glow)
                    for b in base])
        return g

    def cell(self, k, color, fill=0.16, w=3.5, op=1.0):
        sq = facet_squares(4, k)
        sq.sort(key=lambda f: np.mean([self.dep(v) for v in f]), reverse=True)
        g = VGroup(*[poly([self.pt(v) for v in f], color, fill) for f in sq])
        g.add(*[glow_line(self.pt(a), self.pt(b), color, w, op=op) for a, b in facet_edges(4, k)])
        return g

    def slab(self, s, color, fill=0.25, w=2.4, k=3):
        """The slice {x_k = s, others in [0, s]}: a cube of side s (12 edges + faces)."""
        def P(v):
            q = np.asarray(v, float) * s
            q[k] = s
            return self.pt(q)
        others = [i for i in range(4) if i != k]
        V3 = verts(3)
        E3 = edges(3)

        def lift(v3):
            v = np.zeros(4)
            for i, c in zip(others, v3):
                v[i] = c
            return v
        g = VGroup()
        for kk in range(3):
            for val in (0, 1):
                quad3 = []
                for u, w_ in ((0, 0), (1, 0), (1, 1), (0, 1)):
                    o = [i for i in range(3) if i != kk]
                    v3 = np.zeros(3)
                    v3[kk] = val
                    v3[o[0]], v3[o[1]] = u, w_
                    quad3.append(v3)
                g.add(poly([P(lift(v)) for v in quad3], color, fill * 0.5))
        g.add(*[glow_line(P(lift(a)), P(lift(b)), color, w, op=1.0) for a, b in E3])
        return g
