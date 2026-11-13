"""Chasing Pi, Episode 5: "This cone fills its can exactly three times." (Facebook series, ElevenLabs voice)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep5
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep5
Beats: hook (three pours fill the can) -> recap (area pi r^2) -> a can and a cone, same base and height -> fill the cone,
pour: one, two, three, exactly full -> the cone is 1/3, any size -> why: slice into coins; the can's are all full size,
the cone's shrink to a point -> their areas shrink faster (bars: (k/N)^2), the average is 1/3 -> can = pi r^2 h,
cone = 1/3 of that -> your turn (300 ml can: 100 ml) -> cliffhanger: a ball in the can, on his grave -> part 6.
Drawn side-on with ellipses for the circles (2.5D). Water levels are exact thirds.
"""
from manim import *
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from fbkit import *  # noqa: E402,F403

config.frame_height = 16; config.frame_width = 9
RR, HH, YB = 1.0, 2.6, -.25                 # radius, height, base line
CAN_X, CONE_X = 1.3, -2.0
E = .24                                      # ellipse squash (vertical semi-axis / radius)
WATER = '#5CC6C4'


def ell(cx, y, r, **kw): return Ellipse(width=2 * r, height=2 * r * E, **kw).move_to([cx, y, 0])


def can_mob(cx=CAN_X, r=RR, h=HH, yb=YB, color=INK, sw=8):
    back = Arc(radius=1, start_angle=0, angle=PI, color=color, stroke_width=sw * .5).stretch(r, 0).stretch(r * E, 1).move_to([cx, yb + r * E / 2, 0])
    back = DashedVMobject(back, num_dashes=14)
    front = Arc(radius=1, start_angle=PI, angle=PI, color=color, stroke_width=sw).stretch(r, 0).stretch(r * E, 1).move_to([cx, yb - r * E / 2, 0])
    return VGroup(back, front, Line([cx - r, yb, 0], [cx - r, yb + h, 0], color=color, stroke_width=sw),
                  Line([cx + r, yb, 0], [cx + r, yb + h, 0], color=color, stroke_width=sw), ell(cx, yb + h, r, color=color, stroke_width=sw))


def cone_mob(cx=CONE_X, r=RR, h=HH, yb=YB, color=CORAL, sw=8, fill=0.):
    base = ell(cx, yb, r, color=color, stroke_width=sw).set_fill(color, fill * .6)
    body = Polygon([cx - r, yb, 0], [cx + r, yb, 0], [cx, yb + h, 0], stroke_width=0).set_fill(color, fill)
    return VGroup(body, base, Line([cx - r, yb, 0], [cx, yb + h, 0], color=color, stroke_width=sw), Line([cx + r, yb, 0], [cx, yb + h, 0], color=color, stroke_width=sw))


def can_water(level, cx=CAN_X, r=RR, yb=YB, h=HH):
    """Water in the can up to `level` (0..1 of the height)."""
    if level < .005: return VGroup()
    y = yb + level * h
    return VGroup(ell(cx, yb, r, stroke_width=0).set_fill(WATER, .55), Rectangle(width=2 * r, height=y - yb, stroke_width=0).set_fill(WATER, .55).move_to([cx, (yb + y) / 2, 0]),
                  ell(cx, y, r, color=TEAL, stroke_width=4).set_fill('#9ADCDA', .9))


class Ep5(FBScene):
    EP = 5
    TAIL = .7
    PHRASES = [('pi r squared', 'πr²'), ('one third', '⅓'), ('a third', '⅓'), ('three hundred millilitres', '300 ml'),
               ('one hundred millilitres', '100 ml'), ('three times', '3 times'), ('part six', 'part 6')]

    def construct(self):
        self.setup_fb(HERE); w = self.w; L = self.LINE
        lvl = ValueTracker(0.)
        water = always_redraw(lambda: can_water(lvl.get_value()))
        can = can_mob(); cone = cone_mob(fill=.25)
        n_pour = ValueTracker(0.)
        def counter():
            n = int(round(n_pour.get_value()))
            return tex(str(n), 150, CORAL).move_to([CAN_X, YB + HH + 1.15, 0]) if n else VGroup()
        cnt = always_redraw(counter)

        # ---------------- HOOK (0 - 2.6 s): the can fills in three steps from frame 0 ----------------
        h0 = two('this cone fills its can', tex(r'\text{exactly } 3 \text{ times}', 120, CORAL), INK, CORAL, 100)
        self.add(water, can, cone, cnt, h0)
        for k in range(3):
            self.play(lvl.animate.set_value((k + 1) / 3), n_pour.animate.set_value(k + 1), run_time=.65,
                      rate_func=lambda t: smooth(min(1, t * 1.4)))
        full0 = tex(r'\text{full}', 70, TEAL).move_to([CAN_X, YB + HH / 2, 0])
        self.play(FadeIn(full0, scale=1.4), Flash([CAN_X, YB + HH, 0], color=TEAL, line_length=.18, flash_radius=.6), run_time=.4)
        self.start_captions()

        # ---------------- p1: last time: area = pi r^2 ----------------
        prev = two('last time: area', tex(r'\pi r^2', 140, CORAL))
        self.at(L['p1']['start'] - .05)
        self.play(swap(h0, prev), FadeOut(full0), lvl.animate.set_value(0.), n_pour.animate.set_value(0.), run_time=.5)
        disc = ell(CAN_X, YB, RR, color=CORAL, stroke_width=6).set_fill(CORAL, .35)
        dl = tex(r'\pi r^2', 60, CORAL).move_to([CAN_X, YB - .55, 0])
        self.at(w('p1', 'pi') - .05)
        self.play(FadeIn(disc), FadeIn(dl), run_time=.4)

        # ---------------- b1: a can and a cone, same base and height ----------------
        same = two('same circle,', 'same height', INK, CORAL)
        self.at(L['b1']['start'] - .05)
        self.play(swap(prev, same), FadeOut(dl), run_time=.4)
        hb = VGroup(DashedLine([-3.35, YB, 0], [-3.35, YB + HH, 0], color=INK, stroke_width=4, dash_length=.1),
                    DashedLine([-3.35, YB + HH, 0], [CAN_X + RR, YB + HH, 0], color=INK, stroke_width=3, dash_length=.1))
        self.at(w('b1', 'same') - .05)
        cbase = ell(CONE_X, YB, RR, color=CORAL, stroke_width=10)
        self.play(Indicate(disc, color=CORAL, scale_factor=1.1), Create(cbase), run_time=.6)
        self.at(w('b1', 'height') - .05)
        self.play(Create(hb), run_time=.6)
        self.play(FadeOut(VGroup(disc, hb)), run_time=.3)

        # ---------------- b2: fill the cone and pour: one, two, three, exactly full ----------------
        fill_h = two('fill the cone', 'pour it in', INK, TEAL)
        cup = cone_mob(fill=0.).rotate(PI, about_point=[CONE_X, YB + HH / 2, 0])          # apex down: a cup
        cup_w = Polygon([CONE_X - RR, YB + HH, 0], [CONE_X + RR, YB + HH, 0], [CONE_X, YB, 0], stroke_width=0).set_fill(WATER, .6)
        self.at(L['b2']['start'] - .05)
        self.play(swap(same, fill_h), ReplacementTransform(cone, cup), FadeOut(cbase), run_time=.6)
        self.play(FadeIn(cup_w), run_time=.4)
        cupg = VGroup(cup, cup_w)
        pivot = np.array([CONE_X + RR, YB + HH, 0]); target = np.array([CAN_X - RR + .05, YB + HH + .2, 0])
        self.at(w('b2', 'pour') - .05)                                  # tilt 1 rad about the rim, lip at the can's edge, below the headline
        self.play(cupg.animate.rotate(-1.0, about_point=pivot).shift(target - pivot), run_time=.6)
        stream = Line(target + np.array([.1, 0, 0]), [CAN_X - RR + .4, YB + .1, 0], color=WATER, stroke_width=16)
        self.play(FadeIn(stream), run_time=.2)
        for k, word in enumerate(('one', 'two', 'three')):
            self.at(w('b2', word) - .25)
            self.play(lvl.animate.set_value((k + 1) / 3), n_pour.animate.set_value(k + 1), run_time=.45, rate_func=smooth)
        full = two('exactly', 'full', INK, TEAL)
        self.at(w('b2', 'exactly') - .05)
        self.play(swap(fill_h, full), FadeOut(stream), Flash([CAN_X, YB + HH, 0], color=TEAL, line_length=.18, flash_radius=.6), run_time=.5)

        # ---------------- b3: the cone is 1/3 of the can, any size ----------------
        third = fit(VGroup(head('cone =', 104), tex(r'\tfrac{1}{3}', 150, CORAL), head('can', 104)).arrange(RIGHT, buff=.25))
        cone2 = cone_mob(fill=.25)
        self.at(L['b3']['start'] - .05)
        self.play(swap(full, third, 'scale'), FadeOut(cupg), FadeIn(cone2), lvl.animate.set_value(0.), n_pour.animate.set_value(0.), run_time=.6)
        pair = VGroup(can, cone2)
        self.at(w('b3', 'every') - .05)
        self.play(pair.animate.scale(.7, about_point=[-.35, YB, 0]), run_time=.5)
        self.play(pair.animate.scale(1 / .7, about_point=[-.35, YB, 0]), run_time=.5)

        # ---------------- b4: slice into coins: the can's all full size, the cone's shrink to a point ----------------
        NC = 8
        why = fit(head('why?', 130))
        self.at(L['b4']['start'] - .05)
        self.play(swap(third, why), run_time=.36)
        def coins(cx, cone_shape):
            g = VGroup()
            for k in range(NC):
                y = YB + (k + .5) * HH / NC; r = RR * ((1 - (k + .5) / NC) if cone_shape else 1.)
                g.add(ell(cx, y, max(r, .02), color=TEAL if not cone_shape else CORAL, stroke_width=5).set_fill(WATER if not cone_shape else CORAL, .35))
            return g
        can_c, cone_c = coins(CAN_X, False), coins(CONE_X, True)
        sl = two('slice both', 'into thin coins', INK, TEAL)
        self.at(w('b4', 'slice') - .05)
        self.play(swap(why, sl), LaggedStart(*[FadeIn(c) for c in can_c], lag_ratio=.08), LaggedStart(*[FadeIn(c) for c in cone_c], lag_ratio=.08), run_time=.9)
        canc_h = two("the can's coins:", 'all full size', INK, TEAL)
        self.at(w('b4', "can's") - .05)
        self.play(swap(sl, canc_h), Indicate(can_c, color=TEAL, scale_factor=1.05), run_time=.6)
        conec_h = two("the cone's coins:", 'shrink to a point', INK, CORAL)
        self.at(w('b4', "cone's") - .05)
        self.play(swap(canc_h, conec_h), Indicate(cone_c, color=CORAL, scale_factor=1.05), run_time=.6)

        # ---------------- b5: their areas shrink faster: bars (k/N)^2; the average is 1/3 ----------------
        faster = two('their areas', 'shrink even faster', INK, CORAL)
        self.at(L['b5']['start'] - .05)
        self.play(swap(conec_h, faster), FadeOut(VGroup(can, can_c, cone2, cone_c)), run_time=.5)
        X0c, Y0c, Wc, Hc = -2.9, -.6, 5.6, 3.6
        frame_ = VGroup(Line([X0c, Y0c, 0], [X0c + Wc, Y0c, 0], color=INK, stroke_width=5), Line([X0c, Y0c, 0], [X0c, Y0c + Hc, 0], color=INK, stroke_width=5))
        full_bars = VGroup(*[Rectangle(width=Wc / NC * .8, height=Hc, color=TEAL, stroke_width=4).move_to([X0c + (k + .5) * Wc / NC, Y0c + Hc / 2, 0]) for k in range(NC)])
        cone_bars = VGroup(*[Rectangle(width=Wc / NC * .8, height=max(.01, Hc * (1 - (k + .5) / NC) ** 2), stroke_width=0).set_fill(CORAL, .75)
                             .move_to([X0c + (k + .5) * Wc / NC, Y0c + Hc * (1 - (k + .5) / NC) ** 2 / 2, 0]) for k in range(NC)])
        lab_ax = VGroup(head('bottom', 44, INK).next_to([X0c, Y0c, 0], DOWN, buff=.15).shift(RIGHT * .45),
                        head('top', 44, INK).next_to([X0c + Wc, Y0c, 0], DOWN, buff=.15).shift(LEFT * .3))
        self.play(Create(frame_), FadeIn(full_bars), FadeIn(lab_ax), run_time=.5)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in cone_bars], lag_ratio=.1), run_time=1.0)
        avg = VGroup(DashedLine([X0c, Y0c + Hc / 3, 0], [X0c + Wc, Y0c + Hc / 3, 0], color=INK, stroke_width=6, dash_length=.15),
                     tex(r'\text{average} = \tfrac{1}{3}', 66, INK).move_to([X0c + Wc * .62, Y0c + Hc / 3 + .45, 0]))
        avg_h = two('on average:', tex(r'\tfrac{1}{3}\ \text{of full size}', 100, CORAL))         # short enough to clear the top band
        self.at(w('b5', 'average') - .1)
        self.play(swap(faster, avg_h), Create(avg[0]), FadeIn(avg[1]), run_time=.6)

        # ---------------- b6: can = pi r^2 x h; cone = 1/3 of that ----------------
        can3, cone3 = can_mob(), cone_mob(fill=.25)
        f1 = fit(tex(r'\text{can} = \pi r^2 \times h', 120))
        self.at(L['b6']['start'] - .05)
        self.play(swap(avg_h, f1), FadeOut(VGroup(frame_, full_bars, cone_bars, lab_ax, avg)), FadeIn(can3), FadeIn(cone3), run_time=.6)
        f2 = fit(tex(r'\text{cone} = \tfrac{1}{3}\,\pi r^2 h', 120, CORAL))
        self.at(w('b6', 'cone') - .05)
        self.play(swap(f1, f2), Indicate(cone3, color=CORAL, scale_factor=1.05), run_time=.6)
        self.gesture('up')

        # ---------------- q1: your turn: 300 ml can: the cone? (countdown) ----------------
        ml = VGroup(tex(r'300\ \text{ml}', 62, INK).move_to([CAN_X, YB + HH / 2, 0]), tex(r'?\ \text{ml}', 86, CORAL).move_to([CONE_X, YB + HH * .3, 0]))
        yt = fit(head('your turn!', 120, CORAL))
        self.at(L['q1']['start'] - .05)
        self.play(swap(f2, yt), run_time=.36)
        q = two(tex(r'\text{can: } 300\ \text{ml}', 104), tex(r'\text{cone: } ?', 120, CORAL))
        self.at(w('q1', 'can') - .05)
        self.play(swap(yt, q), FadeIn(ml[0], scale=1.3), lvl.animate.set_value(1.), run_time=.6)
        self.at(w('q1', 'cone') - .05)
        self.play(FadeIn(ml[1], scale=1.3), run_time=.4)
        self.at(w('q1', 'comment') - .05)
        self.gesture('up')
        self.countdown(L['q1']['end'], pos=(-.4, 3.6, 0))

        # ---------------- q2: 100 ml, exactly a third ----------------
        ans = tex(r'100\ \text{ml}', 76, CORAL).move_to(ml[1])
        a_h = two(tex(r'\text{cone: } 100\ \text{ml}', 116, CORAL), 'exactly a third', INK, INK)
        self.at(L['q2']['start'] - .05)
        self.play(Transform(ml[1], ans), swap(q, a_h), run_time=.5)

        # ---------------- c1: now a ball in that can; on his grave -> part 6 ----------------
        ball = VGroup(Circle(radius=RR, color=GOLD, stroke_width=8).set_fill(GOLD, .5), Ellipse(width=2 * RR, height=2 * RR * E, color='#B9861A', stroke_width=4))
        ball.move_to([CAN_X, YB + HH + 2.0, 0])
        nb = two('now: a ball', 'in that can', INK, GOLD)
        self.at(L['c1']['start'] - .05)
        self.play(swap(a_h, nb), FadeOut(VGroup(cone3, ml)), lvl.animate.set_value(0.), FadeIn(ball), run_time=.5)
        self.play(ball.animate.move_to([CAN_X, YB + HH / 2, 0]), run_time=.8, rate_func=rate_functions.ease_out_bounce)
        grave = two('so beautiful, he wanted it', 'on his grave', INK, CORAL, 92, 110)
        self.at(w('c1', 'archimedes') - .05)
        self.play(swap(nb, grave), Indicate(VGroup(can3, ball), color=GOLD, scale_factor=1.04), run_time=.6)
        card = self.next_card(6)
        p6 = two('follow for', 'part 6', INK, CORAL)
        self.at(w('c1', 'follow') - .05)
        self.play(swap(grave, p6), FadeIn(card, shift=UP * .4), run_time=.5)
        self.gesture('up')
        self.finish()
