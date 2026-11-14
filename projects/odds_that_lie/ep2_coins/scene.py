"""Odds That Lie, Episode 2: "Six heads in a row? Just as likely as this." (Facebook series, ElevenLabs voice, Pip presents)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep2
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep2
Beats: hook (two rows of coins land HHHHHH and HTTHTH: 1 in 64 each) -> recap (dice: 7 most) -> flip six times: a tree
that doubles six times, 64 sequences -> each is 1/64: the all-heads path and a mixed path, same thin leaf -> why all
heads feels rare: one special pattern; the 64 leaves regroup by number of heads (1, 6, 15, 20, 15, 6, 1), "a mix" is
dozens; exactly three heads: 20 -> the trap: five heads, is tails "due"? No: the coin has no memory, still 50-50 ->
your turn (three heads in a row?), 3-2-1 -> 1/8 = 1/2 x 1/2 x 1/2 -> a room of 23 people: a shared birthday? -> part 3.
"""
from manim import *
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from oddskit import *  # noqa: E402,F403

config.frame_height = 16; config.frame_width = 9
TX0, TW, TY0, TDY = -2.2, 5.3, 3.75, .6          # outcome tree: leaf span, root height, level step
HX0, HDX = .3 - 3 * .72, .72                      # columns for 0..6 heads


def node(L, i): return np.array([TX0 + (i + .5) * TW / 2 ** L, TY0 - TDY * L, 0])
def heads(j): return 6 - bin(j).count('1')        # leaf j: bits from the root, H = 0, T = 1
def path(bits):
    i, out = 0, [(0, 0)]
    for L, b in enumerate(bits): i = 2 * i + b; out.append((L + 1, i))
    return out


class Ep2(OddsScene):
    EP = 2
    TAIL = 1.0
    PHRASES = [('six heads', '6 heads'), ('six times', '6 times'), ('two outcomes', '2 outcomes'), ('six flips', '6 flips'),
               ('two times two times two', '2 × 2 × 2'), ('sixty-four possible', '64 possible'), ('one in sixty-four', '1 in 64'),
               ('five heads', '5 heads'), ('fifty-fifty', '50–50'), ('three heads', '3 heads'), ('twenty', '20'), ('one in eight', '1 in 8'),
               ('one half', '½'), ('twenty-three people', '23 people'), ('part three', 'part 3'), ('two dice', '2 dice'), ('seven', '7'),
               ('two share', '2 share')]

    def construct(self):
        self.setup_odds(HERE); w = self.w; L = self.LINE; p = self.pip; T = lambda: self.renderer.time

        # ---------------- Pip's performance ----------------
        p.arm(-1, 'L', 'present', 0); p.expression(-1, 'sly'); p.look(-1, (.4, 2.0), 0)
        p.expression(w('h1', 'likely') - .2, 'surprised'); p.look(1.6, None); p.arm(1.7, 'L', 'point', .35, at=(.4, 1.0))
        p.expression(2.7, 'grin'); p.arm(3.4, 'both', 'talk', .45); p.expression(3.6, 'smile')
        p.arm(5.6, 'L', 'present', .4)
        TF0 = w('b1', 'flip') + .05; TF1 = TF0 + 1.05
        p.arm(7.0, 'R', 'count', .35); p.arm(7.0, 'L', 'rest', .45); p.arm(TF0 - .08, 'R', 'count', .1, dy=.22); p.arm(TF0 + .06, 'R', 'count', .3)
        p.look(TF0, (-2.7, 2.2)); p.look(TF1 - .15, None)
        p.arm(w('b1', 'each') - .1, 'R', 'rest', .4); p.arm(w('b1', 'each') - .1, 'L', 'present', .4); p.look(w('b1', 'each'), (.4, 3.0))
        p.arm(w('b1', 'so') - .05, 'both', 'talk', .4); p.look(w('b1', 'so'), None)
        p.arm(w('b1', 'sixty-four') - .1, 'L', 'present', .35); p.expression(w('b1', 'sixty-four') - .1, 'grin')
        p.arm(w('b2', 'and') - .05, 'both', 'talk', .4); p.expression(w('b2', 'and'), 'smile')
        p.arm(w('b2', 'all') - .1, 'L', 'point', .35, at=tuple(node(6, 0)[:2])); p.look(w('b2', 'all'), tuple(node(6, 0)[:2]))
        p.arm(w('b2', 'this') - .1, 'L', 'point', .35, at=tuple(node(6, 26)[:2])); p.look(w('b2', 'this'), tuple(node(6, 26)[:2])); p.look(23.3, None)
        p.expression(w('b3', 'why') - .1, 'think'); p.arm(w('b3', 'why') - .1, 'R', 'chin', .45); p.arm(w('b3', 'why') - .1, 'L', 'fold', .45)
        p.headk.set(w('b3', 'why'), [0, 4, 8], .4); p.headk.set(w('b3', 'because'), [0, 0, 0], .3)
        p.arm(w('b3', 'because') - .1, 'both', 'talk', .45); p.expression(w('b3', 'because'), 'smile')
        p.arm(w('b3', 'random') - .1, 'L', 'present', .4); p.look(w('b3', 'random'), (.4, 2.0)); p.look(30.6, None)
        p.arm(w('b3', 'exactly') - .1, 'L', 'point', .35, at=(HX0 + 3 * HDX, 2.0)); p.expression(w('b3', 'twenty') - .1, 'grin')
        p.arm(34.8, 'both', 'talk', .4); p.expression(35.0, 'sly')
        p.arm(w('b4', 'surely') - .1, 'R', 'chin', .4); p.arm(w('b4', 'surely') - .1, 'L', 'fold', .4); p.expression(w('b4', 'surely') - .1, 'think')
        tn = w('b4', 'no') - .08                                                   # "No!": a head shake, arms cross
        for k, yv in enumerate((16, -16, 13, -10, 0)): p.headk.set(tn + .11 * k, [yv, 0, 0], .11)
        p.arm(tn, 'both', 'cross', .3); p.expression(tn, 'worried')
        p.arm(w('b4', 'coin') - .1, 'both', 'talk', .45); p.expression(w('b4', 'coin'), 'smile')
        p.arm(w('b4', 'next') - .1, 'L', 'present', .4); p.look(w('b4', 'next'), (1.2, 2.4)); p.look(43.0, None)
        p.arm(w('q1', 'your') - .05, 'L', 'point', .35, at=(-2.2, -1.0, 3.5)); p.expression(w('q1', 'your') - .05, 'grin')
        p.arm(w('q1', "what's") - .1, 'both', 'talk', .4); p.expression(w('q1', "what's"), 'smile')
        p.arm(w('q1', 'comment') - .1, 'L', 'point', .4, at=(3.0, -2.6)); p.look(w('q1', 'comment'), (3.0, -2.6))
        p.look(47.3, None); p.arm(47.2, 'R', 'chin', .45); p.arm(47.2, 'L', 'fold', .45); p.expression(47.2, 'think')
        p.arm(L['q2']['start'] - .1, 'both', 'talk', .4); p.expression(L['q2']['start'] - .1, 'grin')
        for k in range(3): p.arm(w('q2', 'half', k + 1) - .1, 'L', 'count', .25)
        p.arm(53.6, 'both', 'rest', .4); p.expression(53.6, 'smile')
        p.arm(w('c1', 'put') - .1, 'L', 'present', .4); p.look(w('c1', 'put'), (.6, 1.6)); p.look(56.6, None)
        p.expression(w('c1', 'surprise') - .1, 'surprised'); p.arm(w('c1', 'surprise') - .1, 'both', 'up', .3)
        p.arm(w('c1', 'follow') - .1, 'both', 'rest', .3); p.arm(w('c1', 'follow') + .2, 'L', 'wave', .35); p.expression(w('c1', 'follow'), 'grin')

        # ---------------- HOOK (0 - 3.4 s): two rows of coins land: HHHHHH and HTTHTH, 1 in 64 each ----------------
        h0 = two('6 heads in a row?', 'just as likely as this', INK, CORAL, 104)
        rows = [('HHHHHH', 2.6, -.25), ('HTTHTH', 1.0, .55)]
        def coins():
            t = T(); g = VGroup()
            if t > 3.75: return g
            for seq, y, d in rows:
                for k, s_ in enumerate(seq):
                    t1 = d + .55 + .16 * k
                    g.add(flying_coin(t, t1 - .9, t1, (-1.6 + .82 * k, y), s_, h=.8))
            return g.set_opacity(1 - smooth((t - 3.45) / .3))
        cm = always_redraw(coins)
        odds = VGroup(*[tex(r'1\ \text{in}\ 64', 66, CORAL).move_to([.45, y - .62, 0]) for _, y, _ in rows])
        self.add(h0, cm, self.pipm)
        self.wait(w('h1', 'as', 2) - .05)
        self.play(LaggedStart(*[FadeIn(o, scale=1.5) for o in odds], lag_ratio=.35), run_time=.6)
        self.start_captions()

        # ---------------- p1: last time: dice, 7 most ----------------
        ways = [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
        bars = VGroup(*[Rectangle(width=.36, height=.38 * n, stroke_width=0).set_fill(CORAL if k == 5 else TEAL, .85)
                        .move_to([-1.47 + .44 * k, .55 + .19 * n, 0]) for k, n in enumerate(ways)])
        blab = VGroup(*[Text(str(k + 2), font='Inter', weight=BOLD, font_size=26, color=CORAL if k == 5 else INK).move_to([-1.47 + .44 * k, .3, 0])
                        for k in range(11)])
        prev = two('last time: 2 dice', tex(r'7\ \text{comes up most}', 116, CORAL), INK, CORAL, 100)
        self.at(L['p1']['start'] - .05)
        self.play(swap(h0, prev), FadeOut(odds), run_time=.45)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=.06), FadeIn(blab), run_time=.8)

        # ---------------- b1: six flips: a tree that doubles six times: 64 sequences ----------------
        def coin_in_hand():
            t = T()
            if t < 6.9 or t > TF1 + .35 or TEXT_ONLY: return VGroup()
            if TF0 <= t <= TF1:
                u = (t - TF0) / (TF1 - TF0); return coin_mob(rel + np.array([0, .16 + 3.0 * 4 * u * (1 - u), 0]), .26, u * TAU * 6)
            return coin_mob(p.hand(t, 'R') + np.array([0, .16, 0]), .26, 0.).set_opacity(min(1., (t - 6.9) / .2, (TF1 + .35 - t) / .2))
        rel = p.hand(TF0, 'R'); self.add(always_redraw(coin_in_hand)); self.front()
        flip_h = two('flip a coin', '6 times', INK, CORAL)
        self.at(L['b1']['start'] - .05)
        self.play(swap(prev, flip_h), FadeOut(VGroup(bars, blab)), run_time=.45)
        levels = []
        for Lv in range(6):
            g = VGroup()
            for i in range(2 ** Lv):
                for b in (0, 1):
                    g.add(Line(node(Lv, i), node(Lv + 1, 2 * i + b), color=GOLD if b == 0 else TEAL, stroke_width=max(1.6, 6 - .8 * Lv)))
            levels.append(g)
        root = Dot(node(0, 0), radius=.08, color=INK)
        leaves = VGroup(*[Dot(node(6, j), radius=.045, color=INK) for j in range(64)])
        ht = VGroup(Text('H', font='Inter', weight=BOLD, font_size=30, color=GOLD).move_to(node(.5, 0) + np.array([-.55, .05, 0])),
                    Text('T', font='Inter', weight=BOLD, font_size=30, color=TEAL).move_to(node(.5, 0) + np.array([.55, .05, 0])))
        two_h = two('each flip:', '2 outcomes', INK, CORAL)
        self.at(w('b1', 'each') - .05)
        self.play(swap(flip_h, two_h), FadeIn(root, scale=2), Create(levels[0]), FadeIn(ht), run_time=.6)
        mult = two('6 flips:', tex(r'2 \times 2 \times 2 \times 2 \times 2 \times 2', 96, CORAL), INK, CORAL)
        self.at(w('b1', 'six', 2) - .05)
        self.play(swap(two_h, mult), Create(levels[1]), run_time=.5)
        for k, lv in zip((1, 2, 3), ((2,), (3,), (4, 5))):
            self.at(w('b1', 'two', k + 1) - .05)
            self.play(*[Create(levels[x]) for x in lv], run_time=.45)
        self.play(FadeIn(leaves, lag_ratio=.01), run_time=.4)
        s64 = two(tex(r'2^6 = 64', 140, CORAL), 'possible sequences', CORAL, INK)
        self.at(w('b1', 'sixty-four') - .05)
        self.play(swap(mult, s64, 'scale'), *[Indicate(l, color=CORAL, scale_factor=1.8) for l in leaves], run_time=.6)

        # ---------------- b2: every one is 1/64: all heads, and this mix ----------------
        def glow(bits, col):
            pts = path(bits)
            return VGroup(*[Line(node(*a), node(*b), color=col, stroke_width=11) for a, b in zip(pts, pts[1:])])
        gH, gM = glow([0] * 6, GOLD), glow([0, 1, 1, 0, 1, 0], CORAL)
        each = two('every one:', tex(r'1\ \text{in}\ 64', 130, CORAL), INK, CORAL)
        self.at(L['b2']['start'] - .05)
        self.play(swap(s64, each, 'scale'), run_time=.45)
        lab = lambda j, col, s_: VGroup(coin_row(s_, node(6, j)[0] - .2 * 2.5, -.55, .1, .2),
                                        tex(r'\tfrac{1}{64}', 60, col).move_to([node(6, j)[0], -1.15, 0]))
        lH, lM = lab(0, GOLD, 'HHHHHH'), lab(26, CORAL, 'HTTHTH')
        lH.shift(RIGHT * .55)
        self.at(w('b2', 'all') - .05)
        self.play(Create(gH), FadeIn(lH, shift=UP * .2), run_time=.6)
        self.at(w('b2', 'this') - .05)
        self.play(Create(gM), FadeIn(lM, shift=UP * .2), run_time=.6)

        # ---------------- b3: why all-heads feels rare: group the leaves by number of heads ----------------
        why = two('so why does it', 'feel rarer?', INK, CORAL)
        self.at(L['b3']['start'] - .05)
        self.play(swap(each, why), run_time=.4)
        spec = two('all heads:', 'one special pattern', INK, GOLD)
        self.at(w('b3', 'one') - .05)
        self.play(swap(why, spec), leaves[0].animate.set_color(GOLD).scale(2.2), run_time=.5)
        mix = two('a random mix:', 'dozens of sequences', INK, CORAL)
        cnt = {k: 0 for k in range(7)}; moves = []
        for j in range(64):
            k = heads(j); y = .3 + .16 * cnt[k]; cnt[k] += 1
            moves.append(leaves[j].animate.scale(1.6 if j else 1 / 2.2 * 1.6).move_to([HX0 + (6 - k) * HDX, y, 0])
                         .set_color(GOLD if k == 6 else (CORAL if k == 3 else INK)))
        hl = VGroup(*[Text(f'{6 - c}', font='Inter', weight=BOLD, font_size=28, color=INK).move_to([HX0 + c * HDX, -.05, 0]) for c in range(7)])
        hl.add(Text('heads', font='Inter', weight=BOLD, font_size=26, color=INK).move_to([HX0 + 3 * HDX, -.45, 0]))
        self.at(w('b3', 'random') - .05)
        self.play(swap(spec, mix), FadeOut(VGroup(*levels, root, gH, gM, lH, lM, ht)), LaggedStart(*moves, lag_ratio=.01), run_time=1.3)
        self.play(FadeIn(hl), run_time=.3)
        nums = VGroup(*[Text(str(n), font='Inter', weight=BOLD, font_size=30, color=CORAL if n == 20 else INK)
                        .move_to([HX0 + (6 - k) * HDX, .3 + .16 * n + .12, 0]) for k, n in zip(range(7), (1, 6, 15, 20, 15, 6, 1))])
        self.play(FadeIn(nums, lag_ratio=.1), run_time=.5)
        three = two('exactly 3 heads?', '20 sequences', INK, CORAL)
        col3 = VGroup(*[leaves[j] for j in range(64) if heads(j) == 3])
        self.at(w('b3', 'exactly') - .05)
        self.play(swap(mix, three), Indicate(col3, color=CORAL, scale_factor=1.3), run_time=.6)

        # ---------------- b4: the trap: five heads; is tails due? No: the coin has no memory ----------------
        trap = fit(head('now, the trap', 130, CORAL))
        self.at(L['b4']['start'] - .05)
        self.play(swap(three, trap, 'scale'), FadeOut(VGroup(leaves, hl, nums)), run_time=.5)
        five = VGroup(*[coin_mob((-1.6 + .82 * k, 2.4), .36, 0.) for k in range(5)])
        due = two('5 heads...', 'surely tails is due?', INK, CORAL)
        self.at(w('b4', 'five') - .1)
        self.play(LaggedStart(*[FadeIn(c, shift=DOWN * .5) for c in five], lag_ratio=.12), run_time=.6)
        q6 = tex('?', 120, CORAL).move_to([-1.6 + .82 * 5, 2.4, 0])
        self.at(w('b4', 'surely') - .05)
        self.play(swap(trap, due), FadeIn(q6, scale=1.6), run_time=.45)
        no = fit(head('no!', 160, CORAL))
        self.at(w('b4', 'no') - .05)
        self.play(swap(due, no, 'scale'), run_time=.4)
        mem = two('the coin has', 'no memory', INK, CORAL)
        bubble = VGroup(Ellipse(width=1.6, height=1.0, color=INK, stroke_width=4).set_fill('#FFFDF7', 1).move_to([2.1, .9, 0]),
                        Circle(radius=.1, color=INK, stroke_width=4).set_fill('#FFFDF7', 1).move_to([2.35, 1.75, 0]),
                        Circle(radius=.06, color=INK, stroke_width=4).set_fill('#FFFDF7', 1).move_to([2.45, 2.0, 0]))
        empty = Text('...', font='Inter', weight=BOLD, font_size=40, color='#5E6E86').move_to(bubble[0])
        self.at(w('b4', 'coin') - .05)
        self.play(swap(no, mem), FadeOut(q6), run_time=.4)
        self.play(FadeIn(bubble, scale=.5, lag_ratio=.3), FadeIn(empty), run_time=.5)
        nxt = two('next flip:', tex(r'\text{still } 50\text{–}50', 120, CORAL), INK, CORAL)
        spinner = always_redraw(lambda: coin_mob((-1.6 + .82 * 5, 2.4), .36, (T() - 40) * 14) if not TEXT_ONLY else VGroup())
        bar = VGroup(Rectangle(width=1.6, height=.42, stroke_width=0).set_fill(GOLD, 1).move_to([-.2, 1.2, 0]),
                     Rectangle(width=1.6, height=.42, stroke_width=0).set_fill(TEAL, 1).move_to([1.4, 1.2, 0]),
                     Text('H  50%', font='Inter', weight=BOLD, font_size=28, color='#5C4208').move_to([-.2, 1.2, 0]),
                     Text('T  50%', font='Inter', weight=BOLD, font_size=28, color='#FFFDF7').move_to([1.4, 1.2, 0]))
        self.at(w('b4', 'next') - .05)
        self.play(swap(mem, nxt), FadeOut(VGroup(bubble, empty)), FadeIn(spinner), GrowFromEdge(bar, LEFT), run_time=.55)

        # ---------------- q1: your turn: three heads in a row? 3-2-1 ----------------
        yt = fit(head('your turn!', 130, CORAL))
        self.at(L['q1']['start'] - .05)
        self.play(swap(nxt, yt, 'scale'), FadeOut(VGroup(five, bar, spinner)), run_time=.45)
        q_h = two('3 heads in a row:', 'what are the odds?', INK, CORAL)
        hhh = VGroup(*[coin_mob((-1.0 + .9 * k, 2.3), .4, 0.) for k in range(3)])
        self.at(w('q1', "what's") - .05)
        self.play(swap(yt, q_h), LaggedStart(*[FadeIn(c, shift=DOWN * .4) for c in hhh], lag_ratio=.2), run_time=.6)
        self.countdown(L['q1']['end'], pos=(2.4, 2.9, 0))

        # ---------------- q2: 1/8 = 1/2 x 1/2 x 1/2 ----------------
        ans = two(tex(r'1\ \text{in}\ 8', 140, CORAL), tex(r'= \tfrac{1}{2} \times \tfrac{1}{2} \times \tfrac{1}{2}', 110, INK), CORAL, INK)
        halves = VGroup(*[tex(r'\tfrac{1}{2}', 80, TEAL).move_to([-1.0 + .9 * k, 1.35, 0]) for k in range(3)])
        self.at(L['q2']['start'] - .05)
        self.play(swap(q_h, ans, 'scale'), run_time=.5)
        for k in range(3):
            self.at(w('q2', 'half', k + 1) - .05)
            self.play(FadeIn(halves[k], shift=UP * .3), Indicate(hhh[k], scale_factor=1.15), run_time=.3)

        # ---------------- c1: 23 people in a room: a shared birthday? -> part 3 ----------------
        nx = two('next: 23 people', 'a shared birthday?', INK, CORAL)
        crowd = VGroup()
        for k in range(23):
            r_, c_ = divmod(k, 8)
            crowd.add(person_icon(-1.85 + .64 * c_ + (.32 if r_ == 1 else 0), 2.6 - 1.05 * r_, .78,
                                  hat=[CORAL, TEAL, GOLD, YELLOW][k % 4]))
        self.at(L['c1']['start'] - .05)
        self.play(swap(ans, nx), FadeOut(VGroup(hhh, halves)), run_time=.45)
        self.at(w('c1', 'twenty-three') - .05)
        self.play(LaggedStart(*[FadeIn(m, shift=UP * .25) for m in crowd], lag_ratio=.04), run_time=1.0)
        pair = VGroup(crowd[4], crowd[17])
        cakes = VGroup(*[series_icons(.5)[2].move_to(m.get_top() + UP * .4) for m in pair])
        self.at(w('c1', 'share') - .05)
        self.play(Indicate(pair, color=CORAL, scale_factor=1.25), FadeIn(cakes, shift=UP * .2), run_time=.7)
        card = self.next_card(3)
        self.at(w('c1', 'follow') - .05)
        self.play(FadeIn(card, shift=UP * .4), run_time=.5)
        self.finish()
