"""3D and 4D drawing for the power-rule film: a hand-rolled projection on a plain 2D Manim scene.

Unit cubes live in [0,1]^d. The piece "k" is {x_k is the biggest coordinate}: tip at the origin corner, base = the
facet x_k = 1. Those d pieces fill the cube and are identical (swapping coordinates is a mirror).

4D -> 3D is a Schlegel-style perspective along w: the cell w = 1 is the small inner cube, w = 0 the big outer cube,
so the tip (0,0,0,0) sits on an outer corner and the far corner (1,1,1,1) on the inner cube.
"""
from itertools import product

import numpy as np
from manim import *
from scipy.spatial import ConvexHull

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


# ------------------------------------------------------------------------------------------ solid bodies
INK = "#0B0E13"
LIGHT = np.array([-0.45, 0.72, -0.53]) / np.linalg.norm([-0.45, 0.72, -0.53])   # camera coords, toward the light


def solid(view, pts, color, op=0.95, w=2.2, off=ORIGIN, amb=0.34, edge_op=1.0, edge_color=None):
    """Opaque shaded convex body: hull of the 3D points, back faces culled, faces lit, visible edges drawn.
    Returns a VGroup with .depth (mean camera depth) so several bodies can be painter-sorted with stack()."""
    P = np.asarray(pts, float)
    C = np.array([view._rot(q) for q in P])
    g = VGroup()
    g.depth = float(C[:, 2].mean())
    g.C, g.planes = C, []
    g.eye = np.array([0.0, 0.0, -1.0 / view.persp]) if view.persp else np.array([0.0, 0.0, -1e6])
    try:
        hull = ConvexHull(C)
    except Exception:
        return g
    g.planes = [(np.array(e[:3]), float(e[3])) for e in hull.equations]
    groups = {}
    for simp, eq in zip(hull.simplices, hull.equations):
        groups.setdefault(tuple(np.round(eq, 3)), set()).update(int(i) for i in simp)
    eye = np.array([0.0, 0.0, -1.0 / view.persp]) if view.persp else None
    ec = edge_color or interpolate_color(ManimColor(color), WHITE, 0.3)
    seen = set()
    lines = []
    for key, idx in groups.items():
        n = np.array(key[:3])
        idx = list(idx)
        cen = C[idx].mean(axis=0)
        look = (cen - eye) if eye is not None else np.array([0, 0, 1.0])
        if np.dot(n, look) >= -1e-9:
            continue
        u = C[idx[0]] - cen
        if np.linalg.norm(u) < 1e-9:
            continue
        u /= np.linalg.norm(u)
        v = np.cross(n, u)
        order = [i for _, i in sorted((np.arctan2(np.dot(C[i] - cen, v), np.dot(C[i] - cen, u)), i) for i in idx)]
        lit = max(0.0, float(np.dot(n, LIGHT)))
        shade = amb + (1 - amb) * lit
        fc = interpolate_color(ManimColor(INK), ManimColor(color), min(1.0, 0.25 + 0.85 * shade))
        if lit > 0.85:
            fc = interpolate_color(fc, WHITE, (lit - 0.85) * 0.9)
        pts2 = [view(P[i]) + off for i in order]
        g.add(Polygon(*pts2, stroke_width=0.8, stroke_color=fc, stroke_opacity=op, fill_color=fc, fill_opacity=op))
        for a, b in zip(order, order[1:] + order[:1]):
            e = (min(a, b), max(a, b))
            if e not in seen:
                seen.add(e)
                lines.append(e)
    for a, b in lines:
        ln = Line(view(P[a]) + off, view(P[b]) + off, stroke_color=ec, stroke_width=w, stroke_opacity=edge_op)
        ln.set_cap_style(CapStyleType.ROUND)
        g.add(ln)
    return g


def _before(a, b, eps=1e-6):
    """-1 if body a must be drawn before b (b is nearer), +1 if after. Uses a separating face plane when the two
    convex bodies are disjoint or only touch (the tesseract's cells), else falls back to mean depth."""
    for x, y, sgn in ((a, b, 1), (b, a, -1)):
        for n, o in x.planes:
            if np.all(y.C @ n + o >= -eps):
                eye_out = float(n @ x.eye + o) > 0          # the eye is on y's side of x's face
                return (-1 if eye_out else 1) * sgn
    return -1 if a.depth > b.depth else 1


def stack(*bodies):
    """Painter's order for separate convex bodies: farthest first."""
    from functools import cmp_to_key
    bs = [b for b in bodies if len(b)]
    bs.sort(key=cmp_to_key(_before))
    return VGroup(*bs)


def swap_w(v, k):
    """Piece k moved onto the w-piece by swapping coordinates k and w (a mirror of the tesseract)."""
    u = np.array(v, float)
    u[k], u[3] = u[3], u[k]
    return u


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


def solid_pyr3(view, k, color, s=1.0, xf=None, op=0.95, w=2.2, off=ORIGIN):
    """Solid pyramid {x_k biggest} of [0,s]^3: hull of the tip and the base square."""
    xf = xf or (lambda p: p)
    base = facet_squares(3, k)[0]
    pts = [xf(np.zeros(3))] + [xf(np.asarray(b, float) * s) for b in base]
    return solid(view, pts, color, op=op, w=w, off=off)


def solid_box3(view, lo, hi, color, op=0.95, w=2.2, off=ORIGIN):
    lo, hi = np.asarray(lo, float), np.asarray(hi, float)
    pts = [lo + (hi - lo) * np.array(b) for b in product((0, 1), repeat=3)]
    return solid(view, pts, color, op=op, w=w, off=off)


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

    # ---- solid versions
    def piece_pts(self, k, morph=1.0):
        """3D points of piece k: tip + its 8 base vertices. morph < 1 slides it toward the w-piece's shape."""
        vs = [np.zeros(4)] + [v for v in verts(4) if v[k] == 1]
        return [self.p3(swap_w(v, k) * (1 - morph) + v * morph) for v in vs]

    def solid_piece(self, k, color, op=0.95, w=2.2, off=ORIGIN, morph=1.0):
        return solid(self.view, self.piece_pts(k, morph), color, op=op, w=w, off=off)

    def solid_cell(self, k, color, op=0.95, w=2.2, off=ORIGIN):
        return solid(self.view, [self.p3(v) for v in verts(4) if v[k] == 1], color, op=op, w=w, off=off)

    def rays(self, k, color, w=1.6, op=0.7, off=ORIGIN):
        tip = self.pt(np.zeros(4)) + off
        return VGroup(*[Line(tip, self.pt(b) + off, stroke_color=color, stroke_width=w, stroke_opacity=op)
                        for b in verts(4) if b[k] == 1])

    def assembled(self, ks=(0, 1, 2, 3), colors=None, op=0.95, w=2.2, wire_op=0.8, ray_op=0.6, cell_ops=None,
                  offs=None):
        """The tesseract carved into its pieces, drawn clean: each piece's rays to the shared tip, its base cell as a
        solid block (the bases are boundary cells, so they never overlap), the cyan outline on top. offs[k] pulls a
        piece apart (then its own tip and wire edges go with it)."""
        colors = colors or PIECE
        o_ = lambda k: (offs[k] if offs is not None else ORIGIN)
        a_ = lambda k: (cell_ops[k] if cell_ops else 1.0)
        g = VGroup()
        for k in ks:
            if a_(k) > 0.01:
                g.add(self.rays(k, colors[k], op=ray_op * a_(k), off=o_(k)))
        g.add(stack(*[self.solid_cell(k, colors[k], op=op * a_(k), w=0, off=o_(k)) for k in ks if a_(k) > 0.01]))
        if offs is None or all(np.linalg.norm(o_(k)) < 1e-4 for k in ks):
            g.add(self.wire(CYAN, w * 0.85, op=wire_op, glow=False))      # the tesseract outline stays on top
        else:
            for k in ks:
                g.add(VGroup(*[Line(self.pt(a) + o_(k), self.pt(b) + o_(k), stroke_color=CYAN, stroke_width=w * 0.85,
                                    stroke_opacity=wire_op * a_(k)) for a, b in facet_edges(4, k)]))
        return g

    def cell(self, k, color, fill=0.16, w=3.5, op=1.0):
        sq = facet_squares(4, k)
        sq.sort(key=lambda f: np.mean([self.dep(v) for v in f]), reverse=True)
        g = VGroup(*[poly([self.pt(v) for v in f], color, fill) for f in sq])
        g.add(*[glow_line(self.pt(a), self.pt(b), color, w, op=op) for a, b in facet_edges(4, k)])
        return g

    def solid_slab(self, s, color, op=0.95, w=2.2, k=3):
        """The slice {x_k = s, others in [0, s]} as a solid cube of side s."""
        others = [i for i in range(4) if i != k]
        pts = []
        for v3 in verts(3):
            v = np.zeros(4)
            v[k] = s
            for i, c in zip(others, v3):
                v[i] = c * s
            pts.append(self.p3(v))
        return solid(self.view, pts, color, op=op, w=w)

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
