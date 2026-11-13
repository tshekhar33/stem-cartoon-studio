"""Silent prototype of the Chasing Pi Ep 1 hook in the full-bleed Facebook look (first 4 s only).

manim -r 540,960 --fps 30 --disable_caching hook_proto.py HookProto
Rules shown here: no flat margins (paper background to every edge, the ground line and the wheel run off the frame);
motion on frame 0 (the wheel is already rolling); headline on screen from frame 0; the payoff number by 3 s.
"""
from manim import *
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'src'))
from characters.delta import DeltaCharacter  # noqa: E402
sys.path.insert(0, str(HERE))
from fbkit import paper  # noqa: E402

config.frame_height = 16; config.frame_width = 9
INK = '#16243A'; TEAL = '#18A6A6'; YELLOW = '#F4C542'; CORAL = '#EF6A67'; GOLD = '#D9A21B'; BG = '#F7F3E8'
CX, HY = -.405, 5.1
R = 1.1; D = 2 * R; GY = .3; X0 = -3.9          # the unrolled rim ends at x 3.01, left of the button column


def head(s, size=100, color=INK): return MathTex(r'\text{' + s + '}', font_size=size, color=color)


class HookProto(Scene):
    def construct(self):
        bg = paper()
        self.add(bg)
        floor = Line([-4.0, -3.72, 0], [-2.75, -3.72, 0], color=INK, stroke_width=16)
        delta = DeltaCharacter().scale(.95); delta.move_to([-3.35, 0, 0]); delta.shift(UP * (-3.72 + .1 - delta.get_bottom()[1]))
        ground = Line([-4.8, GY, 0], [4.8, GY, 0], color=INK, stroke_width=8)        # runs off both edges
        x = ValueTracker(X0)

        def wheel():
            c = np.array([x.get_value(), GY + R, 0]); turn = (x.get_value() - X0) / R    # radians rolled
            g = VGroup()
            g.add(Circle(radius=R, color=INK, stroke_width=10).set_fill(BG, 1).move_to(c))
            left = TAU - turn                                                          # paint still on the rim
            if left > 1e-3:
                g.add(Arc(radius=R, start_angle=-PI / 2, angle=-left, arc_center=c, color=CORAL, stroke_width=16).rotate(-turn, about_point=c))
            for k in range(6):
                a = -turn + k * PI / 3
                g.add(Line(c, c + R * .92 * np.array([np.cos(a), np.sin(a), 0]), color=INK, stroke_width=5))
            g.add(Dot(c, radius=.1, color=INK))
            if x.get_value() - X0 > 1e-3:
                g.add(Line([X0, GY, 0], [x.get_value(), GY, 0], color=CORAL, stroke_width=16))   # paint on the ground
            return g

        wh = always_redraw(wheel)
        h0 = VGroup(head('every circle hides', 100), head('the same number', 116, CORAL)).arrange(DOWN, buff=.1)
        h0.scale_to_fit_width(min(h0.width, 7.0)).move_to([CX, HY, 0])
        self.add(ground, wh, floor, delta, h0)
        # 0 - 1.8 s: one full turn; already moving on frame 0 (fast start, soft stop)
        self.play(x.animate.set_value(X0 + TAU * R), run_time=1.8, rate_func=rate_functions.ease_out_sine)
        # 1.8 - 2.5 s: three diameters drop onto the painted strip
        bars, nums = VGroup(), VGroup()
        for k in range(3):
            a, b = X0 + k * D, X0 + (k + 1) * D
            bars.add(Line([a + .03, GY + .2, 0], [b - .03, GY + .2, 0], color=TEAL, stroke_width=14))
            nums.add(MathTex(str(k + 1), font_size=64, color=TEAL).move_to([(a + b) / 2, GY - .5, 0]))
        rest = Line([X0 + 3 * D, GY + .2, 0], [X0 + TAU * R, GY + .2, 0], color=GOLD, stroke_width=14)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(bb, shift=DOWN * .8), FadeIn(n)) for bb, n in zip(bars, nums)], lag_ratio=.35), run_time=.7)
        # 2.5 - 2.9 s: the leftover and the number
        pi_txt = MathTex(r'3.14\ldots', font_size=170, color=CORAL).move_to([CX, 3.1, 0])
        self.play(Create(rest), FadeIn(pi_txt, scale=1.6), run_time=.4)
        self.wait(1.)
