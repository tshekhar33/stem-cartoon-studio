"""Odds That Lie, Episode 3: "Just twenty-three people. Two probably share a birthday." (Facebook series, ElevenLabs voice)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep3
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep3
Beats: hook (people join one by one; the "shared birthday" meter crosses 50% at 23; two of them light up with cakes)
-> recap (the coin has no memory) -> 365 days: you'd think ~180 people; you don't -> flip it: chance nobody matches ->
person 2 must miss 1 day (364/365), person 3 two, person 4 three... -> multiply: "nobody matches" falls below 1/2 at
23, so a match is more likely than not -> why so fast: 23 people make 253 pairs (all drawn) -> your turn (class of
40: likely?), 3-2-1 -> very likely, about 89% -> Pip walks to a deck and draws two cards -> part 4.
Model: 365 equally likely birthdays (29 February ignored); the meter shows the exact 1 - (365/365)(364/365)...
"""
from manim import *
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from oddskit import *  # noqa: E402,F403

config.frame_height = 16; config.frame_width = 9
MX0, MW, MY = -1.85, 4.75, .15                    # the meter: left edge, width, height of its centre


def p_match(n):
    q = 1.
    for k in range(int(n)): q *= (365 - k) / 365
    return 1 - q


def crowd_xy(k, n_cols=8, x0=-1.6, y0=3.0, dx=.62, dy=1.05):
    r, c = divmod(k, n_cols); return x0 + dx * c + (.31 if r % 2 else 0), y0 - dy * r


class Ep3(OddsScene):
    EP = 3
    TAIL = 1.0
    PHRASES = [('twenty-three people', '23 people'), ('three hundred and sixty-five days', '365 days'), ('a hundred and eighty people', '~180 people'),
               ('three sixty-four out of three sixty-five', '364 out of 365'), ('miss two', 'miss 2'), ('fourth, three', 'fourth, 3'),
               ('miss one birthday', 'miss 1 birthday'), ('one half', '½'), ('two hundred and fifty-three pairs', '253 pairs'),
               ('a class of forty', 'a class of 40'), ('eighty-nine percent', '89%'), ('two cards', '2 cards'), ('part four', 'part 4'),
               ('two probably', '2 probably')]

    def construct(self):
        self.setup_odds(HERE); w = self.w; L = self.LINE; p = self.pip; T = lambda: self.renderer.time

        # ---------------- Pip's performance ----------------
        p.arm(-1, 'L', 'present', 0); p.look(-1, (.4, 2.4), 0); p.expression(-1, 'smile')
        p.expression(w('h1', 'probably') - .15, 'surprised'); p.headk.set(1.8, [0, -4, 0], .3)
        p.arm(2.2, 'L', 'point', .35, at=(.9, 2.6)); p.expression(2.5, 'grin'); p.look(2.9, None)
        p.arm(3.4, 'both', 'talk', .45); p.expression(3.6, 'smile')
        p.arm(w('b1', 'year') - .1, 'L', 'present', .4); p.look(w('b1', 'year'), (.5, 2.0)); p.look(8.6, None)
        p.arm(w('b1', 'so') - .1, 'both', 'talk', .4); p.expression(w('b1', 'think') - .1, 'sly')
        tn = w('b1', "don't") - .1
        for k, yv in enumerate((15, -15, 12, -8, 0)): p.headk.set(tn + .11 * k, [yv, 0, 0], .11)
        p.arm(tn, 'L', 'count', .3); p.arm(tn + .7, 'L', 'talk', .4)
        p.arm(w('b2', 'flip') - .1, 'both', 'talk', .4); p.expression(w('b2', 'flip'), 'smile')
        p.arm(w('b2', "what's") - .1, 'R', 'chin', .45); p.arm(w('b2', "what's") - .1, 'L', 'fold', .45); p.expression(w('b2', "what's"), 'think')
        p.headk.set(w('b2', "what's"), [0, 4, 7], .4); p.headk.set(16.0, [0, 0, 0], .3)
        p.arm(16.0, 'R', 'rest', .4); p.arm(16.0, 'L', 'talk', .4); p.expression(16.1, 'smile')
        for word in ('second', 'third', 'fourth'):
            p.arm(w('b3', word) - .1, 'L', 'count', .3); p.arm(w('b3', word) + .7, 'L', 'talk', .4)
        p.arm(w('b3', 'and') - .1, 'L', 'present', .4)
        p.arm(w('b4', 'multiply') - .1, 'both', 'talk', .4)
        p.arm(w('b4', 'below') - .15, 'L', 'point', .35, at=(MX0 + MW / 2, MY + .5)); p.look(w('b4', 'below'), (.5, .3)); p.look(32.2, None)
        p.arm(w('b4', 'so') - .1, 'both', 'talk', .4)
        p.expression(w('b4', 'not') - .15, 'surprised'); p.arm(w('b4', 'not') - .1, 'both', 'cheer', .25); p.jump(w('b4', 'not') - .05)
        p.arm(w('b4', 'not') + .8, 'both', 'rest', .45); p.expression(w('b4', 'not') + .8, 'grin')
        p.arm(w('b5', 'why') - .1, 'R', 'chin', .4); p.expression(w('b5', 'why'), 'think')
        p.arm(w('b5', 'twenty-three') - .1, 'R', 'rest', .4); p.arm(w('b5', 'twenty-three') - .1, 'L', 'present', .4)
        p.expression(w('b5', 'twenty-three'), 'smile'); p.look(w('b5', 'twenty-three'), (.5, 1.8))
        p.expression(w('b5', 'pairs') - .1, 'grin'); p.look(39.6, None); p.arm(w('b5', 'every') - .1, 'both', 'talk', .4)
        p.arm(w('q1', 'your') - .05, 'L', 'point', .35, at=(-2.2, -1.0, 3.5)); p.expression(w('q1', 'your') - .05, 'grin')
        p.arm(w('q1', 'in') - .1, 'both', 'talk', .4); p.expression(w('q1', 'in'), 'smile')
        p.arm(w('q1', 'likely') - .1, 'R', 'chin', .4); p.arm(w('q1', 'likely') - .1, 'L', 'fold', .4); p.expression(w('q1', 'likely'), 'think')
        p.arm(w('q1', 'comment') - .1, 'R', 'rest', .4); p.arm(w('q1', 'comment') - .1, 'L', 'point', .4, at=(3.0, -2.6))
        p.look(w('q1', 'comment'), (3.0, -2.6)); p.look(48.2, None); p.arm(48.2, 'both', 'cross', .45); p.expression(48.2, 'sly')
        p.arm(L['q2']['start'] - .1, 'both', 'shrug', .3); p.shrug(L['q2']['start'] - .05, .5); p.expression(L['q2']['start'] - .1, 'grin')
        p.arm(52.3, 'both', 'talk', .45); p.expression(52.4, 'smile')
        tw = p.walk_to(w('c1', 'next') + .1, -2.4, yaw_end=25.)                    # Pip walks over to the deck
        DECK = (-1.0, -1.1)
        p.arm(tw, 'L', 'hold', .35, at=(DECK[0], DECK[1] + .35)); p.look(tw, DECK)
        TD1 = max(tw + .35, w('c1', 'draw')); TD2 = max(w('c1', 'without'), TD1 + .8)
        p.arm(TD1 + .45, 'L', 'present', .4); p.arm(TD2 - .05, 'L', 'hold', .3, at=(DECK[0], DECK[1] + .35)); p.arm(TD2 + .5, 'L', 'present', .4)
        p.look(TD2 + .8, None); p.arm(w('c1', 'follow') - .05, 'L', 'wave', .35); p.expression(w('c1', 'follow') - .05, 'grin')

        # ---------------- HOOK (0 - 3.1 s): people join; the shared-birthday meter crosses 50% at 23 ----------------
        h0 = two('just 23 people:', '2 probably share a birthday', INK, CORAL, 104)
        hats = [CORAL, TEAL, GOLD, YELLOW]
        crowd = [person_icon(*crowd_xy(k), .8, hat=hats[k % 4]) for k in range(23)]
        nt = lambda t: 8 + 15 * smooth(t / 1.95)
        def people():
            t = T(); n = nt(t); g = VGroup()
            if t > 3.6: return g
            for k in range(23):
                a = float(np.clip(n - k, 0, 1))
                if a > 0: g.add(crowd[k].copy().shift(DOWN * .25 * (1 - a)).set_opacity(a))
            return g.set_opacity(1 - smooth((t - 3.3) / .3))
        def meter(t, n, label=True, base=1.):
            v = p_match(n); hot = v >= .5
            g = VGroup(RoundedRectangle(corner_radius=.12, width=MW, height=.48, color=INK, stroke_width=4).set_fill('#FFFDF7', 1).move_to([MX0 + MW / 2, MY, 0]))
            if v > .002:
                g.add(RoundedRectangle(corner_radius=.1, width=max(.2, MW * v), height=.4, stroke_width=0).set_fill(CORAL if hot else TEAL, 1)
                      .move_to([MX0 + MW * v / 2, MY, 0]))
            g.add(DashedLine([MX0 + MW / 2, MY - .42, 0], [MX0 + MW / 2, MY + .42, 0], color=INK, stroke_width=4, dash_length=.07))
            if label:
                g.add(Text(f'{int(round(n))} people  ·  match: {v * 100:.1f}%', font='Inter', weight=BOLD, font_size=28, color=CORAL if hot else INK,
                           t2c={'people': INK}).next_to([MX0 + MW, MY - .6, 0], LEFT, buff=0))
            return g
        def hook_meter():
            t = T()
            if t > 3.6: return VGroup()
            return meter(t, min(23., nt(t))).set_opacity(1 - smooth((t - 3.3) / .3))
        pm, mm = always_redraw(people), always_redraw(hook_meter)
        self.add(h0, pm, mm, self.pipm)
        pair = VGroup(crowd[4], crowd[19]).copy()
        cakes = VGroup(*[series_icons(.5)[2].move_to(m.get_top() + UP * .32) for m in pair])
        arc = ArcBetweenPoints(pair[0].get_top() + UP * .62, pair[1].get_top() + UP * .62, angle=-.9, color=CORAL, stroke_width=6)
        self.wait(1.95)
        self.play(pair.animate.set_color(CORAL), FadeIn(cakes, shift=UP * .2), Create(arc), run_time=.5)
        self.start_captions()

        # ---------------- p1: last time: the coin has no memory ----------------
        prev = two('last time:', 'the coin has no memory', INK, CORAL)
        coin = coin_mob((-.4, 1.4), .55, 0.)
        bub = VGroup(Ellipse(width=1.7, height=1.05, color=INK, stroke_width=4).set_fill('#FFFDF7', 1).move_to([1.3, 2.7, 0]),
                     Circle(radius=.1, color=INK, stroke_width=4).set_fill('#FFFDF7', 1).move_to([.55, 2.0, 0]),
                     Text('...', font='Inter', weight=BOLD, font_size=40, color='#5E6E86').move_to([1.3, 2.7, 0]))
        self.at(L['p1']['start'] - .05)
        self.play(swap(h0, prev), FadeOut(VGroup(pair, cakes, arc)), FadeIn(coin, scale=.6), FadeIn(bub, lag_ratio=.3), run_time=.5)

        # ---------------- b1: 365 days; you'd think ~180 people; you don't ----------------
        days = VGroup(*[RoundedRectangle(corner_radius=.03, width=.2, height=.2, color=INK, stroke_width=1.5).set_fill('#FFFDF7', 1)
                        .move_to([-1.75 + .25 * (k % 19), 3.6 - .25 * (k // 19), 0]) for k in range(365)])
        y365 = two('a year:', '365 days', INK, CORAL)
        self.at(L['b1']['start'] - .05)
        self.play(swap(prev, y365), FadeOut(VGroup(coin, bub)), run_time=.4)
        self.play(LaggedStart(*[FadeIn(d, scale=.4) for d in days], lag_ratio=.004), run_time=1.1)
        half = two("so you'd need", tex(r'\sim 180\ \text{people?}', 120, CORAL), INK, CORAL)
        self.at(w('b1', 'hundred', 2) - .1)
        self.play(swap(y365, half), LaggedStart(*[d.animate.set_fill(TEAL, 1) for d in days[:183]], lag_ratio=.003), run_time=.9)
        dont = fit(head("you don't.", 150, CORAL))
        cross = VGroup(Line([-1.6, 3.4, 0], [2.8, -1.0, 0], color=CORAL, stroke_width=14), Line([-1.6, -1.0, 0], [2.8, 3.4, 0], color=CORAL, stroke_width=14))
        self.at(w('b1', 'you', 2) - .05)
        self.play(swap(half, dont, 'scale'), Create(cross, lag_ratio=.3), run_time=.5)

        # ---------------- b2: flip it: the chance that nobody matches ----------------
        flip_h = two('flip the question:', 'chance nobody matches?', INK, TEAL)
        self.at(L['b2']['start'] - .05)
        self.play(swap(dont, flip_h), FadeOut(cross), days.animate.set_fill('#FFFDF7', 1), run_time=.5)

        # ---------------- b3: person 2 misses 1 day, person 3 misses 2, person 4 misses 3... ----------------
        taken = [40, 200, 311]
        people4 = VGroup(*[person_icon(-1.75 + 1.15 * k, 2.15, .95, hat=hats[k]) for k in range(4)])
        fr = VGroup(*[tex(rf'\tfrac{{{365 - k}}}{{365}}', 56, CORAL if k else INK).move_to([-1.75 + 1.15 * k, 1.35, 0]) for k in range(4)])
        times = VGroup(*[tex(r'\times', 58, INK).move_to([-1.75 + 1.15 * k + .575, 1.35, 0]) for k in range(3)])
        dots = tex(r'\times\,\cdots', 58, INK).move_to([2.55, 1.35, 0])
        miss1 = two('person 2 must miss', '1 taken day', INK, CORAL)
        self.at(L['b3']['start'] - .05)
        self.play(swap(flip_h, miss1), days.animate.scale(.45).move_to([1.7, -1.0, 0]).set_opacity(.85), FadeIn(people4[0], shift=UP * .2),
                  FadeIn(fr[0]), FadeIn(people4[1], shift=UP * .2), run_time=.55)
        self.play(days[taken[0]].animate.set_fill(CORAL, 1), run_time=.3)
        self.at(w('b3', 'three') - .05)
        self.play(FadeIn(times[0]), FadeIn(fr[1], scale=1.4), days[taken[1]].animate.set_fill(CORAL, 1), run_time=.45)
        miss2 = two('person 3 misses 2,', 'person 4 misses 3...', INK, CORAL)
        self.at(w('b3', 'third') - .05)
        self.play(swap(miss1, miss2), FadeIn(people4[2], shift=UP * .2), FadeIn(times[1]), FadeIn(fr[2], scale=1.4),
                  days[taken[2]].animate.set_fill(CORAL, 1), run_time=.5)
        self.at(w('b3', 'fourth') - .05)
        self.play(FadeIn(people4[3], shift=UP * .2), FadeIn(times[2]), FadeIn(fr[3], scale=1.4), run_time=.45)
        self.at(w('b3', 'and') - .05)
        self.play(FadeIn(dots), run_time=.35)

        # ---------------- b4: multiply: "nobody matches" < 1/2 at 23, so a match is more likely than not ----------------
        mult = two('multiply them:', tex(r'\tfrac{365}{365}\times\tfrac{364}{365}\times\cdots\times\tfrac{343}{365}', 96, CORAL), INK, CORAL)
        self.at(L['b4']['start'] - .05)
        self.play(swap(miss2, mult), FadeOut(days), run_time=.5)
        nv = ValueTracker(1.)
        def nobody():
            n = nv.get_value(); q = 1 - p_match(n); low = q < .5
            g = VGroup(RoundedRectangle(corner_radius=.12, width=MW, height=.48, color=INK, stroke_width=4).set_fill('#FFFDF7', 1).move_to([MX0 + MW / 2, MY, 0]),
                       RoundedRectangle(corner_radius=.1, width=max(.2, MW * q), height=.4, stroke_width=0).set_fill(GOLD if low else TEAL, 1)
                       .move_to([MX0 + MW * q / 2, MY, 0]),
                       DashedLine([MX0 + MW / 2, MY - .42, 0], [MX0 + MW / 2, MY + .42, 0], color=INK, stroke_width=4, dash_length=.07),
                       Text(f'{int(round(n))} people  ·  no match: {q * 100:.1f}%', font='Inter', weight=BOLD, font_size=28, color=INK)
                       .next_to([MX0 + MW, MY - .6, 0], LEFT, buff=0))
            return g
        nb = always_redraw(nobody)
        self.play(FadeIn(nb), run_time=.3)
        self.play(nv.animate.set_value(23), run_time=self.left(w('b4', 'below') - .1), rate_func=linear)
        bel = two('nobody matching:', tex(r'\text{below } \tfrac{1}{2}', 120, GOLD), INK, GOLD)
        self.at(w('b4', 'below') - .05)
        self.play(swap(mult, bel), Flash([MX0 + MW / 2, MY, 0], color=GOLD, flash_radius=.5), run_time=.5)
        more = two('so a match is', tex(r'\text{more likely than not: } 50.7\%', 104, CORAL), INK, CORAL)
        self.at(w('b4', 'so') - .05)
        self.play(swap(bel, more), run_time=.45)
        self.remove(nb); fin = nobody(); self.add(fin)
        q23 = 1 - p_match(23)
        mseg = RoundedRectangle(corner_radius=.1, width=MW * (1 - q23) - .04, height=.4, stroke_width=0).set_fill(CORAL, 1).move_to([MX0 + MW * q23 + MW * (1 - q23) / 2, MY, 0])
        self.play(GrowFromEdge(mseg, LEFT), run_time=.6)

        # ---------------- b5: why so fast: 23 people make 253 pairs ----------------
        why = fit(head('why so fast?', 140, CORAL))
        self.at(L['b5']['start'] - .05)
        self.play(swap(more, why, 'scale'), FadeOut(VGroup(fin, mseg, people4, fr, times, dots)), run_time=.5)
        C = np.array([.55, 1.75, 0]); R = 1.85
        ring = [C + R * np.array([np.cos(a), np.sin(a), 0]) for a in np.linspace(np.pi / 2, np.pi / 2 + TAU, 23, endpoint=False)]
        folks = VGroup(*[person_icon(pt[0], pt[1] - .28, .56, hat=hats[k % 4]) for k, pt in enumerate(ring)])
        lines = VGroup(*[Line(ring[i], ring[j], color=TEAL, stroke_width=1.6).set_opacity(.55) for i in range(23) for j in range(i + 1, 23)])
        pairs_h = two('23 people make', '253 pairs', INK, CORAL)
        self.at(w('b5', 'twenty-three') - .05)
        self.play(swap(why, pairs_h), LaggedStart(*[FadeIn(f, scale=.5) for f in folks], lag_ratio=.03), run_time=.7)
        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=.004), run_time=self.left(w('b5', 'pairs')))
        self.front(folks)
        every = two('every pair:', 'a chance to match', INK, CORAL)
        self.at(w('b5', 'every') - .05)
        self.play(swap(pairs_h, every), lines.animate.set_color(CORAL).set_opacity(.7), run_time=.6)

        # ---------------- q1: your turn: a class of 40? 3-2-1 ----------------
        yt = fit(head('your turn!', 130, CORAL))
        self.at(L['q1']['start'] - .05)
        self.play(swap(every, yt, 'scale'), FadeOut(VGroup(folks, lines)), run_time=.45)
        cls = VGroup(*[person_icon(-1.8 + .48 * (k % 10) + (.24 if (k // 10) % 2 else 0), 1.8 - .8 * (k // 10), .62, hat=hats[k % 4]) for k in range(40)])
        q_h = two('a class of 40:', 'likely or unlikely?', INK, CORAL)
        self.at(w('q1', 'in') - .05)
        self.play(swap(yt, q_h), LaggedStart(*[FadeIn(m, shift=UP * .2) for m in cls], lag_ratio=.02), run_time=.8)
        self.countdown(L['q1']['end'], pos=(2.3, 3.35, 0))

        # ---------------- q2: very likely: about 89% ----------------
        ans = two('very likely:', tex(r'\text{about } 89\%', 140, CORAL), INK, CORAL)
        m40 = meter(0, 40).shift(DOWN * 1.75)
        self.at(L['q2']['start'] - .05)
        self.play(swap(q_h, ans, 'scale'), FadeIn(m40, shift=UP * .2), run_time=.55)

        # ---------------- c1: Pip walks to a deck and draws two cards: no putting back -> part 4 ----------------
        nx = two('next: 2 cards,', 'no putting back', INK, CORAL)
        deck = VGroup(*[card_mob(up=False, w=.8).shift(RIGHT * .02 * k + UP * .02 * k) for k in range(6)]).move_to([DECK[0], DECK[1], 0])
        self.at(L['c1']['start'] - .05)
        self.play(swap(ans, nx), FadeOut(VGroup(cls, m40)), FadeIn(deck, shift=UP * .3), run_time=.5)
        self.front()
        def drawn(tk, dest, rank, suit):
            def f():
                t = T(); u = float(np.clip((t - tk) / .7, 0, 1))
                if t < tk: return VGroup()
                pos = np.array([DECK[0], DECK[1] + .1, 0]) + (np.array([*dest, 0]) - np.array([DECK[0], DECK[1] + .1, 0])) * smooth(u)
                return flip_card(card_mob(rank, suit, True, .95), card_mob(up=False, w=.95), u).move_to(pos + UP * .5 * bump(u))
            return always_redraw(f)
        c1m, c2m = drawn(TD1 + .1, (.75, 1.9), 'A', '♠'), drawn(TD2 + .15, (2.05, 1.9), '7', '♥')
        self.add(c1m, c2m)
        cnt = VGroup(Text('52 cards', font='Inter', weight=BOLD, font_size=30, color=INK), Text('→', font='DejaVu Sans', font_size=34, color=INK),
                     Text('51 left', font='Inter', weight=BOLD, font_size=30, color=CORAL)).arrange(RIGHT, buff=.18).move_to([1.15, .45, 0])
        self.at(w('c1', 'watch') - .05)
        self.play(FadeIn(cnt, shift=UP * .2), run_time=.45)
        card = self.next_card(4)
        self.at(w('c1', 'follow') - .05)
        self.play(FadeIn(card, shift=UP * .4), run_time=.5)
        self.finish()
