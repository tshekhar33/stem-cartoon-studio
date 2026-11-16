"""The Grid Machine: series kit. A matrix warps a sheet of graph paper; basis arrows, the unit square's area
(the determinant), lines and their intersections. Reuses Odds That Lie's kit (Pip, captions, Facebook gates)."""
import sys
from pathlib import Path
import numpy as np
from manim import *

KIT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(KIT_DIR)); sys.path.insert(0, str(KIT_DIR.parent / 'odds_that_lie')); sys.path.insert(0, str(KIT_DIR.parent / 'chasing_pi'))
from oddskit import *  # noqa: E402,F403

SERIES = 'THE GRID MACHINE'
IHAT, JHAT, SHEET = CORAL, '#2E7FC1', '#5DA9C9'      # basis arrows and the warped sheet's lines


def grid_tag(n, total=7):
    t = Text(f'{SERIES}  ·  {n}/{total}', font='Inter', weight=BOLD, font_size=22, color=INK)
    box = RoundedRectangle(corner_radius=.16, width=t.width + .45, height=t.height + .28, stroke_width=0).set_fill(YELLOW, .9)
    return VGroup(box, t).move_to([3.15 - (t.width + .45) / 2, -3.72, 0])


def lerp_m(M, u):
    """Matrix at fraction u of the way from the identity to M (straight-line interpolation of entries)."""
    return np.eye(2) + (np.array(M, float) - np.eye(2)) * u


def sheet(M, origin=(0., 0.), unit=1., extent=14, color=SHEET, width=3., axis_w=6., clip=None):
    """The warped grid: every line x = k and y = k mapped by M (lines stay lines), around origin, `unit` scene units per grid step."""
    M = np.array(M, float); O = np.array(origin, float); g = VGroup()
    def P(x, y): v = M @ np.array([x, y]) * unit + O; return np.array([v[0], v[1], 0.])
    for k in range(-extent, extent + 1):
        ax = k == 0
        for a, b in (((k, -extent), (k, extent)), ((-extent, k), (extent, k))):
            g.add(Line(P(*a), P(*b), color=INK if ax else color, stroke_width=axis_w if ax else width).set_opacity(.9 if ax else .75))
    return g


def basis(M, origin=(0., 0.), unit=1., sw=9):
    M = np.array(M, float); O = np.array([*origin, 0.])
    i = M @ np.array([1., 0.]) * unit; j = M @ np.array([0., 1.]) * unit
    mk = lambda v, c: Arrow(O, O + np.array([*v, 0.]), buff=0, color=c, stroke_width=sw, max_tip_length_to_length_ratio=.25, max_stroke_width_to_length_ratio=20)
    return VGroup(mk(i, IHAT), mk(j, JHAT))


def unit_area(M, origin=(0., 0.), unit=1., color=YELLOW, op=.55):
    M = np.array(M, float); O = np.array(origin, float)
    pts = [M @ np.array(p, float) * unit + O for p in ((0, 0), (1, 0), (1, 1), (0, 1))]
    return Polygon(*[[x, y, 0] for x, y in pts], stroke_width=4, color='#B9861A').set_fill(color, op)


def det(M): M = np.array(M, float); return M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0]


def matrix_tex(M, size=56, color=INK):
    fmt = lambda v: (str(int(v)) if float(v).is_integer() else f'{v:g}')
    rows = r' \\ '.join(' & '.join(fmt(v) for v in r) for r in np.array(M, float))
    return MathTex(r'\begin{bmatrix}' + rows + r'\end{bmatrix}', font_size=size, color=color)


class Machine:
    """The Grid Machine: a box with a matrix window and a lever. lever(t) in [0, 1]: 0 up, 1 pulled down."""
    def __init__(self, center=(-.9, -1.75), w=1.9, h=1.45):
        self.c, self.w, self.h = np.array([*center, 0.]), w, h

    def pivot(self): return self.c + np.array([-self.w / 2 - .05, self.h / 2 - .25, 0])     # the lever is on the left, Pip's side

    def knob(self, u):
        a = np.pi / 2 + .25 + u * 1.25; L = .9                       # up and slightly back, pulled down toward Pip
        return self.pivot() + L * np.array([np.cos(a), np.sin(a), 0])

    def mob(self, M, u=0., glow=0.):
        c, w, h = self.c, self.w, self.h
        body = RoundedRectangle(corner_radius=.18, width=w, height=h, color=INK, stroke_width=6).set_fill('#E6DFCF', 1).move_to(c)
        win = RoundedRectangle(corner_radius=.1, width=w - .36, height=h - .42, color=INK, stroke_width=4).set_fill('#FFFDF7', 1).move_to(c + DOWN * .06)
        key = str(np.array(M, float).tolist())
        if getattr(self, '_mt_key', None) != key:
            mt = matrix_tex(M, 46)
            if mt.width > w - .5: mt.scale_to_fit_width(w - .5)
            if mt.height > h - .55: mt.scale_to_fit_height(h - .55)
            self._mt, self._mt_key = mt.move_to(win), key
        mt = self._mt.copy()
        bolts = VGroup(*[Dot(c + np.array([sx * (w / 2 - .12), sy * (h / 2 - .12), 0]), radius=.04, color=INK) for sx in (-1, 1) for sy in (-1, 1)])
        label = Text('GRID MACHINE', font='Inter', weight=BOLD, font_size=16, color=INK).move_to(c + UP * (h / 2 - .12))
        pv = self.pivot(); kb = self.knob(u)
        lever = VGroup(Line(pv, kb, color=INK, stroke_width=9), Circle(radius=.13, stroke_width=4, color=INK).set_fill(CORAL, 1).move_to(kb),
                       Dot(pv, radius=.07, color=INK))
        lamp = Circle(radius=.09, stroke_width=3, color=INK).set_fill(interpolate_color(ManimColor('#9FB3C8'), ManimColor(YELLOW), glow), 1).move_to(c + np.array([-w / 2 + .2, h / 2 - .12, 0]))
        return VGroup(body, win, mt, bolts, label, lamp, lever)


# ---------------------------------------------------------------- a graph-paper panel that pans and warps (Class 10's lines live on it)
BLUE = JHAT
PANEL_FILL, PANEL_GRID, PANEL_AXIS = '#FFFDF7', '#BFD3DF', '#7F93A6'


def redraw(f):
    """Like always_redraw, but swaps in the new picture instead of become() (which deep-copies to align submobjects:
    very slow when the number of lines changes from frame to frame).
    Starts empty on purpose: Scene.play lists the moving family members once, before the first update, and keeps
    drawing that list; a first picture added here would stay on screen as a ghost for the whole wait."""
    g = VGroup()
    def upd(m): m.submobjects = [f()]
    g.add_updater(upd)
    return g


def clamp(u, a=0., b=1.): return float(min(b, max(a, u)))


def env(t, a, b, fi=.25, fo=.25):
    """Opacity envelope: 0 before a, ramps to 1 over fi, holds until b, ramps to 0 over fo."""
    if t < a or t > b + fo: return 0.
    up = 1. if fi <= 0 else clamp((t - a) / fi)
    return up if t <= b else up * (1 - clamp((t - b) / fo))


def popk(t, a, d=.3): return .6 + .4 * ease_back(clamp((t - a) / d))


def faded(m, o):
    """A copy with every fill and stroke opacity scaled by o (keeps translucent boxes translucent)."""
    c = m.copy()
    if o >= .999: return c
    for sm in c.family_members_with_points():
        sm.set_fill(opacity=sm.get_fill_opacity() * o); sm.set_stroke(opacity=sm.get_stroke_opacity() * o)
        sm.set_stroke(opacity=sm.get_stroke_opacity(background=True) * o, background=True)
    return c


def clip_seg(p, q, x0, x1, y0, y1):
    """Liang-Barsky: the part of segment pq inside the box, or None."""
    dx, dy = q[0] - p[0], q[1] - p[1]; t0, t1 = 0., 1.
    for pp, qq in ((-dx, p[0] - x0), (dx, x1 - p[0]), (-dy, p[1] - y0), (dy, y1 - p[1])):
        if abs(pp) < 1e-12:
            if qq < 0: return None
        else:
            r = qq / pp
            if pp < 0: t0 = max(t0, r)
            else: t1 = min(t1, r)
    if t0 >= t1: return None
    return (p[0] + t0 * dx, p[1] + t0 * dy), (p[0] + t1 * dx, p[1] + t1 * dy)


class Panel:
    """A sheet of graph paper on the desk. Graph point p shows at anchor + unit * (p - cam); L warps the sheet about the anchor."""
    def __init__(self, x0=-4.2, x1=4.2, y0=-2.42, y1=4.38, anchor=(0., .5), unit=.62, pad=.05):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1; self.A = np.array(anchor, float); self.U = unit; self.pad = pad

    def S(self, p, cam, L=None):
        q = self.U * (np.array(p, float) - np.array(cam, float))
        if L is not None: q = np.array(L, float) @ q
        return self.A + q

    def P3(self, p, cam, L=None): s = self.S(p, cam, L); return np.array([s[0], s[1], 0.])

    def box(self):
        w, h = self.x1 - self.x0, self.y1 - self.y0; c = [(self.x0 + self.x1) / 2, (self.y0 + self.y1) / 2, 0]
        shadow = RoundedRectangle(corner_radius=.22, width=w, height=h, stroke_width=0).set_fill(INK, .1).move_to(c).shift(DOWN * .08 + RIGHT * .06)
        sheet_ = RoundedRectangle(corner_radius=.22, width=w, height=h, color=INK, stroke_width=5).set_fill(PANEL_FILL, 1).move_to(c)
        return VGroup(shadow, sheet_)

    def _clip(self, a, b):
        p = self.pad; return clip_seg(a, b, self.x0 + p, self.x1 - p, self.y0 + p, self.y1 - p)

    def seg(self, a, b, color, sw, op=1.):
        r = self._clip(a, b)
        if r is None: return None
        return Line([*r[0], 0], [*r[1], 0], color=color, stroke_width=sw).set_opacity(op)

    def grid(self, cam, op=1., L=None, col=None, axis_col=None, sw=2.2, axis_sw=4.):
        col = col or PANEL_GRID; axis_col = axis_col or PANEL_AXIS
        g = VGroup(); cam = np.array(cam, float)
        sv = 1. if L is None else max(.22, np.linalg.svd(np.array(L, float), compute_uv=False)[-1])
        hx = ((self.x1 - self.x0) / 2 + abs(self.A[0] - (self.x0 + self.x1) / 2)) / self.U / sv + 2
        hy = ((self.y1 - self.y0) / 2 + abs(self.A[1] - (self.y0 + self.y1) / 2)) / self.U / sv + 2
        R = max(hx, hy) * 1.6
        for k in range(int(np.floor(cam[0] - hx)), int(np.ceil(cam[0] + hx)) + 1):
            ax = k == 0
            m = self.seg(self.S((k, cam[1] - R), cam, L), self.S((k, cam[1] + R), cam, L), axis_col if ax else col, axis_sw if ax else sw, op)
            if m: g.add(m)
        for k in range(int(np.floor(cam[1] - hy)), int(np.ceil(cam[1] + hy)) + 1):
            ax = k == 0
            m = self.seg(self.S((cam[0] - R, k), cam, L), self.S((cam[0] + R, k), cam, L), axis_col if ax else col, axis_sw if ax else sw, op)
            if m: g.add(m)
        return g

    def line(self, a, b, c, cam, color, sw=8, op=1., L=None, shift=(0., 0.)):
        """The graph line a x + b y = c (clipped to the sheet); shift moves it on screen (for entrances)."""
        cam = np.array(cam, float); n = np.array([a, b], float); d = np.array([b, -a], float) / np.linalg.norm(n)
        p0 = cam + (c - n @ cam) / (n @ n) * n; R = 60.
        s0 = self.S(p0 - R * d, cam, L) + np.array(shift); s1 = self.S(p0 + R * d, cam, L) + np.array(shift)
        m = self.seg(s0, s1, color, sw, op)
        return m if m is not None else VGroup()

    def y_at(self, a, b, c, cam, sx):
        """Screen y of the line a x + b y = c at screen x sx (no warp)."""
        gx = cam[0] + (sx - self.A[0]) / self.U; gy = (c - a * gx) / b
        return self.A[1] + self.U * (gy - cam[1])


def chip(s, fill, fc='#FFFDF7', size=34, pad=(.36, .2)):
    t = Text(s, font='Inter', weight=BOLD, font_size=size, color=fc)
    box = RoundedRectangle(corner_radius=.18, width=t.width + 2 * pad[0], height=t.height + 2 * pad[1], stroke_width=0).set_fill(fill, 1)
    return VGroup(box, t.move_to(box))


def tag_box(s, color, size=34):
    t = Text(s, font='Inter', weight=BOLD, font_size=size, color=color)
    box = RoundedRectangle(corner_radius=.14, width=t.width + .3, height=t.height + .2, color=color, stroke_width=4).set_fill('#FFFDF7', 1)
    return VGroup(box, t.move_to(box))


def ruler(x, ya, yb, color, label=None, k=1.):
    """A vertical dimension line from ya to yb at x, drawn to fraction k, with its label boxed in the middle."""
    yb_ = ya + (yb - ya) * k; g = VGroup()
    if abs(yb_ - ya) > .02:
        g.add(DoubleArrow([x, ya, 0], [x, yb_, 0], buff=0, color=color, stroke_width=6, tip_length=.16, max_tip_length_to_length_ratio=.35))
    if label is not None and k > .98: g.add(label.copy().move_to([x, (ya + yb) / 2, 0]))
    return g


def pin_mob(p, color=BLUE, s=1.):
    p = np.array([p[0], p[1], 0.]); r = .17 * s
    head_ = Circle(radius=r, stroke_width=4, color=INK).set_fill(color, 1).move_to(p + UP * .42 * s)
    tip = Polygon(p, p + UP * .42 * s + LEFT * r * .8, p + UP * .42 * s + RIGHT * r * .8, stroke_width=4, color=INK).set_fill(color, 1)
    return VGroup(tip, head_, Dot(p + UP * .42 * s, radius=.055 * s, color='#FFFDF7'))


def binoculars(c, ang, s=1.):
    """Side-on binoculars: two barrels pointing along ang (radians), eyepieces at c."""
    g = VGroup(); d = np.array([np.cos(ang), np.sin(ang), 0]); n = np.array([-np.sin(ang), np.cos(ang), 0]); c = np.array([c[0], c[1], 0.])
    for off, col in ((.07, '#5E6E86'), (-.03, INK)):
        b = RoundedRectangle(corner_radius=.05 * s, width=.46 * s, height=.17 * s, stroke_width=0).set_fill(col, 1)
        b.rotate(ang).move_to(c + d * .25 * s + n * off * s); g.add(b)
        lens = Ellipse(width=.07 * s, height=.15 * s, stroke_width=0).set_fill('#9FD3E6', 1).rotate(ang).move_to(c + d * .47 * s + n * off * s); g.add(lens)
    return g


_COUNTER = {}


def counter_mob(x):
    s = f'{int(round(x)):,}'.replace('-', '−')
    if s in _COUNTER: return _COUNTER[s].copy()
    t = Text(f'x = {s}', font='Inter', weight=BOLD, font_size=34, color=INK)
    box = RoundedRectangle(corner_radius=.16, width=max(t.width + .4, 1.9), height=t.height + .26, color=INK, stroke_width=4).set_fill(YELLOW, 1)
    _COUNTER[s] = VGroup(box, t.move_to(box)); return _COUNTER[s].copy()


def grid_card(w=1.54, h=1.03, vals=None, color=INK, size=40, fill='#FFFDF7', q=True):
    """The 2x2 coefficient grid: empty (with ?) or filled. vals: [[a, b], [c, d]], each row may carry its own color."""
    box = RoundedRectangle(corner_radius=.1, width=w, height=h, color=INK, stroke_width=4).set_fill(fill, 1)
    lines_ = VGroup(Line([0, -h / 2 + .08, 0], [0, h / 2 - .08, 0], color=INK, stroke_width=2.5).set_opacity(.5),
                    Line([-w / 2 + .08, 0, 0], [w / 2 - .08, 0, 0], color=INK, stroke_width=2.5).set_opacity(.5))
    g = VGroup(box, lines_); cells = VGroup()
    for i in range(2):
        for j in range(2):
            pos = [(j - .5) * w / 2, (.5 - i) * h / 2, 0]
            if vals is None:
                if q: cells.add(Text('?', font='Inter', weight=BOLD, font_size=size, color=INK).set_opacity(.35).move_to(pos))
            else:
                col = vals[i][2] if len(vals[i]) > 2 else color
                cells.add(MathTex(str(vals[i][j]), font_size=size, color=col).move_to(pos))
    return VGroup(g, cells)


def next_chip(s):
    return chip(s, CORAL, size=30, pad=(.32, .18))


class GridScene(OddsScene):
    """OddsScene with captions on every line (the hook line is captioned too: its words are not the headline's)."""
    def setup_grid(self, here, yaw=0.):
        self.drift = []; self.always_update_mobjects = True; self.here = here
        self.TL, self.WT, self.LINE = load_audio(here); self.w = make_w(self.WT); self.TOTAL = self.TL['duration'] + self.TAIL
        self.add(paper())
        self.caps = captions(self, caption_chunks(self.WT, self.LINE, [l['id'] for l in self.TL['lines']], phrases=self.PHRASES))
        self.tag = grid_tag(self.EP)
        self.pip = Pip(lambda: self.renderer.time, x=self.PIP_X, floor=self.FLOOR, scale=self.PIP_SCALE, yaw=yaw,
                       env=voice_envelope(here / 'audio' / 'narration.wav'),
                       beats=stress_beats(self.WT, [l['id'] for l in self.TL['lines']]))
        for l in self.TL['lines']: self.pip.talking(l['start'] - .04, l['end'] + .06)
        self.pipm = redraw(lambda: self.pip.draw(self.renderer.time)) if not TEXT_ONLY else VGroup()

    def get_moving_and_static_mobjects(self, animations):
        """Moving = top-level mobjects (from the first one with updaters), not their flattened families: Manim keeps
        the list from the start of a play, and redraw() swaps in new children every frame, so a flattened list would
        keep drawing the first picture as a ghost. Each frame re-reads the families of these top-level mobjects."""
        from manim.utils.family import extract_mobject_family_members
        tops = list(self.mobjects) + [m for m in self.foreground_mobjects if m not in self.mobjects]
        i = next((k for k, m in enumerate(tops) if m.get_family_updaters() or m in self.foreground_mobjects), len(tops))
        return tops[i:], extract_mobject_family_members(tops[:i], only_those_with_points=True)

    def run(self, end):
        """Play to the end, or (GRID_STILLS=t1,t2,...) render one frame at each listed time, for quick layout checks."""
        import os
        st = os.environ.get('GRID_STILLS')
        if not st:
            self.wait(end); return
        for x in st.split(','):
            self.renderer.time = float(x); self.wait(1 / config.frame_rate)


def btex(s, size=56, color=INK, w=1.1):
    """MathTex with a little stroke so it reads at phone size."""
    m = MathTex(s, font_size=size, color=color) if isinstance(s, str) else MathTex(*s, font_size=size, color=color)
    return m.set_stroke(color, w)


def btext(s, size=60, color=INK, t2c=None):
    return Text(s, font='Inter', weight=BOLD, font_size=size, color=color, t2c=t2c or {})
