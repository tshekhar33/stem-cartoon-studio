"""Chasing Pi, Episode 6: "A ball fills exactly two thirds of its can." (Facebook series, ElevenLabs voice)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep6
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep6
Beats: hook (the ball's worth of water stops at 2/3 of the can) -> recap (the cone, three pours) -> a ball fits snugly:
same width, same height -> cone, ball, can: volumes 1, 2, 3 -> pour the ball's worth: 2/3 -> the skin: peel the can's
label (2 pi r x 2r = 4 pi r^2) = the ball's skin (4 pi r^2) -> add the lid and base (6 pi r^2): 2/3 again, twice ->
your turn (600 ml can: 400 ml) -> cliffhanger: his tomb; did anyone find it? -> part 7.
Can and cone have radius r and height 2r; the ball has radius r. Volumes: cone 2/3 pi r^3, ball 4/3 pi r^3, can 2 pi r^3.
"""
from manim import *
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from fbkit import *  # noqa: E402,F403

config.frame_height = 16; config.frame_width = 9
R, YB = 1.0, -.3
H = 2 * R
XC, XBL, XK = -2.95, -.8, 1.35             # cone, ball, can line-up (room for the 2/3 label right of the can)


class Ep6(FBScene):
    EP = 6
    TAIL = 1.0
    PHRASES = [('two thirds', '⅔'), ('three times', '3 times'), ('six hundred millilitres', '600 ml'), ('four hundred millilitres', '400 ml'),
               ('one, two, three', '1, 2, 3'), ('part seven', 'part 7')]

    def construct(self):
        self.setup_fb(HERE); w = self.w; L = self.LINE
        lvl = ValueTracker(0.)
        water = always_redraw(lambda: can_water(lvl.get_value(), XK, YB, R, H))
        can = can_mob(XK, YB, R, H)
        ball = ball_mob(XBL, YB + R, R)
        def mark23():
            return VGroup(DashedLine([XK - R - .25, YB + H * 2 / 3, 0], [XK + R + .25, YB + H * 2 / 3, 0], color=CORAL, stroke_width=6, dash_length=.1),
                          tex(r'\tfrac{2}{3}', 72, CORAL).move_to([XK + R + .55, YB + H * 2 / 3, 0]))

        # ---------------- HOOK (0 - 3.2 s): the ball's worth of water rises and stops at 2/3 ----------------
        h0 = two('a ball fills exactly', tex(r'\tfrac{2}{3}\ \text{of its can}', 124, CORAL), INK, CORAL, 100)
        self.add(water, can, ball, h0)
        self.play(lvl.animate.set_value(2 / 3), ball.animate.set_opacity(.35), run_time=1.8, rate_func=rate_functions.ease_out_sine)
        m0 = mark23()
        self.play(Create(m0[0]), FadeIn(m0[1], scale=1.5), run_time=.4)
        self.start_captions()

        # ---------------- p1: last time: the cone filled its can 3 times ----------------
        cone = cone_mob(XC, YB, R, H)
        prev = two('last time: the cone', tex(r'3\ \text{pours fill the can}', 110, CORAL), INK, CORAL, 100)
        self.at(L['p1']['start'] - .05)
        self.play(swap(h0, prev), FadeOut(m0), lvl.animate.set_value(0.), ball.animate.set_opacity(1.), FadeIn(cone), run_time=.6)
        for k in range(3):
            self.play(lvl.animate.set_value((k + 1) / 3), run_time=.45)
        self.at(L['p1']['end'] + .1)
        self.play(lvl.animate.set_value(0.), run_time=.4)

        # ---------------- b1: a ball fits snugly: same width, same height ----------------
        snug = two('a ball inside', 'the same can', INK, GOLD)
        self.at(L['b1']['start'] - .05)
        self.play(swap(prev, snug), run_time=.36)
        self.at(w('b1', 'ball') - .05)
        self.play(ball.animate.move_to([XK, YB + R, 0]), run_time=.8, rate_func=rate_functions.ease_out_back)
        wb = VGroup(Brace(Line([XK - R, YB, 0], [XK + R, YB, 0]), DOWN, buff=.25, color=TEAL), )
        hbr = Brace(Line([XK + R, YB, 0], [XK + R, YB + H, 0]), RIGHT, buff=.12, color=TEAL)
        same_w = two('same width,', 'same height', INK, TEAL)
        self.at(w('b1', 'same', 2) - .05)
        self.play(swap(snug, same_w), FadeIn(wb), run_time=.4)
        self.at(w('b1', 'same', 3) - .05)
        self.play(FadeIn(hbr), run_time=.4)

        # ---------------- b2: cone, ball, can: 1, 2, 3; the ball is 2/3 of the can ----------------
        self.at(L['b2']['start'] - .05)
        self.play(FadeOut(VGroup(wb, hbr)), ball.animate.move_to([XBL, YB + R, 0]), run_time=.5)
        names = VGroup(head('cone', 54, CORAL).move_to([XC, YB - .75, 0]), head('ball', 54, '#B9861A').move_to([XBL, YB - .75, 0]),
                       head('can', 54, INK).move_to([XK, YB - .75, 0]))
        self.play(LaggedStart(*[FadeIn(n) for n in names], lag_ratio=.3), run_time=.7)
        nums = VGroup(*[tex(s, 130, c).move_to([x, YB + H + .85, 0]) for s, c, x in (('1', CORAL, XC), ('2', '#B9861A', XBL), ('3', INK, XK))])
        vols = fit(head('volumes: 1, 2, 3', 110))
        self.at(w('b2', 'volumes') - .05)
        self.play(swap(same_w, vols), run_time=.36)
        for k, word in enumerate(('one', 'two', 'three')):
            self.at(w('b2', word) - .05)
            self.play(FadeIn(nums[k], scale=1.6), run_time=.25)
        b23 = fit(VGroup(head('ball =', 104), tex(r'\tfrac{2}{3}', 150, CORAL), head('can', 104)).arrange(RIGHT, buff=.25))
        self.at(w('b2', 'so') - .05)
        self.play(swap(vols, b23, 'scale'), Indicate(VGroup(nums[1], nums[2]), color=CORAL, scale_factor=1.1), run_time=.6)

        # ---------------- b3: pour the ball's worth of water: it stops at 2/3 ----------------
        pour_h = two("pour the ball's worth", 'of water in', INK, TEAL, 100, 110)
        self.at(L['b3']['start'] - .05)
        self.play(swap(b23, pour_h), FadeOut(nums), run_time=.4)
        self.play(ball.animate.set_opacity(.25), lvl.animate.set_value(2 / 3), run_time=self.left(w('b3', 'exactly') - .1), rate_func=smooth)
        m1 = mark23()
        stops = two('it stops at', tex(r'\text{exactly } \tfrac{2}{3}', 130, CORAL))
        self.play(swap(pour_h, stops), Create(m1[0]), FadeIn(m1[1], scale=1.5), run_time=.5)

        # ---------------- b4: the skin: the can's label = the ball's skin ----------------
        sk = two('and the skin is', 'even stranger', INK, CORAL)
        self.at(L['b4']['start'] - .05)
        self.play(swap(stops, sk), FadeOut(VGroup(m1, cone, names)), lvl.animate.set_value(0.), ball.animate.set_opacity(1.), run_time=.6)
        band = Rectangle(width=2 * R, height=H, stroke_width=0).set_fill(TEAL, .55).move_to([XK, YB + R, 0])
        self.play(FadeIn(band), run_time=.3)
        self.front()
        LX0, LY = -3.3, 2.65                                             # label rectangle: 2 pi r wide, 2r tall
        label = Rectangle(width=TAU * R, height=H, color=TEAL, stroke_width=6).set_fill(TEAL, .4).move_to([LX0 + PI * R, LY, 0])
        peel = two("peel off the", "can's label", INK, TEAL)
        self.at(w('b4', 'peel') - .05)
        self.play(swap(sk, peel), ReplacementTransform(band, label), ball.animate.move_to([-2.2, .4, 0]), FadeOut(can), run_time=.9)
        dims = VGroup(tex(r'2\pi r', 62, TEAL).next_to(label, DOWN, buff=.12).shift(RIGHT * 1.6), tex(r'2r', 62, TEAL).next_to(label, LEFT, buff=.1))
        larea = tex(r'4\pi r^2', 90, INK).move_to(label)
        self.play(FadeIn(dims), FadeIn(larea, scale=1.3), run_time=.5)
        barea = tex(r'4\pi r^2', 76, '#8A6510').move_to([-.45, .4, 0])
        same_a = two('same area as', "the ball's skin", INK, GOLD)
        self.at(w('b4', 'same') - .05)
        self.play(swap(peel, same_a), FadeIn(barea, scale=1.3), Indicate(ball, color=GOLD, scale_factor=1.06), run_time=.6)

        # ---------------- b5: add the lid and base: 6 pi r^2; the ball's skin is 2/3 again ----------------
        lid = VGroup(*[Circle(radius=.6, color=CORAL, stroke_width=5).set_fill(CORAL, .4).move_to([x, .4, 0]) for x in (1.0, 2.4)])
        lidl = VGroup(*[tex(r'\pi r^2', 46, INK).move_to(c) for c in lid])
        add_h = two('add the lid', 'and the base', INK, CORAL)
        self.at(L['b5']['start'] - .05)
        self.play(swap(same_a, add_h), FadeOut(dims), LaggedStart(FadeIn(lid[0], scale=1.4), FadeIn(lid[1], scale=1.4), lag_ratio=.4),
                  FadeIn(lidl), run_time=.8)
        tot = fit(tex(r'4\pi r^2 \div 6\pi r^2 = \tfrac{2}{3}', 110, CORAL))
        self.at(w('b5', 'ball') - .05)
        self.play(swap(add_h, tot), run_time=.4)
        twice = two(tex(r'\tfrac{2}{3}\ \text{the space}', 104), tex(r'\tfrac{2}{3}\ \text{the skin}', 116, CORAL))
        self.at(w('b5', 'two', 2) - .05)
        self.play(swap(tot, twice), run_time=.4)
        self.gesture('up')

        # ---------------- q1: your turn: 600 ml can, the ball? (countdown) ----------------
        yt = fit(head('your turn!', 120, CORAL))
        self.at(L['q1']['start'] - .05)
        self.play(swap(twice, yt), FadeOut(VGroup(label, larea, barea, lid, lidl)), FadeIn(can), ball.animate.move_to([XBL, YB + R, 0]), run_time=.6)
        ml = VGroup(tex(r'600\ \text{ml}', 62, INK).move_to([XK, YB + R, 0]), tex(r'?\ \text{ml}', 76, '#8A6510').move_to([XBL, YB + R, 0]))
        q = two(tex(r'\text{can: } 600\ \text{ml}', 104), tex(r'\text{ball: } ?', 120, CORAL))
        self.at(w('q1', 'can') - .05)
        self.play(swap(yt, q), lvl.animate.set_value(1.), FadeIn(ml[0]), run_time=.6)
        self.at(w('q1', 'ball') - .05)
        self.play(FadeIn(ml[1], scale=1.3), run_time=.4)
        self.at(w('q1', 'comment') - .05)
        self.gesture('up')
        self.countdown(L['q1']['end'], pos=(-.4, 3.0, 0))

        # ---------------- q2: 400 ml, two thirds ----------------
        a_h = two(tex(r'\text{ball: } 400\ \text{ml}', 116, CORAL), tex(r'\tfrac{2}{3}\ \text{of } 600', 100))
        self.at(L['q2']['start'] - .05)
        self.play(Transform(ml[1], tex(r'400\ \text{ml}', 62, INK).move_to(ml[1])), swap(q, a_h), run_time=.5)

        # ---------------- c1: on his tomb; did anyone find it? -> part 7 ----------------
        tomb = VGroup(RoundedRectangle(corner_radius=.6, width=3.4, height=4.2, color=INK, stroke_width=8).set_fill('#E6DFCF', 1).move_to([-.4, 1.0, 0]))
        carve = VGroup(Rectangle(width=1.6, height=1.6, color=INK, stroke_width=6).move_to([-.4, 1.5, 0]), Circle(radius=.8, color=INK, stroke_width=6).move_to([-.4, 1.5, 0]))
        tomb.add(carve)
        tb = two('he asked for it', 'on his tomb', INK, CORAL)
        self.at(L['c1']['start'] - .05)
        self.play(swap(a_h, tb), FadeOut(VGroup(can, ball, ml, water)), FadeIn(tomb, shift=UP * .3), run_time=.7)
        self.remove(water)
        weeds = VGroup(*[Line([x, -1.05, 0], [x + .25 * np.sin(5 * x), -1.05 + .9 + .5 * np.cos(3 * x), 0], color='#4E7D52', stroke_width=7) for x in np.linspace(-2.3, 1.5, 18)])
        fq = two('did anyone', 'ever find it?', INK, CORAL)
        self.at(w('c1', 'did') - .05)
        self.play(swap(tb, fq), LaggedStart(*[Create(x) for x in weeds], lag_ratio=.05), run_time=.9)
        card = self.next_card(7)
        p7 = two('the finale:', 'part 7', INK, CORAL)
        self.at(w('c1', 'follow') - .05)
        self.play(swap(fq, p7), FadeIn(card, shift=UP * .4), run_time=.5)
        self.gesture('up')
        self.finish()
