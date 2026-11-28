"""Infinite ink, v2: the owner's Antigravity Short in its ORIGINAL style, with smoother, more dynamic animation only.

Kept exactly from the original: the narration (unmodified, 77.0 s, audio/source/antigravity_vo.wav), the beats and their
timing, the dark navy plane (#080C19) with full-screen axes and serif tick labels, the [-1,1]^2 box, the #40BDF1 curve,
the thin dashed walls (pink for x, green for x^2), the serif formula on top with its pink/green status line, the pink
bounce arrows and "step ~ 1/n" tag, the red "?" circle, the puzzle text, and the caption wording in a dark pill.
Changed (animation only): 60 fps instead of 15; smooth continuous zooms with live tick labels instead of jumps; the
zigzags keep streaming outward while deep in the zoom; the tracing dot glides with a short trail; the arrows step
inward as the bounces shrink; smooth morphs sin(1/x) -> x sin(1/x) -> x^2 sin(1/x) and a gentle camera breathe so no
shot is ever frozen. No new graphics, colours or sound effects.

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
BG, BOXF, BOXE, AXIS, TICK, GRIDL = '#080C19', '#08111E', '#4A5672', '#8C96A8', '#7D879A', '#0F1A2E'
CURVE, PINKS, GREENS, TXT = '#40BDF1', '#D26F83', '#43B89A', '#E8ECF4'
U0, O0 = 3.04, np.array([-.35, .875])                 # the original's plane: unit and origin (measured from its frames)
CAPS = [('h1', r'Would tracing this curve take infinite ink?'),
        ('s1', r"It's $x\sin(1/x)$, trapped inside a $2\times 2$ box."),
        ('z1', r"Let's zoom in on the center."),
        ('z2', r'Closer\dots\ and closer\dots\ $1{,}000{,}000\times$ closer.'),
        ('z3', r'Even this deep, it keeps bouncing wall to wall.'),
        ('z4', r'Each bounce shrinks like $1/n$---total length explodes to $\infty$.'),
        ('p1', r'What if we pinch the walls tighter with $x^2\sin(1/x)$?'),
        ('p2', r'Zoom in again\dots\ $10{,}000\times$\dots\ $1{,}000{,}000\times$ closer.'),
        ('p3', r'It looks totally flat.'),
        ('p4', r'Wait---could microscopic wiggles still make it infinite?'),
        ('p5', r'Actually, no---the whole curve has finite length.'),
        ('l1', r'$\sin(1/x)$ shatters at 0 and runs forever.'),
        ('l2', r'$x\sin(1/x)$ connects at 0---yet still takes infinite ink.'),
        ('l3', r'Raise it to $x^2$, and the length locks down to finite.'),
        ('q0', r'That leaves two puzzles.'),
        ('q1', r'1. In $|x|^p\sin(1/x)$, what exponent $p$ flips infinite to finite?'),
        ('q2', r'2. Does finite length inside this box guarantee a tangent at 0?')]


def tick_label(v, step):
    if abs(v) < step * 1e-6: return '0'
    if step >= .01:
        s = f'{v:.4f}'.rstrip('0').rstrip('.'); return s.replace('-', '-')
    e = int(np.floor(np.log10(abs(v)))); m = v / 10 ** e
    ms = f'{m:.1f}'.rstrip('0').rstrip('.')
    return (r'%s\times 10^{%d}' % (ms, e)) if ms not in ('1', '-1') else (r'%s10^{%d}' % ('-' if m < 0 else '', e))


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

        # ------------------------------------------------ the camera: zoom (log10), plane origin/unit, a gentle breathe
        def logz(t):
            keys = [(-1, 0.), (tZoom, 0.), (tC1 + .3, -1.2), (tC2 + .3, -3.), (tC3 + .5, -6.), (tP1 - .2, -6.25),
                    (tP1 + .7, 0.), (tP2 + .1, 0.), (tTen + .6, -4.), (tClose2 + .4, -6.), (tL1 - .2, -6.6), (tL1 + .9, 0.)]
            for (a, va), (b, vb) in zip(keys, keys[1:]):
                if t < b:
                    k = (t - a) / max(1e-6, b - a)
                    return va + (vb - va) * (k if (vb < va and abs(vb - va) < .7) else smooth(clamp(k)))
            return 0.
        def plane(t):
            O, U = O0.copy(), U0
            k1 = smooth(clamp((t - tL1 - .2) / .9)); O = O + (np.array([-.35, .275]) - O0) * k1      # the ladder sits a little lower
            k2 = smooth(clamp((t - tQ0) / 1.2)); O = O + (np.array([-.82, .35]) - O) * k2; U = U + (2.25 - U) * k2
            U *= 1 + .022 * np.sin(TAU * t / 13.)                                                     # never a frozen shot
            return O, U, 10 ** logz(t)
        def S(x, y, O, U, z): return np.array([O[0] + U * x / z, O[1] + U * y / z, 0.])

        # ------------------------------------------------ the function on screen: exponent p and the left-half sign
        def shape(t):
            """(p, left_sign) with left_sign -1 for x sin(1/x) (even), +1 for the odd ones."""
            if t < tPinch: return 1., -1.
            if t < tL1: k = smooth(clamp((t - tPinch) / 1.6)); return 1 + k, -1 + 2 * k
            if t < tL2: k = smooth(clamp((t - tL1 - .3) / 1.)); return 2 - 2 * k, 1.
            if t < tL3: k = smooth(clamp((t - tL2) / 1.)); return k, 1 - 2 * k
            if t < tQ1: k = smooth(clamp((t - tL3) / 1.)); return 1 + k, -1 + 2 * k
            return 1.45 + .75 * np.sin((t - tQ1) * .9 + .823), 1.                                    # the puzzle: p wanders (starts at 2)

        # ------------------------------------------------ backdrop: faint grid, axes, tick labels (live while zooming)
        lab_cache = {}
        def lab(s):
            if s not in lab_cache: lab_cache[s] = MathTex(s, font_size=24, color=TICK)
            return lab_cache[s].copy()
        def nice(x):
            e = np.floor(np.log10(x)); f = x / 10 ** e
            return (1 if f < 1.5 else 2 if f < 3.5 else 5 if f < 7.5 else 10) * 10 ** e
        def axes_m():
            t = T(); O, U, z = plane(t); g = VGroup(); sx = z / U                                   # math units per scene unit
            step = nice(.5 * 4.5 * sx)                                                        # about two labels per half-width, like the original
            for kind in 'xy':
                lo, hi = ((-4.6 - O[0]) * sx, (4.6 - O[0]) * sx) if kind == 'x' else ((-8.2 - O[1]) * sx, (8.2 - O[1]) * sx)
                for k in range(int(np.ceil(lo / step)), int(np.floor(hi / step)) + 1):
                    v = k * step; p = S(v, 0, O, U, z) if kind == 'x' else S(0, v, O, U, z)
                    if kind == 'x': g.add(Line([p[0], -8.2, 0], [p[0], 8.2, 0], color=GRIDL, stroke_width=2))
                    else: g.add(Line([-4.6, p[1], 0], [4.6, p[1], 0], color=GRIDL, stroke_width=2))
                    if k == 0: continue
                    m = lab(tick_label(v, step))
                    if kind == 'x':
                        if -4.3 < p[0] < 4.3: g.add(m.move_to(p + np.array([0, -.32, 0])))
                    elif -7.8 < p[1] < 7.8: g.add(m.next_to(p, LEFT, buff=.12))
            g.add(Line([-4.6, O[1], 0], [4.6, O[1], 0], color=AXIS, stroke_width=2.5).set_opacity(.55),
                  Line([O[0], -8.2, 0], [O[0], 8.2, 0], color=AXIS, stroke_width=2.5).set_opacity(.55),
                  lab('0').move_to([O[0] + .2, O[1] - .3, 0]))
            return g
        def box_m():
            t = T(); O, U, z = plane(t)
            o = clamp((np.log10(z) + 1.) / .6)                                              # fades out as the zoom goes deep
            if o <= 0: return VGroup()
            return Rectangle(width=2 * U / z, height=2 * U / z, stroke_width=2.5, color=BOXE).set_fill(BOXF, .9 * o).set_stroke(opacity=o).move_to(S(0, 0, O, U, z))
        self.add(redraw(box_m), redraw(axes_m))

        # ------------------------------------------------ the box, the walls, the curve
        def curve_pts(p, sgn, side, O, U, z, x_lo=None):
            """Sampled where the wiggles are wider than ~5 px; the rest is drawn as the filled band between the walls."""
            W = z * 1.6; xres = .0455 * np.sqrt(z * 3.04 / U * 1.0)
            out = []
            x_min = max(xres, 1e-14)
            if x_min < W:
                tt = np.arange(1 / W, 1 / x_min, TAU / 22.); xs = 1 / tt
                if x_lo is not None: xs = xs[xs >= x_lo]
                xs = xs[xs <= 1.0 + 1e-9]
                if len(xs) > 1:
                    y = xs ** p * np.sin(1 / (side * xs)) * (sgn if side < 0 else 1.)       # left half: sgn -1 gives the even x sin(1/x)
                    out.append([S(side * a, b, O, U, z) for a, b in zip(xs, y)])
            return out, min(xres, W)
        def band(p, side, O, U, z, xr):
            xb = np.linspace(0, xr, 20); top = np.minimum(xb ** p if p > 0 else np.ones_like(xb), 1.)
            pts = [S(side * a, b, O, U, z) for a, b in zip(xb, top)] + [S(side * a, -b, O, U, z) for a, b in zip(xb[::-1], top[::-1])]
            return Polygon(*pts, stroke_width=3, color=CURVE).set_fill(CURVE, .45)
        def glow_line(pts, op=1.):
            g = VGroup()
            for ww, o in ((13, .1), (7.5, .25), (4.6, 1.)):
                g.add(VMobject(stroke_width=ww, color=CURVE).set_points_as_corners(pts).set_stroke(opacity=o * op))
            return g
        def stage():
            t = T(); O, U, z = plane(t); g = VGroup(); p, sg = shape(t); lz = np.log10(z)
            # the box (with the [-1,1] x [-1,1] tag in the opening)
            # walls: y = +-|x|^p, pink for p near 1, green for p near 2 (y = +-1 for sin(1/x))
            if t >= tS1 + .6:
                ow = clamp((t - tS1 - .6) / .5); col = interpolate_color(ManimColor(PINKS), ManimColor(GREENS), clamp(p - 1))
                R = 1 + .6 * clamp(-lz / .5); xs = np.linspace(-R * z, R * z, 121)      # inside the box, like the original
                for sgn_ in (1, -1):
                    pts = [S(a, sgn_ * np.abs(a) ** p if p > 0 else sgn_, O, U, z) for a in xs]
                    g.add(DashedVMobject(VMobject().set_points_as_corners(pts), num_dashes=60).set_stroke(col, 2.5, .7 * ow))
            # the curve: exact while the wiggles can be drawn; deep in the x sin(1/x) zoom, a streaming zigzag between the walls
            deep = clamp((-lz - 1.6) / 1.2) if p < 1.3 else 0.
            if deep < 1:
                for side, sgv in ((1, 1.), (-1, sg)):
                    x_lo = None
                    for op_, s_val in (((1., sgv),) if abs(abs(sgv) - 1) < 1e-6 or side > 0 else ((clamp((1 - sgv) / 2), -1.), (clamp((1 + sgv) / 2), 1.))):
                        if op_ <= .01: continue
                        polys, xr = curve_pts(p, s_val, side, O, U, z, x_lo)
                        for pts in polys: g.add(glow_line(pts, op_ * (1 - deep)))
                        if xr > 0: g.add(band(p, side, O, U, z, xr).set_opacity(.9 * op_ * (1 - deep)))
            if deep > 0:
                N, Wv = 26, 1.25 * z; ph = (t * 2.2) % 1
                for side in (1, -1):
                    us = np.linspace(0, 1, 900); yy = us * np.sin(TAU * (N * us - ph))
                    pts = [S(side * u * Wv, v * Wv, O, U, z) for u, v in zip(us, yy)]
                    g.add(glow_line(pts, deep))
            return g
        self.add(redraw(stage))

        # ------------------------------------------------ the tracing dot (opening), the bounce arrows, the "?" circle
        def dot_x(t): return -(10 ** -(1.7 * smooth(clamp(t / 3.0)) ** .9))
        step_tag = VGroup(MathTex(r'\text{step}\sim\frac{1}{n}', font_size=30, color=PINKS))
        step_tag = VGroup(RoundedRectangle(corner_radius=.08, width=step_tag.width + .25, height=step_tag.height + .16, stroke_width=0).set_fill(BG, .9), step_tag[0])
        step_tag[1].move_to(step_tag[0])
        qmark = MathTex('?', font_size=40, color=PINKS)
        def marks():
            t = T(); O, U, z = plane(t); g = VGroup()
            if t < tS1 + .5:                                             # the dot glides toward 0 with a short trail
                o = 1 - clamp((t - tS1) / .5)
                for j in range(10):
                    tj = max(0., t - .03 * j); x = dot_x(tj); P = S(x, x * np.sin(1 / x), O, U, z)
                    g.add(Dot(P, radius=.11 * (1 - j / 12), color=WHITE).set_opacity(o * (1 - j / 10) * .8))
                x = dot_x(t); P = S(x, x * np.sin(1 / x), O, U, z); g.add(Dot(P, radius=.22, color=CURVE).set_opacity(.3 * o))
            o = env(t, tZ4 + .2, tP1 - .2, .3, .3)                       # pink arrows wall to wall, stepping inward
            if o > 0:
                Wv = 1.6 * z; per = .75; n = int((t - tZ4) / per); k = ((t - tZ4) / per) % 1
                for side in (1, -1):
                    u = .62 * .78 ** (n % 4) - .1 * smooth(clamp(k / .5)) * .78 ** (n % 4)
                    a, b = S(side * u * Wv, -u * Wv, O, U, z), S(side * u * Wv, u * Wv, O, U, z)
                    g.add(DoubleArrow(a, b, buff=0, color=PINKS, stroke_width=5, tip_length=.2, max_tip_length_to_length_ratio=.15).set_opacity(o))
                g.add(faded(step_tag, o).move_to(S(0, 0, O, U, z) + np.array([.95, -.05, 0])))
            o = env(t, tCould - .2, tNo, .3, .35)                        # the red "?" circle at the origin
            if o > 0:
                c = S(0, 0, O, U, z); r = .3 * (1 + .08 * np.sin(t * 5))
                g.add(Circle(radius=r, color=PINKS, stroke_width=4).move_to(c).set_stroke(opacity=o), qmark.copy().move_to(c + UP * (.62 + .05 * np.sin(t * 4))).set_opacity(o))
            return g
        self.add(redraw(marks))

        # ------------------------------------------------ top text: formula, status line, the [-1,1]^2 tag, the puzzles
        def F(s): return MathTex(s, font_size=44, color=TXT)
        heads = [(F(r'f(x)=x\sin\!\left(\frac{1}{x}\right)'), tS1, tSq), (F(r'f(x)=x^2\sin\!\left(\frac{1}{x}\right)'), tSq, tL1),
                 (F(r'f(x)=\sin\!\left(\frac{1}{x}\right)'), tL1, tL2), (F(r'f(x)=x\sin\!\left(\frac{1}{x}\right)'), tL2, tL3),
                 (F(r'f(x)=x^2\sin\!\left(\frac{1}{x}\right)'), tL3, tQ1)]
        for m, _, _ in heads: m.move_to([-.38, 5.05, 0])
        def St(s, col): return MathTex(s, font_size=30, color=col).move_to([-.38, 3.88, 0])
        stats = [(St(r'\sum \tfrac{1}{n}=\infty\ \Longrightarrow\ \text{Length}=\infty', PINKS), tHarm - .3, tP1),
                 (St(r'\sum \tfrac{1}{n^2}<\infty\ \Longrightarrow\ \text{Length}\approx 2.94<\infty', GREENS), tNo + .2, tL1),
                 (St(r'\text{Broken at }0\ \cdot\ \text{Length}=\infty', PINKS), tL1 + .2, tL2),
                 (St(r'\text{Continuous at }0\ \cdot\ \text{Length}=\infty', PINKS), tL2 + .1, tL3),
                 (St(r'\text{Differentiable at }0\ \cdot\ \text{Length}<\infty', GREENS), tL3 + .1, tQ1)]
        boxtag = MathTex(r'[-1,1]\times[-1,1]', font_size=26, color=TICK)
        q1 = VGroup(MathTex(r'\text{1. In }|x|^p\sin(1/x)\text{, what exact exponent }', r'p', font_size=34, color=TXT),
                    MathTex(r'\text{flips the curve from infinite to finite length?}', font_size=34, color=TXT)).arrange(DOWN, buff=.12)
        q1[0][1].set_color(PINKS); q1.move_to([-.38, 5.55, 0])
        q2 = VGroup(MathTex(r'\text{2. Does }', r'\text{finite length}', r'\text{ inside this box}', font_size=34, color=TXT),
                    MathTex(r'\text{always guarantee a }', r'\text{tangent}', r'\text{ at }x=0\text{?}', font_size=34, color=TXT)).arrange(DOWN, buff=.12)
        q2[0][1].set_color(GREENS); q2[1][1].set_color(CURVE); q2.move_to([-.38, 3.55, 0])
        for q in (q1, q2):
            if q.width > 7.6: q.scale_to_fit_width(7.6)
        def writein(m, t, a, d=.6):
            """A left-to-right reveal (the original popped text in; this writes it)."""
            k = clamp((t - a) / d)
            if k >= 1: return m.copy()
            c = m.copy(); fam = c.family_members_with_points(); x0, x1 = c.get_left()[0], c.get_right()[0]
            for sm in fam:
                f = clamp((x0 + (x1 - x0) * k * 1.15 - sm.get_center()[0]) / .25 + .5)
                sm.set_fill(opacity=sm.get_fill_opacity() * f); sm.set_stroke(opacity=sm.get_stroke_opacity() * f)
            return c
        def top():
            t = T(); g = VGroup()
            for m, a, b in heads + stats:
                if a <= t < b + .25:
                    o = 1 - clamp((t - b) / .25); g.add(faded(writein(m, t, a, .5), o))
            o = env(t, tBox - .2, tZoom, .3, .4)
            if o > 0:
                O, U, z = plane(t); g.add(faded(boxtag, o).move_to(S(0, -1, O, U, z) + np.array([0, -.42, 0])))
            if t >= tQ1: g.add(writein(q1, t, tQ1, .9))
            if t >= tQ2: g.add(writein(q2, t, tQ2, .9))
            return g
        self.add(redraw(top))

        # ------------------------------------------------ captions: the original wording, one per line, in the dark pill
        capm = []
        for lid, s in CAPS:
            tx = Tex(s, font_size=34, color=TXT)
            if tx.width > 7.2: tx.scale_to_fit_width(7.2)
            box = RoundedRectangle(corner_radius=.14, width=tx.width + .45, height=tx.height + .3, color='#A5A9B6', stroke_width=1.6).set_fill(BG, .92)
            box.set_stroke(opacity=.45)
            capm.append((span[lid][0], VGroup(box, tx.move_to(box)).move_to([-.38, -3.42, 0])))
        def caps():
            t = T()
            for i, (a, m) in enumerate(capm):
                b = capm[i + 1][0] if i + 1 < len(capm) else END + 1
                if a - .05 <= t < b - .05:
                    k = clamp((t - a + .05) / .18); return faded(m, k).shift(UP * .12 * (1 - k))
            return VGroup()
        self.add(redraw(caps))

        self.run(END)
