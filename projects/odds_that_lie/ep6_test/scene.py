"""Odds That Lie, Episode 6: "A ninety-nine percent accurate test says you're sick. You're probably not." (Bayes)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep6
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep6
Beats: hook (a positive test; the "chance you're sick" gauge falls from 99% to 9%) -> recap (50% + 50% is not 100%)
-> a disease hits 1 in 1,000: line up 1,000 people (a grid) -> 1 is sick and caught; 999 healthy -> the test is wrong
1 time in 100: about 10 healthy people also test positive -> count the positives: 11, only 1 sick: about 9% ->
Bayes' theorem: how rare the disease is matters as much as how good the test is -> your turn (1 in 100 instead: more
worrying or less?), 3-2-1 -> more: about half of the positives are sick -> a roulette wheel: the casino never cheats
-> part 7. Model: the test catches 99% of sick people and wrongly flags 1% of healthy ones.
"""
from manim import *
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from oddskit import *  # noqa: E402,F403

config.frame_height = 16; config.frame_width = 9
NC, NR, PX0, PY0, PP = 40, 25, -1.72, 3.45, .118           # the 1,000-person grid
SICK = 512                                                # index of the sick person
FALSE = [37, 118, 203, 266, 349, 431, 588, 671, 802, 915]  # ten healthy people the test flags (1% of 999, about 10)


def glyph(x, y, col=INK, s=1.):
    return Dot([x, y, 0], radius=.04 * s, color=col)                 # one person = one dot


def gpos(k): r, c = divmod(k, NC); return PX0 + PP * c, PY0 - PP * r


class Ep6(OddsScene):
    EP = 6
    TAIL = 1.0
    PHRASES = [('ninety-nine percent', '99%'), ('fifty percent', '50%'), ('a hundred', '100'), ('one person in a thousand', '1 person in 1,000'),
               ('a thousand people', '1,000 people'), ('nine hundred and ninety-nine', '999'), ('one time in a hundred', '1 time in 100'),
               ('about ten', 'about 10'), ('eleven', '11'), ('nine percent', '9%'), ('one person in a hundred', '1 person in 100'),
               ('part seven', 'part 7')]

    def construct(self):
        self.setup_odds(HERE); w = self.w; L = self.LINE; p = self.pip; T = lambda: self.renderer.time

        # ---------------- Pip's performance ----------------
        p.expression(-1, 'worried'); p.arm(-1, 'R', 'chin', 0); p.arm(-1, 'L', 'fold', 0); p.look(-1, (.9, 2.2), 0)
        p.arm(w('h1', "you're", 2) - .1, 'both', 'shrug', .3); p.shrug(w('h1', "you're", 2), .5); p.expression(w('h1', 'probably') - .1, 'grin')
        p.look(3.0, None); p.arm(4.1, 'both', 'talk', .45); p.expression(4.3, 'smile')
        p.arm(w('b1', 'one') - .1, 'L', 'count', .3); p.arm(w('b1', 'line') - .1, 'L', 'present', .4); p.look(w('b1', 'line'), (.6, 1.9)); p.look(13.0, None)
        p.arm(w('b2', 'one') - .1, 'L', 'point', .35, at=gpos(SICK)); p.look(w('b2', 'one'), gpos(SICK))
        p.arm(w('b2', 'nine') - .1, 'L', 'present', .4); p.look(16.6, None)
        p.arm(w('b3', 'but') - .1, 'both', 'talk', .4); p.expression(w('b3', 'wrong') - .1, 'worried')
        p.arm(w('b3', 'so') - .1, 'L', 'present', .4); p.look(w('b3', 'so'), (.6, 1.9)); p.look(24.0, None); p.expression(23.6, 'smile')
        p.arm(w('b4', 'count') - .1, 'L', 'count', .3); p.arm(w('b4', 'eleven') - .1, 'L', 'present', .4); p.look(w('b4', 'eleven'), (.6, -.4))
        p.arm(w('b4', 'only') - .1, 'L', 'point', .35, at=(-1.35, -.45)); p.look(29.4, None)
        p.expression(w('b4', 'nine') - .15, 'surprised'); p.arm(w('b4', 'nine') - .1, 'both', 'cheer', .25); p.jump(w('b4', 'nine') - .05)
        p.arm(w('b4', 'nine') + .9, 'both', 'rest', .45); p.expression(w('b4', 'nine') + .9, 'grin')
        p.arm(w('b5', 'this') - .1, 'both', 'talk', .4); p.expression(w('b5', 'this'), 'smile')
        p.arm(w('b5', 'rare') - .1, 'L', 'point', .35, at=(-.6, 1.7)); p.arm(w('b5', 'good') - .1, 'L', 'point', .35, at=(2.1, 1.7))
        p.arm(37.4, 'both', 'talk', .4)
        p.arm(w('q1', 'your') - .05, 'L', 'point', .35, at=(-2.2, -1.0, 3.5)); p.expression(w('q1', 'your') - .05, 'grin')
        p.arm(w('q1', 'if') - .1, 'both', 'talk', .4); p.expression(w('q1', 'if'), 'smile')
        p.arm(w('q1', 'would') - .1, 'R', 'chin', .4); p.arm(w('q1', 'would') - .1, 'L', 'fold', .4); p.expression(w('q1', 'would'), 'think')
        p.arm(w('q1', 'comment') - .1, 'R', 'rest', .4); p.arm(w('q1', 'comment') - .1, 'L', 'point', .4, at=(3.0, -2.6)); p.look(w('q1', 'comment'), (3.0, -2.6))
        p.look(46.7, None); p.arm(46.7, 'both', 'cross', .45); p.expression(46.7, 'sly')
        p.arm(L['q2']['start'] - .1, 'L', 'up', .3); p.expression(L['q2']['start'] - .1, 'surprised'); p.arm(50.6, 'both', 'talk', .45)
        p.expression(51.0, 'smile')
        p.arm(w('c1', 'finale') - .1, 'L', 'present', .4); p.look(w('c1', 'finale'), (.6, 1.8)); p.look(58.3, None)
        p.expression(w('c1', 'so') - .1, 'think'); p.shrug(w('c1', 'so'), .5); p.arm(w('c1', 'so') - .05, 'both', 'shrug', .3)
        p.arm(w('c1', 'follow') - .1, 'both', 'rest', .3); p.arm(w('c1', 'follow') + .15, 'L', 'wave', .35); p.expression(w('c1', 'follow'), 'grin')

        # ---------------- HOOK (0 - 3.9 s): a positive test; "chance you're sick" falls from 99% to 9% ----------------
        h0 = two(r"a 99\% accurate test: sick", "you're probably not", INK, CORAL, 96, 116)
        tube = series_icons(2.4)[5].move_to([-.3, 1.95, 0])
        plus = Text('+', font='Inter', weight=BOLD, font_size=110, color=CORAL).move_to([1.05, 2.45, 0])
        pos_l = Text('POSITIVE', font='Inter', weight=BOLD, font_size=34, color=CORAL).move_to([1.75, 1.55, 0])
        def val(t): return 99 - 90 * smooth((t - 1.9) / 1.5)
        def gauge():
            t = T(); v = val(t); a = 1 - smooth((t - 4.0) / .3)
            if a <= 0: return VGroup()
            col = interpolate_color(ManimColor(CORAL), ManimColor(TEAL), smooth((t - 1.9) / 1.5))
            g = VGroup(RoundedRectangle(corner_radius=.12, width=4.6, height=.5, color=INK, stroke_width=4).set_fill('#FFFDF7', 1).move_to([.6, -.05, 0]),
                       RoundedRectangle(corner_radius=.1, width=max(.2, 4.5 * v / 100), height=.42, stroke_width=0).set_fill(col, 1)
                       .move_to([.6 - 2.25 + 4.5 * v / 200, -.05, 0]),
                       Text(f"chance you're sick: {v:.0f}%", font='Inter', weight=BOLD, font_size=28, color=col).move_to([.45, -.68, 0]))
            return g.set_opacity(a)
        gm = always_redraw(gauge)
        self.add(h0, tube, plus, pos_l, gm, self.pipm)
        self.wait(w('h1', 'not') + .1)
        self.start_captions()

        # ---------------- p1: last time: 50% + 50% is not 100% ----------------
        prev = two('last time:', r'50\% + 50\% is not 100\%', INK, CORAL)
        cA = Circle(radius=1.0, color=TEAL, stroke_width=6).set_fill(TEAL, .18).move_to([.15, 1.6, 0])
        cB = Circle(radius=1.0, color=TEAL, stroke_width=6).set_fill(TEAL, .18).move_to([1.35, 1.6, 0])
        venn = VGroup(cA, cB, Intersection(cA, cB, stroke_width=0).set_fill(CORAL, .75))
        self.at(L['p1']['start'] - .05)
        self.play(swap(h0, prev), FadeOut(VGroup(tube, plus, pos_l)), FadeIn(venn, scale=.8), run_time=.55)
        self.remove(gm)

        # ---------------- b1: 1 in 1,000: line up 1,000 people ----------------
        crowd = VGroup(*[glyph(*gpos(k)) for k in range(NC * NR)])
        rare = two('a disease hits', tex(r'1\ \text{in}\ 1{,}000', 130, CORAL), INK, CORAL)
        self.at(L['b1']['start'] - .05)
        self.play(swap(prev, rare), FadeOut(venn), run_time=.45)
        lineup = two('line up', '1,000 people', INK, TEAL)
        self.at(w('b1', 'line') - .05)
        self.play(swap(rare, lineup), LaggedStart(*[FadeIn(c, scale=.3) for c in crowd], lag_ratio=.0012), run_time=1.3)

        # ---------------- b2: 1 sick (caught); 999 healthy ----------------
        ring = Circle(radius=.14, color=CORAL, stroke_width=5).move_to(crowd[SICK])
        one = two('1 is sick:', 'the test catches them', INK, CORAL)
        self.at(L['b2']['start'] - .05)
        self.play(swap(lineup, one), crowd[SICK].animate.set_color(CORAL).scale(1.8), Create(ring), run_time=.5)
        h999 = two('999', 'are healthy', TEAL, INK, 130, 104)
        self.at(w('b2', 'nine') - .05)
        self.play(swap(one, h999), VGroup(*[crowd[k] for k in range(1000) if k != SICK]).animate.set_color(TEAL), run_time=.6)

        # ---------------- b3: wrong 1 time in 100: about 10 healthy people also test positive ----------------
        wrong = two('but the test is wrong', tex(r'1\ \text{time in}\ 100', 120, CORAL), INK, CORAL)
        self.at(L['b3']['start'] - .05)
        self.play(swap(h999, wrong), run_time=.45)
        rings = VGroup(*[Circle(radius=.13, color=GOLD, stroke_width=5).move_to(crowd[k]) for k in FALSE])
        ten = two('about 10 healthy people', 'test positive too', INK, GOLD)
        self.at(w('b3', 'so') - .05)
        self.play(swap(wrong, ten), LaggedStart(*[AnimationGroup(crowd[k].animate.set_color(GOLD).scale(1.8), Create(r)) for k, r in zip(FALSE, rings)],
                                                  lag_ratio=.12), run_time=1.2)

        # ---------------- b4: count the positives: 11, only 1 sick: about 9% ----------------
        cnt = two('count the positives:', '11', INK, CORAL, 100, 150)
        row = VGroup(*[person_icon(-1.35 + .42 * i, -.95, .62, color=CORAL if i == 0 else '#B9861A') for i in range(11)])
        self.at(L['b4']['start'] - .05)
        self.play(swap(ten, cnt), crowd.animate.set_opacity(.35), FadeOut(VGroup(ring, rings)), run_time=.45)
        self.at(w('b4', 'eleven') - .1)
        self.play(LaggedStart(*[TransformFromCopy(crowd[k], row[i]) for i, k in enumerate([SICK] + FALSE)], lag_ratio=.06), run_time=.8)
        only = two('11 positives,', 'only 1 is sick', INK, CORAL)
        self.at(w('b4', 'only') - .05)
        self.play(swap(cnt, only), Indicate(row[0], color=CORAL, scale_factor=1.5), run_time=.6)
        nine = fit(MathTex(r'\frac{1}{11} \approx 9\%', font_size=170, color=CORAL))
        self.at(w('b4', "that's") - .05)
        self.play(swap(only, nine, 'scale'), run_time=.5)

        # ---------------- b5: Bayes: rarity matters as much as accuracy ----------------
        bay = fit(head("Bayes' theorem", 130, TEAL))
        self.at(L['b5']['start'] - .05)
        self.play(swap(nine, bay, 'scale'), FadeOut(VGroup(crowd, row)), run_time=.5)
        def badge(top, big, x, col):
            b = RoundedRectangle(corner_radius=.2, width=2.05, height=1.8, color=col, stroke_width=6).set_fill('#FFFDF7', 1).move_to([x, 1.7, 0])
            t1 = Text(top, font='Inter', weight=BOLD, font_size=24, color=INK); t2 = Text(big, font='Inter', weight=BOLD, font_size=40, color=col)
            for t_ in (t1, t2):
                if t_.width > 1.8: t_.scale_to_fit_width(1.8)
            return VGroup(b, t1.move_to([x, 2.25, 0]), t2.move_to([x, 1.5, 0]))
        b1_, b2_ = badge('how rare it is', '1 in 1,000', -.6, CORAL), badge('how good the test is', '99%', 2.1, TEAL)
        eqs = Text('=', font='Inter', weight=BOLD, font_size=60, color=INK).move_to([.75, 1.7, 0])
        both = two('how rare it is matters', 'as much as the test', CORAL, TEAL, 92, 92)
        self.at(w('b5', 'how') - .05)
        self.play(swap(bay, both), FadeIn(b1_, shift=UP * .3), run_time=.5)
        self.at(w('b5', 'good') - .05)
        self.play(FadeIn(b2_, shift=UP * .3), FadeIn(eqs), run_time=.45)

        # ---------------- q1: your turn: 1 in 100 instead: more worrying or less? 3-2-1 ----------------
        yt = fit(head('your turn!', 130, CORAL))
        self.at(L['q1']['start'] - .05)
        self.play(swap(both, yt, 'scale'), FadeOut(VGroup(b1_, b2_, eqs)), run_time=.45)
        hundred = VGroup(*[glyph(-1.1 + .3 * (k % 10), 3.05 - .3 * (k // 10), CORAL if k == 44 else TEAL, 2.2) for k in range(100)])
        q_h = two('if it hit 1 in 100:', 'more worrying, or less?', INK, CORAL)
        self.at(w('q1', 'if') - .05)
        self.play(swap(yt, q_h), LaggedStart(*[FadeIn(c, scale=.4) for c in hundred], lag_ratio=.01), run_time=.8)
        self.countdown(L['q1']['end'], pos=(2.3, 1.6, 0))

        # ---------------- q2: more: about half of the positives are sick ----------------
        ans = two('more worrying!', tex(r'\text{about half are sick: } 50\%', 110, CORAL), CORAL, INK)
        pos20 = VGroup(*[person_icon(-1.8 + .42 * (i % 10), -.25 - .85 * (i // 10), .6, color=CORAL if i < 10 else '#B9861A') for i in range(20)])
        lab = VGroup(Text('10 really sick', font='Inter', weight=BOLD, font_size=28, color=CORAL).next_to(pos20[:10], UP, buff=.18),
                     Text('10 false alarms', font='Inter', weight=BOLD, font_size=28, color='#B9861A').next_to(pos20[10:], DOWN, buff=.18))
        self.at(L['q2']['start'] - .05)
        self.play(swap(q_h, ans), FadeOut(hundred), LaggedStart(*[FadeIn(m, shift=UP * .2) for m in pos20], lag_ratio=.03), run_time=.8)
        self.play(FadeIn(lab), run_time=.35)

        # ---------------- c1: the finale: the casino never needs to cheat -> part 7 ----------------
        nx = two('the finale:', 'the casino never cheats', INK, CORAL)
        wheel = series_icons(3.4)[6].move_to([.65, 1.7, 0])
        spin = always_redraw(lambda: wheel.copy().rotate(-(T() - 55.0) * 2.2) if T() > 55.0 else wheel.copy())
        self.at(L['c1']['start'] - .05)
        self.play(swap(ans, nx), FadeOut(VGroup(pos20, lab)), FadeIn(wheel, scale=.6), run_time=.55)
        self.remove(wheel); self.add(spin); self.front()
        how = two('so how does it', 'always win?', INK, CORAL)
        self.at(w('c1', 'so') - .05)
        self.play(swap(nx, how), run_time=.4)
        card = self.next_card(7)
        self.at(w('c1', 'follow') - .05)
        self.play(FadeIn(card, shift=UP * .4), run_time=.5)
        self.finish()
