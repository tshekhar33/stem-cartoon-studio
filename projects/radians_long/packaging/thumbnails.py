"""Three thumbnail variants for YouTube Test & Compare (CHANNEL_GROWTH_PLAYBOOK.md section 4).

    cd projects/radians_long/packaging
    ~/.venv-manim/bin/manim -s -r 1280,720 --disable_caching thumbnails.py ThumbA ThumbB ThumbC
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from manim import *  # noqa: E402
from theme import *  # noqa: E402
from components import Calculator  # noqa: E402

ALERT = "#D62839"   # the single bright accent: brighter than INVALID so it survives at 160 px


def calc_deg(result="0.0001745", res_size=30):   # 30 fits the display, as in the film
    c = Calculator("DEG")
    c.add(c.make_input("sin(0.01)"))
    c.add(c.make_result(result, color=INK, size=res_size))
    return c


def switch_ring(c, scale):
    sw = c.switch
    return RoundedRectangle(width=sw.width * 1.0 + 0.5 / scale, height=sw.height + 0.45 / scale,
                            corner_radius=0.3 / scale, stroke_color=ALERT,
                            stroke_width=10).move_to(sw)


class _Thumb(Scene):
    def setup(self):
        self.camera.background_color = BG


class ThumbA(_Thumb):
    """Object + contradiction: DEG calculator and the broken rule."""
    def construct(self):
        c = calc_deg()
        ring = switch_ring(c, 1)
        g = VGroup(c, ring).scale(1.5).move_to([-3.6, -0.1, 0]).rotate(4 * DEGREES)
        rule = MathTex(r"\sin'", r"\neq", r"\cos", font_size=150, color=INK)
        rule[1].set_color(ALERT)
        rule[0].set_stroke(INK, 4); rule[2].set_stroke(INK, 4); rule[1].set_stroke(ALERT, 6)   # heavier glyphs read at 160 px
        rule.move_to([3.4, 0.2, 0])
        self.add(g, rule)


class ThumbB(_Thumb):
    """Same object reframed: the size of the error."""
    def construct(self):
        c = calc_deg()
        ring = switch_ring(c, 1)
        g = VGroup(c, ring).scale(1.5).move_to([-3.6, -0.1, 0]).rotate(4 * DEGREES)
        big = Text("57×", font=SANS, weight=BOLD, font_size=190, color=ALERT).move_to([3.3, 0.75, 0])
        small = Text("off", font=SANS, weight=BOLD, font_size=120, color=INK).next_to(big, DOWN, 0.15)
        self.add(g, big, small)


class ThumbC(_Thumb):
    """No text: the switch itself is the question."""
    def construct(self):
        c = calc_deg()
        ring = switch_ring(c, 1)
        g = VGroup(c, ring).scale(1.45).move_to([-1.2, 0.0, 0]).rotate(4 * DEGREES)
        tip = ring.get_right()
        arrow = Arrow(tip + np.array([4.2, 1.6, 0]), tip + RIGHT * 0.12, buff=0, color=ALERT,
                      stroke_width=16, max_tip_length_to_length_ratio=0.18,
                      max_stroke_width_to_length_ratio=12)
        self.add(g, arrow)
