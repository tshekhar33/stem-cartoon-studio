"""Convex solids (boxes and transformed boxes), Lambert lighting, painter-sorted faces drawn with skia."""
import numpy as np
import skia
from dataclasses import dataclass, field

LIGHT = np.array([-0.30, 0.88, 0.50]); LIGHT = LIGHT / np.linalg.norm(LIGHT)      # toward the key light
FILL = np.array([0.90, 0.20, -0.20]); FILL = FILL / np.linalg.norm(FILL)           # weak rim from the right

_BOX_FACES = [(0, 2, 6, 4), (1, 3, 7, 5), (0, 1, 5, 4), (2, 3, 7, 6), (0, 1, 3, 2), (4, 5, 7, 6)]

class Solid:
    def __init__(self, verts, faces=_BOX_FACES, sid=""):
        self.v = np.asarray(verts, float); self.faces = faces; self.id = sid
    @staticmethod
    def box(lo, hi, sid=""):
        lo, hi = np.asarray(lo, float), np.asarray(hi, float)
        v = np.array([[hi[0] if i & 1 else lo[0], hi[1] if i & 2 else lo[1], hi[2] if i & 4 else lo[2]] for i in range(8)])
        return Solid(v, sid=sid)
    @property
    def center(self): return self.v.mean(0)
    def transformed(self, R=None, T=None, pivot=None):
        v = self.v.copy()
        if R is not None:
            p = self.center if pivot is None else np.asarray(pivot, float)
            v = (v - p) @ np.asarray(R).T + p
        if T is not None: v = v + np.asarray(T, float)
        return Solid(v, self.faces, self.id)
    def face_geom(self, fi):
        q = self.v[list(self.faces[fi])]
        c = q.mean(0)
        n = np.cross(q[1] - q[0], q[3] - q[0])
        nn = np.linalg.norm(n)
        n = n / nn if nn > 1e-12 else n
        if np.dot(n, c - self.center) < 0: n = -n
        return q, c, n

def rot_x(a):
    c, s = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def rot_y(a):
    c, s = np.cos(a), np.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rot_z(a):
    c, s = np.cos(a), np.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])

@dataclass
class Style:
    light: tuple = (0.93, 0.90, 0.97)          # colour at full key light
    dark: tuple = (0.27, 0.22, 0.40)           # colour in shadow
    alpha: float = 1.0
    edge: tuple = (1.0, 1.0, 1.0)
    edge_a: float = 0.35
    edge_w: float = 1.4
    glow: float = 0.0                          # emissive strength into the glow pass
    glow_rgb: tuple = (0.85, 0.96, 0.24)
    cull: bool = True
    dash: tuple = None
    gamma: float = 1.0
    dim: float = 0.0                           # spotlight isolation: mix faces toward the void
    only: tuple = None                         # draw only these face indices
    inner: float = 0.0                         # inner edge glow (luminous panel look)
    fade_tiny: bool = False                    # fade parts out as their shortest screen edge drops below ~3 px

PORCELAIN = Style()
ACCENT_LIGHT, ACCENT_DARK = (0.96, 1.0, 0.52), (0.38, 0.50, 0.05)
def accent_style(alpha=0.78, glow=0.8, edge_a=0.9, edge_w=1.6, inner=0.0):
    return Style(light=ACCENT_LIGHT, dark=ACCENT_DARK, alpha=alpha, edge=(0.96, 1.0, 0.70), edge_a=edge_a,
                 edge_w=edge_w, glow=glow, cull=True, gamma=1.15, inner=inner)
GHOST_BONE = (0.96, 0.93, 0.89)
def ghost_style(alpha=0.28, edge_a=0.75):
    return Style(light=(0.80, 0.78, 0.86), dark=(0.45, 0.42, 0.55), alpha=alpha, edge=GHOST_BONE, edge_a=edge_a,
                 edge_w=1.4, cull=False, dash=(7, 6))

def clamp_(x):
    return 0.0 if x < 0 else 1.0 if x > 1 else x

def _shade(n):
    k = max(0.0, float(np.dot(n, LIGHT))) + 0.10 * max(0.0, float(np.dot(n, FILL)))
    return min(1.0, 0.09 + 0.91 * k)

def _mix(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))

def _path(pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    p.close(); return p

def project_solid(cam, solid):
    return cam.project(solid.v)

DIMC = (0.09, 0.06, 0.14)

def draw_solid(ctx, cam, solid, st, mirror=False, alpha_mul=1.0):
    """Draw a solid; returns projected vertices (for anchoring labels to real geometry)."""
    sv = solid.v.copy()
    if mirror: sv[:, 1] = -sv[:, 1]
    work = Solid(sv, solid.faces, solid.id)
    P, Z = cam.project(work.v)
    order = []
    for fi in range(len(work.faces)):
        if st.only is not None and fi not in st.only: continue
        q, c, n = work.face_geom(fi)
        if st.cull and not cam.facing(n, c): continue
        d = float(np.linalg.norm(cam.pos - c))
        order.append((d, fi, n))
    order.sort(key=lambda x: -x[0])
    a_all = st.alpha * alpha_mul
    if st.fade_tiny:
        ed = [(0, 1), (2, 3), (4, 5), (6, 7), (0, 2), (1, 3), (4, 6), (5, 7), (0, 4), (1, 5), (2, 6), (3, 7)]
        mn = min(float(np.linalg.norm(P[i] - P[j])) for i, j in ed)
        a_all *= clamp_(mn / 3.0)
    if a_all <= 0.002: return P
    for d, fi, n in order:
        idx = list(work.faces[fi])
        pts = [tuple(P[i]) for i in idx]
        sh = _shade(n) ** st.gamma
        base = _mix(st.dark, st.light, sh)
        if st.dim > 0: base = _mix(base, DIMC, st.dim)
        c0 = tuple(min(1.0, x * 1.07) for x in base); c1 = tuple(x * 0.88 for x in base)
        path = _path(pts)
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        shader = skia.GradientShader.MakeLinear([(min(xs), min(ys)), (max(xs), max(ys))],
                                                [skia.Color4f(*c0, 1), skia.Color4f(*c1, 1)], [0, 1])
        fp = skia.Paint(AntiAlias=True, Shader=shader); fp.setAlphaf(a_all)
        ctx.c.drawPath(path, fp)
        if st.inner > 0:
            ctx.c.save(); ctx.c.clipPath(path, doAntiAlias=True)
            ip = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=26,
                            Color=skia.Color4f(*st.glow_rgb, 1), ImageFilter=skia.ImageFilters.Blur(9, 9))
            ip.setAlphaf(min(1.0, st.inner * a_all)); ctx.c.drawPath(path, ip); ctx.c.restore()
        if st.edge_a > 0 and st.edge_w > 0:
            ep = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=st.edge_w,
                            StrokeJoin=skia.Paint.kRound_Join, Color=skia.Color4f(*st.edge, 1))
            ep.setAlphaf(min(1.0, st.edge_a * (a_all if a_all < 1 else 1.0) * (0.55 + 0.45 * sh) * (1.0 - 0.65 * st.dim)))
            if st.dash: ep.setPathEffect(skia.DashPathEffect.Make(list(st.dash), 0))
            ctx.c.drawPath(path, ep)
        if st.glow > 0:
            gp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(2.0, st.edge_w * 1.8),
                            StrokeJoin=skia.Paint.kRound_Join, Color=skia.Color4f(*st.glow_rgb, 1))
            gp.setAlphaf(min(1.0, st.glow * a_all))
            ctx.g.drawPath(path, gp)
            fg = skia.Paint(AntiAlias=True, Color=skia.Color4f(*st.glow_rgb, 1)); fg.setAlphaf(min(1.0, st.glow * 0.045 * a_all))
            ctx.g.drawPath(path, fg)
    return P
