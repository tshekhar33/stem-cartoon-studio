"""The Grid Machine, Episode 1 remake: "These four numbers just flattened an entire sheet into one line." (owner VO)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep1v2
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep1v2
Stills: GRID_STILLS=0,9.8,14.8,24.5,28.5,33.2,37,44,51,55,61.7 manim -r 540,960 --fps 1 --disable_caching scene.py Ep1v2

Structure (SCRIPT.md): frame 0 is the reel's most satisfying motion, the sheet collapsing under [[2,3],[4,6]] while the
AREA meter falls; rewind; the machine with [[2,1],[1,3]] makes every square 5x bigger; where is 5 hiding? the diagonals
throw out tiles, 6 - 1 = 5; then 2 3 4 6: grow or shrink? (3-2-1); 12 - 12 = 0 before the lever; the lever: both arrows
land on one line, the square has nowhere to go, the whole sheet folds flat; "that zero has a name: the determinant. And
it's exactly why" runs into the first line, while the sheet rewinds and Pip pulls again: the last frame is frame 0.
Look: midnight palette (src/shorts_style.py) on the full-bleed sheet; one test against the cream-paper series.
"""
from manim import *
import sys, json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from gridkit import *  # noqa: E402,F403
import stickman, fbkit  # noqa: E402

config.frame_height = 16; config.frame_width = 9
BGC, FG, MUTE, CYAN, GOLDN, CORALN, TEALN = '#14161B', '#ECEFF4', '#8B93A1', '#58C4DD', '#F9D65C', '#FC6255', '#5CD0B3'
stickman.INK, stickman.FAR, stickman.FACE = FG, MUTE, '#262A33'          # Pip, light on dark
ROOT = HERE.parents[2]

O = np.array([-.5, -.8]); U = .8                                         # the sheet's origin and square size
MA = np.array([[2., 1.], [1., 3.]]); MB = np.array([[2., 3.], [4., 6.]])
SHEET = Panel(x0=-4.75, x1=4.75, y0=-8.25, y1=8.25, anchor=tuple(O), unit=U, pad=0.)
DISP_C = np.array([-1.35, 5.1, 0]); METER_C = np.array([1.95, 5.1, 0])
CAP_C = np.array([.55, -3.05, 0])
TILE = .38


def LA(u): return np.eye(2) + u * (MA - np.eye(2))                       # area 1 + 3u + u^2: grows steadily to 5


def LB(u):
    """Collapse path: both arrows turn onto the line y = 2x first (area falls to 0 by u = 0.6), then stretch to (2,4), (3,6)."""
    a = ease(clamp(u / .6)); k = smooth(clamp((u - .6) / .4)); th = np.arctan2(2, 1)
    t1, t2 = a * th, np.pi / 2 + a * (th - np.pi / 2)
    l1, l2 = 1 + k * (np.hypot(2, 4) - 1), 1 + k * (np.hypot(3, 6) - 1)
    return np.array([[l1 * np.cos(t1), l2 * np.cos(t2)], [l1 * np.sin(t1), l2 * np.sin(t2)]])


def P3(v): return np.array([O[0] + U * v[0], O[1] + U * v[1], 0.])


def dark_caption(s):
    s = s.replace('...', '…')
    t = Text(s, font='Inter', weight=BOLD, font_size=44, color=FG)
    if t.width > 4.6: t.scale_to_fit_width(4.6)
    box = RoundedRectangle(corner_radius=.2, width=t.width + .5, height=t.height + .34, stroke_width=0).set_fill('#0B0D11', .86)
    return VGroup(box, t).move_to(CAP_C)


fbkit.caption_mob = dark_caption                                          # captions() looks it up at call time


def tile(col, op=1.):
    return Square(TILE, stroke_width=3, color=col).set_fill(col, .55 * op).set_stroke(opacity=op)


def block(n_rows, n_cols, center, col):
    g = VGroup(*[tile(col) for _ in range(n_rows * n_cols)]).arrange_in_grid(n_rows, n_cols, buff=.05)
    return g.move_to(center)


def make_bg():
    bg = VGroup(Rectangle(width=9.4, height=16.4, stroke_width=0).set_fill(BGC, 1))
    for k in range(10):                                                   # a soft glow behind the sheet: the vignette, in vectors
        bg.add(Circle(radius=7.5 - .65 * k, stroke_width=0).set_fill('#232833', .07).move_to([O[0] + .5, O[1] + 1.5, 0]))
    return bg


class BgOnly(Scene):
    """The background alone: the reference image for tools/safe_zone_check.py --bg-image."""
    def construct(self): self.add(make_bg()); self.wait(1 / config.frame_rate)


class Ep1v2(GridScene):
    EP = 1
    TAIL = .35                                                            # the last word runs straight into the first
    PIP_X, PIP_SCALE = -3.3, 1.0
    PHRASES = [('two three four six', '2, 3, 4, 6'), ('diagonal six', 'diagonal: 6'), ('other diagonal one', 'other diagonal: 1'),
               ('six minus one', '6 − 1'), ('twelve minus twelve', '12 − 12'), ('twelve', '12'), ('five', '5'),
               ('four numbers', '4 numbers')]

    def construct(self):
        self.drift = []; self.always_update_mobjects = True; self.here = HERE
        self.TL, self.WT, self.LINE = load_audio(HERE); self.w = make_w(self.WT); END = self.TOTAL = self.TL['duration'] + self.TAIL
        self.add(make_bg())
        self.caps = captions(self, caption_chunks(self.WT, self.LINE, [l['id'] for l in self.TL['lines']], phrases=self.PHRASES))
        p = self.pip = Pip(lambda: self.renderer.time, x=self.PIP_X, floor=self.FLOOR, scale=self.PIP_SCALE, yaw=25.,
                           env=voice_envelope(HERE / 'audio' / 'narration.wav'),
                           beats=stress_beats(self.WT, [l['id'] for l in self.TL['lines']]))
        for l in self.TL['lines']: p.talking(l['start'] - .04, l['end'] + .06)
        w, T = self.w, (lambda: self.renderer.time)

        # ------------------------------------------------ word clock
        tRew = w('s1', 'this'); tWatch = w('s1', 'watch'); tS1e = self.LINE['s1']['end']
        tPullA = tS1e + .75; tWarpA = tPullA + .35; tEvery = w('t1', 'every'); tFive = w('t1', 'five')
        tFive2, tWhere, tNums = w('t2', 'five'), w('t2', 'where'), w('t2', 'numbers')
        tMul, tSix, tOther, tOne, tSixB, tMinus, tOne2, tFiveR = (w('r1', 'multiply'), w('r1', 'six'), w('r1', 'other'), w('r1', 'one'),
                                                                   w('r1', 'six', 2), w('r1', 'minus'), w('r1', 'one', 2), w('r1', 'five'))
        tBut, tTwo, tThree, tFour, tSix6 = w('e1', 'but'), w('e1', 'two'), w('e1', 'three'), w('e1', 'four'), w('e1', 'six')
        tGrow, tLock, tE1e = w('e1', 'grow'), w('e1', 'lock'), self.LINE['e1']['end']
        tThis2, t12a, tOth2, t12b, t12c, tMin2, tZero = (w('e2', 'this'), w('e2', 'twelve'), w('e2', 'other'), w('e2', 'twelve', 2),
                                                          w('e2', 'twelve', 3), w('e2', 'minus'), w('e2', 'zero'))
        tE2e = self.LINE['e2']['end']; tPullB = tE2e + .55; tWarpB = tPullB + .3
        tBoth, tLine, tGo, tWhole, tFlat = w('e3', 'both'), w('e3', 'line'), w('e3', 'go'), w('e3', 'whole'), w('e3', 'flat')
        tE3e = self.LINE['e3']['end']
        tName, tDet, tAnd = w('lp', 'zero'), w('lp', 'determinant'), w('lp', 'and')
        tLoopPull = tAnd + .95; tLoopFwd = tLoopPull + .2
        tCD = tE1e + .25

        # ------------------------------------------------ the sheet's matrix at time t (and which machine is loaded)
        def uB_hook(t): return .25 + .35 * clamp(t / 3.4) + .2 * smooth(clamp((t - 3.4) / 1.2))   # moving at frame 0; flat on 'line'
        def uB_main(t):
            if t < tLine + .25: return .6 * ease(clamp((t - tWarpB) / (tLine + .25 - tWarpB)))
            if t < tWhole: return .6 + .08 * (t - tLine - .25) / (tWhole - tLine - .25)      # keeps creeping: never still
            return .68 + .32 * smooth(clamp((t - tWhole) / (tE3e + 1.9 - tWhole)))

        def state(t):
            """(matrix, numbers in the display)"""
            if t < tRew: return LB(uB_hook(t)), MB
            if t < tRew + 1.6:
                k = smooth((t - tRew) / 1.6); return LB(uB_hook(tRew) * (1 - k)), (MB if k < .5 else MA)
            if t < tBut: return LA(ease(clamp((t - tWarpA) / 2.3))), MA
            if t < tWarpB:
                k = smooth(clamp((t - tBut) / .9)); disp = MA.copy()
                for (i, j), tw in (((0, 1), tThree), ((1, 0), tFour), ((1, 1), tSix6)):
                    if t >= tw: disp[i, j] = MB[i, j]
                return LA(1 - k), disp
            if t < tAnd: return LB(uB_main(t)), MB
            if t < tLoopFwd: return LB(1 - smooth(clamp((t - tAnd) / .7))), MB
            return LB(.25 * clamp((t - tLoopFwd) / (END - tLoopFwd)) ** 1.4), MB         # lands on frame 0's state

        def lever(t):
            """0 up, 1 pulled down."""
            if t < tRew + .1: return 1.
            if t < tRew + .4: return 1 - ease_back(clamp((t - tRew - .1) / .3))
            if t < tBut: return smooth(clamp((t - tPullA) / .55))
            if t < tBut + .3: return 1 - ease_back(clamp((t - tBut) / .3))
            if t < tAnd: return smooth(clamp((t - tPullB) / .55))
            if t < tAnd + .3: return 1 - ease_back(clamp((t - tAnd) / .3))
            return smooth(clamp((t - tLoopPull) / .45))

        # ------------------------------------------------ the full-bleed sheet, the gold square and the two arrows
        def sheet_m():
            t = T(); L, _ = state(t)
            g = VGroup(SHEET.grid((0., 0.), 1., L, col=CYAN, axis_col=MUTE, sw=2.4, axis_sw=4.))
            sv = np.linalg.svd(L, compute_uv=False)[-1]; g[0].set_stroke(opacity=.32 * clamp(.3 + 2.2 * sv))   # bunched lines: softer
            for m in g[0]:
                if m.get_color() == ManimColor(MUTE): m.set_stroke(opacity=.75)
            sq = Polygon(*[P3(L @ np.array(v, float)) for v in ((0, 0), (1, 0), (1, 1), (0, 1))], color=GOLDN, stroke_width=5)
            sq.set_fill(GOLDN, .48 + .1 * np.sin(2 * np.pi * .7 * t))                  # a slow glow: the picture is never still
            if tWatch - .1 <= t < tWatch + .7: sq.scale(1 + .22 * bump((t - tWatch + .1) / .8))
            if abs(np.linalg.det(L)) < .02: sq = Line(P3((0, 0)), P3(L @ np.array([1., 1.])), color=GOLDN, stroke_width=7)
            arr = VGroup(*[Arrow(P3((0, 0)), P3(L @ v), buff=0, color=c, stroke_width=9, max_tip_length_to_length_ratio=.18,
                                 max_stroke_width_to_length_ratio=30) for v, c in ((np.array([1., 0.]), CORALN), (np.array([0., 1.]), TEALN))])
            sp = VGroup()
            if tLine + .3 <= t < tAnd + .2:                                            # sparks run along the flattened sheet
                d = np.array([1., 2.]) / np.sqrt(5); o = clamp((t - tLine - .3) / .4) * (1 - clamp((t - tAnd) / .2))
                for k in range(5):
                    u = ((t - tLine) * .22 + k / 5) % 1; c = P3(d * (-9 + 18 * u) / U * U)
                    sp.add(Dot(c, radius=.16, color=GOLDN).set_opacity(.18 * o), Dot(c, radius=.07, color=GOLDN).set_opacity(.9 * o))
            return bleed(VGroup(g, sq, arr, sp))
        self.add(redraw(sheet_m))

        # ------------------------------------------------ the machine's display (four numbers) and the AREA meter
        disp_box = RoundedRectangle(corner_radius=.22, width=3.0, height=1.75, color=MUTE, stroke_width=4).set_fill('#1C1F27', .96).move_to(DISP_C)
        disp_lab = Text('GRID MACHINE', font='Inter', weight=BOLD, font_size=20, color=MUTE).move_to(DISP_C + UP * .66)
        meter_box = RoundedRectangle(corner_radius=.22, width=2.35, height=1.75, color=MUTE, stroke_width=4).set_fill('#1C1F27', .96).move_to(METER_C)
        num_cache, txt_cache = {}, {}

        def num(v, col=FG, size=78):
            key = (v, col, size)
            if key not in num_cache: num_cache[key] = MathTex(str(int(v)), font_size=size, color=col).set_stroke(col, 1.2)
            return num_cache[key].copy()

        def txt(s, col, size):
            key = (s, col, size)
            if key not in txt_cache: txt_cache[key] = Text(s, font='Inter', weight=BOLD, font_size=size, color=col)
            return txt_cache[key].copy()

        CELL = {(i, j): DISP_C + np.array([(j - .5) * 1.05, (.5 - i) * .62 - .08, 0]) for i in range(2) for j in range(2)}
        brk = VGroup(*[Line(DISP_C + np.array([s * 1.12, -.68, 0]), DISP_C + np.array([s * 1.12, .52, 0]), color=FG, stroke_width=5) for s in (-1, 1)],
                     *[Line(DISP_C + np.array([s * 1.12, y, 0]), DISP_C + np.array([s * .97, y, 0]), color=FG, stroke_width=5) for s in (-1, 1) for y in (-.68, .52)])

        def display():
            t = T(); _, D = state(t); g = VGroup(disp_box.copy(), disp_lab.copy(), brk.copy())
            pulse = env(t, tNums - .1, tNums + .9, .15, .3)
            for (i, j), c in CELL.items():
                m = num(D[i, j]).move_to(c)
                for tw, ij in ((tThree, (0, 1)), (tFour, (1, 0)), (tSix6, (1, 1))):
                    if tBut < t and (i, j) == ij and tw <= t < tw + .3: m.scale(1 + .4 * (1 - ease((t - tw) / .3)))
                if pulse > 0: m.scale(1 + .12 * pulse * np.sin((t - tNums) * 9) ** 2)
                g.add(m)
            for t0, t1, a, b, col in ((tMul, tSix + .9, (0, 0), (1, 1), CORALN), (tOther - .1, tOne + .9, (0, 1), (1, 0), TEALN),
                                      (tThis2, t12a + .9, (0, 0), (1, 1), CORALN), (tOth2 - .1, t12b + .9, (0, 1), (1, 0), TEALN)):
                o = env(t, t0, t1, .2, .3)
                if o > 0:
                    k = smooth(clamp((t - t0) / .35)); s, e = CELL[a] + (CELL[a] - CELL[b]) * .25, CELL[b] + (CELL[b] - CELL[a]) * .25
                    g.add(Line(s, s + (e - s) * k, color=col, stroke_width=10).set_opacity(.85 * o))
            return g
        self.add(redraw(display))

        def meter():
            t = T(); L, _ = state(t); a = abs(np.linalg.det(L))
            v = f'{a:.0f}' if abs(a - round(a)) < .015 else f'{a:.2f}'
            lab = 'DETERMINANT' if tDet - .05 <= t < tAnd else 'AREA'
            g = VGroup(meter_box.copy(), txt(lab, MUTE, 17 if len(lab) > 5 else 22).move_to(METER_C + UP * .5))
            col = GOLDN if a > .015 else CORALN
            n = txt(v, col, 64).move_to(METER_C + DOWN * .18)
            for tk in (tFive, tFiveR, tLine + .25):
                if tk <= t < tk + .35: n.scale(1 + .35 * (1 - ease((t - tk) / .35)))
            g.add(n)
            return g
        self.add(redraw(meter))

        # ------------------------------------------------ tiles: the diagonals' products, cancelling in pairs
        r_cor = block(2, 3, (-2.45, 2.95, 0), CORALN); r_tea = block(1, 1, (1.55, 2.95, 0), TEALN)
        e_cor = block(2, 6, (-2.35, 2.9, 0), CORALN); e_tea = block(3, 4, (1.45, 2.9, 0), TEALN)
        parallelogram_c = P3(MA @ np.array([.5, .5]))
        UNITS = [np.array([2.7, -.15 + .62 * k, 0]) for k in range(5)]
        unit_sq = Square(.52, color=GOLDN, stroke_width=4).set_fill(GOLDN, .35)
        tCount = w('t1', 'now')

        def units():
            t = T(); g = VGroup(); o = env(t, tCount, tBut - .1, .1, .35)
            if o <= 0: return g
            for k, c in enumerate(UNITS):
                a = tCount + .33 * k
                if t >= a: g.add(faded(unit_sq.copy().move_to(c).scale(popk(t, a, .25)), o))
            return g
        self.add(redraw(units))

        def drop(m, t, t0, src, i, n):
            """Tile m flies from the display (src) to its place, staggered."""
            k = smooth(clamp((t - t0 - .04 * i) / .45)); c = src + (m.get_center() - src) * k
            return m.copy().move_to(c).scale(.5 + .5 * k)

        def tiles():
            t = T(); g = VGroup()
            # A: 6 coral, 1 teal; teal cancels one coral; 5 fly into the gold shape
            o = env(t, tSix - .05, tBut - .2, .1, .3)
            if o > 0:
                for i, m in enumerate(r_cor):
                    if i == 5 and t >= tMinus + .55: continue
                    mm = drop(m, t, tSix - .05, CELL[(0, 0)] / 2 + CELL[(1, 1)] / 2, i, 6)
                    if i < 5 and t >= tFiveR - .1:
                        k = smooth(clamp((t - tFiveR + .1 - .05 * i) / .5)); mm.move_to(mm.get_center() + (UNITS[i] - mm.get_center()) * k)
                        if t >= tBut - .1: continue
                    g.add(faded(mm, o))
                if tOne - .05 <= t < tMinus + .55:
                    mm = drop(r_tea[0], t, tOne - .05, CELL[(0, 1)] / 2 + CELL[(1, 0)] / 2, 0, 1)
                    if t >= tMinus:
                        k = smooth(clamp((t - tMinus) / .5)); mm.move_to(mm.get_center() + (r_cor[5].get_center() - mm.get_center()) * k)
                    g.add(faded(mm, o))
                if tMinus + .5 <= t < tMinus + .9:                                      # the pop
                    k = (t - tMinus - .5) / .4; g.add(Circle(radius=.15 + .45 * k, color=FG, stroke_width=6 * (1 - k)).move_to(r_cor[5].get_center()))
            # B: 12 coral, 12 teal; they cancel in pairs; nothing left
            o = env(t, t12a - .05, tPullB, .1, .3)
            if o > 0:
                for i, m in enumerate(e_cor):
                    tp = tMin2 + .1 + .07 * i
                    if t >= tp + .45: continue
                    g.add(faded(drop(m, t, t12a - .05, CELL[(0, 0)] / 2 + CELL[(1, 1)] / 2, i, 12), o))
                for i, m in enumerate(e_tea):
                    if t < t12b - .05: break
                    tp = tMin2 + .1 + .07 * i
                    if t >= tp + .45: continue
                    mm = drop(m, t, t12b - .05, CELL[(0, 1)] / 2 + CELL[(1, 0)] / 2, i, 12)
                    if t >= tp:
                        k = smooth(clamp((t - tp) / .4)); mm.move_to(mm.get_center() + (e_cor[i].get_center() - mm.get_center()) * k)
                    g.add(faded(mm, o))
                for i in range(12):
                    tp = tMin2 + .1 + .07 * i + .4
                    if tp <= t < tp + .35:
                        k = (t - tp) / .35; g.add(Circle(radius=.12 + .35 * k, color=FG, stroke_width=5 * (1 - k)).move_to(e_cor[i].get_center()))
                o2 = env(t, tZero - .05, tPullB + .4, .1, .3)                             # the prediction, before the lever
                if o2 > 0:
                    z = txt('→ 0', CORALN, 96).move_to([-.4, 3.0, 0]); g.add(faded(z.scale(popk(t, tZero - .05)), o2 * o))
            return g
        self.add(redraw(tiles))

        # ------------------------------------------------ grow or shrink? 3-2-1
        chips = VGroup(chip('GROW', '#B8901A', size=40), chip('SHRINK', '#2B7E95', size=40)).arrange(RIGHT, buff=.5).move_to([-.45, 3.35, 0])
        digits = [MathTex(n, font_size=180, color=CORALN).set_stroke(CORALN, 2).move_to([-.45, 1.75, 0]) for n in '321']

        def guess():
            t = T(); g = VGroup(); o = env(t, tGrow - .05, tThis2 - .1, .2, .3)
            if o > 0: g.add(faded(chips, o).scale(min(1., popk(t, tGrow - .05))))
            for k in range(3):
                a = tCD + k
                if a <= t < a + .85:
                    g.add(faded(digits[k].copy().scale(1.5 - .5 * ease(clamp((t - a) / .25))), min(1., (t - a) / .1) * (1 - clamp((t - a - .6) / .25))))
            return g
        self.add(redraw(guess))

        # ------------------------------------------------ the lever on its console, beside Pip
        PIV = np.array([-2.35, -2.95, 0])
        def knob(u): a = np.pi / 2 + .3 + .8 * u; return PIV + .95 * np.array([np.cos(a), np.sin(a), 0])
        console = VGroup(RoundedRectangle(corner_radius=.1, width=.8, height=.95, color=MUTE, stroke_width=4).set_fill('#262A33', 1).move_to(PIV + DOWN * .48),
                         Circle(radius=.06, color=GOLDN, stroke_width=0).set_fill(GOLDN, 1).move_to(PIV + DOWN * .75 + RIGHT * .22))
        def lever_m():
            t = T(); u = lever(t); kb = knob(u)
            return VGroup(console.copy(), Line(PIV, kb, color=FG, stroke_width=9), Circle(radius=.13, color=FG, stroke_width=4).set_fill(CORALN, 1).move_to(kb),
                          Dot(PIV, radius=.07, color=FG))
        self.add(redraw(lever_m))

        # ------------------------------------------------ Pip: pulls, watches, points, predicts, pulls again
        def hold_lever(t0, t1, side='L'):
            for j in range(int((t1 - t0) / .1) + 1):
                tk = t0 + .1 * j; p.arm(tk, side, 'hold', .1, at=tuple(knob(lever(tk + .1))[:2]))
        hold_lever(-1, tRew + .05); p.expression(-1, 'surprised'); p.look(-1, (0., .5), 0); p.lean.set(-1, 7., 0)
        p.arm(tRew + .1, 'L', 'rest', .35); p.arm(tRew + .45, 'L', 'talk', .4); p.look(tRew + .2, None); p.expression(tRew, 'sly')
        p.arm(tWatch - .1, 'L', 'point', .35, at=tuple(P3((.5, .5))[:2])); p.look(tWatch, tuple(P3((.5, .5))[:2]))
        p.arm(tS1e + .1, 'L', 'hold', .35, at=tuple(knob(0)[:2])); hold_lever(tS1e + .45, tPullA + .7); p.expression(tPullA, 'grin')
        p.arm(tPullA + .8, 'L', 'rest', .4); p.look(tPullA + .4, tuple(parallelogram_c[:2])); p.lean.set(tPullA, 9., .4); p.lean.set(tPullA + 1.2, 3., .5)
        p.arm(tEvery + .2, 'L', 'talk', .4); p.look(tEvery + 1.5, None)
        p.arm(tFive - .1, 'L', 'point', .35, at=tuple(METER_C[:2] + np.array([0., -.6]))); p.expression(tFive, 'grin'); p.look(tFive, tuple(METER_C[:2]))
        p.arm(tFive + 1.2, 'L', 'talk', .4); p.look(tFive2, None)
        p.arm(tWhere - .1, 'L', 'chin', .45); p.expression(tWhere, 'think'); p.look(tWhere + .3, tuple(DISP_C[:2]))
        p.arm(tMul - .1, 'L', 'point', .35, at=tuple(DISP_C[:2] + np.array([0., -.5]))); p.expression(tMul, 'smile')
        p.arm(tSixB - .1, 'L', 'point', .35, at=(-2.45, 2.9)); p.look(tSixB, (-2.45, 2.9))
        p.expression(tFiveR, 'grin'); p.nod(tFiveR); p.arm(tFiveR + .4, 'L', 'talk', .4); p.look(tFiveR + .6, None)
        p.arm(tBut - .05, 'L', 'rest', .3); p.arm(tTwo, 'L', 'count', .35)
        p.shrug(tGrow, .5); p.expression(tGrow, 'think'); p.arm(tGrow, 'both', 'shrug', .25)
        p.arm(tLock - .05, 'both', 'fold', .45); p.expression(tLock, 'sly')
        p.arm(tThis2 - .1, 'both', 'rest', .3); p.arm(tThis2 + .2, 'L', 'point', .35, at=(-2.35, 2.9)); p.look(tThis2, tuple(DISP_C[:2]))
        p.arm(tOth2 - .1, 'L', 'point', .35, at=(1.45, 2.9)); p.look(tOth2, (1.45, 2.9))
        p.expression(tZero - .05, 'surprised'); p.look(tZero, (-.4, 3.)); p.arm(tZero + .2, 'L', 'talk', .3)
        p.arm(tE2e + .05, 'L', 'hold', .35, at=tuple(knob(0)[:2])); hold_lever(tE2e + .4, tPullB + .7); p.expression(tPullB, 'grin')
        p.arm(tPullB + .8, 'L', 'rest', .4); p.look(tPullB + .3, tuple(P3((1., 2.))[:2])); p.lean.set(tPullB, 9., .4)
        p.expression(tLine, 'surprised'); p.look(tLine, (0., 1.)); p.lean.set(tGo, 3., .5)
        p.expression(tFlat, 'grin'); p.jump(tFlat - .1, .2)
        p.look(tE3e + .8, None); p.arm(tName - .1, 'L', 'talk', .4); p.expression(tName, 'smile')
        p.arm(tDet - .1, 'L', 'point', .35, at=tuple(METER_C[:2] + np.array([0., -.6]))); p.look(tDet, tuple(METER_C[:2]))
        p.arm(tAnd + .1, 'L', 'hold', .4, at=tuple(knob(0)[:2])); hold_lever(tAnd + .5, END + .1); p.look(tAnd + .4, (0., .5))
        p.expression(tAnd + .3, 'sly'); p.expression(tLoopFwd + .2, 'surprised'); p.lean.set(tLoopPull, 7., .4)

        self.add(redraw(lambda: self.pip.draw(self.renderer.time)) if not TEXT_ONLY else VGroup(), self.caps)
        self.run(END)
        (HERE / 'audio' / 'sfx_events.json').write_text(json.dumps({'events': [], 'drift': self.drift, 'end': self.t}))
