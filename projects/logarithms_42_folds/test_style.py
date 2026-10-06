"""Style-frame test for the Paper World kit (not part of the film)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pw import *
from puppet import draw_pleat, draw_bit


class Film:
    fps = 30
    def __init__(self, scale=1.0):
        self.scale = scale; self.duration = 4.0
    def blur_samples(self, t): return [(0.0, 1.0)]
    def bloom(self, t): return (0.0, 0.0)
    def post_params(self, t): return dict(grain=0.006, chroma=0.0, vignette=0.6)
    def draw(self, ctx, t):
        c = ctx.c
        draw_stage(ctx, t)
        # desk line
        c.drawLine(80, 820, 1840, 820, paint(INK, 0.85, stroke=3.0))
        draw_pleat(c, dict(x=330, y=820, face=1, hand_r=(470, 640), hand_l=(250, 720), look=(4, -2)), t)
        draw_bit(c, dict(x=1650, y=820, face=-1, hand_l=(1580, 700), mouth="o", look=(-5, -3)), t)
        stack_side(c, 520, 820, 520, 8, 4.0, fold=0.45)
        eyebrow(c, "the backward question", 1180, 150)
        card(c, 880, 190, 600, 170, lift=0.4)
        row = MathRow([dict(text="log", key="stx_r", size=84, rgb=INK, t0=0),
                       dict(text="2", key="stx_r", size=50, rgb=TEAL, t0=0, dy=18, gb=2),
                       dict(text="(", key="stx_r", size=84, rgb=INK, t0=0, gb=4),
                       dict(text="8", key="ch_b", size=84, rgb=INK, t0=0, gb=2),
                       dict(text=")", key="stx_r", size=84, rgb=INK, t0=0, gb=2),
                       dict(text="=", key="stx_r", size=84, rgb=INK, t0=0, gb=18),
                       dict(text="3", key="ch_b", size=84, rgb=VERM, t0=0, gb=18)])
        row.draw(c, 1180, 305, 3.0)
        pencil_ellipse(c, 1395, 278, 44, 50, 1.0, seed=3)
        tag(c, "Count the zeros", 1180, 0, t + 3, 0.0, length=420, size=26)
        crease_ruler(c, 760, 560, 840, [(0, "1", "0"), (210, "2", "1"), (420, "4", "2"), (630, "8", "3"), (840, "16", "4")],
                     hi={3})
        stamp_text(c, "42", 1650, 470, "ch_b", 150, VERM, 3.0, 2.5, shadow_a=0.2)
        ink_text(c, "a tenth of a millimetre", 250, 960, "ch_r", 40, INK, 0.62)
