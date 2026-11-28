"""Infinite ink, v2: the owner's Antigravity Short in its ORIGINAL style, with smoother, more dynamic animation only.

Kept from the original, measured from its 1080x1920 frames: the narration (unmodified, 77.0 s,
audio/source/antigravity_vo.wav); the beats; the navy plane (#080C19) centred on screen with full-screen axes, a faint
1/8-unit grid and serif tick labels (Caladea, the metric twin of the original's Cambria-style face); the [-1,1]^2 box
(782 px, origin 0.35 above centre; 0.35 below centre for the ladder; 2.725 units at the puzzles); the #40BDF1 curve with
its 5 px line; the dashed walls (pink for x, green for x^2); the formula and status line on their dark plates; the pink
bounce arrows and "step ~ 1/n" tag; the "?" circle; the puzzle text; the captions' wording, font, pill and place.
Changed (animation only): 60 fps instead of 15; smooth continuous zooms with live tick labels instead of jumps; the
zigzags keep streaming while deep in the zoom; the tracing dot glides with a short trail; the arrows step inward as the
bounces shrink; smooth morphs between the curves; sin(1/x) shown in the box on its line; p sweeps on "what exponent p
flips"; text writes in; a gentle camera breathe so no shot is frozen. No new graphics, colours or sound effects.
Kept correct: x sin(1/x) is drawn even (the original drew |x| sin(1/x) under that label).

Proof:  manim -r 540,960 --fps 30 --disable_caching scene_v2.py InfiniteInkV2
Master: manim -r 1080,1920 --fps 60 --disable_caching scene_v2.py InfiniteInkV2
"""
from manim import *
import sys, json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'grid_machine'))
from gridkit import redraw, clamp, env, faded, GridScene  # noqa: E402
from stickman import smooth, ease, bump  # noqa: E402

config.frame_height = 16; config.frame_width = 9
# Colours, sizes and positions are measured from the original's 1080x1920 frames (120 px per scene unit).
BG, BOXF, BOXE, AXIS, TICK = '#080C19', '#08111E', '#8E95A1', '#A7ABB8', '#9AA4BC'
GRIDM, GRIDN, PANEL, PILL, PILLE = '#101828', '#0B0F1C', '#080F1D', '#0A1222', '#26324A'
CURVE, PINKS, GREENS, TXT = '#40BDF1', '#D26F83', '#43B89A', '#F8FAFF'
FONT, TICK_FS, CAP_FS, CAP_MAX = 'Caladea', 23, 26, 7.39   # Caladea: metric twin of the original's Cambria-style serif
U0 = 3.258                                                # [-1,1] box = 782 px
O_BOX, O_LAD, O_PUZ, U_PUZ = np.array([0, .354]), np.array([0, -.346]), np.array([0, -1.346]), 2.725
CAPS = [('h1', 'Would tracing this curve take infinite ink?'),
        ('s1', "It's x sin(1/x), trapped inside a 2×2 box."),
        ('z1', "Let's zoom in on the center."),
        ('z2', 'Closer... and closer... 1,000,000× closer.'),
        ('z3', 'Even this deep, it keeps bouncing wall to wall.'),
        ('z4', 'Each bounce shrinks like 1/n—total length explodes to ∞.'),
        ('p1', 'What if we pinch the walls tighter with x² sin(1/x)?'),
        ('p2', 'Zoom in again... 10,000×... 1,000,000× closer.'),
        ('p3', 'It looks totally flat.'),
        ('p4', 'Wait—could microscopic wiggles still make it infinite?'),
        ('p5', 'Actually, no—the whole curve has finite length.'),
        ('l1', 'sin(1/x) shatters at 0 and runs forever.'),
        ('l2', 'x sin(1/x) connects at 0—yet still takes infinite ink.'),
        ('l3', 'Raise it to x², and the length locks down to finite.'),
        ('q0', 'That leaves two puzzles.'),
        ('q1', '1. In |x|ᵖ sin(1/x), what exponent p flips infinite to finite?'),
        ('q2', '2. Does finite length inside this box guarantee a tangent at 0?')]


def tick_label(v, step):
    """('0.5', None) or ('1.5×10', '-6'), as the original writes them."""
    if abs(v) < step * 1e-6: return '0', None
    if step >= .01: return f'{v:.4f}'.rstrip('0').rstrip('.'), None
    e = int(np.floor(np.log10(abs(v)) + 1e-9)); m = v / 10 ** e
    return f'{m:.1f}'.rstrip('0').rstrip('.') + '×10', str(e)


class InfiniteInkV2(GridScene):
    TAIL = .3

    def construct(self):
        self.drift = []; self.always_update_mobjects = True
        T = lambda: self.renderer.time
        A = json.loads((HERE / 'audio' / 'alignment.json').read_text())      # word times on the ORIGINAL clock
        span = {}
        for lid, wd, s, e in A:
            span.setdefault(lid, [s, e]); span[lid][1] = e
        def w(lid, word, n=1):
            hits = [s for l_, wd, s, e in A if l_ == lid and wd.lower().strip(".,?!:;'…") == word]
            return hits[n - 1]
        END = 77.0 + self.TAIL
        self.add(Rectangle(width=9.4, height=16.4, stroke_width=0).set_fill(BG, 1))

        # ------------------------------------------------ word clock (original audio)
        tS1, tBox = span['s1'][0], w('s1', 'box'); tZoom = w('z1', 'zoom')
        tC1, tC2, tC3 = w('z2', 'closer'), w('z2', 'closer', 2), w('z2', 'closer', 3)
        tZ3, tZ4, tHarm = span['z3'][0], span['z4'][0], w('z4', 'harmonic')
        tP1, tPinch, tSq = span['p1'][0], w('p1', 'pinch'), w('p1', 'squared')
        tP2, tTen, tClose2 = span['p2'][0], w('p2', 'ten'), w('p2', 'closer')
        tP3, tP4, tCould, tP5, tNo = span['p3'][0], span['p4'][0], w('p4', 'could'), span['p5'][0], w('p5', 'no')
        tL1, tL2, tL3, tQ0, tQ1, tQ2 = span['l1'][0], span['l2'][0], span['l3'][0], span['q0'][0], span['q1'][0], span['q2'][0]
        tTight, tAbs, tWhat = w('p1', 'tighter'), w('q1', 'absolute'), w('q1', 'what')

        # ------------------------------------------------ the camera: zoom (log10), plane origin/unit, a gentle breathe
        def logz(t):
            keys = [(-1, 0.), (tZoom - .3, 0.), (tC1, -1.1), (tC2 + .3, -3.), (tC3 + .5, -6.), (tP1 - .2, -6.25),
                    (tP1 + 1.7, 0.), (tP2 - .2, 0.), (tTen + .6, -4.), (tClose2 + .4, -6.), (tL1 - .2, -6.6), (tL1 + .9, 0.)]
            for (a, va), (b, vb) in zip(keys, keys[1:]):
                if t < b:
                    k = (t - a) / max(1e-6, b - a)
                    return va + (vb - va) * (k if (vb < va and abs(vb - va) < .7) else smooth(clamp(k)))
            return 0.
        def plane(t):
            """Box view: the original's origin and unit. Zoomed in, the origin glides to the frame centre, as in the original."""
            z = 10 ** logz(t); Ob, U = O_BOX.copy(), U0
            k1 = smooth(clamp((t - tL1 + .3) / .6)); Ob = Ob + (O_LAD - Ob) * k1                  # the ladder box sits lower
            k2 = smooth(clamp((t - tQ0 + .8) / 1.)); Ob = Ob + (O_PUZ - Ob) * k2; U = U + (U_PUZ - U) * k2
            U *= 1 + .015 * np.sin(TAU * t / 13.)                                                     # never a frozen shot
            return Ob * min(1., z) ** 1.5, U, z
        def S(x, y, O, U, z): return np.array([O[0] + U * x / z, O[1] + U * y / z, 0.])

        # ------------------------------------------------ the function on screen: exponent p and the left-half sign
        def shape(t):
            """(p, left_sign) with left_sign -1 for x sin(1/x) (even), +1 for the odd ones."""
            if t < tPinch: return 1., -1.
            if t < tL1: k = smooth(clamp((t - tPinch) / 1.6)); return 1 + k, -1 + 2 * k
            if t < tL2: k = smooth(clamp((t - tL1 - .3) / 1.)); return 2 - 2 * k, 1.
            if t < tL3: k = smooth(clamp((t - tL2) / 1.)); return k, 1 - 2 * k
            if t < tQ0: k = smooth(clamp((t - tL3) / 1.)); return 1 + k, -1 + 2 * k
            # the puzzles plot |x|^p sin(1/x) (odd for every p): p = 1 at "two puzzles", 2 from "absolute value", as in
            # the original; on "what exact exponent p flips" p sweeps 2 -> 1 -> 2 so the question is seen, then settles at 2
            p = 2 - smooth(clamp((t - tQ0) / .8)) + smooth(clamp((t - tAbs - .3) / 1.2))
            k = clamp((t - tWhat - .1) / 3.3); p -= .5 * (1 - np.cos(TAU * k)) if 0 < k < 1 else 0.
            return p, 1.

        # ------------------------------------------------ backdrop: faint grid, axes, tick labels (live while zooming)
        lab_cache = {}
        def lab(key):
            """A tick label in the original's serif: '0.5', or '1.5×10' with a raised exponent."""
            if key not in lab_cache:
                base, e = key; m = Text(base, font=FONT, font_size=TICK_FS, color=TICK)
                if e is not None:
                    sup = Text(e, font=FONT, font_size=TICK_FS * .62, color=TICK)
                    sup.next_to(m, RIGHT, buff=.015).align_to(m, UP).shift(UP * .07); m = VGroup(m, sup)
                lab_cache[key] = m
            return lab_cache[key].copy()
        def nice(x):
            e = np.floor(np.log10(x)); f = x / 10 ** e
            return (1 if f < 1.5 else 2 if f < 3 else 5 if f < 7.5 else 10) * 10 ** e
        def axes_m():
            t = T(); O, U, z = plane(t); g = VGroup(); sx = z / U                                   # math units per scene unit
            step = nice(.4 * 4.5 * sx)                                                        # 0.5 in the box views, 5e-7 deep: as the original
            for kind in 'xy':
                lo, hi = ((-4.6 - O[0]) * sx, (4.6 - O[0]) * sx) if kind == 'x' else ((-8.2 - O[1]) * sx, (8.2 - O[1]) * sx)
                for k in range(int(np.ceil(4 * lo / step)), int(np.floor(4 * hi / step)) + 1):   # faint grid every step/4, a touch brighter on labels
                    v = k * step / 4; p = S(v, 0, O, U, z) if kind == 'x' else S(0, v, O, U, z); col = GRIDM if k % 4 == 0 else GRIDN
                    if kind == 'x': g.add(Line([p[0], -8.2, 0], [p[0], 8.2, 0], color=col, stroke_width=1))
                    else: g.add(Line([-4.6, p[1], 0], [4.6, p[1], 0], color=col, stroke_width=1))
            labs = VGroup()
            for kind in 'xy':
                lo, hi = ((-4.6 - O[0]) * sx, (4.6 - O[0]) * sx) if kind == 'x' else ((-8.2 - O[1]) * sx, (8.2 - O[1]) * sx)
                for k in range(int(np.ceil(lo / step)), int(np.floor(hi / step)) + 1):
                    if k == 0: continue
                    v = k * step; m = lab(tick_label(v, step))
                    if kind == 'x':
                        p = S(v, 0, O, U, z)
                        if -4.5 + m.width / 2 < p[0] < 4.5 - m.width / 2: labs.add(m.move_to(p + np.array([0, -.27, 0])))
                    else:
                        p = S(0, v, O, U, z)
                        if -7.8 < p[1] < 7.8: labs.add(m.next_to(p, LEFT, buff=.1))
            ao = .5 + .5 * smooth(clamp((t - tS1 + .2) / 1.2))                                 # half bright until the formula arrives, as the original
            g.add(Line([-4.6, O[1], 0], [4.6, O[1], 0], color=AXIS, stroke_width=1.8).set_opacity(ao),
                  Line([O[0], -8.2, 0], [O[0], 8.2, 0], color=AXIS, stroke_width=1.8).set_opacity(ao),
                  faded(labs, ao), lab(('0', None)).set_opacity(ao).move_to([O[0] - .2, O[1] - .27, 0]))
            return g
        def box_m():
            t = T(); O, U, z = plane(t)
            o = clamp((np.log10(z) + 1.6) / .6)                                             # its tint fills the screen early in the zoom, as the original
            if o <= 0: return VGroup()
            return Rectangle(width=2 * U / z, height=2 * U / z, stroke_width=0).set_fill(BOXF, o).move_to(S(0, 0, O, U, z))
        def box_edge():
            t = T(); O, U, z = plane(t)
            o = clamp((np.log10(z) + 1.) / .6)
            if o <= 0: return VGroup()
            return Rectangle(width=2 * U / z, height=2 * U / z, stroke_width=1.8, color=BOXE).set_stroke(opacity=o).move_to(S(0, 0, O, U, z))
        self.add(redraw(box_m), redraw(axes_m), redraw(box_edge))

        # ------------------------------------------------ the box, the walls, the curve
        def curve_pts(p, sgn, side, O, U, z, x_lo=None):
            """Sampled where the wiggles are wider than ~5 px; the rest is drawn as the filled band between the walls."""
            W = z * 1.6; xres = .0455 * np.sqrt(z * 3.04 / U * 1.0)
            out = []
            x_min = max(xres, 1e-14)
            if x_min < W:
                tt = np.arange(1 / W, 1 / x_min, TAU / 22.); xs = 1 / tt
                if x_lo is not None: xs = xs[xs >= x_lo]
                xe = min(1., W); xs = xs[xs < xe - 1e-12]                                # run right to the box edge (or the frame edge when zoomed)
                xs = np.concatenate([np.linspace(xe, xs[0], 8, endpoint=False) if len(xs) else [xe], xs])
                if len(xs) > 1:
                    y = xs ** p * np.sin(1 / (side * xs)) * (sgn if side < 0 else 1.)       # left half: sgn -1 gives the even x sin(1/x)
                    out.append([S(side * a, b, O, U, z) for a, b in zip(xs, y)])
            return out, min(xres, W)
        def band(p, side, O, U, z, xr, op):
            xb = np.linspace(0, xr, 20); top = np.minimum(xb ** p if p > 0 else np.ones_like(xb), 1.)
            pts = [S(side * a, b, O, U, z) for a, b in zip(xb, top)] + [S(side * a, -b, O, U, z) for a, b in zip(xb[::-1], top[::-1])]
            return VGroup(Polygon(*pts).set_fill(CURVE, .9 * op).set_stroke(CURVE, 3, .9 * op),
                          glow_line([S(0, 0, O, U, z), S(side * xr, 0, O, U, z)], op))      # where the band is a hairline: the 5 px line
        def glow_line(pts, op=1.):
            g = VGroup()
            for ww, o in ((12, .1), (7.5, .22), (4.2, 1.)):                                # the original's 5 px line with a soft halo
                g.add(VMobject(stroke_width=ww, color=CURVE).set_points_as_corners(pts).set_stroke(opacity=o * op))
            return g
        def stage():
            t = T(); O, U, z = plane(t); g = VGroup(); p, sg = shape(t); lz = np.log10(z)
            # the box (with the [-1,1] x [-1,1] tag in the opening)
            # walls: y = +-|x|^p, pink for p near 1, green for p near 2 (y = +-1 for sin(1/x))
            if t >= tS1 + .3:
                ow = clamp((t - tS1 - .3) / .5); col = interpolate_color(ManimColor(PINKS), ManimColor(GREENS), clamp(p - 1))
                R = 1 + .6 * clamp(-lz / .5); xs = np.linspace(-R * z, R * z, 121)      # inside the box, like the original
                ow *= 1 - clamp((p - 1.3) / .3) * clamp((-lz - .8) / .6)                  # deep in x^2 the walls lie on the flat curve: hide
                for sgn_ in (1, -1) if ow > .01 else ():
                    pts = np.array([S(a, sgn_ * np.abs(a) ** p if p > 0 else sgn_, O, U, z) for a in xs])
                    L = np.linalg.norm(np.diff(pts, axis=0), axis=1).sum()
                    g.add(DashedVMobject(VMobject().set_points_as_corners(pts), num_dashes=max(4, int(L / .358)), dashed_ratio=.47).set_stroke(col, 2.5, .7 * ow))
            # the curve: exact while the wiggles can be drawn; deep in the x sin(1/x) zoom, a streaming zigzag between the walls
            deep = clamp((-lz - 1.6) / 1.2) if p < 1.3 else 0.
            if deep < 1:
                for side, sgv in ((1, 1.), (-1, sg)):
                    x_lo = None
                    for op_, s_val in (((1., sgv),) if abs(abs(sgv) - 1) < 1e-6 or side > 0 else ((clamp((1 - sgv) / 2), -1.), (clamp((1 + sgv) / 2), 1.))):
                        if op_ <= .01: continue
                        polys, xr = curve_pts(p, s_val, side, O, U, z, x_lo)
                        for pts in polys: g.add(glow_line(pts, op_ * (1 - deep)))
                        if xr > 0: g.add(band(p, side, O, U, z, xr, op_ * (1 - deep)))
            if deep > 0:
                N, Wv = 26, 1.25 * z; ph = (t * 2.2) % 1
                for side in (1, -1):
                    us = np.linspace(0, 1, 900); yy = us * np.sin(TAU * (N * us - ph))
                    pts = [S(side * u * Wv, v * Wv, O, U, z) for u, v in zip(us, yy)]
                    g.add(glow_line(pts, deep))
            return g
        self.add(redraw(stage))

        # ------------------------------------------------ the tracing dot (opening), the bounce arrows, the "?" circle
        def dot_x(t): return -.7 * 10 ** -(1.5 * smooth(clamp(t / 3.0)) ** .9)
        step_tag = VGroup(MathTex(r'\text{step}\sim\frac{1}{n}', font_size=30, color=PINKS))
        step_tag = VGroup(RoundedRectangle(corner_radius=.08, width=step_tag.width + .25, height=step_tag.height + .16, stroke_width=0).set_fill(BG, .9), step_tag[0])
        step_tag[1].move_to(step_tag[0])
        qmark = MathTex('?', font_size=32, color=PINKS)
        def marks():
            t = T(); O, U, z = plane(t); g = VGroup()
            if t < tS1 + .5:                                             # the dot glides toward 0 with a short trail
                o = 1 - clamp((t - tS1) / .5)
                for j in range(10):
                    tj = max(0., t - .03 * j); x = dot_x(tj); P = S(x, x * np.sin(1 / x), O, U, z)
                    g.add(Dot(P, radius=.075 * (1 - j / 14), color=WHITE).set_opacity(o * (1 - j / 10) * (1 if j == 0 else .5)))
            o = env(t, tZ3 + .2, tP1 - .2, .3, .3)                       # pink arrows wall to wall, stepping inward
            if o > 0:
                Wv = 1.6 * z; per = .75; n = int((t - tZ3) / per); k = ((t - tZ3) / per) % 1
                for side in (1, -1):
                    u = .62 * .78 ** (n % 4) - .1 * smooth(clamp(k / .5)) * .78 ** (n % 4)
                    a, b = S(side * u * Wv, -u * Wv, O, U, z), S(side * u * Wv, u * Wv, O, U, z)
                    g.add(DoubleArrow(a, b, buff=0, color=PINKS, stroke_width=5, tip_length=.22, max_tip_length_to_length_ratio=.2).set_opacity(o))
                o2 = o * clamp((t - tZ4) / .3)
                if o2 > 0: g.add(faded(step_tag, o2).move_to(S(0, 0, O, U, z) + np.array([.95, -.05, 0])))
            o = env(t, tP4 + .15, tNo, .3, .35)                          # the red "?" circle at the origin
            if o > 0:
                c = S(0, 0, O, U, z); r = .38 * (1 + .06 * np.sin(t * 5))
                g.add(Circle(radius=r, color=PINKS, stroke_width=2.4).move_to(c).set_stroke(opacity=o), qmark.copy().move_to(c + UP * (.77 + .04 * np.sin(t * 4))).set_opacity(o))
            return g
        self.add(redraw(marks))

        # ------------------------------------------------ top text: formula, status line, the [-1,1]^2 tag, the puzzles
        def panel(m, px=.34, py=.2):
            """The original's dark plate behind top text: hides the grid, axis and curve under the words."""
            return Rectangle(width=m.width + 2 * px, height=m.height + 2 * py, stroke_width=0).set_fill(PANEL, 1).move_to(m)
        def F(s): return MathTex(s, font_size=39, color=TXT).move_to([0, 4.80, 0])
        tHead2 = tTight - .3                                          # the original switches to x^2 on "tighter"
        heads = [(F(r'f(x)=x\sin\left(\frac{1}{x}\right)'), tS1 - .45, tHead2), (F(r'f(x)=x^2\sin\left(\frac{1}{x}\right)'), tHead2, tL1),
                 (F(r'f(x)=\sin\left(\frac{1}{x}\right)'), tL1, tL2), (F(r'f(x)=x\sin\left(\frac{1}{x}\right)'), tL2, tL3),
                 (F(r'f(x)=x^2\sin\left(\frac{1}{x}\right)'), tL3, tQ0)]
        def St(s, col, fs=30.5): return MathTex(s, font_size=fs, color=col).move_to([0, 3.53, 0])
        stats = [(St(r'\sum \frac{1}{n}=\infty\quad\Longrightarrow\quad\text{Length}=\infty', PINKS, 32), tHarm - .3, tP1),
                 (St(r'\sum \frac{1}{n^2}<\infty\quad\Longrightarrow\quad\text{Length}\approx 2.94<\infty', GREENS), tP5, tL1),
                 (St(r'\text{Broken at }0\ \cdot\ \text{Length}=\infty', PINKS), tL1 + .2, tL2),
                 (St(r'\text{Continuous at }0\ \cdot\ \text{Length}=\infty', PINKS), tL2 + .1, tL3),
                 (St(r'\text{Differentiable at }0\ \cdot\ \text{Length}<\infty', GREENS), tL3 + .1, tQ0)]
        heads = [(VGroup(panel(m), m), a, b) for m, a, b in heads]
        stats = [(VGroup(panel(m, .36), m), a, b) for m, a, b in stats]
        boxtag = Text('[-1, 1] × [-1, 1]', font=FONT, font_size=24.4, color=TICK).scale_to_fit_width(1.717)
        q1 = VGroup(MathTex(r'\text{1.\ \ In }|x|^p\sin(1/x)\text{, what exact exponent }', r'p', font_size=30, color=TXT),
                    MathTex(r'\text{flips the curve from infinite to finite length?}', font_size=30, color=TXT)).arrange(DOWN, buff=.065)
        q1[0][1].set_color(PINKS); q1.move_to([0, 4.95, 0])
        q2 = VGroup(MathTex(r'\text{2.\ \ Does }', r'\textbf{finite length}', r'\text{ inside this box}', font_size=30, color=TXT),
                    MathTex(r'\text{always guarantee a }', r'\textbf{tangent}', r'\text{ at }x=0\text{?}', font_size=30, color=TXT)).arrange(DOWN, buff=.065)
        q2[0][1].set_color(GREENS); q2[1][1].set_color(CURVE); q2.move_to([0, 2.60, 0])
        def writein(m, t, a, d=.6):
            """A left-to-right reveal (the original faded text in; this writes it)."""
            k = clamp((t - a) / d)
            if k >= 1: return m.copy()
            c = m.copy(); fam = c.family_members_with_points(); x0, x1 = c.get_left()[0], c.get_right()[0]
            for sm in fam:
                f = clamp((x0 + (x1 - x0) * k * 1.15 - sm.get_center()[0]) / .25 + .5)
                sm.set_fill(opacity=sm.get_fill_opacity() * f); sm.set_stroke(opacity=sm.get_stroke_opacity() * f)
            return c
        def plate_text(m, t, a, d):
            """Plate fades in, words write in on it."""
            return VGroup(faded(m[0], clamp((t - a) / .25)), writein(m[1], t, a, d))
        def top():
            t = T(); g = VGroup()
            for m, a, b in heads + stats:
                if a <= t < b + .25:
                    o = 1 - clamp((t - b) / .25); g.add(faded(plate_text(m, t, a, .5), o))
            o = env(t, tS1 + .5, tZoom - .3, .3, .4)
            if o > 0:
                O, U, z = plane(t); g.add(faded(boxtag, o).move_to(S(0, -1, O, U, z) + np.array([0, -.48, 0])))
            for q, a in ((q1, tQ1), (q2, tQ2)):
                if t >= a: g.add(plate_text(VGroup(panel(q), q), t, a, .9))
            return g
        self.add(redraw(top))

        # ------------------------------------------------ captions: the original wording, font, pill and place
        capm = []
        for i, (lid, s) in enumerate(CAPS):
            tx = Text(s, font=FONT, font_size=CAP_FS, color=TXT)
            if tx.width > CAP_MAX: tx.scale_to_fit_width(CAP_MAX)
            box = RoundedRectangle(corner_radius=.12, width=tx.width + .566, height=.59, stroke_width=1.3).set_stroke(PILLE, 1.3, 1).set_fill(PILL, 1)
            a = 0. if i == 0 else max(span[CAPS[i - 1][0]][1] + .05, span[lid][0] - .5)     # the original swaps as the last line ends
            capm.append((a, VGroup(box, tx.move_to(box)).move_to([0, -4.346, 0])))
        def caps():
            t = T()
            for i, (a, m) in enumerate(capm):
                b = capm[i + 1][0] if i + 1 < len(capm) else END + 1
                if a <= t < b:
                    k = clamp((t - a) / .18) if i else 1.; return faded(m, k).shift(UP * .12 * (1 - k))
            return VGroup()
        self.add(redraw(caps))

        self.run(END)
