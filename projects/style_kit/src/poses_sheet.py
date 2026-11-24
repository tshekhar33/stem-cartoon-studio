from manim import *
from kit import *

class PoseSheet(Scene):
    def construct(self):
        self.camera.background_color = BG
        names = ["stand", "lean_in", "think", "point", "present", "shrug", "cheer", "shock", "slump", "walk_a", "sit", "defeated"]
        title = hand("Nu: pose library (eyes carry the emotion)", 44, CHALK).to_edge(UP, buff=0.35)
        self.add(title)
        for i, n in enumerate(names):
            col, rowi = i % 6, i // 6
            x = -5.9 + col * 2.36
            y = 0.35 - rowi * 3.45
            ground = not n in ("sit",)
            if n == "sit":
                seat = Rectangle(width=0.6, height=0.08, fill_color=DIM, fill_opacity=1, stroke_width=0).move_to([x - 0.25, y + 0.55, 0])
                legs = Line([x - 0.45, y + 0.55, 0], [x - 0.45, y, 0], stroke_color=DIM, stroke_width=3)
                self.add(seat, legs)
                fig = Nu(n, at=[x - 0.2, y + 0.62, 0], ground=False, scale=0.95)
            else:
                fig = Nu(n, at=[x, y, 0], scale=0.95)
            self.add(fig)
            self.add(Line([x - 0.9, y, 0], [x + 0.9, y, 0], stroke_color=FLOOR_EDGE, stroke_width=2))
            self.add(hand(n.replace("_", " "), 30, DIM).move_to([x, y - 0.35, 0]))
