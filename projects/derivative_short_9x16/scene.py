"""Vertical (9:16) Shorts recut of the 30-second derivative cartoon.

Hook: a prediction bet in the first 3 seconds. The gap between two moments
is about to shrink to zero, so rise/run heads toward 0/0. Will the line
spin, vanish, or settle? The rest of the Short answers with computed geometry:
the moving point is evaluated on f, the secant slope is the difference
quotient, and the final tangent uses the analytic derivative.

Render (preview):  manim -ql --fps 30 -r 540,960 scene.py DerivativeShort
Render (master):   manim -qh --fps 30 -r 1080,1920 scene.py DerivativeShort
"""
from manim import *
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for p in (ROOT / 'src', ROOT):
    sys.path.insert(0, str(p))
try:
    from characters.delta import DeltaCharacter
    from components.function_road import FunctionRoad
except ImportError:  # flat repo layout: delta.py / function_road.py at the root
    from delta import DeltaCharacter
    from function_road import FunctionRoad

# 9:16 canvas: 8 units wide, 14.22 tall (1 unit = 135 px at 1080x1920).
config.frame_width = 8.0
config.frame_height = 8.0 * 16 / 9

BG = '#F7F3E8'; INK = '#16243A'; TEAL = '#18A6A6'; YELLOW = '#F4C542'
CORAL = '#EF6A67'; GREEN = '#56B881'

# Same position curve and instant as the 16:9 film.
f = lambda x: .075 * (x + 1.5) ** 2 - .55
fprime = lambda x: .15 * (x + 1.5)
X0 = .15
H_START = 1.9


def chip(word):
    label = Text(word, font_size=34, color=INK, weight=BOLD)
    box = RoundedRectangle(width=label.width + .5, height=.78, corner_radius=.2,
                           stroke_color=INK, stroke_width=3, fill_color=BG, fill_opacity=1)
    return VGroup(box, label.move_to(box))


class DerivativeShort(Scene):
    def construct(self):
        self.camera.background_color = BG

        # ---- world (graph zone: y -3.0 .. 1.6, clear of the Shorts UI band) ----
        road = FunctionRoad(f, (-3.2, 3.2), 1.05, 2.2, origin=DOWN * 1.2 + LEFT * .1)
        contours = VGroup(*[ParametricFunction(lambda t, off=off: road.point(t) + UP * off,
                                               t_range=[-3.2, 3.2, .08], stroke_color=TEAL,
                                               stroke_opacity=.08, stroke_width=2)
                            for off in (-.7, -.4, .4, .7)])
        time_axis = Line(LEFT * 3.5 + DOWN * 3.0, RIGHT * 3.5 + DOWN * 3.0, color=INK,
                         stroke_width=2, stroke_opacity=.35)
        time_label = Text('time', font_size=26, color=INK).set_opacity(.7).next_to(time_axis, DOWN, buff=.12).align_to(time_axis, RIGHT)
        pos_label = Text('position', font_size=26, color=INK).set_opacity(.7).rotate(PI / 2).move_to(LEFT * 3.65 + DOWN * 1.0)

        delta = DeltaCharacter().scale(.75).move_to(road.point(-2.4) + UP * .72)

        h = ValueTracker(H_START)
        p0 = road.point(X0)
        fixed = Dot(p0, radius=.11, color=TEAL, stroke_color=INK, stroke_width=2)
        moving = always_redraw(lambda: Dot(road.point(X0 + h.get_value()), radius=.105,
                                           color=CORAL, stroke_color=INK, stroke_width=2))
        secant = always_redraw(lambda: road.line_at(X0, road.secant_slope(X0, h.get_value()), 5.0))
        # Rise/run legs, computed from the same two points.
        run_leg = always_redraw(lambda: Line(p0, road.origin + RIGHT * (X0 + h.get_value()) * road.x_unit + UP * f(X0) * road.y_unit,
                                             color=YELLOW, stroke_width=8))
        rise_leg = always_redraw(lambda: DashedLine(run_leg.get_end(), road.point(X0 + h.get_value()),
                                                    color=INK, stroke_width=4, dash_length=.12))

        # ---- hook zone (y 3.6 .. 6.2) ----
        headline = VGroup(Text('Shrink the gap to 0.', font_size=44, color=INK, weight=BOLD),
                          MathTex(r'\frac{\text{rise}}{\text{run}}\to\frac{0}{0}\;?', font_size=64, color=CORAL)
                          ).arrange(DOWN, buff=.3).move_to(UP * 5.35)
        chips = VGroup(*[chip(w) for w in ('SPIN', 'VANISH', 'SETTLE')]).arrange(RIGHT, buff=.28).move_to(UP * 3.55)

        # ---- readout zone (y 2.0 .. 2.8), next to the figure it measures ----
        gap_name = Text('gap', font_size=34, color=INK)
        gap_val = DecimalNumber(H_START, num_decimal_places=2, font_size=48, color=INK)
        gap_val.add_updater(lambda m: m.set_value(h.get_value()))
        gap_swatch = Line(ORIGIN, RIGHT * .45, color=YELLOW, stroke_width=8)
        gap_row = VGroup(gap_swatch, gap_name, gap_val).arrange(RIGHT, buff=.2)
        slope_name = Text('slope', font_size=34, color=INK)
        slope_val = DecimalNumber(road.secant_slope(X0, H_START), num_decimal_places=2, font_size=48, color=CORAL)
        slope_val.add_updater(lambda m: m.set_value(road.secant_slope(X0, h.get_value())))
        slope_row = VGroup(slope_name, slope_val).arrange(RIGHT, buff=.2)
        readouts = VGroup(gap_row, slope_row).arrange(RIGHT, buff=.9).move_to(UP * 2.25)
        avg_tag = Text('average velocity', font_size=28, color=CORAL).next_to(slope_row, DOWN, buff=.15)

        # ---- frame 0: the full bet is already on screen ----
        self.add(contours, time_axis, time_label, pos_label, road, secant, fixed, moving, delta, headline, chips)

        # 0.0-3.0  "Shrink the gap to zero. Will this line spin, vanish, or settle?"
        self.play(Indicate(headline[1], color=CORAL, scale_factor=1.08), run_time=1.0)
        for c in chips:
            self.play(c[0].animate.set_stroke(CORAL, width=5), run_time=.33)
            self.play(c[0].animate.set_stroke(INK, width=3), run_time=.33)
        # 3.0 s

        # 3.0-6.2  "This road is Delta's position over time."
        self.play(delta.animate.shift(RIGHT * .35), Indicate(pos_label, color=TEAL), run_time=1.6)
        self.play(delta.animate.shift(LEFT * .35), Indicate(time_label, color=TEAL), run_time=1.6)

        # 6.2-10.0  "Two moments apart, rise over run is 0.39: her average velocity."
        self.play(Create(run_leg), Create(rise_leg), run_time=1.0)
        self.play(FadeIn(readouts, shift=DOWN * .1), run_time=.9)
        self.play(FadeIn(avg_tag), Indicate(slope_val, color=CORAL), run_time=1.0)
        self.wait(.9)

        # 10.0-12.0  "Now close the gap."
        self.play(FadeOut(avg_tag), Indicate(gap_row, color=YELLOW), run_time=1.0)
        self.wait(1.0)

        # 12.0-19.5  "Rise and run both head to zero, but their ratio doesn't blow up. 0.29. 0.26. 0.25."
        self.play(h.animate.set_value(.6), run_time=3.5, rate_func=smooth)
        self.play(h.animate.set_value(.15), run_time=2.0, rate_func=smooth)
        self.play(h.animate.set_value(.03), run_time=2.0, rate_func=smooth)

        # 19.5-23.0  "It settles. That line is the tangent."
        strike = lambda c: Line(c.get_left() + RIGHT * .1, c.get_right() + LEFT * .1, color=CORAL, stroke_width=6)
        strikes = VGroup(strike(chips[0]), strike(chips[1]))
        self.play(h.animate.set_value(.01), Create(strikes),
                  chips[0].animate.set_opacity(.35), chips[1].animate.set_opacity(.35),
                  chips[2][0].animate.set_fill(GREEN, opacity=1).set_stroke(INK, width=4),
                  run_time=1.5)
        for m in (gap_val, slope_val):
            m.clear_updaters()
        tangent = road.line_at(X0, fprime(X0), 5.0, color=TEAL).set_stroke(width=11)
        deriv_name = MathTex(r"f'(t_0)", font_size=52, color=TEAL).move_to(slope_name, aligned_edge=RIGHT)
        deriv_val = DecimalNumber(fprime(X0), num_decimal_places=2, font_size=48, color=TEAL).move_to(slope_val, aligned_edge=LEFT)
        self.play(FadeOut(secant), FadeOut(moving), FadeOut(run_leg), FadeOut(rise_leg),
                  Create(tangent), gap_row.animate.set_opacity(.4), run_time=1.0)
        # Sequential replacement keeps the label legible at every frame.
        self.play(FadeOut(slope_name), FadeOut(slope_val), run_time=.2)
        self.play(FadeIn(deriv_name), FadeIn(deriv_val), run_time=.2)
        fixed.set_z_index(2)
        self.wait(.6)  # 23.0 s

        # 23.0-24.2  silent hold on the result (breathing point on the tangent)
        self.play(fixed.animate.scale(1.35), run_time=1.2, rate_func=there_and_back)

        # 24.2-28.5  "Zero over zero isn't a number. But this limit is: the derivative."
        limit_line = MathTex(r"\lim_{h\to 0}\frac{f(t_0+h)-f(t_0)}{h}=f'(t_0)", font_size=50, color=INK).move_to(UP * 5.35)
        self.play(FadeOut(headline[0]), headline[1].animate.set_opacity(.35), run_time=.6)
        self.play(FadeOut(headline[1]), FadeOut(chips), FadeOut(strikes), Write(limit_line), run_time=1.6)
        self.play(Indicate(deriv_val, color=TEAL), Indicate(deriv_name, color=TEAL), run_time=1.0)
        self.play(fixed.animate.scale(1.35), tangent.animate.set_stroke(width=14), run_time=1.1, rate_func=there_and_back)

        # 28.5-31.0  "Her velocity, right now."
        anchor = Text('CHANGE RIGHT NOW', font_size=42, color=INK, weight=BOLD).move_to(UP * 3.55)
        u = (RIGHT * road.x_unit + UP * fprime(X0) * road.y_unit)
        u = u / np.linalg.norm(u)
        target = road.point(X0 - .5) + UP * .72
        normal = np.array([-u[1], u[0], 0])
        start = road.point(X0) + normal * .3 + u * .35
        vel = Arrow(start, start + u * 1.15, buff=0, color=INK,
                    stroke_width=10, max_tip_length_to_length_ratio=.25)
        self.play(delta.animate.move_to(target), FadeIn(anchor, shift=UP * .1), run_time=1.3)
        self.play(GrowArrow(vel), run_time=.7)
        self.wait(1.2)
