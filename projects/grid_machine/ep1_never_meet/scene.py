"""The Grid Machine, Episode 1: "Which one never meets black?" (Class 10: a pair of linear equations; ElevenLabs voice)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep1
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep1
Structure (reel playbook, reports/Reel hooks retention playbook.md): one question opens at 0 s and stays open until the
payoff at ~53 s. Frame 0: red and blue sliding in beside black, Pip squinting through binoculars, the question with two
candidate answers. 4-7 s foreshadow (an empty 2x2 grid; "from the equations alone"). 8-17 s gaps measured, mini-loop
"where does blue hit?" -> 18-22 s slide along black, blue hits at (-36, 25) -> 24 s re-hook "sliding can't prove never"
-> 28 s prediction (lock in) with the slide running to a million -> 32-47 s the test, a1b2 - a2b1, for both pairs (progress
dots) -> 48 s same tilt, gap never closes -> 53-59 s payoff on the frame-0 picture -> 60-64 s twist: the zero has a name
in Class 12 and flattens a whole sheet; the machine starts; "Next:" chip; hard stop mid-flatten.
Lines: black 2x + 3y = 3, red 4x + 6y = -3 (2*6 - 4*3 = 0: parallel), blue 5x + 8y = 20 (2*8 - 5*3 = 1: meets at (-36, 25)).
"""
from manim import *
import sys
from pathlib import Path
import numpy as np
import json

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from gridkit import *  # noqa: E402,F403

config.frame_height = 16; config.frame_width = 9
K, R_, B_ = (2, 3, 3), (4, 6, -3), (5, 8, 20)             # black, red, blue: a x + b y = c
PAN = Panel()
RX = PAN.U * 4.0                                         # rulers at graph x = -4 and +4 from the centre: blue's gap 1.33 / 1.67
CARD_C = np.array([-.9, -1.81, 0])                       # the 2x2 grid lives where the machine's window will be
SLOPE = np.arctan2(-2, 3)


def cam_of(s): return np.array([s, (3 - 2 * s) / 3])     # the camera rides along black


class Ep1(GridScene):
    EP = 1
    PHRASES = [('one and a half', '1.5'), ('one point three', '1.3'), ('one point seven', '1.7'), ('thirty-six', '36'),
               ('two times six', '2 × 6'), ('four times three', '4 × 3'), ('twelve minus twelve', '12 − 12'),
               ('two times eight', '2 × 8'), ('five times three', '5 × 3'), ('sixteen minus fifteen', '16 − 15'),
               ('ten', '10'), ('twenty', '20'), ('a million', '1,000,000'), ('class twelve', 'Class 12')]

    def construct(self):
        self.setup_grid(HERE, yaw=22.)
        w, T, p = self.w, (lambda: self.renderer.time), self.pip
        END = self.TOTAL

        # ------------------------------------------------ times (all from the narration's word clock)
        tF = w('f1', 'by'); tLegend = w('f1', 'liar'); tCard = w('f1', 'equations')
        tRed1, tRed1L, tRed2 = w('b1', 'red'), w('b1', 'one'), w('b1', 'at')
        tBlue1, tBlue1L, tBlue2, tBlue2L = w('b2', 'blue'), w('b2', 'one'), w('b2', 'one', 2), w('b2', 'seven')
        tClose, tWhere = w('b2', 'closing'), w('b2', 'but')
        tSlide, tTen, tTwenty, tThere = w('b3', 'slide'), w('b3', 'ten'), w('b3', 'twenty'), w('b3', 'there')
        tBut, tRedFar, tMillion = w('b4', 'but'), w('b4', 'red'), w('b4', 'million')
        tLock, tGuess = w('p1', 'lock'), w('p1', 'guess')
        tTest, tCross, tNums = w('c1', "here's"), w('c1', 'cross-multiply'), w('c1', 'numbers')
        r_two, r_minus, r_four, r_12, r_0 = w('c1', 'two'), w('c1', 'minus'), w('c1', 'four'), w('c1', 'twelve'), w('c1', 'zero')
        tBlueC, b_two, b_minus, b_five, b_16, b_1 = w('c2', 'blue'), w('c2', 'two'), w('c2', 'minus'), w('c2', 'five'), w('c2', 'sixteen'), w('c2', 'one')
        tZero, tTilt, tGap, tCloses = w('c3', 'zero'), w('c3', 'tilt'), w('c3', 'gap'), w('c3', 'closes')
        tSo, tNever, tEver, tAny, tMust = w('pay', 'so'), w('pay', 'never'), w('pay', 'ever'), w('pay', 'any'), w('pay', 'must')
        tTw, tClass, tFlat = w('tw', 'but'), w('tw', 'class'), w('tw', 'flattens')
        tCD = tGuess + .5                                   # 3-2-1 over the running slide
        tPanEnd = tCD + 2.85

        # ------------------------------------------------ the slide along black: stop-go on the counts, then a log sweep to a million
        moves = [(tSlide + .35, tTen + .15, 0., -10.), (tTen + .35, tTwenty + .15, -10., -20.), (tTwenty + .4, tThere + .08, -20., -36.)]
        L0, L1 = np.log10(36.), 6.

        def s_of(t):
            if t >= tTest + 1.0: return 0.                   # reset under the build's cover
            if t >= tRedFar:
                return -10 ** (L0 + (L1 - L0) * smooth(clamp((t - tRedFar) / (tPanEnd - tRedFar))))
            s = 0.
            for a, b, x0, x1 in moves:
                if t >= a: s = x0 + (x1 - x0) * smooth(clamp((t - a) / (b - a)))
            return s

        def speed(t): return PAN.U * abs(s_of(t + .01) - s_of(t - .01)) / .02 * 1.2

        def cover(t): return env(t, tTest + .1, tZero - .05, .5, .45)          # the build covers the graph
        def warp(t):
            u = .78 * smooth(clamp((t - tFlat - .25) / 2.6))
            if u <= 0: return None
            d = np.array([1., 2.]) / np.sqrt(5); n = np.array([-d[1], d[0]])
            return np.outer(d, d) + (1 - u) * np.outer(n, n)                      # squash across the line y = 2x
        lines_op = lambda t: 1 - clamp((t - tFlat) / .4)

        # ------------------------------------------------ the sheet, its grid and the three lines
        box = PAN.box(); self.add(bleed(box))

        def graph():
            t = T(); c = cam_of(s_of(t)); g = 1 - .92 * cover(t); L = warp(t)
            gop = g * (1 - .88 * clamp((speed(t) - 7) / 18))
            out = VGroup(PAN.grid(c, gop, L))
            lo = g * lines_op(t)
            if lo > 0:
                k0 = ease(clamp(t / 1.25)); bfade = 1 - .7 * env(t, tTilt - .3, tSo - .2, .4, .4)
                out.add(PAN.line(*K, c, INK, 8, lo),
                        PAN.line(*R_, c, CORAL, 8, lo, shift=(0, -1.1 * (1 - k0))),
                        PAN.line(*B_, c, BLUE, 8, lo * bfade, shift=(0, 1.1 * (1 - k0))))
            return bleed(out)
        self.add(redraw(graph))

        # ------------------------------------------------ the legend (equations) in the free top-right corner
        rows = []
        for i, ((a, b, cc), col) in enumerate(((K, INK), (R_, CORAL), (B_, BLUE))):
            eq = btex(f'{a}x + {b}y = {cc}', 50, col, .9)
            sw = Line(ORIGIN, RIGHT * .45, color=col, stroke_width=8)
            row = VGroup(sw, eq).arrange(RIGHT, buff=.18); rows.append(row)
        lw_ = max(r.width for r in rows)
        for i, row in enumerate(rows):
            if lw_ > 2.9: row.scale(2.9 / lw_)
            row.move_to([0, 0, 0]).align_to([.25, 0, 0], LEFT).set_y(3.9 - .6 * i)
        def legend():
            t = T(); g = VGroup()
            for i, r in enumerate(rows):
                o = env(t, tLegend + .22 * i, tSlide - .1, .25, .35)
                if o > 0: g.add(faded(r, o).scale(popk(t, tLegend + .22 * i), about_point=r.get_left()))
            return g
        self.add(redraw(legend))

        # ------------------------------------------------ the empty 2x2 grid (foreshadow), later filled, later the machine's window
        card_q = grid_card().move_to(CARD_C)
        card_f = grid_card(vals=[[2, 3, INK], [4, 6, CORAL]]).move_to(CARD_C)
        mach = Machine()
        lever = lambda t: smooth(clamp((t - tFlat - .05) / .6))
        def card():
            t = T()
            if t < tCard: return VGroup()
            if t >= tClass + .1:
                o = clamp((t - tClass - .1) / .3)
                m = mach.mob([[2, 3], [4, 6]], lever(t), clamp((t - tFlat) / .5))
                return m.scale(.75 + .25 * ease_back(o), about_point=CARD_C)
            base = card_f if t >= tZero else card_q
            m = base.copy().scale(popk(t, tCard) if t < tZero else popk(t, tZero), about_point=CARD_C)
            if tTw <= t < tClass + .1: m.rotate(.06 * np.sin((t - tTw) * 22) * (1 - clamp((t - tTw) / 1.)), about_point=CARD_C)
            return m
        self.add(redraw(card))

        # ------------------------------------------------ rulers: red's gap at both ends, then blue's
        def lab(s, col): return tag_box(s, col, 36)
        L15r, L13, L17 = lab('1.5', CORAL), lab('1.3', BLUE), lab('1.7', BLUE)
        c0 = cam_of(0.)
        def yK(x, c=c0): return PAN.y_at(*K, c, x)
        def yR(x, c=c0): return PAN.y_at(*R_, c, x)
        def yB(x, c=c0): return PAN.y_at(*B_, c, x)
        def rulers():
            t = T(); g = VGroup(); off = tSlide + .1
            for x, yf, col, lb, t0, tl in ((-RX, yR, CORAL, L15r, tRed1, tRed1L), (RX, yR, CORAL, L15r, tRed2, tRed2 + .2),
                                           (-RX, yB, BLUE, L13, tBlue1, tBlue1L), (RX, yB, BLUE, L17, tBlue2, tBlue2L)):
                o = env(t, t0, off, .15, .3)
                if o <= 0: continue
                k = smooth(clamp((t - t0) / .35)); m = ruler(x + (.1 if col == BLUE else -.1), yK(x), yf(x), col, lb if t >= tl else None, k)
                g.add(faded(m, o))
            o = env(t, tClose, tWhere + .3, .2, .3)                 # chevrons: blue closing in toward the left
            if o > 0:
                for j in range(3):
                    u = ((t - tClose) * .6 + j / 3) % 1; x = 1.2 - 3.4 * u; y = (yK(x) + yB(x)) / 2
                    ch = Text('‹', font='Inter', weight=BOLD, font_size=60, color=BLUE).move_to([x, y, 0])
                    g.add(faded(ch, o * bump(u)))
            return g
        self.add(redraw(rulers))

        # ------------------------------------------------ the slide: counter, the pin where blue hits, red's gap that never changes
        PIN = (-36., 25.)
        digits = [btex(n, 200, CORAL, 2).move_to([2.0, 2.15, 0]) for n in '321']
        pinlab = tag_box('(−36, 25)', BLUE, 36)
        def slide():
            t = T(); g = VGroup(); s = s_of(t); c = cam_of(s)
            o = env(t, tSlide, tPanEnd + .3, .25, .35)
            if o > 0: cm = faded(counter_mob(s), o); g.add(cm.shift([3.1 - cm.get_right()[0], 3.92 - cm.get_y(), 0]))
            o = env(t, tThere - .05, tTest + .2, .2, .3)
            if o > 0:
                pp = PAN.S(PIN, c)
                if PAN.x0 + .3 < pp[0] < 2.9 and PAN.y0 + .3 < pp[1] < PAN.y1 - .6:
                    drop = 1 - ease_back(clamp((t - tThere + .05) / .35))
                    g.add(faded(pin_mob(pp + np.array([0, .9 * drop])), o))
                    if pp[0] + 1.25 + pinlab.width / 2 < 3.15:
                        g.add(faded(pinlab, o * clamp((t - tThere - .25) / .2)).move_to([pp[0] + 1.25, pp[1] + .95, 0]))
            o = env(t, tRedFar, tPanEnd + .2, .3, .3)
            if o > 0: g.add(faded(ruler(0., yK(0., c), yR(0., c), CORAL, L15r, 1.), o))
            for k, n in enumerate('321'):
                a = tCD + k
                if a <= t < a + .85:
                    d = digits[k].copy()
                    g.add(faded(d.scale(1.5 - .5 * ease(clamp((t - a) / .25))), min(1., (t - a) / .1) * (1 - clamp((t - a - .6) / .25))))
            return g
        self.add(redraw(slide))

        # ------------------------------------------------ the build: one card per pair (grid, cross arrows, the subtraction)
        def make_card(cy, col, e2, top, bot):
            frame = RoundedRectangle(corner_radius=.22, width=6.9, height=1.75, color=col, stroke_width=6).set_fill('#FFFDF7', .97).move_to([-.3, cy, 0])
            E1 = btex(('2', 'x', '+', '3', 'y', '=', '3'), 56, INK, .9)
            E2 = btex(e2, 56, col, .9)
            VGroup(E1, E2).arrange(DOWN, buff=.2, aligned_edge=LEFT).move_to([-2.0, cy, 0])
            gx, gy = -2.75, cy
            cells = {(0, 0): (gx - .42, gy + .38), (0, 1): (gx + .42, gy + .38), (1, 0): (gx - .42, gy - .38), (1, 1): (gx + .42, gy - .38)}
            gl = VGroup(Line([gx, gy - .68, 0], [gx, gy + .68, 0], color=INK, stroke_width=2.5).set_opacity(.45),
                        Line([gx - .78, gy, 0], [gx + .78, gy, 0], color=INK, stroke_width=2.5).set_opacity(.45))
            br = VGroup(Line([gx - .8, gy - .7, 0], [gx - .8, gy + .7, 0], color=INK, stroke_width=5),
                        Line([gx + .8, gy - .7, 0], [gx + .8, gy + .7, 0], color=INK, stroke_width=5))
            a1 = Arrow([cells[(0, 0)][0], cells[(0, 0)][1], 0], [cells[(1, 1)][0], cells[(1, 1)][1], 0], buff=.2, color=TEAL, stroke_width=9, max_tip_length_to_length_ratio=.32)
            a2 = Arrow([cells[(1, 0)][0], cells[(1, 0)][1], 0], [cells[(0, 1)][0], cells[(0, 1)][1], 0], buff=.2, color=GOLD, stroke_width=9, max_tip_length_to_length_ratio=.32)
            R1 = btex(top, 72, INK, 1.0); R1[0].set_color(TEAL); R1[2].set_color(GOLD)
            R1.move_to([0, cy + .4, 0]).align_to([-1.25, 0, 0], LEFT)
            R2 = btex(bot, 72, INK, 1.0); R2[-1].set_color(col).scale(1.3)
            for R in (R1, R2):
                if R.width > 4.05: R.scale_to_fit_width(4.05)
            R2.move_to([0, cy - .42, 0]).align_to([-1.25, 0, 0], LEFT)
            return dict(frame=frame, E1=E1, E2=E2, cells=cells, gl=gl, br=br, a1=a1, a2=a2, R1=R1, R2=R2)

        cards = []
        for cy, col, e2, top, bot, tt in (
                (3.38, CORAL, ('4', 'x', '+', '6', 'y', '=', '-3'), (r'2\cdot 6', r'\,-\,', r'4\cdot 3'), (r'=12-12', r'\,=\,', r'0'),
                 dict(t0=tTest, hi=tCross, mv=tNums + .1, a1=r_two, mn=r_minus, a2=r_four, r2=r_12, r3=r_0)),
                (1.55, BLUE, ('5', 'x', '+', '8', 'y', '=', '20'), (r'2\cdot 8', r'\,-\,', r'5\cdot 3'), (r'=16-15', r'\,=\,', r'1'),
                 dict(t0=tBlueC - .15, hi=tBlueC, mv=tBlueC + .15, a1=b_two, mn=b_minus, a2=b_five, r2=b_16, r3=b_1))):
            cd = make_card(cy, col, e2, top, bot); cd['tt'] = tt; cards.append(cd)

        def build():
            t = T(); g = VGroup(); off = tZero - .05
            for cd in cards:
                tt = cd['tt']; o = env(t, tt['t0'], off, .3, .4)
                if o <= 0: continue
                cg = VGroup(cd['frame'].copy())
                k = smooth(clamp((t - tt['mv']) / .55))                        # equations -> grid
                hi = env(t, tt['hi'], tt['mv'] + .3, .25, .25)
                for row, E in ((0, cd['E1']), (1, cd['E2'])):
                    for j, idx in ((0, 0), (1, 3)):
                        src = E[idx].get_center(); dst = np.array([*cd['cells'][(row, j)], 0])
                        m = E[idx].copy().move_to(src + (dst - src) * k).scale(1 + .1 * k)
                        if hi > 0:
                            g_ = SurroundingRectangle(m, buff=.06, stroke_width=0, corner_radius=.06).set_fill(YELLOW, .55 * hi); cg.add(g_)
                        cg.add(m)
                    rest = VGroup(*[E[i].copy() for i in range(len(E)) if i not in (0, 3)])
                    if k < 1: cg.add(faded(rest, 1 - k))
                if k > 0: cg.add(faded(cd['gl'], k), faded(cd['br'], k))
                for key, ar in (('a1', cd['a1']), ('a2', cd['a2'])):
                    ka = smooth(clamp((t - tt[key]) / .35))
                    if ka > 0:
                        s0, e0 = ar.get_start(), ar.get_end()
                        cg.add(Arrow(s0, s0 + (e0 - s0) * max(.05, ka), buff=0, color=ar.get_color(), stroke_width=9, max_tip_length_to_length_ratio=.32 / max(.32, ka)))
                for part, key in ((0, 'a1'), (1, 'mn'), (2, 'a2')):
                    kk = clamp((t - tt[key]) / .2)
                    if kk > 0: cg.add(faded(cd['R1'][part], kk))
                kk = clamp((t - tt['r2']) / .2)
                if kk > 0: cg.add(faded(cd['R2'][0], kk))
                kk = clamp((t - tt['r3']) / .2)
                if kk > 0:
                    z = cd['R2'][2].copy().scale(popk(t, tt['r3'], .35)); cg.add(faded(cd['R2'][1], kk), faded(z, kk))
                g.add(faded(cg, o))
            return g
        self.add(redraw(build))

        # ------------------------------------------------ same tilt, the gap that never closes, NEVER, and where blue really meets
        def tri(x0, yf, col):
            y0 = yf(x0); dx, dy = 1.5 * PAN.U, -1. * PAN.U
            return Polygon([x0, y0, 0], [x0, y0 + dy, 0], [x0 + dx, y0 + dy, 0], color=col, stroke_width=5).set_fill(col, .18)
        tK, tR = tri(.95, yK, INK), tri(-1.45, yR, CORAL)
        stamp = tag_box('NEVER', CORAL, 44).rotate(SLOPE).move_to([1.55, yR(1.55) - .02, 0])
        meet = tag_box('meets at (−36, 25)', BLUE, 30).move_to([-1.75, 3.95, 0])
        def payoff():
            t = T(); g = VGroup()
            o = env(t, tTilt - .1, tSo + .3, .35, .4)
            if o > 0:
                k = smooth(clamp((t - tTilt + .1) / .4)); g.add(faded(tK, o * k), faded(tR, o * clamp((t - tTilt - .25) / .4)))
            o = env(t, tGap - .05, tSo - .1, .2, .3)
            if o > 0:
                x = -.6 + 2.5 * smooth(clamp((t - tGap) / 1.4)); g.add(faded(ruler(x, yK(x), yR(x), CORAL, L15r, 1.), o))
            o = env(t, tNever, tTw + .2, .1, .35)
            if o > 0: g.add(faded(stamp, o).scale(1.6 - .6 * ease_back(clamp((t - tNever) / .3))))
            o = env(t, tAny, tTw + .2, .3, .35)
            if o > 0:
                k = smooth(clamp((t - tAny) / .5)); x0, x1 = -.9, -.9 - 2.5 * k
                g.add(faded(Arrow([x0, yB(x0), 0], [x1, yB(x1), 0], buff=0, color=BLUE, stroke_width=9, max_tip_length_to_length_ratio=.25), o))
                g.add(faded(meet, o * clamp((t - tAny - .35) / .25)))
            return g
        self.add(redraw(payoff))

        # ------------------------------------------------ headline: the question (row 1) and its candidates / progress / next (row 2)
        Y1, Y2 = 5.6, 4.86
        def row2(*ms, buff=.42): return VGroup(*ms).arrange(RIGHT, buff=buff).move_to([CX, Y2, 0])
        q1 = fit(btext('Which one never meets black?', 64), 7.25, Y1)
        q2 = fit(btext('Can red EVER meet black?', 64, t2c={'red': CORAL}), 7.25, Y1)
        q3 = fit(btex(r'a_1b_2 - a_2b_1 = \;?', 92, INK, 1.4), 7.2, Y1)
        q4 = fit(btex(r'a_1b_2 - a_2b_1 = 0', 92, INK, 1.4), 7.2, Y1)
        cRed, cBlue = chip('RED', CORAL, size=42), chip('BLUE', BLUE, size=42)
        cands = row2(cRed, cBlue, buff=.6)
        strike = Line(cBlue.get_left() + LEFT * .1, cBlue.get_right() + RIGHT * .1, color=INK, stroke_width=8)
        yesno = row2(chip('YES', TEAL, size=42), chip('NO', INK, size=42), buff=.6)
        dots = [Circle(radius=.13, color=INK, stroke_width=4) for _ in range(3)]; VGroup(*dots).arrange(RIGHT, buff=.32).move_to([CX, Y2, 0])
        note = fit(btext('→ parallel (or the same line)', 36), 7.0, Y2)
        nxt = next_chip('NEXT: the zero that flattens the grid').move_to([CX, Y2, 0])
        if nxt.width > 7.0: nxt.scale_to_fit_width(7.0)
        dot_t = (r_0, b_1, tCloses)
        heads = [(q1, 0., tBut), (q2, tBut, tTest), (q3, tTest, tSo), (q4, tSo, END + 1)]
        dotrow = VGroup(*dots)
        subs = [(cands, 0., tBut), (yesno, tLock, tTest), (dotrow, tTest, tSo), (note, tSo, tClass), (nxt, tClass, END + 1)]
        def headline():
            t = T(); g = VGroup()
            for m, a, b in heads + subs:
                if a <= t < b + .2:
                    fi = 0. if a == 0 else .22
                    o = env(t, a, b, fi, .16); dy = .3 * clamp((t - b) / .16) if t > b else 0.
                    mm = faded(m, o).shift(UP * dy)
                    if a > 0 and t < a + .3: mm.scale(min(1., popk(t, a, .3)) if m in (q1, q2, q3, q4, nxt, note) else popk(t, a, .3))
                    g.add(mm)
                    if m is cands and t >= tThere:
                        g.add(faded(strike, o).scale(clamp((t - tThere) / .2) or .01, about_point=strike.get_left()))
                    if m is dotrow:
                        for d, td in zip(dots, dot_t):
                            if t >= td: g.add(faded(Dot(d.get_center(), radius=.13, color=TEAL), o))
            return g
        self.add(redraw(headline))

        # ------------------------------------------------ Pip: binoculars, measuring, the slide, the test, the lever
        ang = np.arctan2(1.6 - .3, .3 + 2.85)
        hd0 = p.P(p.pose(0.)['head'])
        dvec = np.array([np.cos(ang), np.sin(ang), 0]); nvec = np.array([-np.sin(ang), np.cos(ang), 0])
        bc0 = hd0 + dvec * .14 + nvec * .02
        tDrop = tF + .05
        p.arm(-1, 'L', 'hold', 0, at=tuple((bc0 + dvec * .42 - nvec * .14)[:2]))
        p.arm(-1, 'R', 'hold', 0, at=tuple((bc0 + dvec * .2 - nvec * .17)[:2]))
        p.look(-1, (.3, 1.6), 0); p.expression(-1, 'think'); p.lean.set(-1, 8., 0)
        p.expression(w('h1', 'lying') - .1, 'sly')
        p.arm(tDrop, 'both', 'rest', .45); p.look(tDrop + .1, None, .4); p.lean.set(tDrop, 3., .5)
        p.arm(tDrop + .5, 'L', 'talk', .4)
        p.arm(tCard - .05, 'L', 'point', .35, at=(-.9, -1.8)); p.look(tCard, (-.9, -1.8)); p.look(tCard + .9, None)
        p.arm(tRed1 - .1, 'L', 'point', .35, at=(-RX, 1.7)); p.look(tRed1 - .05, (-RX, 1.7))
        p.arm(tRed2 - .1, 'L', 'point', .35, at=(RX, -1.6)); p.look(tRed2 - .05, (RX, -1.6))
        p.arm(tBlue1 - .1, 'L', 'point', .35, at=(-RX, 2.55)); p.look(tBlue1 - .05, (-RX, 2.55))
        p.arm(tBlue2 - .1, 'L', 'point', .35, at=(RX, -.65)); p.look(tBlue2 - .05, (RX, -.65))
        p.arm(tClose, 'L', 'present', .35); p.look(tClose + .1, None)
        p.shrug(tWhere, .6); p.expression(tWhere, 'think'); p.arm(tWhere, 'L', 'shrug', .25); p.arm(tWhere, 'R', 'shrug', .25)
        p.arm(tSlide, 'both', 'rest', .3); p.arm(tSlide + .2, 'L', 'point', .4, at=(0., .5)); p.look(tSlide, (0., .5))
        p.lean.set(tSlide, 7., .5)
        p.expression(tThere - .05, 'surprised'); p.jump(tThere - .1, .25); p.look(tThere, (0., .9))
        p.arm(tThere + .3, 'L', 'talk', .4); p.lean.set(tThere + .5, 3., .5)
        p.arm(tBut, 'L', 'chin', .45); p.expression(tBut, 'think'); p.look(tBut + .1, None)
        p.expression(tMillion, 'worried'); p.look(tMillion, (0., -.2))
        p.arm(tLock - .05, 'both', 'fold', .45); p.expression(tLock, 'sly'); p.look(tLock, None)
        p.arm(tTest, 'both', 'rest', .35); p.arm(tTest + .3, 'L', 'talk', .4); p.expression(tTest, 'smile')
        p.arm(w('c1', 'red') - .1, 'L', 'point', .35, at=(-2.75, 3.38)); p.look(w('c1', 'red'), (-2.75, 3.38))
        p.expression(r_0 - .05, 'surprised'); p.nod(r_0); p.arm(r_0 + .3, 'L', 'talk', .4); p.look(r_0 + .3, None)
        p.arm(tBlueC - .1, 'L', 'point', .35, at=(-2.75, 1.55)); p.look(tBlueC, (-2.75, 1.55)); p.expression(tBlueC, 'smile')
        p.expression(b_1 - .05, 'grin'); p.arm(b_1 + .25, 'L', 'talk', .4); p.look(b_1 + .3, None)
        p.arm(tTilt - .1, 'L', 'point', .35, at=(.4, -.3)); p.look(tTilt, (.4, -.3)); p.expression(tTilt, 'think')
        p.arm(tGap, 'L', 'talk', .4); p.look(tGap + .2, None)
        p.expression(tSo, 'grin'); p.arm(tNever - .1, 'L', 'point', .35, at=(1.55, yR(1.55))); p.look(tNever, (1.55, yR(1.55)))
        p.arm(tEver, 'both', 'hips', .4); p.look(tEver, None)
        p.arm(tAny, 'L', 'point', .35, at=(-1.9, yB(-1.9))); p.look(tAny, (-1.9, yB(-1.9)))
        p.arm(tTw - .05, 'both', 'rest', .4); p.expression(tTw, 'sly'); p.look(tTw, (-.9, -1.8))
        p.expression(tClass + .1, 'surprised')
        for j in range(12):                                           # grab the knob, then pull it down with the lever
            tk = tClass + .45 + .1 * j if j < 4 else tFlat - .05 + .1 * (j - 4)
            p.arm(tk, 'L', 'hold', .1, at=tuple(mach.knob(lever(tk + .1))[:2]))
        p.lean.set(tFlat, 9., .4); p.expression(tFlat + .35, 'grin'); p.look(tFlat + .3, (.6, 1.2))

        def binoc():
            t = T()
            if t > tDrop + .35 or TEXT_ONLY: return VGroup()
            hd = p.P(p.pose(t)['head']); c = hd + dvec * .14 + nvec * .02
            o = 1 - clamp((t - tDrop) / .3); drop = DOWN * .9 * clamp((t - tDrop) / .35)
            return faded(binoculars(c + drop, ang - .4 * clamp((t - tDrop) / .35), 1.2), o)
        self.add(self.pipm, redraw(binoc))
        self.add(self.caps, self.tag)
        self.run(END)
        (self.here / 'audio' / 'sfx_events.json').write_text(json.dumps({'events': [], 'drift': self.drift, 'end': self.t}))
