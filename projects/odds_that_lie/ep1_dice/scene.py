"""Odds That Lie, Episode 1: "Roll two dice: seven comes up the most." (Facebook series, ElevenLabs voice, Pip presents)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep1
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep1
Beats: hook (Pip has just thrown two dice; 1,000 simulated rolls race up a bar chart and 7 wins) -> series intro (the
seven icons) -> each die has 6 faces: 6 x 6 = 36 equally likely ways (grid) -> write each total: 2 and 12 have one way
-> 7: 1+6, 2+5, 3+4 and back again: six ways -> the cells stack into columns: 7 tallest, 6/36 = 1/6; 2 or 12: 1/36
-> your turn (6 or 8?), 3-2-1 -> neither: five ways each -> Pip flips a coin: six heads vs a mix? -> part 2.
The chart's 1,000 rolls are a real simulation (fixed seed), not drawn to order.
"""
from manim import *
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from oddskit import *  # noqa: E402,F403

config.frame_height = 16; config.frame_width = 9
CELL, GX0, GY0 = .7, -1.0, 3.7                # 6x6 grid: cell size, left edge, top edge (row = first die, column = second)
BX0, BW, BASE = -1.47, .44, .3                # columns for totals 2..12: first centre, pitch, baseline
ROLLS = np.random.default_rng(2026).integers(1, 7, size=(1000, 2)).sum(1)   # the hook's simulated rolls


def cell_xy(i, j): return np.array([GX0 + CELL * (j - .5), GY0 - CELL * (i - .5), 0])     # i, j in 1..6
def col_x(total): return BX0 + BW * (total - 2)


class Ep1(OddsScene):
    EP = 1
    TAIL = .9
    PHRASES = [('six times six', '6 × 6'), ('thirty-six different ways', '36 different ways'), ('six out of thirty-six', '6 out of 36'),
               ('one in thirty-six', '1 in 36'), ('one roll in every six', '1 roll in every 6'), ('a total of two', 'a total of 2'),
               ('a total of six', 'a total of 6'), ('a total of eight', 'a total of 8'), ('one and one', '1 and 1'), ('six and six', '6 and 6'),
               ('one and six', '1 and 6'), ('two and five', '2 and 5'), ('three and four', '3 and 4'), ('six ways', '6 ways'),
               ('five ways', '5 ways'), ('two or twelve', '2 or 12'), ('twelve', '12'), ('seven', '7'), ('six heads', '6 heads'),
               ('six times', '6 times'), ('six faces', '6 faces'), ('two dice', '2 dice'), ('part two', 'part 2'), ('number one', 'number 1')]

    def construct(self):
        self.setup_odds(HERE, yaw=50.); w = self.w; L = self.LINE; p = self.pip; T = lambda: self.renderer.time

        # ---------------- Pip's performance, keyed to the words ----------------
        p.lean.set(-1, 13., 0); p.arm(-1, 'R', 'hold', 0, at=(-2.0, -1.2))                 # frame 0: the throw has just left the hand
        p.arm(0, 'R', 'hold', .22, at=(-1.55, -.7), fn=ease_back); p.arm(.3, 'R', 'rest', .6); p.lean.set(.15, 3., .7)
        p.face(1.15, 0., .55); p.look(1.4, (1.0, 2.6)); p.arm(1.5, 'L', 'present', .45); p.expression(2.25, 'grin'); p.look(2.7, None)
        p.arm(3.25, 'L', 'wave', .35); p.expression(3.3, 'smile'); p.arm(4.5, 'L', 'talk', .45); p.arm(3.3, 'R', 'talk', .5)
        p.expression(6.2, 'sly'); p.shrug(6.6, .4); p.arm(6.6, 'both', 'shrug', .3); p.arm(7.4, 'both', 'talk', .4)
        p.arm(7.85, 'L', 'present', .4); p.look(7.9, (-.4, 2.6)); p.expression(7.9, 'smile'); p.look(8.9, None)
        p.arm(9.3, 'L', 'point', .4, at=(-1.42, 1.8)); p.look(9.3, (-1.4, 1.8)); p.arm(9.3, 'R', 'rest', .5)
        p.arm(11.7, 'L', 'point', .4, at=(.85, -.4)); p.look(11.7, (.85, -.3))
        p.arm(12.7, 'L', 'talk', .45); p.arm(12.7, 'R', 'talk', .45); p.look(12.7, None)
        p.arm(14.8, 'L', 'present', .4); p.expression(14.8, 'grin'); p.arm(16.9, 'L', 'talk', .45); p.expression(16.9, 'smile')
        p.arm(19.1, 'L', 'present', .4); p.look(19.2, (.9, 2.0)); p.look(20.2, None)
        p.arm(20.6, 'L', 'point', .35, at=tuple(cell_xy(1, 1)[:2])); p.arm(20.6, 'R', 'rest', .4)
        p.arm(21.85, 'R', 'count', .35); p.arm(23.0, 'R', 'rest', .4)
        p.arm(23.75, 'L', 'point', .4, at=tuple(cell_xy(6, 6)[:2])); p.look(23.8, tuple(cell_xy(6, 6)[:2])); p.look(25.0, None)
        p.expression(25.9, 'think'); p.arm(25.9, 'R', 'chin', .45); p.arm(25.9, 'L', 'fold', .45); p.headk.set(25.9, [0, 5, 7], .4)
        p.headk.set(26.8, [0, 0, 0], .3); p.arm(26.8, 'R', 'rest', .4); p.expression(26.8, 'smile')
        for word, cell in (('One', (1, 6)), ('two', (2, 5)), ('three', (3, 4))):
            p.arm(w('b4', word) - .1, 'L', 'point', .3, at=tuple(cell_xy(*cell)[:2]))
        p.arm(w('b4', 'same') - .1, 'L', 'present', .4); p.look(w('b4', 'same'), (1.2, 1.5)); p.look(w('b4', 'round'), None)
        p.expression(w('b4', 'six', 2) - .15, 'surprised'); p.arm(w('b4', 'six', 2) - .1, 'both', 'cheer', .25); p.jump(w('b4', 'six', 2) - .05)
        p.expression(w('b4', 'six', 2) + .9, 'grin'); p.arm(w('b4', 'six', 2) + .9, 'both', 'rest', .5)
        p.arm(33.8, 'both', 'talk', .4); p.arm(35.8, 'both', 'hips', .45); p.expression(35.8, 'grin'); p.look(35.85, (col_x(7), 2.2))
        p.look(36.7, None); p.arm(37.2, 'both', 'talk', .45); p.expression(37.2, 'smile')
        p.arm(40.3, 'L', 'present', .4); p.expression(41.2, 'sly'); p.shrug(41.3, .35); p.arm(41.3, 'R', 'shrug', .3); p.arm(42.0, 'R', 'rest', .4)
        p.arm(42.75, 'L', 'point', .35, at=(-2.2, -1.0, 3.5)); p.expression(42.75, 'grin')                 # "Your turn!": points at you
        p.arm(43.8, 'L', 'talk', .4); p.arm(43.8, 'R', 'talk', .4); p.expression(43.8, 'smile')
        p.arm(45.0, 'R', 'chin', .45); p.arm(45.0, 'L', 'fold', .45); p.expression(45.0, 'think'); p.headk.set(45.0, [0, 4, -8], .4)
        p.headk.set(47.8, [0, 0, 0], .3); p.arm(47.8, 'R', 'rest', .4); p.arm(47.8, 'L', 'point', .4, at=(3.0, -2.6)); p.look(47.8, (3.0, -2.6))
        p.look(48.9, None); p.expression(48.9, 'sly'); p.arm(49.3, 'both', 'cross', .45)
        p.expression(52.4, 'grin'); p.shrug(52.45, .5); p.arm(52.45, 'both', 'shrug', .3); p.arm(53.4, 'both', 'talk', .45); p.expression(53.6, 'smile')
        p.arm(56.45, 'both', 'rest', .45); p.expression(56.6, 'sly')
        p.arm(57.3, 'R', 'count', .45)
        TF0, TF1 = w('c1', 'flip') + .02, w('c1', 'flip') + 1.15                                    # the coin flip
        p.arm(TF0 - .08, 'R', 'count', .1, dy=.22); p.arm(TF0 + .06, 'R', 'count', .3); p.look(TF0, (-2.7, 2.0)); p.look(TF1 - .2, None)
        p.arm(w('c1', 'is') - .1, 'R', 'talk', .45); p.arm(w('c1', 'is') - .1, 'L', 'talk', .45)
        p.arm(w('c1', 'follow') - .05, 'L', 'wave', .35); p.expression(w('c1', 'follow') - .05, 'grin')

        # ---------------- HOOK (0 - 2.9 s): two dice land; 1,000 simulated rolls race up; 7 wins ----------------
        h0 = two('roll two dice:', tex(r'7\ \text{comes up most}', 124, CORAL), INK, CORAL, 104)
        dA = Toss(-.03, .82, (-1.95, -1.15), (-.75, -3.4), 3, size=.62, peak=1.3)
        dB = Toss(.0, .95, (-1.85, -1.05), (.3, -3.35), 4, size=.62, axis=(.2, 1, .7), yaw=-24, peak=1.5, face=DIE_B)
        gone = lambda t: 1 - smooth((t - 3.2) / .35)
        dice = VGroup(*[always_redraw(lambda d=d: die_mob(*d.state(T())[:1], d.size, d.state(T())[1], d.face).set_opacity(gone(T()))) for d in (dA, dB)])
        def chart():
            t = T(); a = gone(t)
            if a <= 0: return VGroup()
            n = int(1000 * min(1., t / 2.15) ** 1.15); cnt = np.bincount(ROLLS[:n], minlength=13)
            g = VGroup()
            for k in range(2, 13):
                hgt = max(.02, cnt[k] / 185 * 3.0); hot = k == 7 and t > 1.9
                g.add(Rectangle(width=.36, height=hgt, stroke_width=0).set_fill(CORAL if hot else TEAL, .9 if hot else .75)
                      .move_to([col_x(k), .55 + hgt / 2, 0]))
                g.add(Text(str(k), font='Inter', weight=BOLD, font_size=26 if not hot else 34, color=CORAL if hot else INK).move_to([col_x(k), .28, 0]))
            g.add(Text(f'{n:,} rolls', font='Inter', weight=BOLD, font_size=30, color=INK).move_to([-.95, 3.75, 0]))
            return g.set_opacity(a)
        bars = always_redraw(chart)
        self.add(h0, bars, dice, self.pipm)
        self.wait(2.9)
        self.start_captions()

        # ---------------- b1: series intro; the seven icons; number one: dice ----------------
        title = two('odds that lie', tex(r'7\ \text{ways chance fools you}', 104, CORAL), INK, CORAL, 120)
        self.at(L['b1']['start'] - .05)
        self.play(swap(h0, title), run_time=.4)
        icons = series_icons(1.0)
        for i, m in enumerate(icons): m.move_to([CX + (i - 3) * .95, 2.2, 0])
        self.at(w('b1', 'seven') - .05)
        self.play(LaggedStart(*[FadeIn(m, scale=.4) for m in icons], lag_ratio=.12), run_time=1.0)
        n1 = two('number 1:', 'dice', INK, CORAL)
        big = die_icon(5, 1.2).move_to([CX + .3, 2.0, 0])
        self.at(w('b1', 'number') - .05)
        self.play(swap(title, n1), FadeOut(VGroup(*icons[1:]), shift=DOWN * .3), ReplacementTransform(icons[0], big), run_time=.6)
        self.remove(dice, bars)

        # ---------------- b2: 6 faces each: 6 x 6 = 36 equally likely ways ----------------
        rowh = VGroup(*[die_icon(v, .46).move_to([GX0 - .46, cell_xy(v, 1)[1], 0]) for v in range(1, 7)])
        colh = VGroup(*[die_icon(v, .46, DIE_B).move_to([cell_xy(1, v)[0], GY0 - 6 * CELL - .45, 0]) for v in range(1, 7)])
        faces_h = two('each die:', '6 faces', INK, CORAL)
        self.at(L['b2']['start'] - .05)
        self.play(swap(n1, faces_h), FadeOut(big, scale=.5), run_time=.4)
        self.at(w('b2', 'six') - .1)
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * .2) for m in rowh], lag_ratio=.1), run_time=.7)
        self.at(w('b2', 'two') - .05)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * .2) for m in colh], lag_ratio=.1), run_time=.7)
        cells = {}
        for i in range(1, 7):
            for j in range(1, 7):
                sq = RoundedRectangle(corner_radius=.07, width=CELL * .92, height=CELL * .92, color=INK, stroke_width=3).set_fill('#FFFDF7', 1)
                cells[i, j] = VGroup(sq).move_to(cell_xy(i, j))
        grid = VGroup(*cells.values())
        x36 = two(tex(r'6 \times 6 = 36', 130, INK), 'ways to land', INK, CORAL)
        self.at(w('b2', 'six', 2) - .1)
        self.play(LaggedStart(*[FadeIn(c, scale=.6) for c in grid], lag_ratio=.03), run_time=1.0)
        self.at(w('b2', 'thirty-six') - .05)
        self.play(swap(faces_h, x36, 'scale'), run_time=.45)
        eq_h = two('every one', 'equally likely', INK, TEAL)
        self.at(w('b2', 'every') - .05)
        self.play(swap(x36, eq_h), run_time=.4)
        self.at(w('b2', 'equally') - .05)
        self.play(LaggedStart(*[c.animate(rate_func=there_and_back).scale(1.12) for c in grid], lag_ratio=.015), run_time=.9)

        # ---------------- b3: write each total; 2 and 12 have one way each ----------------
        nums = {}
        for (i, j), c in cells.items():
            nums[i, j] = Text(str(i + j), font='Inter', weight=BOLD, font_size=34, color=INK).move_to(c); c.add(nums[i, j])
        wr_h = two('now write', 'each total', INK, CORAL)
        self.at(L['b3']['start'] - .05)
        self.play(swap(eq_h, wr_h), run_time=.4)
        self.play(LaggedStart(*[FadeIn(nums[k], scale=1.4) for k in sorted(nums)], lag_ratio=.02), run_time=self.left(w('b3', 'a') - .05))
        def light(keys, col=CORAL, dim=True, rt=.45):
            anims = []
            for k, c in cells.items():
                on = k in keys
                anims.append(c[0].animate.set_fill(col if on else '#FFFDF7', 1).set_stroke(opacity=1 if on or not dim else .3))
                anims.append(c[1].animate.set_color('#FFFDF7' if on else INK).set_opacity(1 if on or not dim else .3))
            return AnimationGroup(*anims, run_time=rt)
        t2_h = two('a total of 2?', 'only one way', INK, CORAL)
        self.at(w('b3', 'a') - .05)
        self.play(swap(wr_h, t2_h), light({(1, 1)}), run_time=.5)
        t12_h = two('12?', 'only 6 and 6', INK, CORAL)
        self.at(w('b3', 'twelve') - .05)
        self.play(swap(t2_h, t12_h), light({(1, 1), (6, 6)}), run_time=.5)

        # ---------------- b4: 7 has six ways ----------------
        s7_h = fit(tex(r'\text{but } 7\,?', 150, CORAL))
        self.at(L['b4']['start'] - .05)
        self.play(swap(t12_h, s7_h, 'scale'), light(set()), run_time=.5)
        seven = [(1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1)]
        on = set()
        for word, ks in (('One', seven[:1]), ('two', seven[1:2]), ('three', seven[2:3])):
            on |= set(ks); self.at(w('b4', word) - .05)
            self.play(light(on, rt=.3), *[Indicate(cells[k], color=CORAL, scale_factor=1.15) for k in ks], run_time=.4)
        on |= set(seven[3:]); self.at(w('b4', 'same') - .05)
        self.play(light(on, rt=.6), run_time=.6)
        six_h = two(tex(r'7:', 130, CORAL), 'six ways!', CORAL, CORAL)
        TC = w('b4', 'six', 2) - .05; rng = np.random.default_rng(11)
        bits = [(rng.uniform(-1, 1) * 3.2, rng.uniform(2.5, 5.5), rng.uniform(0, TAU), rng.uniform(-9, 9), [CORAL, TEAL, GOLD, YELLOW][k % 4]) for k in range(46)]
        def confetti():
            u = T() - TC
            if TEXT_ONLY or not 0 < u < 1.6: return VGroup()
            g = VGroup()
            for vx, vy, a0, sp, col in bits:
                x, y = 1.1 + vx * u, 1.6 + vy * u - 4.5 * u * u
                g.add(Rectangle(width=.13, height=.07, stroke_width=0).set_fill(col, 1).rotate(a0 + sp * u).move_to([x, y, 0]))
            return g.set_opacity(1 - smooth((u - 1.0) / .6))
        self.add(bleed(always_redraw(confetti)))
        self.at(w('b4', 'six', 2) - .1)
        self.play(swap(s7_h, six_h, 'scale'), *[Indicate(cells[k], color=GOLD, scale_factor=1.12) for k in seven], run_time=.6)

        # ---------------- b5: the cells stack into columns: 7 stands tallest (6/36 = 1/6); 2 or 12: 1/36 ----------------
        stack_h = two('stack the', 'totals up', INK, CORAL)
        self.at(L['b5']['start'] - .05)
        self.play(swap(six_h, stack_h), light(set(seven), dim=False), FadeOut(rowh), FadeOut(colh), run_time=.45)
        heights = {k: 0 for k in range(2, 13)}; moves = []
        for (i, j) in sorted(cells):
            k = i + j; y = BASE + .21 + .42 * heights[k]; heights[k] += 1
            moves.append(cells[i, j].animate.scale(.4 / (CELL * .92)).move_to([col_x(k), y, 0]))
        labels = VGroup(*[Text(str(k), font='Inter', weight=BOLD, font_size=28, color=CORAL if k == 7 else INK).move_to([col_x(k), BASE - .27, 0])
                          for k in range(2, 13)])
        self.play(LaggedStart(*moves, lag_ratio=.02), FadeIn(labels, lag_ratio=.05), run_time=1.3)
        col7 = VGroup(*[cells[k] for k in seven])
        frac = fit(tex(r'\tfrac{6}{36} = \tfrac{1}{6}', 150, CORAL))
        self.at(w('b5', 'tallest') - .05)
        spark = Star(n=5, outer_radius=.32, inner_radius=.14, stroke_width=0).set_fill(GOLD, 1).move_to([col_x(7), BASE + .42 * 6 + .45, 0])
        self.play(Indicate(col7, color=GOLD, scale_factor=1.08), FadeIn(spark, scale=2.2), Flash(spark, color=GOLD, flash_radius=.5, line_length=.25), run_time=.6)
        self.at(w('b5', 'six') - .05)
        self.play(swap(stack_h, frac, 'scale'), run_time=.45)
        one36 = two('2 or 12?', tex(r'\text{just } \tfrac{1}{36}', 120, INK), INK, INK)
        self.at(w('b5', 'two') - .05)
        self.play(swap(frac, one36), Indicate(cells[1, 1], color=TEAL, scale_factor=1.3), Indicate(cells[6, 6], color=TEAL, scale_factor=1.3), run_time=.6)

        # ---------------- q1: your turn: 6 or 8? 3-2-1 ----------------
        yt = fit(head('your turn!', 130, CORAL))
        self.at(L['q1']['start'] - .05)
        self.play(swap(one36, yt, 'scale'), run_time=.45)
        q_h = two('which is more likely:', tex(r'6 \text{ or } 8\,?', 130, CORAL), INK, CORAL, 96)
        c6 = VGroup(*[cells[k] for k in cells if sum(k) == 6]); c8 = VGroup(*[cells[k] for k in cells if sum(k) == 8])
        others = VGroup(*[cells[k] for k in cells if sum(k) not in (6, 8)])
        qm = VGroup(*[tex('?', 90, CORAL).move_to([col_x(k), BASE + .42 * 5 + .5, 0]) for k in (6, 8)])
        self.at(w('q1', 'which') - .05)
        self.play(swap(yt, q_h), others.animate.set_opacity(.22), FadeOut(spark), *[c[0].animate.set_fill(TEAL, 1) for c in [*c6, *c8]],
                  *[c[1].animate.set_color('#FFFDF7') for c in [*c6, *c8]], run_time=.5)
        self.play(FadeIn(qm, scale=1.6), run_time=.35)
        self.countdown(L['q1']['end'], pos=(2.3, 3.0, 0))

        # ---------------- q2: neither: five ways each ----------------
        ans = two('neither!', '5 ways each', CORAL, INK)
        fives = VGroup(*[tex('5', 90, TEAL).move_to(m) for m in qm])
        self.at(L['q2']['start'] - .05)
        self.play(swap(q_h, ans, 'scale'), ReplacementTransform(qm, fives), Indicate(c6, color=TEAL, scale_factor=1.06), Indicate(c8, color=TEAL, scale_factor=1.06), run_time=.6)

        # ---------------- c1: a coin flip: six heads vs a mix? -> part 2 ----------------
        strange = two('now, something', 'stranger', INK, CORAL)
        self.at(L['c1']['start'] - .05)
        self.play(swap(ans, strange), FadeOut(VGroup(*cells.values(), labels, fives)), run_time=.5)
        rel = p.hand(TF0, 'R')
        def coin():
            t = T()
            if t < 57.45 or TEXT_ONLY: return VGroup()                         # a prop in Pip's hand, not text
            if TF0 <= t <= TF1:
                u = (t - TF0) / (TF1 - TF0); pos = rel + np.array([0, .16 + 3.4 * 4 * u * (1 - u), 0])
                return coin_mob(pos, .26, u * TAU * 7)
            pos = p.hand(t, 'R') + np.array([0, .16, 0])
            return coin_mob(pos, .26, 0. if t > TF1 else .0).set_opacity(min(1., (t - 57.45) / .2))
        cm = always_redraw(coin); self.add(cm); self.front()
        rows = VGroup(coin_row('HHHHHH', -1.6, 2.55, .36, .82), coin_row('HTTHTH', -1.6, 1.2, .36, .82))
        q6 = two('6 heads in a row:', 'rarer than a mix?', INK, CORAL, 96)
        self.at(w('c1', 'six', 2) - .05)
        self.play(swap(strange, q6), LaggedStart(*[FadeIn(c, shift=DOWN * .3) for c in rows[0]], lag_ratio=.08), run_time=.7)
        self.at(w('c1', 'random') - .05)
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * .3) for c in rows[1]], lag_ratio=.08), run_time=.7)
        card = self.next_card(2)
        self.at(w('c1', 'follow') - .05)
        self.play(FadeIn(card, shift=UP * .4), run_time=.5)
        self.finish()
