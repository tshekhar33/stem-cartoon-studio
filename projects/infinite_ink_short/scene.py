"""Infinite ink: x sin(1/x) vs x^2 sin(1/x). A remake of the owner's Antigravity Short with more energetic visuals.

The narration is the owner's (extracted from the Antigravity render, voice untouched), re-spaced per line by
tools/owner_vo.py. Proof:  manim -r 540,960 --fps 30 --disable_caching scene.py InfiniteInk
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py InfiniteInk
Stills: GRID_STILLS=0,1.5,6,9.5,12,15.5,19.5,23.8,26.5,31.5,35.6,38.5,44.6,47.7,52.5,57.5,63,70 manim -r 540,960 --fps 1 ...

What changes from the original (same story, same voice): a live INK bar driven by the true arc length (it climbs for
x sin(1/x), the 1/n bounces fly in and it overflows to infinity; for x^2 sin(1/x) it stalls and locks at 2.94); frame 0
is a glowing pen already racing toward 0; walls and the 2x2 box slam in; a big zoom counter; a ball bouncing wall to
wall; a pinch; a spirit level on "flat"; a magnifier on "hidden wiggles"; a shatter on sin(1/x); ladder panels; puzzle
cards with a live p slider that does not give the answer away. 60 fps, thick glowing strokes.
Numbers (checked with scipy): length of x^2 sin(1/x) on [-1, 1] = 2.939; x sin(1/x) on [eps, 1] grows ~1.466 per decade.
"""
from manim import *
import sys, json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'grid_machine'))
from gridkit import *  # noqa: E402,F403
import fbkit  # noqa: E402

config.frame_height = 16; config.frame_width = 9
BGC, GRIDC = '#070B1A', '#16285A'
CYANE, PINK, GOLDE, TEALE, WHITE, MUTE = '#2EE6FF', '#FF4D8D', '#FFC83D', '#3DFFB0', '#F2F6FF', '#7B8BB2'
CXs = -.405
BC = np.array([CXs, .75, 0]); S = 3.2                     # the box: [-1, 1]^2 maps to a 6.4 x 6.4 square
INK_Y, INK_X0, INK_X1, INK_MAX = 4.45, -3.05, 1.55, 30.   # the ink bar (length 30 fills it)
CAP_C = np.array([CXs, -3.32, 0])


def neon(m, col, w=6., inner=.35, outer=.15):
    a = m.copy().set_fill(opacity=0).set_stroke(col, w * 2.4, outer)
    b = m.copy().set_fill(opacity=0).set_stroke(col, w, inner)
    return VGroup(a, b, m)


def T_(s, col, size=64, w=1.):
    return MathTex(s, font_size=size, color=col).set_stroke(col, w)


def neon_caption(s):
    s = s.replace('...', '…')
    t = Text(s, font='Inter', weight=BOLD, font_size=44, color=WHITE)
    if t.width > 5.4: t.scale_to_fit_width(5.4)
    box = RoundedRectangle(corner_radius=.22, width=t.width + .5, height=t.height + .34, color=CYANE, stroke_width=3).set_fill('#0B1430', .9)
    box.set_stroke(opacity=.6)
    return VGroup(box, t).move_to(CAP_C)


fbkit.caption_mob = neon_caption


def burst(c, k, col=WHITE, r0=.15, r1=.75, n=10, w=5.):
    if not 0 <= k < 1: return VGroup()
    g = VGroup(); c = np.array([c[0], c[1], 0.])
    for i in range(n):
        a = TAU * i / n + .3; d = np.array([np.cos(a), np.sin(a), 0])
        g.add(Line(c + d * (r0 + (r1 - r0) * k), c + d * (r0 + (r1 - r0) * min(1, k + .3)), color=col, stroke_width=w * (1 - k)))
    return g


# ---------------------------------------------------------------- the curves
def fval(kind, x, p=1.):
    if kind == 'x0': return np.sin(1 / x)
    if kind == 'x1': return x * np.sin(1 / x)
    if kind == 'x2': return x * x * np.sin(1 / x)
    return np.abs(x) ** p * np.sin(1 / x)                   # 'xp'


def amp(kind, x, p=1.):
    return np.ones_like(x) if kind == 'x0' else np.abs(x) ** ({'x1': 1., 'x2': 2.}.get(kind, p))


def curve(kind, w=1., c=BC, sx=S, sy=S, p=1., side=(1, -1), x_from=None, col=CYANE, sw=6., op=1., exag=1.):
    """|x| <= w of the curve, scaled so [-w, w] spans +-sx (and y by sy/w * exag). Oscillations too fine to draw (under
    ~5 px a period) are drawn as the filled band between the walls, which is what the eye sees."""
    g = VGroup(); xres = .0455 * np.sqrt(w) * (S / sx) ** .5
    for sd in side:
        x_lo = max(xres, 1e-12)
        if x_lo < w:
            tt = np.arange(1 / w, 1 / x_lo, TAU / 20.); xs = np.concatenate([1 / tt, [x_lo]])
            if x_from is not None: xs = xs[xs >= x_from]
            if len(xs) > 1:
                X = c[0] + sd * sx * xs / w; Y = c[1] + sy * exag * fval(kind, sd * xs, p) / w
                pts = [np.array([a, b, 0.]) for a, b in zip(X, Y)]
                for ww, o in ((sw * 2.6, .14), (sw * 1.5, .3), (sw, 1.)):
                    g.add(VMobject(stroke_width=ww, color=col).set_points_as_corners(pts).set_stroke(opacity=o * op))
        if x_from is None or x_from < min(xres, w):
            xb = np.linspace(0, min(xres, w), 24); top = sy * exag * amp(kind, xb, p) / w
            if kind != 'x0': top = np.minimum(top, sy * 1.02)
            pts = [np.array([c[0] + sd * sx * a / w, c[1] + b, 0]) for a, b in zip(xb, top)] + \
                  [np.array([c[0] + sd * sx * a / w, c[1] - b, 0]) for a, b in zip(xb[::-1], top[::-1])]
            band = Polygon(*pts, stroke_width=sw * .7, color=col).set_fill(col, .42 * op).set_stroke(opacity=.9 * op)
            g.add(band)
    return g


def walls(kind, w=1., c=BC, sx=S, sy=S, p=1., op=1.):
    g = VGroup()
    if kind == 'x0':
        for s_ in (1, -1):
            g.add(DashedLine(c + np.array([-sx, s_ * sy, 0]), c + np.array([sx, s_ * sy, 0]), color=PINK, stroke_width=5, dash_length=.16).set_opacity(.85 * op))
        return g
    xs = np.linspace(-w, w, 81)
    for s_ in (1, -1):
        Y = np.clip(s_ * sy * np.abs(xs) ** p / w, -sy * 1.05, sy * 1.05)
        pts = [np.array([c[0] + sx * a / w, c[1] + b, 0]) for a, b in zip(xs, Y)]
        d = DashedVMobject(VMobject().set_points_as_corners(pts), num_dashes=34).set_stroke(PINK, 5, .85 * op)
        g.add(d)
    return g


class InfiniteInk(GridScene):
    TAIL = .4
    PHRASES = [('x sine of one over x', 'x·sin(1/x)'), ('sine of one over x', 'sin(1/x)'), ('x squared', 'x²'), ('one over n', '1/n'),
               ('two by two', '2×2'), ('a million', '1,000,000×'), ('ten thousand', '10,000×'),
               ('absolute value of x to the p', '|x|ᵖ')]

    def construct(self):
        self.drift = []; self.always_update_mobjects = True; self.here = HERE
        self.TL, self.WT, self.LINE = load_audio(HERE); self.w = make_w(self.WT); END = self.TOTAL = self.TL['duration'] + self.TAIL
        w, T = self.w, (lambda: self.renderer.time)
        self.add(Rectangle(width=9.4, height=16.4, stroke_width=0).set_fill(BGC, 1))
        self.caps = captions(self, caption_chunks(self.WT, self.LINE, [l['id'] for l in self.TL['lines']], phrases=self.PHRASES))

        # ------------------------------------------------ word clock
        tIts, tTrapped, tBox = w('s1', "it's"), w('s1', 'trapped'), w('s1', 'box')
        tZoom, tC1, tC2, tMil, tC3 = w('z1', 'zoom'), w('z2', 'closer'), w('z2', 'closer', 2), w('z2', 'million'), w('z2', 'closer', 3)
        tEven, tBouncing, tWall2 = w('z3', 'even'), w('z3', 'bouncing'), w('z3', 'wall', 2)
        tEach, tOneOver, tHarm, tExplodes, tInf = w('z4', 'each'), w('z4', 'one'), w('z4', 'harmonic'), w('z4', 'explodes'), w('z4', 'infinity')
        tSo, tPinch, tSq = w('p1', 'so'), w('p1', 'pinch'), w('p1', 'squared')
        tZ2, tTen, tTimes1, tMil2, tCl2 = w('p2', 'zoom'), w('p2', 'ten'), w('p2', 'times'), w('p2', 'million'), w('p2', 'closer')
        tFlat, tWait, tHidden, tInf2 = w('p3', 'flat'), w('p4', 'wait'), w('p4', 'hidden'), w('p4', 'infinite')
        tActually, tNo, tThese, tFinite = w('p5', 'actually'), w('p5', 'no'), w('p5', 'these'), w('p5', 'finite')
        tL1, tShatters, tForever = w('l1', 'sine'), w('l1', 'shatters'), w('l1', 'forever')
        tL2, tConnects, tYet, tInk = w('l2', 'x'), w('l2', 'connects'), w('l2', 'yet'), w('l2', 'ink')
        tL3, tLocks, tFin3 = w('l3', 'raise'), w('l3', 'locks'), w('l3', 'finite')
        tQ0, tQ1, tExp, tQ2, tTangent = w('q0', 'that'), w('q1', 'first'), w('q1', 'exponent'), w('q2', 'and'), w('q2', 'tangent')

        # ------------------------------------------------ true arc lengths (scipy, see FACT-CHECK.md), one half of the curve
        def L1(e):                                            # x sin(1/x) on [e, 1]
            e = max(e, 1e-12); tab = {1e-1: 1.935, 1e-2: 3.389, 1e-3: 4.857, 1e-4: 6.323}
            if e >= .1: return 1.935 * (1 - e) / .9 if e < 1 else 0.
            lg = -np.log10(e); k = int(np.floor(lg))
            if k >= 4: return 6.323 + 1.466 * (lg - 4)
            a, b = tab[10. ** -k], tab[10. ** -(k + 1)]; return a + (b - a) * (lg - k)
        def L2(e):                                            # x^2 sin(1/x) on [e, 1]
            e = max(e, 1e-12)
            if e >= .1: return 1.3486 * (1 - e) / .9 if e < 1 else 0.
            pts = [(1, 1.3486), (2, 1.4572), (3, 1.4682), (4, 1.46925), (5, 1.4694)]
            lg = min(-np.log10(e), 5.); k = int(np.floor(lg)); k = min(max(k, 1), 4)
            (a1, v1), (a2, v2) = pts[k - 1], pts[k]; return v1 + (v2 - v1) * (lg - a1)

        # ------------------------------------------------ zoom (window half-width) and the exponent
        def logw(t):
            keys = [(-1, 0.), (tZoom + .2, 0.), (tC1 + .2, -1.), (tC2 + .2, -3.), (tC3 + .35, -6.), (tEach - .05, -6.), (tEach + .55, -.52),
                    (tSo + .1, -.52), (tSo + .7, 0.), (tZ2 + .2, 0.), (tTimes1 + .3, -4.), (tCl2 + .3, -6.), (tNo + .3, -6.), (tFinite - .2, 0.)]
            for (a, va), (b, vb) in zip(keys, keys[1:]):
                if t < b: return va + (vb - va) * smooth(clamp((t - a) / max(1e-6, b - a)))
            return 0.
        def pexp(t): return 1. + smooth(clamp((t - tPinch) / 1.5))
        def phase(t):
            if t < tL1 - .3: return 'main'
            if t < tQ0 - .2: return 'ladder'
            return 'puzzle'

        # ------------------------------------------------ impacts
        IMPACTS = [tBox, tInf, tPinch + 1.4, tFinite, tShatters, tLocks, tQ0 + .1]
        def shake(t):
            v = np.zeros(3); s = 0.
            for ti in IMPACTS:
                if 0 <= t - ti < .5:
                    a = np.exp(-(t - ti) * 9); v += .08 * a * np.array([np.sin(70 * (t - ti)), np.cos(53 * (t - ti)), 0]); s += .03 * a
            return v, 1 + s

        # ------------------------------------------------ backdrop: a faint drifting grid and sparks, full bleed
        rng = np.random.default_rng(11); STARS = rng.uniform([-4.6, -8.2], [4.6, 8.2], (70, 2)); SPD = rng.uniform(.2, .7, 70)
        def backdrop():
            t = T(); g = VGroup(); off = (t * .2) % .75
            for x in np.arange(-4.5, 4.6, .75): g.add(Line([x, -8.2, 0], [x, 8.2, 0], color=GRIDC, stroke_width=3.2).set_opacity(.6))
            for y in np.arange(-8.25, 8.3, .75): g.add(Line([-4.6, y + off, 0], [4.6, y + off, 0], color=GRIDC, stroke_width=3.2).set_opacity(.6))
            for (x, y), s_ in zip(STARS, SPD):
                yy = (y + t * s_ * .5 + 8.2) % 16.4 - 8.2; tw = .5 + .5 * np.sin(t * 3 * s_ + x)
                g.add(Dot([x, yy, 0], radius=.035 + .04 * s_, color=CYANE if s_ > .45 else PINK).set_opacity(.3 + .4 * tw))
            return bleed(g)
        self.add(redraw(backdrop))

        # ------------------------------------------------ the main stage: box, walls, curve, pen, bouncing ball
        frame_box = RoundedRectangle(corner_radius=.25, width=2 * S + .25, height=2 * S + .25, color=MUTE, stroke_width=5).move_to(BC)
        def pen_x(t):                                          # the pen races from x = 1 toward 0 (frame 0 is mid-race)
            return 10 ** -(.35 + 2.3 * clamp(t / (tIts + .1)) ** .85)
        def stage():
            t = T(); ph = phase(t); g = VGroup(); sv, sc = shake(t)
            if ph != 'main':
                o = 1 - clamp((t - tL1 + .3) / .35)
                if o <= 0: return g
            else: o = 1.
            lw = logw(t); W_ = 10 ** lw; p = pexp(t)
            # the box (slams in on "box")
            if t >= tBox - .05:
                k = clamp((t - tBox + .05) / .25); g.add(frame_box.copy().scale(1.25 - .25 * ease_back(k)).set_stroke(opacity=k))
            # the walls (on "trapped")
            if t >= tTrapped - .05:
                kw = clamp((t - tTrapped + .05) / .35)
                g.add(walls('xp', W_, p=p, op=kw))
            # the curve
            if t < tIts + .1:                                   # the hook: the right half traced by the pen, over a ghost
                g.add(curve('x1', 1., op=.16), curve('x1', 1., side=(1,), x_from=pen_x(t)))
            elif t < tTrapped:                                  # the left half sweeps in
                k = smooth(clamp((t - tIts - .1) / 1.1)); g.add(curve('x1', 1., side=(1,)))
                if k > 0: g.add(curve('x1', 1., side=(-1,), x_from=max(pen_x(tIts + .1), 1 - k)))
            elif t < tPinch:
                g.add(curve('x1', W_))
            elif t < tPinch + 1.5:                              # the pinch: right half morphs; left half crossfades
                k = smooth(clamp((t - tPinch) / 1.5))
                g.add(curve('xp', W_, p=p, side=(1,)))
                g.add(curve('x1', W_, side=(-1,), op=1 - k), curve('x2', W_, side=(-1,), op=k))
            else:
                g.add(curve('x2', W_))
            # the pen and its comet trail (hook)
            if t < tIts + .45:
                po = 1 - clamp((t - tIts - .1) / .35)
                for j in range(8):
                    tj = max(0., t - .035 * j); x = pen_x(tj); P = BC + np.array([S * x, S * x * np.sin(1 / x), 0])
                    g.add(Dot(P, radius=.13 * (1 - j / 9), color=WHITE).set_opacity(po * (1 - j / 8) * .9))
                x = pen_x(t); P = BC + np.array([S * x, S * x * np.sin(1 / x), 0]); g.add(Dot(P, radius=.24, color=CYANE).set_opacity(.35 * po))
            # the ball bouncing wall to wall (deep zoom)
            if tEven - .2 <= t < tEach:
                ob = env(t, tEven - .2, tEach - .3, .2, .25); per = .55; k = ((t - tEven) / per) % 1; n = int(np.floor((t - tEven) / per)) % 9
                x0 = .95 * .78 ** n; x1 = .95 * .78 ** (n + 1); xx = x0 + (x1 - x0) * k; sgn = 1 if n % 2 == 0 else -1
                yy = sgn * (x0 * (1 - k) - x1 * k)
                P = BC + np.array([S * xx, S * yy, 0]); g.add(Dot(P, radius=.17, color=WHITE).set_opacity(ob), Dot(P, radius=.32, color=GOLDE).set_opacity(.3 * ob))
                if k < .3: g.add(burst(BC + np.array([S * x0, S * sgn * x0, 0]), k / .3, PINK, .1, .55, 8))
            g.scale(sc, about_point=BC).shift(sv)
            return faded(g, o) if o < .999 else g
        self.add(redraw(stage))

        # ------------------------------------------------ the bounce heights (1, 1/2, 1/3, 1/4) and the 1/n^2 ones
        LBL = [r'1', r'\tfrac12', r'\tfrac13', r'\tfrac14']; LBL2 = [r'1', r'\tfrac14', r'\tfrac19', r'\tfrac1{16}']
        def bounce_bars():
            t = T(); g = VGroup(); W_ = 10 ** logw(t)
            if tOneOver - .3 <= t < tHarm + .6:
                o = env(t, tOneOver - .3, tHarm + .2, .2, .35)
                for n in range(4):
                    xn = 1 / ((n + 1.5) * PI); a = tOneOver - .2 + .22 * n
                    if t < a: continue
                    k = smooth(clamp((t - a) / .25)); X = BC[0] + S * xn / W_; top = BC[1] + S * xn / W_ * k
                    bar = Line([X, BC[1], 0], [X, top, 0], color=GOLDE, stroke_width=12)
                    lb = T_(LBL[n], GOLDE, 56, 1.3).next_to([X, top, 0], UP, buff=.12)
                    g.add(faded(VGroup(bar, lb), o))
            return g
        self.add(redraw(bounce_bars))

        # ------------------------------------------------ the INK bar (true lengths; the bounces fly in; infinity; the lock at 2.94)
        val_cache = {}
        def vtext(s, col):
            key = (s, col)
            if key not in val_cache:
                m_ = Text(s, font='Inter', weight=BOLD, font_size=46, color=col)
                if m_.width > 1.15: m_.scale_to_fit_width(1.15)
                val_cache[key] = m_
            return val_cache[key].copy()
        ink_lab = Text('INK', font='Inter', weight=BOLD, font_size=34, color=MUTE).move_to([INK_X0 - .55, INK_Y, 0])
        frame_bar = RoundedRectangle(corner_radius=.17, width=INK_X1 - INK_X0 + .12, height=.46, color=MUTE, stroke_width=4).move_to([(INK_X0 + INK_X1) / 2, INK_Y, 0])
        lockx = INK_X0 + (INK_X1 - INK_X0) * 2 * 1.4694 / INK_MAX
        def pill(m, col):
            b = RoundedRectangle(corner_radius=.2, width=m.width + .5, height=m.height + .3, color=col, stroke_width=4).set_fill('#0B1430', .92)
            return VGroup(b.move_to(m), m)
        harm = pill(T_(r'1+\tfrac12+\tfrac13+\tfrac14+\cdots=\infty', PINK, 56, 1.2), PINK).move_to([CXs, -1.85, 0])
        sq = pill(T_(r'1+\tfrac14+\tfrac19+\tfrac1{16}+\cdots<\infty', TEALE, 56, 1.2), TEALE).move_to([CXs, -1.85, 0])
        def ink_value(t):
            """(value, color, text) the bar shows at time t."""
            if t < tIts + .1: return L1(pen_x(t)), GOLDE, None
            if t < tTrapped: return L1(pen_x(tIts + .1)) + L1(max(pen_x(tIts + .1), 1 - smooth(clamp((t - tIts - .1) / 1.1)))), GOLDE, None
            base = 2 * L1(pen_x(tIts + .1))
            if t < tEach: return max(base, 2 * L1(min(1., 10 ** logw(t) * .1))), GOLDE, None
            v0 = max(base, 2 * L1(1e-7))
            if t < tSo:                                              # the 1/n bounces pile in until it overflows
                k = clamp((t - tOneOver) / (tInf - tOneOver)); v = v0 + 40 * k ** 3
                return (v, PINK, '∞') if t >= tInf else (v, GOLDE, None)
            if t < tSo + .45: return (v0 + 40) * (1 - smooth(clamp((t - tSo) / .45))), GOLDE, None      # drains
            if t < tPinch: return 0., TEALE, None
            if t < tPinch + 1.5: return 2 * L2(.1) * smooth(clamp((t - tPinch) / 1.5)), TEALE, None
            if t < tL1:
                if t >= tFinite: return 2 * 1.4694, TEALE, '2.94'
                return 2 * L2(min(.1, 10 ** logw(t) * .1)), TEALE, None
            return 0., GOLDE, None
        def inkbar():
            t = T(); g = VGroup(); o = 1 - clamp((t - tL1 + .3) / .35)
            if o <= 0: return g
            v, col, txt = ink_value(t); fr = v / INK_MAX
            g.add(ink_lab.copy(), frame_bar.copy())
            if fr > .002:
                xe = INK_X0 + (INK_X1 - INK_X0) * min(fr, 1.04)
                bar = RoundedRectangle(corner_radius=.13, width=max(.05, xe - INK_X0), height=.32, stroke_width=0).set_fill(col, .95)
                bar.move_to([(INK_X0 + xe) / 2, INK_Y, 0]); g.add(bar.copy().set_fill(opacity=.25).scale([1, 1.8, 1]), bar)
                if fr > 1: g.add(burst([INK_X1, INK_Y, 0], ((t * 3) % 1), PINK, .2, .7, 10))
            s_ = txt if txt else (f'{v:.1f}' if t < tSo else f'{v:.2f}')
            m = vtext(s_, PINK if s_ == '∞' else col); m.move_to([INK_X1 + .22 + m.width / 2, INK_Y, 0])
            if s_ == '∞' and t < tInf + .5: m.scale(1 + .5 * (1 - ease((t - tInf) / .5)), about_edge=LEFT)
            if s_ == '2.94' and t < tFinite + .4: m.scale(1 + .15 * (1 - ease((t - tFinite) / .4)), about_edge=LEFT)
            g.add(m)
            if t >= tPinch + 1.5:                                       # the lock line
                g.add(DashedLine([lockx, INK_Y - .38, 0], [lockx, INK_Y + .38, 0], color=TEALE, stroke_width=4, dash_length=.07).set_opacity(.85))
            if t >= tFinite:
                lk = VGroup(RoundedRectangle(corner_radius=.05, width=.34, height=.26, stroke_width=0).set_fill(TEALE, 1),
                            Arc(radius=.11, start_angle=0, angle=PI, color=TEALE, stroke_width=5).shift(UP * .13)).move_to([lockx, INK_Y + .55, 0])
                g.add(lk.scale(popk(t, tFinite, .3)))
            if tInf - .1 <= t < tInf + .5: g.add(burst([INK_X1, INK_Y, 0], (t - tInf + .1) / .6, PINK, .3, 1.3, 16))
            o2 = env(t, tHarm, tSo - .2, .25, .3)
            if o2 > 0: g.add(faded(harm, o2))
            o3 = env(t, tThese, tL1 - .4, .25, .3)
            if o3 > 0: g.add(faded(sq, o3))
            return faded(g, o) if o < .999 else g
        self.add(redraw(inkbar))

        # ------------------------------------------------ headline: the hook chip, then the formula
        hook = chip('INFINITE INK?', PINK, size=58, pad=(.4, .2)).move_to([CXs, 5.45, 0])
        F1 = neon(T_(r'f(x)=x\,\sin(1/x)', WHITE, 76, 1.4), CYANE, 4).move_to([CXs, 5.45, 0])
        F2 = neon(T_(r'f(x)=x^2\sin(1/x)', WHITE, 76, 1.4), TEALE, 4).move_to([CXs, 5.45, 0])
        H3 = neon(Text('HOW MUCH INK?', font='Inter', weight=BOLD, font_size=56, color=WHITE), CYANE, 3).move_to([CXs, 5.45, 0])
        H4 = neon(Text('2 PUZZLES', font='Inter', weight=BOLD, font_size=60, color=GOLDE), GOLDE, 3).move_to([CXs, 5.45, 0])
        for m in (F1, F2, H3, H4):
            if m.width > 7.0: m.scale_to_fit_width(7.0)
        heads = [(hook, -1, tIts), (F1, tIts, tSq), (F2, tSq, tL1 - .2), (H3, tL1 - .2, tQ0 - .2), (H4, tQ0 - .2, END + 1)]
        def headline():
            t = T(); g = VGroup()
            for m, a, b in heads:
                if a <= t < b + .2:
                    o = env(t, max(a, 0), b, 0. if a < 0 else .2, .15)
                    mm = faded(m, o)
                    if a > 0 and t < a + .3: mm.scale(min(1., popk(t, a, .3)))
                    if m is hook: mm.scale(1 + .06 * np.sin(t * 9))
                    g.add(mm)
            return g
        self.add(redraw(headline))

        # ------------------------------------------------ zoom counter, reticle, pinch arrows, level, magnifier
        zc_cache = {}
        def zoom_text(z):
            s_ = '×' + f'{z:,.0f}'
            if s_ not in zc_cache: zc_cache[s_] = Text(s_, font='Inter', weight=BOLD, font_size=50, color=GOLDE)
            return zc_cache[s_].copy()
        level = VGroup(RoundedRectangle(corner_radius=.25, width=2.6, height=.55, color=WHITE, stroke_width=5).set_fill('#0B1430', .9),
                       Line([0, -.27, 0], [0, .27, 0], color=MUTE, stroke_width=3).shift(LEFT * .32), Line([0, -.27, 0], [0, .27, 0], color=MUTE, stroke_width=3).shift(RIGHT * .32))
        def tools():
            t = T(); g = VGroup(); lw = logw(t); W_ = 10 ** lw
            o = env(t, tZoom, tEach + .3, .2, .3) + env(t, tZ2, tFinite + .2, .2, .3)
            if o > 0 and W_ < .98:
                z = 10 ** (-lw); zz = float(f'{z:.2g}')
                zt = zoom_text(zz); zt.move_to([1.1, 3.5, 0]).shift(RIGHT * min(0, 2.85 - zt.get_right()[0])); g.add(faded(zt, min(1, o)))
            if tZoom - .1 <= t < tC1 + .4:                                   # target reticle on the centre
                k = smooth(clamp((t - tZoom + .1) / .5)); r = 1.6 - 1.1 * k; oo = env(t, tZoom - .1, tC1 + .1, .15, .3)
                ret = VGroup(Circle(radius=r, color=GOLDE, stroke_width=5), *[Line(BC + d * (r - .25), BC + d * (r + .25), color=GOLDE, stroke_width=5) for d in (UP, DOWN, LEFT, RIGHT)])
                g.add(faded(ret.move_to(BC), oo))
            if tPinch - .1 <= t < tPinch + 1.8:                               # pinch arrows squeezing the walls
                oo = env(t, tPinch - .1, tPinch + 1.4, .15, .35); k = smooth(clamp((t - tPinch) / 1.5))
                for s_ in (1, -1):
                    a = BC + np.array([1.6, s_ * (2.6 - 1.2 * k), 0]); g.add(faded(Arrow(a + UP * s_ * .9, a, buff=0, color=PINK, stroke_width=10, max_tip_length_to_length_ratio=.4), oo))
            o = env(t, tFlat - .45, tWait + .1, .2, .3)                       # the spirit level: totally flat
            if o > 0:
                k = clamp((t - tFlat + .45) / .6); bx = .9 * np.exp(-4 * k) * np.cos(9 * k)
                lv = level.copy().move_to(BC + UP * 1.35); bub = Ellipse(width=.5, height=.32, stroke_width=0).set_fill(TEALE, .9).move_to(BC + UP * 1.35 + RIGHT * bx)
                g.add(faded(VGroup(lv, bub), o))
            o = env(t, tWait - .1, tNo + .25, .25, .3)                        # the magnifier: hidden wiggles?
            if o > 0:
                k = smooth(clamp((t - tHidden) / (tInf2 - tHidden + .3))); cx = -2.0 + 3.2 * k
                if t >= tActually: cx += .25 * np.sin((t - tActually) * 28) * (1 - clamp((t - tActually) / .6))
                c = np.array([cx, BC[1], 0]); R = .95
                inner = VGroup(Circle(radius=R, stroke_width=0).set_fill('#0B1430', .95).move_to(c))
                band = curve('x2', 1., c=c, sx=R * .95, sy=R * .95, side=(1, -1), col=TEALE, sw=4., exag=1.)
                inner.add(band)
                ring = VGroup(Circle(radius=R, color=WHITE, stroke_width=8).move_to(c), Line(c + np.array([.68, -.68, 0]), c + np.array([1.3, -1.3, 0]), color=WHITE, stroke_width=14))
                lab = Text('hidden wiggles?', font='Inter', weight=BOLD, font_size=26, color=MUTE).move_to(c + DOWN * (R + .3))   # a schematic, not a scale
                g.add(faded(VGroup(inner, ring, lab), o))
                if tInf2 <= t < tInf2 + .6: g.add(faded(T_('?', PINK, 120, 2.).move_to(c + UP * 1.5).scale(1 + .4 * bump((t - tInf2) / .6)), o))
            return g
        self.add(redraw(tools))

        # ------------------------------------------------ the ladder: sin(1/x), x sin(1/x), x^2 sin(1/x)
        PANELS = [('x0', 3.0, tL1, PINK, 'Broken at 0  ·  ink ∞'), ('x1', .75, tL2, PINK, 'Continuous at 0  ·  ink ∞'),
                  ('x2', -1.5, tL3, TEALE, 'Differentiable at 0  ·  ink 2.94')]
        PSX, PSY = 3.0, .78
        tags = {k: chip(s, col, size=30, pad=(.26, .12)) for k, _, _, col, s in PANELS}
        pframe = RoundedRectangle(corner_radius=.22, width=2 * PSX + .4, height=2.05, color=MUTE, stroke_width=4).set_fill('#0B1430', .7)
        def ladder():
            t = T(); g = VGroup(); sv, _ = shake(t)
            if not (tL1 - .3 <= t < tQ0 + .2): return g
            o = 1 - clamp((t - tQ0 + .1) / .3)
            for i, (kind, y, a, col, _) in enumerate(PANELS):
                if t < a - .3: continue
                k = smooth(clamp((t - a + .3) / .4)); c = np.array([CXs, y, 0])
                pg = VGroup(pframe.copy().move_to(c), walls(kind, 1., c=c + DOWN * .12, sx=PSX, sy=PSY, p={'x1': 1., 'x2': 2.}.get(kind, 0.), op=.7),
                            curve(kind, 1., c=c + DOWN * .12, sx=PSX, sy=PSY, col=CYANE, sw=4.))
                tg = tags[kind].copy().move_to(c + np.array([0, .78, 0]))
                pg.add(tg)
                if kind == 'x0' and t >= tShatters:                           # sin(1/x) shatters at 0
                    kk = clamp((t - tShatters) / .35); cc = c + DOWN * .12
                    for j in range(9):
                        ang = TAU * j / 9 + .2; d = np.array([np.cos(ang), np.sin(ang), 0])
                        pg.add(VMobject(stroke_width=4, color=WHITE).set_points_as_corners([cc, cc + d * .35 * kk + np.array([d[1], -d[0], 0]) * .08, cc + d * .85 * kk]).set_stroke(opacity=.9))
                if kind == 'x1' and t >= tConnects:                           # connects cleanly at 0
                    pg.add(Dot(c + DOWN * .12, radius=.12, color=TEALE).scale(popk(t, tConnects, .3)), burst(c + DOWN * .12, (t - tConnects) / .4, TEALE, .15, .6, 8))
                if kind == 'x2' and t >= tLocks:                              # the length locks: a teal burst on the tag
                    pg.add(burst(tg.get_center(), (t - tLocks) / .5, TEALE, .6, 2.0, 14))
                g.add(faded(pg, k * o).scale(.85 + .15 * ease_back(k), about_point=c))
            return g.shift(sv)
        self.add(redraw(ladder))

        # ------------------------------------------------ two puzzles: a live p slider (no answer given), and a tangent that searches
        card1 = RoundedRectangle(corner_radius=.25, width=7.0, height=3.5, color=GOLDE, stroke_width=5).set_fill('#0B1430', .92).move_to([CXs, 2.45, 0])
        card2 = RoundedRectangle(corner_radius=.25, width=7.0, height=3.4, color=CYANE, stroke_width=5).set_fill('#0B1430', .92).move_to([CXs, -1.1, 0])
        q1t = VGroup(T_(r'\text{1. Which } p \text{ makes } |x|^{p}\sin(1/x)', WHITE, 54, 1.1), T_(r'\text{flip from } \infty \text{ to finite?}', WHITE, 54, 1.1)).arrange(DOWN, buff=.15)
        q2t = VGroup(T_(r'\text{2. Does finite ink}', WHITE, 54, 1.1), T_(r'\text{guarantee a tangent at } 0\,?', WHITE, 54, 1.1)).arrange(DOWN, buff=.15)
        for m in (q1t, q2t):
            if m.width > 6.5: m.scale_to_fit_width(6.5)
        q1t.move_to([CXs, 3.45, 0]); q2t.move_to([CXs, -.1, 0])
        pcache = {}
        def ptext(p):
            s_ = f'p = {p:.2f}'
            if s_ not in pcache:
                m_ = Text(s_, font='Inter', weight=BOLD, font_size=40, color=GOLDE)
                if m_.width > 1.35: m_.scale_to_fit_width(1.35)
                pcache[s_] = m_
            return pcache[s_].copy()
        def puzzles():
            t = T(); g = VGroup(); sv, _ = shake(t)
            if t < tQ0 - .2: return g
            k1 = smooth(clamp((t - tQ0 - .05) / .35)); k2 = smooth(clamp((t - tQ0 - .3) / .35))
            g.add(faded(VGroup(card1.copy(), q1t.copy()), k1).scale(.85 + .15 * ease_back(k1), about_point=card1.get_center()))
            g.add(faded(card2.copy(), k2).scale(.85 + .15 * ease_back(k2), about_point=card2.get_center()))
            if t >= tQ1 - .1:
                p = 1.5 + .9 * np.sin((t - tQ1) * 1.6)                         # the slider wanders: no answer given
                c = np.array([CXs - .4, 1.45, 0])
                g.add(walls('xp', 1., c=c, sx=2.6, sy=.75, p=p, op=.6), curve('xp', 1., c=c, sx=2.6, sy=.75, p=p, sw=4.))
                pt = ptext(round(p, 2)).move_to([1.95, 1.45, 0])
                if tExp <= t < tExp + .6: pt.scale(1 + .15 * bump((t - tExp) / .6))
                g.add(pt, T_('?', PINK, 60, 1.5).move_to([1.95, 2.05, 0]))
            if t >= tQ2 - .1:
                ko = clamp((t - tQ2 + .1) / .3); c = np.array([CXs, -1.85, 0])
                grp = VGroup(q2t.copy(), walls('x2', 1., c=c, sx=2.8, sy=.95, p=2., op=.6), curve('xp', 1., c=c, sx=2.8, sy=.95, p=1.5, sw=4.))
                ang = .9 * np.sin((t - tQ2) * 2.3)                              # a tangent that keeps searching
                d = np.array([np.cos(ang), np.sin(ang), 0]); grp.add(Line(c - d * 1.6, c + d * 1.6, color=PINK, stroke_width=6), Dot(c, radius=.09, color=WHITE))
                if tTangent <= t < tTangent + .6: grp[-2].set_stroke(width=6 + 8 * bump((t - tTangent) / .6))
                g.add(faded(grp, ko))
            return g.shift(sv)
        self.add(redraw(puzzles))

        self.add(self.caps)
        self.run(END)
        (HERE / 'audio' / 'sfx_events.json').write_text(json.dumps({'events': [], 'drift': self.drift, 'end': self.t}))
