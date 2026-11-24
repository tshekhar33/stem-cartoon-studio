"""Tabular integration by parts (the DI method): a vertical Short, "lightning" neon look (owner VO, ElevenLabs "Dan").

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py TabularDI
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py TabularDI
Stills: GRID_STILLS=0,3.2,4.9,9.4,12.6,16.2,18.6,21.0,22.6,28.9,30.4,31.9,35.2,37.8,39.9,42.9 manim -r 540,960 --fps 1 --disable_caching scene.py TabularDI

Script (SCRIPT in README): frame 0 is the finished table firing its diagonals while the answer assembles, over a wall of
messy u/dv algebra that shatters on "without"; the table rewinds and rebuilds: D column x^2, 2x, 2, 0 ("until it
dies"), I column sin x, -cos x, -sin x, cos x, signs + - + (a "?" stays beside them); the three diagonals fire and the
answer drops in: -x^2 cos x + 2x sin x + 2 cos x + C; check: differentiate back, the pairs collide and vanish, x^2 sin x
is left and lands on the integral; why: each diagonal is one round of uv - int v du, and every round brings a minus
(x(-1) chips down the sign column, ? becomes a tick); "That's how one little table does..." cuts back to frame 0 (loop).
Energy as in the Thales Short: something moves on every word; slams shake the table, bolts punch in, pops spark.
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
BGC, GRIDC = '#0B0A1F', '#3B2F94'
CYANE, GOLDE, VIOLET, PINK, WHITE, CORE = '#22E4FF', '#FFD23F', '#B44CFF', '#FF3D7F', '#F5F3FF', '#E9D5FF'
CXs = -.405                                                        # centre of the text-safe band
XS, XD, XI = -3.15, -1.5, 1.5                                      # sign, D and I columns
YH = 3.75; ROWS = [2.7, 1.5, .3, -.9]                             # header row, data rows
YA = -2.05                                                          # the answer line
CAP_C = np.array([CXs, -3.45, 0])


def neon(m, col, w=6., inner=.35, outer=.16):
    """A glow: two stroke-only copies behind m."""
    a = m.copy().set_fill(opacity=0).set_stroke(col, w * 2.4, outer)
    b = m.copy().set_fill(opacity=0).set_stroke(col, w, inner)
    return VGroup(a, b, m)


def T_(s, col, size=64, w=1.):
    return MathTex(s, font_size=size, color=col).set_stroke(col, w)


def neon_caption(s):
    s = s.replace('...', '…')
    t = Text(s, font='Inter', weight=BOLD, font_size=44, color=WHITE)
    if t.width > 5.4: t.scale_to_fit_width(5.4)                  # the pop-in scales 1.12x: stays in the safe band
    box = RoundedRectangle(corner_radius=.22, width=t.width + .5, height=t.height + .34, color=VIOLET, stroke_width=3).set_fill('#14102E', .9)
    box.set_stroke(opacity=.7)
    return VGroup(box, t).move_to(CAP_C)


fbkit.caption_mob = neon_caption


def burst(c, k, col=WHITE, r0=.15, r1=.75, n=10, w=5.):
    """Spark burst at c, progress k in [0, 1]."""
    if not 0 <= k < 1: return VGroup()
    g = VGroup(); c = np.array([c[0], c[1], 0.])
    for i in range(n):
        a = TAU * i / n + .3; d = np.array([np.cos(a), np.sin(a), 0])
        s, e = c + d * (r0 + (r1 - r0) * k), c + d * (r0 + (r1 - r0) * min(1, k + .3))
        g.add(Line(s, e, color=col, stroke_width=w * (1 - k)))
    return g


def bolt_pts(s, e, jag=.16):
    s, e = np.array(s, float), np.array(e, float); d = e - s; n = np.array([-d[1], d[0], 0]) / np.linalg.norm(d)
    return [s, s + d * .42 + n * jag, s + d * .58 - n * jag, e]


def partial_poly(pts, k):
    """The first fraction k (by length) of a polyline."""
    L = [np.linalg.norm(b - a) for a, b in zip(pts, pts[1:])]; tot = sum(L); goal = tot * k; out = [pts[0]]
    for (a, b), l in zip(zip(pts, pts[1:]), L):
        if goal <= l: out.append(a + (b - a) * goal / l); return out
        out.append(b); goal -= l
    return out


def bolt(s, e, k=1., glow=1.):
    pts = partial_poly(bolt_pts(s, e), max(.02, k)); g = VGroup()
    for w, col, o in ((26, VIOLET, .12 * glow), (13, VIOLET, .35 * glow), (6, CORE, 1.)):
        g.add(VMobject(stroke_width=w, color=col).set_points_as_corners([np.array(p) for p in pts]).set_stroke(opacity=o))
    if k > .97:
        e = np.array(e, float); d = (e - pts[-2]) / np.linalg.norm(e - pts[-2]); n = np.array([-d[1], d[0], 0])
        g.add(Polygon(e + d * .08, e - d * .26 + n * .15, e - d * .26 - n * .15, stroke_width=0).set_fill(CORE, 1))
    return g


class TabularDI(GridScene):
    TAIL = .35
    PHRASES = [('x squared sine x', 'x² sin x'), ('x squared', 'x²'), ('three diagonals', '3 diagonals'), ('three terms', '3 terms'),
               ('two columns', '2 columns')]

    def construct(self):
        self.drift = []; self.always_update_mobjects = True; self.here = HERE
        self.TL, self.WT, self.LINE = load_audio(HERE); self.w = make_w(self.WT); END = self.TOTAL = self.TL['duration'] + self.TAIL
        w, T = self.w, (lambda: self.renderer.time)
        self.add(Rectangle(width=9.4, height=16.4, stroke_width=0).set_fill(BGC, 1))
        self.caps = captions(self, caption_chunks(self.WT, self.LINE, [l['id'] for l in self.TL['lines']], phrases=self.PHRASES))

        # ------------------------------------------------ word clock
        tWithout, tU, tDv = w('h1', 'without'), w('h1', 'u'), w('h1', 'dv')
        tRew = self.LINE['h1']['end'] + .05; tBuild = w('s1', 'two')
        tLeft, tSq, tDiff, tDies = w('s1', 'left'), w('s1', 'squared'), w('s1', 'differentiate'), w('s1', 'dies')
        tSine, tAg1, tAnd, tAg2 = w('s2', 'sine'), w('s2', 'again'), w('s2', 'and'), w('s2', 'again', 2)
        tP1, tM1, tP2, tSecret = w('s3', 'plus'), w('s3', 'minus'), w('s3', 'plus', 2), w('s3', 'secret')
        tDiag = w('d1', 'diagonals'); tD1e = self.LINE['d1']['end']
        tThree, tThree2, tIntegral = w('d2', 'three'), w('d2', 'three', 2), w('d2', 'integral')
        tTrust, tBack = w('v1', 'trust'), w('v1', 'differentiate')
        tCancel, tExcept, tSineX = w('v2', 'cancels'), w('v2', 'except'), w('v2', 'sine')
        tWhy, tEach, tOne, tInt, tParts = w('w1', 'why'), w('w1', 'each'), w('w1', 'one'), w('w1', 'integration'), w('w1', 'parts')
        tEvery, tMinus = w('w1', 'every'), w('w1', 'minus')
        tYP1, tYM, tYP2 = w('w1', 'plus'), w('w1', 'minus', 2), w('w1', 'plus', 2)
        tLoop = w('lp', "that's")
        BOLT_T = [tDiag - .05, tD1e - .15, tD1e + .6]                      # the three diagonals fire
        TERM_T = [b + .45 for b in BOLT_T] + [BOLT_T[-1] + 1.15]           # their products land (and + C)

        def hook_tau(t):
            """Hook time: t at the start, t - END at the end, so the last frame is frame 0."""
            if t < tRew: return t
            if t >= tLoop: return t - END
            return None

        # ------------------------------------------------ impacts: shake and punch-in
        IMPACTS = [tU + .15, tDv + .15, tBuild + .05, tDies, *BOLT_T, tSineX + .45, tYP2]
        def shake(t):
            v = np.zeros(3); s = 0.
            for ti in IMPACTS:
                if 0 <= t - ti < .5:
                    a = np.exp(-(t - ti) * 9); v += .07 * a * np.array([np.sin(70 * (t - ti)), np.cos(53 * (t - ti)), 0]); s += .035 * a
            return v, 1 + s

        # ------------------------------------------------ background: faint grid and drifting sparks, full bleed
        rng = np.random.default_rng(7); STARS = rng.uniform([-4.6, -8.2], [4.6, 8.2], (70, 2)); SP = rng.uniform(.2, .7, 70)
        def backdrop():
            t = T(); g = VGroup()
            off = (t * .25) % .75
            for x in np.arange(-4.5, 4.6, .75): g.add(Line([x, -8.2, 0], [x, 8.2, 0], color=GRIDC, stroke_width=3.2).set_opacity(.6))
            for y in np.arange(-8.25, 8.3, .75): g.add(Line([-4.6, y + off, 0], [4.6, y + off, 0], color=GRIDC, stroke_width=3.2).set_opacity(.6))
            for (x, y), s in zip(STARS, SP):
                yy = (y + t * s * .6 + 8.2) % 16.4 - 8.2; tw = .5 + .5 * np.sin(t * 3 * s + x)
                g.add(Dot([x, yy, 0], radius=.035 + .04 * s, color=CYANE if s > .45 else VIOLET).set_opacity(.35 + .45 * tw))
            return bleed(g)
        self.add(redraw(backdrop))

        # ------------------------------------------------ the messy u/dv wall (hook only)
        WALL = [r'u = x^2,\quad dv = \sin x\,dx', r'du = 2x\,dx,\quad v = -\cos x', r'= -x^2\cos x + \int 2x\cos x\,dx',
                r'u = 2x,\quad dv = \cos x\,dx', r'du = 2\,dx,\quad v = \sin x', r'= 2x\sin x - \int 2\sin x\,dx',
                r'= -x^2\cos x + 2x\sin x - \int 2\sin x\,dx', r'\int 2\sin x\,dx = -2\cos x', r'\Rightarrow\ \ ?\,?\,?\ \ \text{sign?}']
        wall = VGroup(*[MathTex(s, font_size=46, color=PINK) for s in WALL]).arrange(DOWN, buff=.55, aligned_edge=LEFT)
        wall2 = VGroup(wall, wall.copy()).arrange(DOWN, buff=.55, aligned_edge=LEFT).move_to([-.2, 0, 0])
        WH = wall.height + .55
        def wall_m():
            t = T(); tau = hook_tau(t)
            if tau is None or TEXT_ONLY: return VGroup()
            o = 1.
            if tau >= tWithout: o = 1 - clamp((tau - tWithout) / .6)
            if t >= tLoop: o = clamp((t - tLoop) / .9)
            if o <= 0: return VGroup()
            y = (tau * 1.3) % WH; drop = 2.2 * clamp((tau - tWithout) / .6) ** 2 if tau >= tWithout else 0.
            m = wall2.copy().shift(UP * (y - WH / 2) + DOWN * drop).set_opacity(.2 * o)
            return m
        self.add(redraw(wall_m))

        # ------------------------------------------------ the table: headers, entries, signs, bolts
        hD = VGroup(RoundedRectangle(corner_radius=.16, width=1.5, height=.85, color=CYANE, stroke_width=5).set_fill(CYANE, .12), T_('D', CYANE, 70, 1.5))
        hI = VGroup(RoundedRectangle(corner_radius=.16, width=1.5, height=.85, color=GOLDE, stroke_width=5).set_fill(GOLDE, .12), T_('I', GOLDE, 70, 1.5))
        hD[1].move_to(hD[0]); hI[1].move_to(hI[0]); hD.move_to([XD, YH, 0]); hI.move_to([XI, YH, 0])
        hD, hI = neon(hD, CYANE, 4), neon(hI, GOLDE, 4)
        DS = [r'x^2', r'2x', r'2', r'0']; IS = [r'\sin x', r'-\cos x', r'-\sin x', r'\cos x']
        Dm = [neon(T_(s, CYANE if i < 3 else PINK, 76, 1.3).move_to([XD, y, 0]), CYANE if i < 3 else PINK, 5) for i, (s, y) in enumerate(zip(DS, ROWS))]
        Im = [neon(T_(s, GOLDE, 70, 1.3).move_to([XI, y, 0]), GOLDE, 5) for s, y in zip(IS, ROWS)]
        Sm = [neon(T_(s, WHITE if s == '+' else PINK, 84, 2.).move_to([XS, y, 0]), WHITE if s == '+' else PINK, 5) for s, y in zip('+-+', ROWS)]
        BS = [(np.array([XD + .7, ROWS[k], 0]), np.array([XI - .95, ROWS[k + 1] + .05, 0])) for k in range(3)]
        D_T = [tSq, tDiff + .2, tDiff + .55, tDies]; I_T = [tSine, tAg1, tAnd, tAg2]; S_T = [tP1, tM1, tP2]

        def drop_in(m, t, a, d=.28):
            """Falls into place from above with a little overshoot."""
            if t < a: return None
            k = clamp((t - a) / d); return faded(m.copy().shift(UP * .9 * (1 - ease_back(k))), min(1., k * 2))

        def table():
            t = T(); tau = hook_tau(t); g = VGroup(); sv, sc = shake(t)
            full = tau is not None
            rew = 1 - clamp((t - tRew) / .3) if tRew <= t < tBuild else None          # the rewind: everything flies out
            dim = 1 - .9 * env(t, tBack - .25, tWhy - .1, .35, .4)
            parts = []
            for hdr, a in ((hD, tBuild), (hI, tBuild + .12)):
                parts.append(hdr.copy() if full or rew is not None else drop_in(hdr, t, a, .25))
            for i, m in enumerate(Dm): parts.append(m.copy() if full or rew is not None else drop_in(m, t, D_T[i]))
            for i, m in enumerate(Im): parts.append(m.copy() if full or rew is not None else drop_in(m, t, I_T[i]))
            for i, m in enumerate(Sm):
                mm = m.copy() if full or rew is not None else drop_in(m, t, S_T[i], .22)
                if mm is not None and not full:
                    for tp in ((S_T[i],) + ((tYP1, tYM, tYP2)[i],)):
                        if tp <= t < tp + .45: mm.scale(1 + .45 * bump((t - tp) / .45))
                parts.append(mm)
            for p_ in parts:
                if p_ is None: continue
                if rew is not None: p_ = faded(p_.shift(UP * 1.6 * (1 - rew)), rew)
                g.add(p_)
            # the bolts
            for k, (s, e) in enumerate(BS):
                if full:
                    ph = (tau - .4 * k) % 1.2; fl = 1 - clamp(ph / .5)
                    g.add(bolt(s, e, 1., .45 + .55 * fl))
                elif rew is not None:
                    g.add(faded(bolt(s, e, 1., .5), rew))
                elif t >= BOLT_T[k]:
                    kk = clamp((t - BOLT_T[k]) / .25); fl = 0.
                    for tf in (BOLT_T[k], (tThree, tThree + .3, tThree2)[k], (tOne, tInt, tParts)[k]):
                        if tf <= t < tf + .5: fl = max(fl, 1 - (t - tf) / .5)
                    g.add(bolt(s, e, kk, .45 + .55 * max(fl, 1 - kk)))
                    g.add(burst(e, (t - BOLT_T[k]) / .4, CORE))
            # pops: the 0 dies, headers slam
            g.add(burst([XD, ROWS[3], 0], (t - tDies) / .45, PINK, .3, 1.1, 12))
            g.add(burst([CXs, YH, 0], (t - tBuild - .05) / .4, CYANE, .6, 2.2, 14))
            g.scale(sc, about_point=np.array([CXs, .8, 0])).shift(sv)
            return faded(g, dim) if dim < .999 else g
        self.add(redraw(table))

        # ------------------------------------------------ the answer line
        A = [r'=', r'-x^2\cos x', r'+\,2x\sin x', r'+\,2\cos x', r'+\,C']
        ans = VGroup(*[T_(s, WHITE, 70, 1.2) for s in A])
        r1 = VGroup(*ans[:3]).arrange(RIGHT, buff=.22); r2 = VGroup(*ans[3:]).arrange(RIGHT, buff=.22)
        VGroup(r1, r2).arrange(DOWN, buff=.25)
        if max(r1.width, r2.width) > 6.6: VGroup(r1, r2).scale(6.6 / max(r1.width, r2.width))
        r1.move_to([CXs, YA + .38, 0]); r2.move_to([CXs, YA - .42, 0])
        ans_n = [neon(m, VIOLET if i else WHITE, 4) for i, m in enumerate(ans)]
        frame_a = SurroundingRectangle(ans, buff=.22, corner_radius=.2, color=CYANE, stroke_width=5)
        flip = T_(r'(-)(-)=+', PINK, 44, 1.).move_to((BS[1][0] + BS[1][1]) / 2 + np.array([0, .55, 0]))

        def answer():
            t = T(); tau = hook_tau(t); g = VGroup(); sv, _ = shake(t)
            if tau is not None:
                g.add(*[m.copy() for m in ans_n])
                for k in range(3):                                                   # each term pulses as its bolt fires
                    ph = (tau - .4 * k) % 1.2
                    if ph < .45: g[k + 1].scale(1 + .14 * bump(ph / .45))
            elif tRew <= t < tBuild:
                o = 1 - clamp((t - tRew) / .3); g.add(*[faded(m.copy().shift(DOWN * 1.2 * (1 - o)), o) for m in ans_n])
            elif t >= TERM_T[0] - .45:
                for i, m in enumerate(ans_n):
                    a = TERM_T[max(0, i - 1)] if i else TERM_T[0]
                    if t < a - .45: continue
                    k = smooth(clamp((t - a + .45) / .45))
                    if i == 0: g.add(faded(m, k)); continue
                    src = (BS[i - 1][0] + BS[i - 1][1]) / 2 if i <= 3 else np.array([2.6, .2, 0])
                    mm = m.copy(); c = mm.get_center(); mm.move_to(src + (c - src) * k).scale(1.4 - .4 * k)
                    g.add(mm)
                    if t >= a: g.add(burst(c, (t - a) / .35, VIOLET, .25, .8))
                if BOLT_T[1] + .1 <= t < BOLT_T[1] + 1.3:                            # minus times minus: plus
                    g.add(faded(flip, env(t, BOLT_T[1] + .1, BOLT_T[1] + 1.0, .15, .3)))
                o = env(t, tIntegral - .1, tTrust - .2, .2, .3)
                if o > 0: g.add(faded(frame_a, o).scale(1 + .05 * bump(clamp((t - tIntegral + .1) / .5))))
            return g.shift(sv)
        self.add(redraw(answer))

        # ------------------------------------------------ the headline: the integral, and the hook chips
        HEAD = VGroup(T_(r'\int', WHITE, 84, 1.5), T_(r'x^2\sin x', WHITE, 80, 1.5), T_(r'\,dx', WHITE, 80, 1.5)).arrange(RIGHT, buff=.12)
        HEAD.move_to([CXs, 5.2, 0]); HEAD_N = neon(HEAD, CYANE, 4)
        def stamp(s_, ang, pos):
            c = chip(s_, PINK, size=66, pad=(.42, .22)); c[0].set_stroke(WHITE, 5)
            return c.rotate(ang).move_to(pos)
        chipU = stamp('NO u', .16, [-1.45, 1.95, 0]); chipV = stamp('NO dv', -.13, [.85, .35, 0])
        def headline():
            t = T(); tau = hook_tau(t); g = VGroup(faded(HEAD_N, 1 - env(t, tEach - .2, tLoop - .45, .3, .35)))
            if tSineX + .4 <= t < tSineX + 1.1:                                       # x^2 sin x lands back home
                k = (t - tSineX - .4) / .7
                for layer in g[0]: layer[1].scale(1 + .25 * bump(k), about_point=HEAD[1].get_center())
                g[0][2][1].set_color(CYANE)
                g.add(burst(HEAD[1].get_center(), k, CYANE, .5, 1.6, 14))
            if tau is not None and tau >= 0:
                for c, a in ((chipU, tU), (chipV, tDv)):
                    if tau >= a:
                        o = 1 - clamp((tau - tRew + .05) / .3)
                        k = clamp((tau - a) / .22); g.add(faded(c, o).scale(1.8 - .8 * ease(k)))          # slams down like a stamp
                        g.add(burst(c.get_center(), (tau - a - .15) / .4, PINK, .9, 1.9, 14))
            return g
        self.add(redraw(headline))

        # ------------------------------------------------ the "?" beside the signs (opened on "secret", closed on the last "plus")
        qb = VGroup(Circle(radius=.36, color=PINK, stroke_width=5).set_fill(PINK, .15), Text('?', font='Inter', weight=BOLD, font_size=44, color=PINK))
        tick = VGroup(Circle(radius=.36, color=CYANE, stroke_width=5).set_fill(CYANE, .15), Text('✓', font='DejaVu Sans', font_size=40, color=CYANE))
        qb[1].move_to(qb[0]); tick[1].move_to(tick[0]); qb.move_to([XS, YH, 0]); tick.move_to([XS, YH, 0])
        def question():
            t = T(); g = VGroup(); o = env(t, tSecret - .1, tWhy + 7.6, .2, .35)
            if o <= 0 or t >= tLoop: return g
            m = (tick if t >= tYP2 else qb).copy()
            m.rotate(.12 * np.sin(t * 5) * (t < tYP2))
            if tWhy <= t < tWhy + .5: m.scale(1 + .6 * bump((t - tWhy) / .5))
            if tYP2 <= t < tYP2 + .4: m.scale(1 + .5 * bump((t - tYP2) / .4))
            g.add(faded(m, o * (1 - .7 * env(t, tBack - .25, tWhy - .1, .3, .3))))
            return g
        self.add(redraw(question))

        # ------------------------------------------------ check: differentiate back; the pairs collide; x^2 sin x is left
        DV = {'p1L': (r'-2x\cos x', VIOLET, (-1.85, 2.3), 1, tBack), 'p1R': (r'+\,2x\cos x', VIOLET, (1.25, 2.3), 2, tBack + .35),
              'p2L': (r'+\,2\sin x', GOLDE, (-1.85, 1.0), 2, tBack + .35), 'p2R': (r'-2\sin x', GOLDE, (1.25, 1.0), 3, tBack + .7),
              'sv': (r'x^2\sin x', CYANE, (CXs, -.3), 1, tBack)}
        DVm = {k: neon(T_(s, c, 72, 1.3).move_to([x, y, 0]), c, 5) for k, (s, c, (x, y), _, _) in DV.items()}
        dlab = T_(r'\frac{d}{dx}', WHITE, 60, 1.).move_to([CXs, 3.55, 0])
        def check():
            t = T(); g = VGroup()
            if not (tBack - .3 <= t < tWhy + .2): return g
            o = 1 - clamp((t - tWhy + .2) / .35)
            g.add(faded(dlab, env(t, tTrust, tCancel, .2, .3)))
            for key, (s, c, pos, src_i, a) in DV.items():
                if t < a: continue
                k = smooth(clamp((t - a) / .45)); m = DVm[key].copy(); dst = m.get_center(); src = ans[src_i].get_center()
                m.move_to(src + (dst - src) * k).scale(.6 + .4 * k)
                pair = {'p1L': tCancel, 'p1R': tCancel, 'p2L': tCancel + .35, 'p2R': tCancel + .35}.get(key)
                if pair is not None and t >= pair:
                    kc = smooth(clamp((t - pair) / .35)); m.move_to(dst + (np.array([CXs, dst[1], 0]) - dst) * kc)
                    if kc >= 1:
                        g.add(burst([CXs, dst[1], 0], (t - pair - .35) / .45, c, .3, 1.3, 14)); continue
                if key == 'sv':
                    if tExcept <= t: m.scale(1 + .3 * smooth(clamp((t - tExcept) / .3)))
                    if t >= tSineX:
                        kf = smooth(clamp((t - tSineX) / .45)); m.move_to(m.get_center() + (HEAD[1].get_center() - m.get_center()) * kf)
                        if kf >= 1: continue
                g.add(faded(m, o))
            return g
        self.add(redraw(check))

        # ------------------------------------------------ why: uv - int v du; each round brings a minus
        F = VGroup(T_(r'\int u\,dv', WHITE, 64, 1.1), T_(r'=', WHITE, 64, 1.1), T_(r'uv', WHITE, 64, 1.1), T_(r'-', PINK, 72, 2.),
                   T_(r'\int v\,du', WHITE, 64, 1.1)).arrange(RIGHT, buff=.2).move_to([CXs, 5.2, 0])
        F_N = neon(F, VIOLET, 4)
        rnd = [VGroup(Circle(radius=.27, color=VIOLET, stroke_width=4).set_fill(BGC, 1), Text(str(k + 1), font='Inter', weight=BOLD, font_size=30, color=CORE))
               for k in range(3)]
        for k, r in enumerate(rnd): r[1].move_to(r[0]); r.move_to((BS[k][0] + BS[k][1]) / 2 + np.array([.0, -.55, 0]))
        flipc = [T_(r'\times(-1)', PINK, 50, 1.2).move_to([XS + .05, (ROWS[k] + ROWS[k + 1]) / 2, 0]) for k in range(2)]
        def why():
            t = T(); g = VGroup()
            o = env(t, tEach - .2, tLoop - .3, .3, .35)
            if o <= 0: return g
            f = faded(F_N, o)
            if tMinus - .05 <= t < tMinus + .6: f[2][3].scale(1 + .6 * bump((t - tMinus + .05) / .65))
            g.add(f)
            for r, a in zip(rnd, (tOne, tInt, tParts)):
                if t >= a: g.add(faded(r, o).scale(popk(t, a, .25)))
            for k, c in enumerate(flipc):
                a = tMinus + .25 + .4 * k
                if t >= a:
                    kk = smooth(clamp((t - a) / .45)); m = faded(c, o); dst = m.get_center(); src = F[3].get_center()
                    m.move_to(src + (dst - src) * kk).scale(.6 + .4 * kk); g.add(m)
            return g
        self.add(redraw(why))

        self.add(self.caps)
        self.run(END)
        (HERE / 'audio' / 'sfx_events.json').write_text(json.dumps({'events': [], 'drift': self.drift, 'end': self.t}))
