"""Odds That Lie, Episode 4: "Two aces in a row? One in two hundred and twenty-one." (Facebook series, ElevenLabs voice)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep4
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep4
Beats: hook (Pip flips two cards off a deck: A spades, A hearts; 1 in 221) -> recap (23 people: a match is likely; Pip
walks back to centre) -> the whole deck: 52 cards, 4 aces: the first card is an ace 4 times in 52 -> don't put it
back: the ace leaves; 51 cards, 3 aces: 4/52 -> 3/51 -> conditional probability: a two-step tree -> multiply:
4/52 x 3/51 = 1/221 -> put it back instead: (4/52)^2 = 1/169; keeping it out makes two aces rarer (bars) -> your turn
(two hearts in a row, no putting back), 3-2-1 -> 1/17 = 13/52 x 12/51 -> a weekend, 50% rain each day: 100%? -> part 5.
"""
from manim import *
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from oddskit import *  # noqa: E402,F403

config.frame_height = 16; config.frame_width = 9
RANKS = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
SUITS = ['♠', '♥', '♦', '♣']
GX0, GDX, GY0, GDY, CW, CH = -1.68, .385, 3.25, .6, .34, .48     # deck grid: 4 suits x 13 ranks
DECK = (-1.2, -1.05)


def mini(rank, suit):
    col = CORAL if suit in RED_SUITS else INK
    r = Text(rank, font='Inter', weight=BOLD, font_size=40, color=col).scale_to_fit_height(CH * .3 if rank != '10' else CH * .27)
    if r.width > CW * .8: r.scale_to_fit_width(CW * .8)
    s = Text(suit, font='DejaVu Sans', font_size=40, color=col).scale_to_fit_height(CH * .28)
    return VGroup(RoundedRectangle(corner_radius=.04, width=CW, height=CH, color=INK, stroke_width=2.5).set_fill('#FFFDF7', 1),
                  VGroup(r, s).arrange(DOWN, buff=.03))


def gpos(row, col): return np.array([GX0 + GDX * col, GY0 - GDY * row, 0])


class Ep4(OddsScene):
    EP = 4
    TAIL = .9
    PIP_X = -2.4
    PHRASES = [('two aces', '2 aces'), ('one in two hundred and twenty-one', '1 in 221'), ('twenty-three people', '23 people'),
               ('fifty-two cards', '52 cards'), ('four of them', '4 of them'), ('four times in fifty-two', '4 times in 52'),
               ('fifty-one cards', '51 cards'), ('three aces', '3 aces'), ('four over fifty-two', '4/52'), ('three over fifty-one', '3/51'),
               ('one in a hundred and sixty-nine', '1 in 169'), ('two hearts', '2 hearts'), ('one in seventeen', '1 in 17'),
               ('thirteen over fifty-two', '13/52'), ('twelve over fifty-one', '12/51'), ('fifty percent', '50%'), ('fifty on', '50% on'),
               ('a hundred percent', '100%'), ('part five', 'part 5')]

    def construct(self):
        self.setup_odds(HERE, yaw=25.); w = self.w; L = self.LINE; p = self.pip; T = lambda: self.renderer.time

        # ---------------- Pip's performance ----------------
        p.arm(-1, 'L', 'hold', 0, at=(DECK[0], DECK[1] + .35)); p.look(-1, (.6, 1.6), 0); p.expression(-1, 'sly')
        p.arm(.55, 'L', 'hold', .3, at=(DECK[0], DECK[1] + .35)); p.arm(1.1, 'L', 'present', .4)
        p.expression(w('h1', 'one') - .15, 'surprised'); p.expression(2.5, 'grin'); p.look(2.6, None)
        tw = p.walk_to(L['p1']['start'] + .05, -3.0, yaw_end=0.)                           # back to centre stage
        p.arm(tw, 'both', 'talk', .45); p.expression(tw, 'smile')
        p.arm(w('b1', 'deck') - .1, 'L', 'present', .4); p.look(w('b1', 'deck'), (.6, 2.4)); p.look(9.2, None)
        p.arm(w('b1', 'four') - .1, 'L', 'point', .35, at=tuple(gpos(1.5, 0)[:2])); p.look(w('b1', 'four'), tuple(gpos(1.5, 0)[:2]))
        p.look(11.2, None); p.arm(w('b1', 'first') - .1, 'L', 'count', .35); p.arm(w('b1', 'first') + 1.2, 'both', 'talk', .45)
        tn = w('b2', "don't") - .05
        for k, yv in enumerate((12, -12, 8, 0)): p.headk.set(tn + .11 * k, [yv, 0, 0], .11)
        p.arm(w('b2', 'fifty-one') - .1, 'L', 'present', .4)
        p.arm(w('b2', 'three') - .1, 'L', 'point', .35, at=tuple(gpos(2, 0)[:2])); p.look(w('b2', 'three'), tuple(gpos(2, 0)[:2]))
        p.look(19.8, None); p.expression(w('b2', 'odds') - .1, 'surprised'); p.shrug(w('b2', 'odds'), .45); p.arm(w('b2', 'odds') - .05, 'both', 'shrug', .3)
        p.expression(21.2, 'smile'); p.arm(21.3, 'both', 'talk', .45)
        p.arm(w('b3', 'conditional') - .1, 'R', 'chin', .4); p.arm(w('b3', 'conditional') - .1, 'L', 'fold', .4); p.expression(w('b3', 'conditional'), 'think')
        p.headk.set(w('b3', 'conditional'), [0, 4, 7], .4); p.headk.set(w('b3', 'chance'), [0, 0, 0], .3)
        p.arm(w('b3', 'chance') - .1, 'R', 'rest', .4); p.arm(w('b3', 'chance') - .1, 'L', 'present', .4); p.expression(w('b3', 'chance'), 'smile')
        p.look(w('b3', 'chance'), (.6, .3)); p.look(26.5, None)
        p.arm(w('b4', 'multiply') - .1, 'both', 'talk', .4)
        for word in ('four', 'three'): p.arm(w('b4', word) - .1, 'L', 'count', .3); p.arm(w('b4', word) + .7, 'L', 'talk', .35)
        p.arm(w('b4', "that's") - .1, 'L', 'present', .35); p.expression(w('b4', "that's"), 'grin')
        p.arm(w('b5', 'put') - .1, 'both', 'talk', .4); p.expression(w('b5', 'put'), 'smile')
        p.arm(w('b5', 'twice') - .1, 'L', 'count', .3, dy=.12); p.arm(w('b5', 'twice') + .6, 'L', 'talk', .4)
        p.arm(w('b5', 'keeping') - .1, 'L', 'point', .35, at=(.4, -.9)); p.look(w('b5', 'keeping'), (.4, -.9)); p.look(42.6, None)
        p.expression(w('b5', 'rarer') - .1, 'sly')
        p.arm(w('q1', 'your') - .05, 'L', 'point', .35, at=(-2.2, -1.0, 3.5)); p.expression(w('q1', 'your') - .05, 'grin')
        p.arm(w('q1', 'two') - .1, 'L', 'point', .35, at=tuple(gpos(1, 6)[:2])); p.look(w('q1', 'two'), tuple(gpos(1, 6)[:2])); p.look(46.6, None)
        p.arm(w('q1', "what's") - .1, 'R', 'chin', .4); p.arm(w('q1', "what's") - .1, 'L', 'fold', .4); p.expression(w('q1', "what's"), 'think')
        p.arm(w('q1', 'comment') - .1, 'R', 'rest', .4); p.arm(w('q1', 'comment') - .1, 'L', 'point', .4, at=(3.0, -2.6)); p.look(w('q1', 'comment'), (3.0, -2.6))
        p.look(50.3, None); p.arm(50.3, 'both', 'cross', .45); p.expression(50.3, 'sly')
        p.arm(L['q2']['start'] - .1, 'both', 'talk', .4); p.expression(L['q2']['start'] - .1, 'grin')
        p.arm(w('c1', 'fifty') - .1, 'L', 'present', .4); p.look(w('c1', 'fifty'), (.5, 2.4)); p.look(61.3, None)
        p.expression(w('c1', 'is') - .1, 'think'); p.shrug(w('c1', 'is'), .5); p.arm(w('c1', 'is') - .05, 'both', 'shrug', .3)
        p.arm(w('c1', 'follow') - .1, 'both', 'rest', .3); p.arm(w('c1', 'follow') + .15, 'L', 'wave', .35); p.expression(w('c1', 'follow'), 'grin')

        # ---------------- HOOK (0 - 3.0 s): two cards flip off the deck: two aces; 1 in 221 ----------------
        h0 = two('2 aces in a row?', tex(r'1\ \text{in}\ 221', 140, CORAL), INK, CORAL)
        deck = VGroup(*[card_mob(up=False, w=.8).shift(RIGHT * .02 * k + UP * .02 * k) for k in range(6)]).move_to([DECK[0], DECK[1], 0])
        def drawn(tk, dest, rank, suit, dur=.75, fade=None):
            up_, dn_ = card_mob(rank, suit, True, 1.0), card_mob(up=False, w=1.0)
            def f():
                t = T(); u = float(np.clip((t - tk) / dur, 0, 1))
                if t < tk: return VGroup()
                start = np.array([DECK[0] + .1, DECK[1] + .12, 0])
                pos = start + (np.array([*dest, 0]) - start) * smooth(u)
                m = flip_card(up_, dn_, u).move_to(pos + UP * .6 * bump(u))
                if fade: m.set_opacity(1 - smooth((t - fade) / .35))
                return m
            return always_redraw(f)
        a1, a2 = drawn(-.38, (.35, 1.75), 'A', '♠', fade=3.35), drawn(.62, (1.75, 1.75), 'A', '♥', fade=3.35)
        odds = tex(r'1\ \text{in}\ 221', 120, CORAL).move_to([.85, .25, 0])
        self.add(h0, deck, a1, a2, self.pipm)
        self.wait(1.85)
        self.play(FadeIn(odds, scale=1.25), run_time=.45)
        self.start_captions()

        # ---------------- p1: last time: 23 people, a match is likely ----------------
        prev = two('last time: 23 people,', 'a match is likely', INK, CORAL)
        bar = VGroup(RoundedRectangle(corner_radius=.12, width=4.4, height=.46, color=INK, stroke_width=4).set_fill('#FFFDF7', 1),
                     RoundedRectangle(corner_radius=.1, width=4.4 * .507, height=.38, stroke_width=0).set_fill(CORAL, 1).shift(LEFT * 4.4 * .493 / 2),
                     Text('match: 50.7%', font='Inter', weight=BOLD, font_size=30, color=CORAL).shift(DOWN * .55)).move_to([.6, 1.2, 0])
        cakes = VGroup(*[series_icons(.75)[2].move_to([x, 2.4, 0]) for x in (-.2, 1.4)])
        self.at(L['p1']['start'] - .05)
        self.play(swap(h0, prev), FadeOut(VGroup(deck, odds)), FadeIn(bar, shift=UP * .2), FadeIn(cakes, lag_ratio=.3), run_time=.55)
        self.remove(a1, a2)

        # ---------------- b1: the deck: 52 cards, 4 aces: 4 times in 52 ----------------
        cards = {(r, c): mini(RANKS[c], SUITS[r]).move_to(gpos(r, c)) for r in range(4) for c in range(13)}
        grid = VGroup(*cards.values()); aces = VGroup(*[cards[r, 0] for r in range(4)])
        d52 = two('a deck:', '52 cards', INK, CORAL)
        self.at(L['b1']['start'] - .05)
        self.play(swap(prev, d52), FadeOut(VGroup(bar, cakes)), run_time=.4)
        self.play(LaggedStart(*[FadeIn(cards[r, c], shift=DOWN * .15) for c in range(13) for r in range(4)], lag_ratio=.012), run_time=1.1)
        a4 = two('4 of them', 'are aces', INK, CORAL)
        self.at(w('b1', 'four') - .05)
        self.play(swap(d52, a4), *[c[0].animate.set_fill('#FDE3E1', 1).set_stroke(CORAL, width=5) for c in aces], run_time=.5)
        f452 = fit(MathTex(r'\text{1st card: }', r'\frac{4}{52}', font_size=130, color=INK)); f452[1].set_color(CORAL)
        self.at(w('b1', 'first') - .05)
        self.play(swap(a4, f452), run_time=.45)

        # ---------------- b2: don't put it back: 51 cards, 3 aces ----------------
        nb = two("don't put it back:", '51 cards left', INK, CORAL)
        out = cards[0, 0]
        self.at(L['b2']['start'] - .05)
        self.play(swap(f452, nb), out.animate.scale(2.1).move_to([-.85, -.15, 0]), run_time=.6)
        n3 = two('51 cards,', 'only 3 aces', INK, CORAL)
        self.at(w('b2', 'three') - .05)
        self.play(swap(nb, n3), *[Indicate(cards[r, 0], color=CORAL, scale_factor=1.25) for r in (1, 2, 3)], run_time=.6)
        chg = fit(MathTex(r'\frac{4}{52}', r'\;\to\;', r'\frac{3}{51}', font_size=140, color=INK)); chg[2].set_color(CORAL)
        self.at(w('b2', 'odds') - .05)
        self.play(swap(n3, chg), run_time=.45)

        # ---------------- b3: conditional probability: a two-step tree ----------------
        cp = two('conditional', 'probability', INK, TEAL)
        self.at(L['b3']['start'] - .05)
        self.play(swap(chg, cp), run_time=.4)
        r0, r1, r2 = np.array([-.35, .2, 0]), np.array([1.05, .2, 0]), np.array([2.45, .2, 0])
        tree = VGroup(Dot(r0, radius=.08, color=INK), Arrow(r0, r1, buff=.1, color=INK, stroke_width=6), Arrow(r1, r2, buff=.45, color=INK, stroke_width=6))
        c1m, c2m = card_mob('A', '♠', True, .62).move_to(r1), card_mob('A', '♥', True, .62).move_to(r2)
        fr1 = tex(r'\tfrac{4}{52}', 76, CORAL).move_to((r0 + r1) / 2 + DOWN * .65); fr2 = tex(r'\tfrac{3}{51}', 76, CORAL).move_to((r1 + r2) / 2 + DOWN * .65)
        lab = VGroup(Text('1st', font='Inter', weight=BOLD, font_size=26, color=INK).next_to(c1m, UP, buff=.12),
                     Text('2nd', font='Inter', weight=BOLD, font_size=26, color=INK).next_to(c2m, UP, buff=.12))
        dep = two('2nd card depends', 'on the 1st', INK, TEAL)
        self.at(w('b3', 'chance') - .05)
        self.play(swap(cp, dep), FadeOut(out), FadeIn(tree), FadeIn(VGroup(c1m, c2m), scale=.6), FadeIn(fr1), FadeIn(fr2), FadeIn(lab), run_time=.7)

        # ---------------- b4: multiply: 4/52 x 3/51 = 1/221 ----------------
        m1 = fit(MathTex(r'\frac{4}{52}', font_size=140, color=CORAL))
        m2 = fit(MathTex(r'\frac{4}{52} \times \frac{3}{51}', font_size=140, color=CORAL))
        m3 = fit(MathTex(r'\frac{4}{52} \times \frac{3}{51} =', r'\frac{1}{221}', font_size=112, color=INK)); m3[1].set_color(CORAL)
        self.at(w('b4', 'four') - .05)
        self.play(swap(dep, m1), Indicate(fr1, scale_factor=1.3), run_time=.45)
        self.at(w('b4', 'three') - .05)
        self.play(swap(m1, m2), Indicate(fr2, scale_factor=1.3), run_time=.45)
        self.at(w('b4', "that's") - .05)
        self.play(swap(m2, m3), run_time=.45)

        # ---------------- b5: put it back instead: 1/169; keeping it out makes two aces rarer ----------------
        pb = fit(MathTex(r'\frac{4}{52} \times \frac{4}{52} = ', r'\frac{1}{169}', font_size=130, color=INK)); pb[1].set_color(TEAL)
        self.at(L['b5']['start'] - .05)
        self.play(swap(m3, pb), FadeOut(VGroup(tree, c1m, c2m, fr1, fr2, lab)), run_time=.5)
        BL = 3.4
        bars = VGroup(
            VGroup(Rectangle(width=BL, height=.42, stroke_width=0).set_fill(TEAL, 1).move_to([-.75 + BL / 2, .2, 0]),
                   Text('put back: 1 in 169', font='Inter', weight=BOLD, font_size=28, color=INK).move_to([-.75 + 1.7, .7, 0])),
            VGroup(Rectangle(width=BL * 169 / 221, height=.42, stroke_width=0).set_fill('#9FB3C8', 1).move_to([-.75 + BL * 169 / 221 / 2, -.9, 0]),
                   Text('kept out: 1 in 221', font='Inter', weight=BOLD, font_size=28, color=INK).move_to([-.75 + 1.7, -.4, 0])))
        self.at(w('b5', 'twice') - .05)
        self.play(GrowFromEdge(bars[0][0], LEFT), FadeIn(bars[0][1]), run_time=.5)
        rare = two('keeping it out:', '2 aces are rarer', INK, CORAL)
        self.at(w('b5', 'keeping') - .05)
        self.play(swap(pb, rare), GrowFromEdge(bars[1][0], LEFT), FadeIn(bars[1][1]), run_time=.55)
        self.at(w('b5', 'rarer') - .1)
        self.play(bars[1][0].animate.set_fill(CORAL, 1), run_time=.35)

        # ---------------- q1: your turn: two hearts in a row, no putting back? 3-2-1 ----------------
        yt = fit(head('your turn!', 130, CORAL))
        self.at(L['q1']['start'] - .05)
        self.play(swap(rare, yt, 'scale'), FadeOut(bars), run_time=.45)
        hearts = VGroup(*[cards[1, c] for c in range(13)]); rest = VGroup(*[cards[r, c] for r in (0, 2, 3) for c in range(13) if (r, c) != (0, 0)])
        q_h = two('2 hearts in a row,', 'no putting back?', INK, CORAL)
        self.at(w('q1', 'two') - .05)
        self.play(swap(yt, q_h), rest.animate.set_opacity(.25), *[c[0].animate.set_fill('#FDE3E1', 1).set_stroke(CORAL, width=5) for c in hearts], run_time=.55)
        self.countdown(L['q1']['end'], pos=(2.2, -.35, 0))

        # ---------------- q2: 1/17 = 13/52 x 12/51 ----------------
        ans = fit(MathTex(r'1\ \text{in}\ 17', r'= \frac{13}{52} \times \frac{12}{51}', font_size=112, color=INK)); ans[0].set_color(CORAL)
        self.at(L['q2']['start'] - .05)
        self.play(swap(q_h, ans), *[Indicate(c, color=CORAL, scale_factor=1.15) for c in hearts], run_time=.55)

        # ---------------- c1: 50% rain Saturday, 50% Sunday: a 100% wet weekend? -> part 5 ----------------
        nx = two(r'next: 50\% rain each day:', r'a 100\% wet weekend?', INK, CORAL, 92)
        def day(name, x):
            box = RoundedRectangle(corner_radius=.18, width=1.9, height=2.3, color=INK, stroke_width=5).set_fill('#FFFDF7', 1).move_to([x, 1.6, 0])
            top = Rectangle(width=1.9, height=.5, stroke_width=0).set_fill(CORAL, 1).move_to([x, 2.5, 0])
            return VGroup(box, top, Text(name, font='Inter', weight=BOLD, font_size=30, color='#FFFDF7').move_to([x, 2.5, 0]),
                          series_icons(1.0)[4].move_to([x, 1.45, 0]), Text('50%', font='Inter', weight=BOLD, font_size=34, color=INK).move_to([x, .75, 0]))
        sat, sun = day('SAT', -.35), day('SUN', 1.85)
        self.at(L['c1']['start'] - .05)
        self.play(swap(ans, nx), FadeOut(VGroup(*[c for k, c in cards.items() if k != (0, 0)])), run_time=.5)
        self.at(w('c1', 'fifty') - .05)
        self.play(FadeIn(sat, shift=UP * .3), run_time=.45)
        self.at(w('c1', 'fifty', 2) - .05)
        self.play(FadeIn(sun, shift=UP * .3), run_time=.45)
        q100 = tex(r'100\%\,?', 120, CORAL).move_to([.75, -.55, 0])
        self.at(w('c1', 'hundred') - .1)
        self.play(FadeIn(q100, scale=1.5), run_time=.4)
        card = self.next_card(5)
        self.at(w('c1', 'follow') - .05)
        self.play(FadeIn(card, shift=UP * .4), run_time=.5)
        self.finish()
