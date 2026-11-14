"""Odds That Lie, Episode 7 (finale): "The casino never cheats. It still wins." (Facebook series, ElevenLabs voice)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep7
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep7
Beats: hook (the wheel spins, the ball drops into the green zero, the chips on red slide to the house) -> recap (a
positive test: probably fine) -> 37 pockets: 18 red, 18 black, 1 green -> bet on red: 18/37, just under half ->
one spin: a noisy 100-spin walk; millions of spins: the house's total climbs in a straight line -> it keeps about
1 rupee in every 37 bet (2.7%); nobody has to cheat -> seven lies, one truth: the seven episodes as tiles -> your turn:
which part fooled you most? (opinion: no countdown) -> thanks; follow; share with the friend who says "I'm due a win".
The chart is a simulation (fixed seed) of a player betting 1 rupee on red every spin: 100 spins, then 1,000,000.
"""
from manim import *
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from oddskit import *  # noqa: E402,F403

config.frame_height = 16; config.frame_width = 9
WC, WR = np.array([.6, 1.75, 0]), 1.7                  # the wheel
DA = TAU / 37
GREEN = '#3E8E5B'
TL0 = 1.55                                              # the ball lands
CX0, CW, CY0, CH = -1.55, 4.5, -.55, 3.6                # the chart box


def wheel_angle(t): return -2.4 * min(t, 2.6) * (1 - min(t, 2.6) / 6.5)


def wheel_mob(ang, hi=None, hi_op=0.):
    g = VGroup(Circle(radius=WR + .12, stroke_width=0).set_fill('#7A4E2D', 1).move_to(WC))
    for k in range(37):
        col = GREEN if k == 0 else (CORAL if k % 2 else INK)
        sec = AnnularSector(inner_radius=WR * .55, outer_radius=WR, angle=DA, start_angle=PI / 2 + k * DA + ang, stroke_width=1.5, stroke_color='#FFFDF7')
        sec.set_fill(col, 1).shift(WC)
        g.add(sec)
    g.add(Circle(radius=WR * .55, stroke_width=0).set_fill(GOLD, 1).move_to(WC))
    for k in range(4):
        a = ang + k * PI / 2; d = np.array([np.cos(a), np.sin(a), 0])
        g.add(Line(WC - d * WR * .4, WC + d * WR * .4, color='#8A6510', stroke_width=7))
    g.add(Circle(radius=WR * .12, stroke_width=0).set_fill('#8A6510', 1).move_to(WC))
    if hi is not None and hi_op > 0:
        for k in range(37):
            if (hi == 'green' and k == 0) or (hi == 'red' and k and k % 2) or (hi == 'black' and k and not k % 2):
                g.add(AnnularSector(inner_radius=WR * .55, outer_radius=WR + .1, angle=DA, start_angle=PI / 2 + k * DA + ang, stroke_width=0)
                      .set_fill(YELLOW, .55 * hi_op).shift(WC))
    return g


def ball_pos(t):
    if t >= TL0:
        a = wheel_angle(t) + PI / 2 + .5 * DA; r = WR * .78 + .05 * np.exp(-(t - TL0) * 9) * abs(np.sin((t - TL0) * 30))
    else:
        u = TL0 - t; a = wheel_angle(TL0) + PI / 2 + .5 * DA + 7.5 * u ** 1.25; r = WR * .78 + .22 * min(1., u / 1.2)
    return WC + r * np.array([np.cos(a), np.sin(a), 0])


def chip(x, y, col=CORAL):
    return VGroup(Ellipse(width=.52, height=.2, color='#FFFDF7', stroke_width=3).set_fill(col, 1).move_to([x, y, 0]),
                  Ellipse(width=.3, height=.1, color='#FFFDF7', stroke_width=2).move_to([x, y, 0]))


class Ep7(OddsScene):
    EP = 7
    TAIL = 1.0
    PHRASES = [('thirty-seven pockets', '37 pockets'), ('eighteen red', '18 red'), ('eighteen black', '18 black'), ('one green zero', '1 green zero'),
               ('eighteen times in thirty-seven', '18 times in 37'), ('one spin', '1 spin'), ('one rupee in every thirty-seven', '₹1 in every ₹37'),
               ('seven lies', '7 lies')]

    def construct(self):
        self.setup_odds(HERE); w = self.w; L = self.LINE; p = self.pip; T = lambda: self.renderer.time

        # ---------------- Pip's performance ----------------
        p.arm(-1, 'L', 'present', 0); p.look(-1, (.6, 1.8), 0); p.expression(-1, 'sly')
        p.expression(w('h1', 'still') - .1, 'grin'); p.shrug(w('h1', 'still'), .4); p.look(2.0, None)
        p.arm(2.3, 'both', 'talk', .45); p.expression(2.6, 'smile')
        p.arm(w('b1', 'roulette') - .1, 'L', 'present', .4); p.look(w('b1', 'roulette'), (.6, 1.8)); p.look(8.0, None)
        p.arm(w('b1', 'eighteen') - .1, 'L', 'count', .3); p.arm(w('b1', 'eighteen', 2) - .1, 'L', 'count', .3, dy=.1)
        p.arm(w('b1', 'one') - .1, 'L', 'point', .35, at=(.6, 3.3)); p.look(w('b1', 'one'), (.6, 3.3)); p.look(12.7, None)
        p.arm(L['b2']['start'] - .1, 'both', 'talk', .4)
        p.arm(w('b2', 'just') - .1, 'both', 'shrug', .3); p.shrug(w('b2', 'just'), .4); p.expression(w('b2', 'just'), 'think')
        p.arm(L['b3']['start'] - .1, 'L', 'count', .35); p.expression(L['b3']['start'], 'smile')
        p.arm(w('b3', 'but') - .1, 'L', 'present', .4); p.look(w('b3', 'but'), (.7, 1.5)); p.look(23.3, None)
        p.arm(w('b4', 'keeps') - .1, 'both', 'talk', .4)
        p.arm(w('b4', 'nobody') - .1, 'both', 'shrug', .3); p.shrug(w('b4', 'nobody'), .5); p.expression(w('b4', 'nobody'), 'sly')
        p.arm(w('b4', 'that') - .1, 'L', 'point', .35, at=(2.4, 2.0)); p.expression(w('b4', 'that'), 'grin')
        p.arm(L['b5']['start'] - .1, 'both', 'talk', .4); p.expression(L['b5']['start'], 'smile')
        p.arm(w('b5', 'dice') - .1, 'L', 'present', .4); p.look(w('b5', 'dice'), (.6, 2.2)); p.look(42.6, None)
        p.arm(w('b5', 'once') - .1, 'both', 'cheer', .3); p.expression(w('b5', 'once') - .1, 'grin'); p.arm(w('b5', 'once') + 1.2, 'both', 'talk', .4)
        p.arm(w('q1', 'your') - .05, 'L', 'point', .35, at=(-2.2, -1.0, 3.5)); p.expression(w('q1', 'your') - .05, 'grin')
        p.arm(w('q1', 'which') - .1, 'R', 'chin', .4); p.arm(w('q1', 'which') - .1, 'L', 'fold', .4); p.expression(w('q1', 'which'), 'think')
        p.arm(w('q1', 'tell') - .1, 'R', 'rest', .4); p.arm(w('q1', 'tell') - .1, 'L', 'point', .4, at=(3.0, -2.6)); p.look(w('q1', 'tell'), (3.0, -2.6))
        p.look(52.3, None); p.expression(w('q1', 'read') - .1, 'smile'); p.arm(52.4, 'both', 'talk', .4)
        p.arm(L['c1']['start'] - .1, 'L', 'wave', .35); p.expression(L['c1']['start'], 'grin'); p.arm(w('c1', 'follow') - .1, 'L', 'up', .3)
        p.arm(w('c1', 'share') - .1, 'both', 'talk', .4); p.arm(w('c1', "i'm") - .1, 'both', 'cheer', .25); p.jump(w('c1', "i'm") - .05)
        p.expression(w('c1', "i'm") - .1, 'sly'); p.arm(w('c1', 'win') + .7, 'L', 'wave', .4); p.expression(w('c1', 'win') + .5, 'grin')

        # ---------------- HOOK (0 - 2.2 s): the ball lands on green zero; the chips on red go to the house ----------------
        h0 = two('the casino never cheats.', 'it still wins.', INK, CORAL, 100, 130)
        wheel = always_redraw(lambda: wheel_mob(wheel_angle(T())))
        ball = always_redraw(lambda: Dot(ball_pos(T()), radius=.1, color='#FFFDF7').set_stroke(INK, 2))
        bet = VGroup(RoundedRectangle(corner_radius=.12, width=1.5, height=.75, color='#FFFDF7', stroke_width=4).set_fill(CORAL, 1).move_to([-.55, -.95, 0]),
                     Text('RED', font='Inter', weight=BOLD, font_size=30, color='#FFFDF7').move_to([-.55, -.75, 0]))
        stack = VGroup(*[chip(-.55, -1.05 + .09 * k, [GOLD, TEAL, GOLD][k]) for k in range(3)])
        house = VGroup(RoundedRectangle(corner_radius=.12, width=1.7, height=.75, color=INK, stroke_width=4).set_fill('#E6DFCF', 1).move_to([2.05, -.95, 0]),
                       Text('HOUSE', font='Inter', weight=BOLD, font_size=30, color=INK).move_to([2.05, -.95, 0]))
        zero = VGroup(Circle(radius=.36, stroke_width=0).set_fill(GREEN, 1), Text('0', font='Inter', weight=BOLD, font_size=44, color='#FFFDF7')).move_to(WC + UP * (WR + .55))
        self.add(h0, wheel, ball, bet, stack, house, self.pipm)
        self.wait(TL0)
        self.play(FadeIn(zero, scale=1.6), Flash(WC + UP * WR * .78, color=GREEN, flash_radius=.35, line_length=.2), run_time=.35)
        self.play(stack.animate.move_to([2.05, -.6, 0]), run_time=.4)
        self.start_captions()

        # ---------------- p1: last time: a positive test, probably fine ----------------
        prev = two('last time: positive test,', tex(r'\text{but only } 9\%\text{ sick}', 110, CORAL), INK, CORAL, 96)
        self.at(L['p1']['start'] - .05)
        self.play(swap(h0, prev), FadeOut(VGroup(bet, stack, house)), run_time=.45)

        # ---------------- b1: 37 pockets: 18 red, 18 black, 1 green ----------------
        self.remove(wheel); hl = ValueTracker(0.); which = {'k': None}
        W0 = wheel_angle(3.0)
        wheel2 = always_redraw(lambda: wheel_mob(W0, which['k'], hl.get_value()))
        self.add(wheel2); self.bring_to_front(ball, zero); self.front()
        p37 = two('a roulette wheel:', '37 pockets', INK, CORAL)
        self.at(L['b1']['start'] - .05)
        self.play(swap(prev, p37), FadeOut(zero), FadeOut(ball), run_time=.45)
        legend = VGroup(*[VGroup(Circle(radius=.17, stroke_width=0).set_fill(c, 1), Text(s, font='Inter', weight=BOLD, font_size=26, color=INK)).arrange(RIGHT, buff=.12)
                          for c, s in ((CORAL, '18 red'), (INK, '18 black'), (GREEN, '1 green'))]).arrange(RIGHT, buff=.3).move_to([.2, -.55, 0])
        for k, (key, word, nth) in enumerate((('red', 'eighteen', 1), ('black', 'eighteen', 2), ('green', 'one', 1))):
            self.at(w('b1', word, nth) - .05)
            which['k'] = key; hl.set_value(0)
            self.play(hl.animate(rate_func=there_and_back).set_value(1.), FadeIn(legend[k], shift=UP * .2), run_time=.7)

        # ---------------- b2: bet on red: 18/37, just under half ----------------
        red = fit(MathTex(r'\text{red wins } ', r'\frac{18}{37} \approx 48.6\%', font_size=124, color=INK)); red[1].set_color(CORAL)
        bar = VGroup(RoundedRectangle(corner_radius=.12, width=4.4, height=.46, color=INK, stroke_width=4).set_fill('#FFFDF7', 1).move_to([.6, -1.35, 0]),
                     RoundedRectangle(corner_radius=.1, width=4.32 * 18 / 37, height=.38, stroke_width=0).set_fill(CORAL, 1).move_to([.6 - 2.16 + 4.32 * 9 / 37, -1.35, 0]),
                     DashedLine([.6, -1.75, 0], [.6, -.95, 0], color=INK, stroke_width=4, dash_length=.07))
        self.at(L['b2']['start'] - .05)
        which['k'] = 'red'
        self.play(swap(p37, red), hl.animate.set_value(.9), FadeIn(bar), run_time=.55)
        under = two('just under', 'half', INK, CORAL)
        self.at(w('b2', 'just') - .05)
        self.play(swap(red, under, 'scale'), Indicate(bar[2], color=CORAL), run_time=.45)

        # ---------------- b3: one spin is noise; millions of spins: a straight climb ----------------
        rng = np.random.default_rng(37)
        walk100 = np.concatenate([[0], np.cumsum(np.where(rng.random(100) < 19 / 37, 1, -1))])
        n_pts = 240; ns = np.linspace(0, 1_000_000, n_pts + 1)
        incr = rng.normal((ns[1:] - ns[:-1]) / 37, np.sqrt(ns[1:] - ns[:-1]))
        walk1m = np.concatenate([[0], np.cumsum(incr)])
        frame = VGroup(Line([CX0, CY0, 0], [CX0 + CW, CY0, 0], color=INK, stroke_width=4), Line([CX0, CY0, 0], [CX0, CY0 + CH, 0], color=INK, stroke_width=4))
        zline = DashedLine([CX0, CY0 + CH / 2, 0], [CX0 + CW, CY0 + CH / 2, 0], color='#9FB3C8', stroke_width=3, dash_length=.08)
        zl = Text('house: 0', font='Inter', weight=BOLD, font_size=22, color='#5E6E86').next_to([CX0 + .05, CY0 + CH / 2, 0], UR, buff=.06)
        def path(vals, ymax, mid=True):
            xs = np.linspace(CX0, CX0 + CW, len(vals)); ys = CY0 + (CH / 2 if mid else .1) + vals / ymax * (CH / 2 - .1 if mid else CH - .3)
            return VMobject(stroke_width=5, color=TEAL).set_points_as_corners([[x, y, 0] for x, y in zip(xs, ys)])
        p100 = path(walk100, 16); p1m = path(walk1m, 30000, mid=False).set_color(CORAL)
        one = two('1 spin:', "you'd barely notice", INK, TEAL)
        self.at(L['b3']['start'] - .05)
        self.play(swap(under, one), FadeOut(VGroup(wheel2, legend, bar)), FadeIn(VGroup(frame, zline, zl)), run_time=.5)
        lab100 = Text('100 spins: up, down, who knows?', font='Inter', weight=BOLD, font_size=24, color=TEAL).move_to([CX0 + CW / 2 - .35, CY0 - .4, 0])
        self.play(Create(p100), FadeIn(lab100), run_time=self.left(w('b3', 'but') - .1))
        mil = two('a casino runs', 'millions of spins', INK, CORAL)
        cnt = ValueTracker(0)
        counter = always_redraw(lambda: Text(f'{int(cnt.get_value()):,} spins · house +₹{int(cnt.get_value() / 37):,}', font='Inter', weight=BOLD,
                                             font_size=24, color=CORAL).move_to([CX0 + CW / 2 - .35, CY0 - .4, 0]))
        self.at(w('b3', 'but') - .05)
        self.play(swap(one, mil), FadeOut(VGroup(p100, lab100, zline, zl)), run_time=.45)
        self.add(counter)
        self.play(Create(p1m), cnt.animate.set_value(1_000_000), run_time=self.left(L['b3']['end'] + .1), rate_func=linear)

        # ---------------- b4: about 1 rupee in every 37 bet; nobody has to cheat ----------------
        edge = two('the house keeps about', tex(r'1\ \text{rupee in every}\ 37', 116, CORAL), INK, CORAL, 96)
        coins = VGroup(*[coin_mob((-1.6 + .24 * (k % 19), 1.15 - .62 * (k // 19)), .11, 0.) for k in range(37)])
        self.at(L['b4']['start'] - .05)
        self.play(swap(mil, edge), FadeOut(VGroup(frame, p1m, counter)), LaggedStart(*[FadeIn(c, scale=.5) for c in coins], lag_ratio=.02), run_time=.8)
        hbox = VGroup(RoundedRectangle(corner_radius=.12, width=1.7, height=.75, color=INK, stroke_width=4).set_fill('#E6DFCF', 1).move_to([2.05, 2.4, 0]),
                      Text('HOUSE', font='Inter', weight=BOLD, font_size=30, color=INK).move_to([2.05, 2.4, 0]))
        self.at(w('b4', 'one') - .05)
        self.play(FadeIn(hbox), coins[36].animate.move_to([2.05, 1.85, 0]).scale(1.6), run_time=.6)
        pct = fit(MathTex(r'\text{house edge: } \frac{1}{37} \approx 2.7\%', font_size=120, color=CORAL))
        self.at(w('b4', 'nobody') - .05)
        self.play(swap(edge, pct), run_time=.45)
        never = two('that tiny edge', 'never misses', INK, CORAL)
        self.at(w('b4', 'that') - .05)
        self.play(swap(pct, never), Indicate(coins[36], color=CORAL, scale_factor=1.4), run_time=.5)

        # ---------------- b5: seven lies, one truth: the series as tiles ----------------
        seven = two('7 lies,', 'one truth: chance has rules', INK, CORAL, 120, 100)
        self.at(L['b5']['start'] - .05)
        self.play(swap(never, seven), FadeOut(VGroup(coins, hbox)), run_time=.5)
        icons = series_icons(.95); nums = ['1 in 6', '1 in 64', '23 people', '1 in 221', '75%', '9%', '1 in 37']
        tiles = VGroup()
        for k in range(7):
            x, y = (-1.5 + 1.33 * k, 2.4) if k < 4 else (-.83 + 1.33 * (k - 4), .3)
            box = RoundedRectangle(corner_radius=.18, width=1.24, height=1.85, color=INK, stroke_width=3).set_fill('#FFFDF7', .95).move_to([x, y, 0])
            tiles.add(VGroup(box, icons[k].move_to([x, y + .3, 0]),
                             Text(nums[k], font='Inter', weight=BOLD, font_size=24, color=CORAL).scale_to_fit_width(min(1.05, .2 * len(nums[k]))).move_to([x, y - .58, 0]),
                             Text(str(k + 1), font='Inter', weight=BOLD, font_size=20, color=TEAL).move_to([x - .48, y + .74, 0])))
        for k, word in enumerate(('dice', 'coins', 'birthdays', 'cards', 'rain', 'tests', 'roulette')):
            self.at(w('b5', word) - .05)
            self.play(FadeIn(tiles[k], scale=.7), run_time=.3)
        know = two('know the rules:', 'the lies stop working', INK, TEAL)
        self.at(w('b5', 'once') - .05)
        rims = VGroup(*[t[0].copy().set_fill(opacity=0).set_stroke(TEAL, width=7) for t in tiles])
        self.play(swap(seven, know), LaggedStart(*[Create(r_) for r_ in rims], lag_ratio=.08), run_time=.7)

        # ---------------- q1: your turn: which part fooled you most? (no countdown) ----------------
        yt = fit(head('your turn!', 130, CORAL))
        self.at(L['q1']['start'] - .05)
        self.play(swap(know, yt, 'scale'), run_time=.45)
        q_h = two('which part', 'fooled you most?', INK, CORAL)
        self.at(w('q1', 'which') - .05)
        self.play(swap(yt, q_h), LaggedStart(*[Indicate(t, color=CORAL, scale_factor=1.06) for t in tiles], lag_ratio=.1), run_time=1.0)
        tell = two('comment', 'a number: 1--7', INK, CORAL)
        self.at(w('q1', 'tell') - .05)
        self.play(swap(q_h, tell), run_time=.4)

        # ---------------- c1: thanks; follow; share with the friend who's "due a win" ----------------
        th = two('thanks for', 'playing along!', INK, CORAL)
        self.at(L['c1']['start'] - .05)
        self.play(swap(tell, th), VGroup(tiles, rims).animate.scale(.8).move_to([.55, 1.8, 0]), run_time=.6)
        ct_ = Text('FOLLOW  ·  NEXT SERIES SOON', font='Inter', weight=BOLD, font_size=32, color='#FFFDF7')
        card = VGroup(RoundedRectangle(corner_radius=.25, width=ct_.width + .7, height=ct_.height + .45, stroke_width=0).set_fill(CORAL, 1), ct_)
        if card.width > 6.2: card.scale_to_fit_width(6.2)
        card.move_to([CX, -1.3, 0]); card[1].move_to(card[0])
        self.at(w('c1', 'follow') - .05)
        self.play(FadeIn(card, shift=UP * .4), run_time=.5)
        due = two('share with the friend', r"who says ``I'm due a win!''", INK, CORAL)
        self.at(w('c1', 'share') - .05)
        self.play(swap(th, due), run_time=.4)
        self.finish()
