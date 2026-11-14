"""Odds That Lie, Episode 5: "Fifty percent, plus fifty percent... is not a hundred." (Facebook series, ElevenLabs voice)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep5
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep5
Beats: hook (rain falling on SAT 50% and SUN 50%; "= 100%" is struck out) -> recap (keep the card out: 4/52 -> 3/51)
-> 50% Saturday, 50% Sunday: 100% this weekend? No way -> independent days: four equally likely weekends (wet-wet,
wet-dry, dry-wet, dry-dry) -> only one stays dry: some rain = 3/4 = 75% -> the trick: 1 - P(never) = 1 - 1/2 x 1/2
-> adding only works when events can't happen together: a Venn diagram, the overlap is "both days" -> your turn
(three days at 50%: at least one rainy day?), 3-2-1 -> 7/8: only dry-dry-dry is missing -> a 99% test: sick? -> part 6.
Assumption (stated on screen): the days are independent.
"""
from manim import *
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from oddskit import *  # noqa: E402,F403

config.frame_height = 16; config.frame_width = 9


def sun_mob(s=1.):
    return VGroup(*[Line([0, .3 * s, 0], [0, .44 * s, 0], color=GOLD, stroke_width=5 * s).rotate(k * TAU / 8, about_point=ORIGIN) for k in range(8)],
                  Circle(radius=.22 * s, stroke_width=0).set_fill(GOLD, 1))


def weather(kind, s=1.): return series_icons(s)[4] if kind == 'W' else sun_mob(s)


def day_tile(name, x, y, w=1.9, h=2.3, kind='W', pct='50%'):
    box = RoundedRectangle(corner_radius=.18, width=w, height=h, color=INK, stroke_width=5).set_fill('#FFFDF7', 1).move_to([x, y, 0])
    top = Rectangle(width=w, height=h * .22, stroke_width=0).set_fill(CORAL, 1).move_to([x, y + h * .39, 0])
    g = VGroup(box, top, Text(name, font='Inter', weight=BOLD, font_size=30, color='#FFFDF7').move_to([x, y + h * .39, 0]),
               weather(kind, w / 1.9).move_to([x, y - h * .06, 0]))
    if pct: g.add(Text(pct, font='Inter', weight=BOLD, font_size=34, color=INK).move_to([x, y - h * .36, 0]))
    return g


def rain(T, clouds, n=7, drop=1.15):
    """Falling rain streaks under cloud centres (decoration: hidden in the text-only proof)."""
    rng = np.random.default_rng(5); ph = rng.uniform(0, 1, (len(clouds), n)); xs = rng.uniform(-.38, .38, (len(clouds), n))
    def f():
        g = VGroup()
        if TEXT_ONLY: return g
        t = T()
        for ci, (cx, cy, a0, a1) in enumerate(clouds):
            a = float(np.clip((t - a0) / .3, 0, 1) * np.clip((a1 - t) / .3, 0, 1))
            if a <= 0: continue
            for k in range(n):
                u = (t * 1.4 + ph[ci, k]) % 1.
                y = cy - .25 - u * drop
                g.add(Line([cx + xs[ci, k], y, 0], [cx + xs[ci, k] - .05, y - .2, 0], color=TEAL, stroke_width=4).set_opacity(a * (1 - u)))
        return g
    return always_redraw(f)


class Ep5(OddsScene):
    EP = 5
    TAIL = .7
    PHRASES = [('fifty percent', '50%'), ('a hundred percent', '100%'), ('a hundred', '100'), ('two days', '2 days'), ('four equally', '4 equally'),
               ('three out of four', '3 out of 4'), ('seventy-five percent', '75%'), ('a half times a half', '½ × ½'), ('three days', '3 days'),
               ('at least one', 'at least 1'), ('seven in eight', '7 in 8'), ('ninety-nine percent', '99%'), ('part six', 'part 6')]

    def construct(self):
        self.setup_odds(HERE); w = self.w; L = self.LINE; p = self.pip; T = lambda: self.renderer.time

        # ---------------- Pip's performance ----------------
        p.arm(-1, 'L', 'present', 0); p.look(-1, (.75, 1.8), 0); p.expression(-1, 'sly')
        tn = w('h1', 'not') - .1
        for k, yv in enumerate((14, -14, 10, -6, 0)): p.headk.set(tn + .11 * k, [yv, 0, 0], .11)
        p.look(tn, None); p.expression(tn, 'grin'); p.arm(2.9, 'both', 'talk', .45); p.expression(3.3, 'smile')
        p.arm(w('b1', 'saturday') - .1, 'L', 'present', .4); p.look(w('b1', 'saturday'), (-.35, 1.8))
        p.look(w('b1', 'sunday'), (1.85, 1.8)); p.look(13.6, None)
        p.arm(w('b1', 'so') - .1, 'both', 'shrug', .3); p.shrug(w('b1', 'so'), .6); p.expression(w('b1', 'so'), 'think')
        tn2 = w('b1', 'no') - .08
        for k, yv in enumerate((15, -15, 12, -8, 0)): p.headk.set(tn2 + .11 * k, [yv, 0, 0], .11)
        p.arm(tn2, 'both', 'cross', .3); p.expression(tn2, 'sly')
        p.arm(L['b2']['start'] - .1, 'both', 'talk', .45); p.expression(L['b2']['start'], 'smile')
        cells_at = [(-.6, 2.0), (1.9, 2.0), (-.6, .1), (1.9, .1)]
        for k, (word, nth) in enumerate((('wet', 1), ('wet', 3), ('dry', 2), ('dry', 3))):
            p.arm(w('b2', word, nth) - .12, 'L', 'point', .3, at=cells_at[k])
        p.arm(26.8, 'both', 'talk', .4)
        p.arm(w('b3', 'one') - .1, 'L', 'point', .35, at=cells_at[3]); p.look(w('b3', 'one'), cells_at[3]); p.look(29.5, None)
        p.arm(w('b3', 'so') - .1, 'L', 'present', .4); p.expression(w('b3', 'seventy-five') - .1, 'grin')
        p.arm(L['b4']['start'] - .1, 'both', 'talk', .4); p.expression(L['b4']['start'], 'sly')
        p.arm(w('b4', 'never') - .1, 'L', 'point', .35, at=cells_at[3]); p.arm(w('b4', 'take') - .1, 'both', 'talk', .4)
        for word in ('one', 'half'): p.arm(w('b4', word, 2 if word == 'one' else 1) - .1, 'L', 'count', .3); p.arm(w('b4', word, 2 if word == 'one' else 1) + .5, 'L', 'talk', .3)
        p.expression(40.9, 'grin')
        p.arm(L['b5']['start'] - .1, 'R', 'chin', .4); p.arm(L['b5']['start'] - .1, 'L', 'fold', .4); p.expression(L['b5']['start'], 'think')
        p.arm(w('b5', 'and') - .1, 'R', 'rest', .4); p.arm(w('b5', 'and') - .1, 'L', 'point', .35, at=(.85, 1.6)); p.look(w('b5', 'and'), (.85, 1.6))
        p.expression(w('b5', 'both') - .1, 'surprised'); p.look(46.3, None)
        p.arm(w('q1', 'your') - .05, 'L', 'point', .35, at=(-2.2, -1.0, 3.5)); p.expression(w('q1', 'your') - .05, 'grin')
        p.arm(w('q1', 'three') - .1, 'both', 'talk', .4); p.expression(w('q1', 'three'), 'smile')
        p.arm(w('q1', "what's") - .1, 'R', 'chin', .4); p.arm(w('q1', "what's") - .1, 'L', 'fold', .4); p.expression(w('q1', "what's"), 'think')
        p.arm(w('q1', 'comment') - .1, 'R', 'rest', .4); p.arm(w('q1', 'comment') - .1, 'L', 'point', .4, at=(3.0, -2.6)); p.look(w('q1', 'comment'), (3.0, -2.6))
        p.look(55.1, None); p.arm(55.1, 'both', 'cross', .45); p.expression(55.1, 'sly')
        p.arm(L['q2']['start'] - .1, 'both', 'cheer', .3); p.jump(L['q2']['start'] - .05); p.expression(L['q2']['start'] - .1, 'grin')
        p.arm(58.9, 'both', 'talk', .45); p.expression(59.2, 'smile')
        p.arm(w('c1', 'medical') - .1, 'L', 'present', .4); p.look(w('c1', 'medical'), (.6, 2.0)); p.look(65.4, None)
        p.expression(w('c1', 'sick') - .1, 'worried'); p.arm(w('c1', 'sick') - .1, 'R', 'chin', .4)
        p.arm(w('c1', 'follow') - .1, 'R', 'rest', .3); p.arm(w('c1', 'follow') + .1, 'L', 'wave', .35); p.expression(w('c1', 'follow'), 'grin')

        # ---------------- HOOK (0 - 3.1 s): rain on SAT 50% and SUN 50%; "= 100%" struck out ----------------
        h0 = two(r'50\% + 50\%', r'is not 100\%', INK, CORAL, 120, 120)
        sat, sun = day_tile('SAT', -.4, 1.95, 2.2, 2.6), day_tile('SUN', 1.95, 1.95, 2.2, 2.6)
        eq = VGroup(tex(r'50\% + 50\% =', 78, INK), tex(r'100\%', 88, INK)).arrange(RIGHT, buff=.2).scale_to_fit_width(4.9).move_to([.5, -.2, 0])
        strike = Line(eq[1].get_corner(DL) + LEFT * .05, eq[1].get_corner(UR) + RIGHT * .02, color=CORAL, stroke_width=12)
        rn = rain(T, [(-.4, 1.8, -1, 3.4), (1.95, 1.8, -1, 3.4)]); hook_rain = bleed(rn)
        self.add(h0, sat, sun, eq[0], hook_rain, self.pipm)
        self.wait(w('h1', 'is') - .25)
        self.play(FadeIn(eq[1], scale=1.3), run_time=.3)
        self.at(w('h1', 'not') - .02)
        self.play(Create(strike), eq[1].animate.set_color(CORAL), run_time=.35)
        self.start_captions()

        # ---------------- p1: last time: keep the card out, the odds change ----------------
        prev = fit(MathTex(r'\frac{4}{52}', r'\;\to\;', r'\frac{3}{51}', font_size=140, color=INK)); prev[2].set_color(CORAL)
        ace = card_mob('A', '♠', True, 1.0).move_to([.75, 1.6, 0])
        self.at(L['p1']['start'] - .05)
        self.play(swap(h0, prev), FadeOut(VGroup(sat, sun, eq, strike)), FadeIn(ace, shift=UP * .3), run_time=.55)

        # ---------------- b1: 50% Saturday, 50% Sunday: 100% this weekend? No way ----------------
        sat, sun = day_tile('SAT', -.4, 1.95, 2.2, 2.6), day_tile('SUN', 1.95, 1.95, 2.2, 2.6)
        b1h = two('rain on Saturday:', r'50\%', INK, TEAL)
        self.at(L['b1']['start'] - .05)
        self.play(swap(prev, b1h), FadeOut(ace), FadeIn(sat, shift=UP * .3), run_time=.5)
        self.add(rain(T, [(-.4, 1.8, 8.6, 16.9), (1.95, 1.8, 11.6, 16.9)])); self.front()
        b1s = two('rain on Sunday:', r'50\%', INK, TEAL)
        self.at(w('b1', 'rain', 2) - .05)
        self.play(swap(b1h, b1s), FadeIn(sun, shift=UP * .3), run_time=.5)
        q100 = two('rain this weekend:', r'100\%?', INK, CORAL)
        self.at(w('b1', 'so') - .05)
        self.play(swap(b1s, q100, 'scale'), run_time=.45)
        nw = fit(head('no way.', 150, CORAL))
        self.at(w('b1', 'no') - .05)
        self.play(swap(q100, nw, 'scale'), run_time=.4)

        # ---------------- b2: independent days: four equally likely weekends ----------------
        def weekend(a, b, x, y):
            box = RoundedRectangle(corner_radius=.2, width=2.3, height=1.75, color=INK, stroke_width=4).set_fill('#FFFDF7', 1).move_to([x, y, 0])
            g = VGroup(box)
            for k, (kind, nm) in enumerate(((a, 'SAT'), (b, 'SUN'))):
                cx = x - .55 + 1.1 * k
                g.add(weather(kind, .82).move_to([cx, y + .12, 0]), Text(nm, font='Inter', weight=BOLD, font_size=22, color=INK).move_to([cx, y - .55, 0]))
            g.add(tex(r'\tfrac14', 60, TEAL).move_to([x + 1.0, y + .62, 0]))
            return g
        combos = [('W', 'W'), ('W', 'D'), ('D', 'W'), ('D', 'D')]
        cells = [weekend(a, b, *cells_at[k]) for k, (a, b) in enumerate(combos)]
        ind = two('if the days are independent:', '4 equally likely weekends', INK, TEAL, 92)
        self.at(L['b2']['start'] - .05)
        self.play(swap(nw, ind), FadeOut(VGroup(sat, sun)), run_time=.5)
        for k, (word, nth) in enumerate((('wet', 1), ('wet', 3), ('dry', 2), ('dry', 3))):
            self.at(w('b2', word, nth) - .1)
            self.play(FadeIn(cells[k], scale=.8), run_time=.35)

        # ---------------- b3: only one stays dry: some rain = 3/4 = 75% ----------------
        one_dry = two('only one', 'stays dry', INK, GOLD)
        self.at(w('b3', 'one') - .05)
        self.play(swap(ind, one_dry), cells[3][0].animate.set_stroke(GOLD, width=9), run_time=.45)
        some = two('some rain:', '3 out of 4', INK, CORAL)
        self.at(w('b3', 'so') - .05)
        self.play(swap(one_dry, some), *[cells[k][0].animate.set_fill('#DDF3F2', 1).set_stroke(TEAL, width=7) for k in range(3)], run_time=.5)
        p75 = two('some rain:', r'75\%', INK, CORAL, 104, 150)
        self.at(w('b3', 'seventy-five') - .05)
        self.play(swap(some, p75, 'scale'), run_time=.45)

        # ---------------- b4: the trick: 1 - P(never) = 1 - 1/2 x 1/2 ----------------
        trick = two('the trick:', tex(r'1 - P(\text{never})', 120, CORAL), INK, CORAL)
        self.at(L['b4']['start'] - .05)
        self.play(swap(p75, trick), run_time=.45)
        self.at(w('b4', 'never') - .05)
        self.play(Indicate(cells[3], color=GOLD, scale_factor=1.08), run_time=.5)
        calc = fit(MathTex(r'1 - \tfrac12 \times \tfrac12', r'= \tfrac34', font_size=130, color=INK)); calc[1].set_color(CORAL)
        self.at(w('b4', 'one', 2) - .05)
        self.play(swap(trick, VGroup(calc[0])), run_time=.45)
        self.at(w('b4', 'half', 2) + .15)
        self.play(FadeIn(calc[1], shift=LEFT * .2), run_time=.35)

        # ---------------- b5: adding only works when events can't happen together: the overlap ----------------
        cA, cB = Circle(radius=1.3, color=TEAL, stroke_width=6).set_fill(TEAL, .18).move_to([.15, 1.55, 0]), \
            Circle(radius=1.3, color=TEAL, stroke_width=6).set_fill(TEAL, .18).move_to([1.75, 1.55, 0])
        both = Intersection(cA, cB, stroke_width=0).set_fill(CORAL, .75)
        vlab = VGroup(Text('SAT', font='Inter', weight=BOLD, font_size=30, color=INK).move_to([-.5, 1.85, 0]),
                      Text('50%', font='Inter', weight=BOLD, font_size=30, color=INK).move_to([-.5, 1.35, 0]),
                      Text('SUN', font='Inter', weight=BOLD, font_size=30, color=INK).move_to([2.4, 1.85, 0]),
                      Text('50%', font='Inter', weight=BOLD, font_size=30, color=INK).move_to([2.4, 1.35, 0]))
        add_h = two('adding only works', "when they can't overlap", INK, CORAL)
        self.at(L['b5']['start'] - .05)
        self.play(swap(VGroup(calc), add_h), FadeOut(VGroup(*cells)), FadeIn(VGroup(cA, cB), scale=.8), FadeIn(vlab), run_time=.55)
        bl = VGroup(Text('both days', font='Inter', weight=BOLD, font_size=26, color='#FFFDF7'), Text('25%', font='Inter', weight=BOLD, font_size=30, color='#FFFDF7')
                    ).arrange(DOWN, buff=.08).move_to([.95, 1.55, 0])
        sub = tex(r'50\% + 50\% - 25\% = 75\%', 52, INK).scale_to_fit_width(4.3).move_to([.75, -.3, 0])
        both_h = two('it can rain', 'on both days', INK, CORAL)
        self.at(w('b5', 'and') - .05)
        self.play(swap(add_h, both_h), FadeIn(both), FadeIn(bl, scale=1.3), run_time=.55)
        self.play(FadeIn(sub, shift=UP * .2), run_time=.4)

        # ---------------- q1: your turn: three days at 50%: at least one rainy day? 3-2-1 ----------------
        yt = fit(head('your turn!', 130, CORAL))
        self.at(L['q1']['start'] - .05)
        self.play(swap(both_h, yt, 'scale'), FadeOut(VGroup(cA, cB, both, vlab, bl, sub)), run_time=.45)
        d3 = VGroup(*[day_tile(nm, x, 1.75, 1.45, 1.9) for nm, x in (('FRI', -1.0), ('SAT', .6), ('SUN', 2.2))])
        q_h = two(r'3 days, 50\% each:', 'at least 1 rainy day?', INK, CORAL)
        self.at(w('q1', 'three') - .05)
        self.play(swap(yt, q_h), LaggedStart(*[FadeIn(d, shift=UP * .3) for d in d3], lag_ratio=.2), run_time=.7)
        self.countdown(L['q1']['end'], pos=(1.4, -.45, 0))

        # ---------------- q2: 7/8: only dry-dry-dry is missing ----------------
        ans = fit(MathTex(r'\frac{7}{8}', font_size=170, color=CORAL))
        strips = VGroup()
        for k in range(8):
            bits = [(k >> (2 - j)) & 1 for j in range(3)]           # 0 = wet, 1 = dry
            x, y = (-.35 if k < 4 else 1.85), 2.75 - .78 * (k % 4)
            g = VGroup(RoundedRectangle(corner_radius=.12, width=1.95, height=.68, color=INK, stroke_width=3).set_fill('#FFFDF7', 1).move_to([x, y, 0]))
            for j, b in enumerate(bits): g.add(weather('D' if b else 'W', .5).move_to([x - .6 + .6 * j, y, 0]))
            strips.add(g)
        self.at(L['q2']['start'] - .05)
        self.play(swap(q_h, ans, 'scale'), FadeOut(d3), LaggedStart(*[FadeIn(s_, shift=UP * .15) for s_ in strips], lag_ratio=.06), run_time=.8)
        self.at(w('q2', 'dry') - .05)
        self.play(strips[7].animate.set_opacity(.25), *[s_[0].animate.set_stroke(TEAL, width=5) for s_ in strips[:7]], run_time=.5)

        # ---------------- c1: a 99% accurate test says you're sick. Are you? -> part 6 ----------------
        nx = two(r'next: a 99\% accurate test', "says you're sick. are you?", INK, CORAL, 92)
        tube = series_icons(2.6)[5].move_to([-.05, 1.7, 0])
        plus = Text('+', font='Inter', weight=BOLD, font_size=120, color=CORAL).move_to([1.9, 2.3, 0])
        pos_l = Text('POSITIVE', font='Inter', weight=BOLD, font_size=34, color=CORAL).move_to([1.95, 1.3, 0])
        self.at(L['c1']['start'] - .05)
        self.play(swap(ans, nx), FadeOut(strips), FadeIn(tube, shift=UP * .3), run_time=.55)
        self.at(w('c1', 'says') - .05)
        self.play(FadeIn(plus, scale=1.6), FadeIn(pos_l), run_time=.45)
        card = self.next_card(6)
        self.at(w('c1', 'follow') - .05)
        self.play(FadeIn(card, shift=UP * .4), run_time=.5)
        self.finish()
