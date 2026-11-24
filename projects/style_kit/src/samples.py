"""Sample frames for the dark-style kit (stills). Topic used for the demos: daily compound growth
(1.01^n) and Euler, chosen only to show the techniques; none of it is a film yet.

    ~/.venv-manim/bin/manim -s -qh samples.py StageShot DataStage CrowdShot HistoryScene \
        DocumentShot BridgeA BridgeB BridgeC MathBoard
"""
from manim import *
import numpy as np
from kit import *

FLOOR_Y = -2.35


class Base(Scene):
    def setup(self):
        self.camera.background_color = BG


# 1 -------------------------------------------------------------------------------------------
class StageShot(Base):
    """The two-character stage. Protagonist left third, foil right third, the event (a coin) in
    the gap between them, the rule hanging top centre, the running value top-left."""

    def construct(self):
        self.add(stage_floor(FLOOR_Y), light_cone(top=np.array([-0.2, 4.3, 0]), floor_y=FLOOR_Y, spread=3.6),
                 dust(70))
        self.add(slate("+1% a day", at=np.array([0.4, 2.75, 0]), width=3.0))
        self.add(counter("$7.32", "day 200 of 365"))
        stack = block([-2.2, FLOOR_Y, 0], 0.55, width=1.1)
        self.add(stack)
        self.add(Nu("lean_in", at=[-4.2, FLOOR_Y, 0], scale=1.25))
        self.add(shade(at=[4.6, FLOOR_Y, 0], height=3.9))
        c = coin([0.9, 0.2, 0], r=0.34, kind="gold", label="×1.01")
        self.add(c)
        self.add(hand("heads", 26, GOLD).next_to(c, DOWN, buff=0.25).set_opacity(0.8))


# 2 -------------------------------------------------------------------------------------------
class DataStage(Base):
    """Data as set: the bars are physical blocks; the character stands on the answer."""

    def construct(self):
        self.add(stage_floor(FLOOR_Y), dust(50, seed=7))
        xs = [-5.2, -3.4, -1.6, 0.2, 2.0, 4.1]
        days = [0, 73, 146, 219, 292, 365]
        vals = [1.01 ** d for d in days]
        hmax = 3.35
        for x, d, v in zip(xs, days, vals):
            h = max(0.12, hmax * v / vals[-1])
            self.add(light_cone(top=np.array([x, 4.2, 0]), floor_y=FLOOR_Y, spread=0.9, strength=0.05, layers=4))
            self.add(block([x, FLOOR_Y, 0], h, width=0.95, label=f"{v:.1f}×" if d else "1×",
                           label_color=GOLD if d == 365 else CHALK))
            self.add(hand(f"day {d}", 26, DIM).move_to([x, FLOOR_Y - 0.4, 0]))
        top = FLOOR_Y + hmax
        self.add(Nu("cheer", at=[xs[-1], top + 0.62, 0], scale=0.85))
        self.add(Nu("shrug", at=[xs[1] - 0.85, FLOOR_Y, 0], scale=0.85))
        self.add(counter("37.8×", "1.01 to the 365"))


# 3 -------------------------------------------------------------------------------------------
class CrowdShot(Base):
    """Scale shot: one character becomes a population. Winners lit and cheering, the rest dim."""

    def construct(self):
        rng = np.random.default_rng(11)
        rows, cols = 6, 11
        winners = set(rng.choice(rows * cols, 7, replace=False))
        for r in range(rows - 1, -1, -1):                     # back rows first
            depth = r / (rows - 1)
            k = 0.95 - 0.55 * depth
            y = -3.0 + 4.6 * depth ** 0.85
            span = 12.5 - 5.5 * depth
            for c in range(cols):
                x = -span / 2 + span * c / (cols - 1)
                i = r * cols + c
                win = i in winners
                pool = Ellipse(width=0.9 * k, height=0.22 * k, stroke_width=0,
                               fill_color=GOLD if win else "#1D262E", fill_opacity=0.35 if win else 0.9).move_to([x, y, 0])
                self.add(pool)
                if win:
                    self.add(block([x + 0.28 * k, y, 0], 1.1 * k, width=0.18 * k, color=GOLD))
                self.add(Nu("cheer" if win else "slump", at=[x - 0.05, y, 0], scale=0.36 * k,
                            dim=1.0 if win else 0.45, width=8))
        self.add(hand("only 7 of 66 end up ahead", 52, GOLD).to_edge(UP, buff=0.4))
        self.add(vignette_overlay(0.8))


# 4 -------------------------------------------------------------------------------------------
def person_silhouette(at, scale=1.0, rim=GOLD, rim_side=1):
    """Back view of a seated person (head and shoulders), with a rim light on one side."""
    s = scale
    head = Circle(radius=0.42 * s, stroke_width=0, fill_color="#06070A", fill_opacity=1).move_to(at + UP * 1.55 * s)
    body = VMobject(stroke_width=0, fill_color="#06070A", fill_opacity=1)
    body.set_points_smoothly([at + np.array([x * s, y * s, 0]) for x, y in
                              [(-1.15, -0.6), (-1.1, 0.4), (-0.85, 0.95), (-0.3, 1.15), (0, 1.12),
                               (0.3, 1.15), (0.85, 0.95), (1.1, 0.4), (1.15, -0.6)]])
    body.close_path()
    rimline = VGroup(
        Arc(radius=0.42 * s, start_angle=-0.4 if rim_side > 0 else PI - 1.2, angle=1.6,
            stroke_color=rim, stroke_width=3, stroke_opacity=0.9).move_to(head.get_center() + RIGHT * 0.12 * s * rim_side),
    )
    edge = VMobject(stroke_color=rim, stroke_width=2.5, stroke_opacity=0.75)
    edge.set_points_smoothly([at + np.array([x * s * rim_side, y * s, 0]) for x, y in [(0.3, 1.15), (0.85, 0.95), (1.1, 0.4), (1.15, -0.4)]])
    return VGroup(body, head, edge)


def candle(at):
    stick = Rectangle(width=0.14, height=0.5, fill_color="#D9CBB0", fill_opacity=1, stroke_width=0).move_to(at + UP * 0.25)
    flame = Ellipse(width=0.1, height=0.22, fill_color="#FFE6A8", fill_opacity=1, stroke_width=0).move_to(at + UP * 0.62)
    halo = VGroup(*[Circle(radius=0.25 + 0.45 * i, stroke_width=0, fill_color="#FFC870",
                           fill_opacity=0.16 / (i + 1)) for i in range(7)]).move_to(flame)
    return VGroup(halo, stick, flame)


class HistoryScene(Base):
    """Illustrated history beat: one light source, a silhouette with its back to us, a serif lower
    third. Warm light = discovery; use cold blue light for loss or prison."""

    def construct(self):
        wall = Rectangle(width=16, height=9, stroke_width=0, fill_color="#1A1510", fill_opacity=1)
        self.add(wall)
        # window with night and a few stars, left third
        win = Rectangle(width=1.6, height=2.4, stroke_color="#3A3128", stroke_width=6, fill_color="#0E1626",
                        fill_opacity=1).move_to([-4.6, 1.6, 0])
        bars = VGroup(Line(win.get_top(), win.get_bottom()), Line(win.get_left(), win.get_right())).set_stroke("#3A3128", 5)
        stars = VGroup(*[Dot([-4.6 + np.cos(a) * 0.5, 1.6 + np.sin(2 * a) * 0.8, 0], radius=0.015, color=WHITE)
                         for a in np.linspace(0, 5, 7)])
        self.add(win, stars, bars)
        # shelves right
        for i in range(4):
            y = 2.6 - i * 0.8
            self.add(Line([4.0, y, 0], [6.6, y, 0], stroke_color="#2E261D", stroke_width=6))
            for j in range(9):
                h = 0.45 + 0.2 * ((i * 7 + j * 3) % 4) / 3
                self.add(Rectangle(width=0.2, height=h, stroke_width=0, fill_color=["#3B2A1F", "#2D3527", "#3A2E22"][j % 3],
                                   fill_opacity=1).move_to([4.2 + j * 0.27, y + h / 2 + 0.03, 0]))
        desk = Polygon([-3.2, -1.25, 0], [3.4, -1.25, 0], [3.9, -1.75, 0], [-3.7, -1.75, 0], stroke_width=0,
                       fill_color="#4A3523", fill_opacity=1)
        desk_front = Rectangle(width=7.6, height=0.3, stroke_width=0, fill_color="#2F2117", fill_opacity=1).move_to([0.1, -1.9, 0])
        paper = Polygon([0.2, -1.32, 0], [1.6, -1.32, 0], [1.75, -1.62, 0], [0.05, -1.62, 0], stroke_width=0,
                        fill_color=PAPER, fill_opacity=1)
        light = VGroup(*[Circle(radius=0.6 + 0.14 * i, stroke_width=0, fill_color="#FFB85C", fill_opacity=0.013)
                         for i in range(30)]).move_to([1.9, -0.6, 0])
        self.add(light, desk, desk_front, paper, candle(np.array([2.3, -1.4, 0])))
        self.add(person_silhouette(np.array([-0.9, -2.2, 0]), scale=1.25, rim=GOLD, rim_side=1))
        self.add(dust(45, seed=5, color="#FFD9A0"))
        self.add(lower_third("Leonhard Euler", "St Petersburg · 1735 · age 28"))
        self.add(vignette_overlay(0.9))


# 5 -------------------------------------------------------------------------------------------
class DocumentShot(Base):
    """A typeset page on the dark table, tilted, warm-lit, with a highlighter on the phrase the
    voice is saying and the attribution card. (Sample text is ours, not an archival quote.)"""

    def construct(self):
        page = Polygon([-1.2, 3.6, 0], [6.2, 3.35, 0], [6.5, -3.9, 0], [-1.0, -3.7, 0], stroke_width=0,
                       fill_color="#D9D2C2", fill_opacity=1)
        self.add(page)
        lines = ["Take a number and grow it by one percent,",
                 "then do it again tomorrow, and the day after.",
                 "After a year the small step has compounded",
                 "into nearly thirty-eight times the start.",
                 "No single day looks like progress; the year does."]
        body = VGroup(*[Text(l, font=SERIF, font_size=21, color="#2A2520") for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        body.rotate(-0.035).move_to([2.65, 0.6, 0])
        self.add(body)
        hl = highlighter(body[3][4:].copy(), opacity=0.5)
        self.add(hl, body)
        shade_l = VGroup(*[Rectangle(width=16, height=9, stroke_width=0, fill_color=BLACK, fill_opacity=0.0)])
        self.add(vignette_overlay(0.8))
        self.add(quote(["Small steps,", "compounded,", "become the year."], "sample text · not a quotation",
                       at=np.array([-4.3, 1.0, 0]), size=34))
        self.add(lower_third("Daily growth", "1.01 to the 365"))


# 6 ------------------------------------------------------------------------------------------- object bridge
class BridgeA(HistoryScene):
    """Bridge frame 1: the history scene, with the formula visible on the paper."""

    def construct(self):
        super().construct()
        f = euler(16, "#3A2E22").move_to([0.9, -1.47, 0]).rotate(-0.02)
        self.add(f)
        frame = Rectangle(width=1.9, height=0.9, stroke_color=GOLD, stroke_width=2).move_to([1.05, -1.47, 0])
        self.add(DashedVMobject(frame, num_dashes=30))
        self.add(hand("push in here", 26, GOLD).next_to(frame, UP, buff=0.12))


class BridgeB(Base):
    """Bridge frame 2: the camera is inside the paper; the ink formula fills the frame."""

    def construct(self):
        paper = Rectangle(width=16, height=9, stroke_width=0, fill_color=PAPER, fill_opacity=1)
        self.add(paper)
        f = euler(150, "#3A2E22").move_to(ORIGIN).rotate(-0.02)
        self.add(f)
        self.add(vignette_overlay(0.7))


class BridgeC(Base):
    """Bridge frame 3: the paper dissolves to the dark board; the same formula, now chalk, docks."""

    def construct(self):
        f = euler(150, CHALK).move_to(ORIGIN)
        self.add(f)
        ghost = euler(40, CHALK).to_corner(UL, buff=0.45).set_opacity(0.55)
        arrow = CurvedArrow(f.get_corner(UL) + UP * 0.1, ghost.get_bottom() + DOWN * 0.1, color=DIM, stroke_width=2)
        self.add(ghost, DashedVMobject(arrow, num_dashes=18))
        self.add(hand("then it docks top-left for the rest of the act", 30, DIM).to_edge(DOWN, buff=0.6))


# 7 -------------------------------------------------------------------------------------------
class MathBoard(Base):
    """Math board: anchor docked top-left, the graph owns the middle, a ledger fills on the right,
    the live readout lands bottom-right, a magnifier shows the step too small to see."""

    def construct(self):
        self.add(hand("1.01ⁿ = ?", 34, CHALK).to_corner(UL, buff=0.45))
        o = np.array([-5.6, -2.6, 0])
        W, Hh = 7.6, 4.6
        ax = VGroup(Line(o, o + RIGHT * W), Line(o, o + UP * Hh)).set_stroke(DIM, 2)
        self.add(ax)
        n_max = 365
        vmax = 1.01 ** n_max

        def p(n, v):
            return o + np.array([W * n / n_max, Hh * v / vmax, 0])
        stair = VMobject(stroke_color=TEAL, stroke_width=3)
        pts = [p(0, 1)]
        for n in range(1, n_max + 1, 5):
            pts += [p(n, 1.01 ** (n - 5)), p(n, 1.01 ** n)]
        stair.set_points_as_corners(pts)
        self.add(stair)
        for n in (0, 100, 200, 300, 365):
            self.add(hand(str(n), 24, DIM).move_to(o + np.array([W * n / n_max, -0.3, 0])))
        self.add(hand("day", 26, DIM).move_to(o + np.array([W + 0.75, 0.0, 0])))
        # magnifier on the first steps
        src = p(30, 1.01 ** 30)
        lens = Circle(radius=0.85, stroke_color=CHALK, stroke_width=2.5, fill_color=BG, fill_opacity=1).move_to(o + np.array([2.0, 2.6, 0]))
        tiny = VMobject(stroke_color=TEAL, stroke_width=4)
        tiny.set_points_as_corners([lens.get_center() + np.array([-0.6 + 0.3 * i + 0.3 * (j == 1), -0.3 + 0.12 * i + 0.12 * (j == 1) * 0, 0])
                                    for i in range(4) for j in range(2)])
        tiny.set_points_as_corners([lens.get_center() + np.array(v) for v in
                                    [(-0.6, -0.3, 0), (-0.3, -0.3, 0), (-0.3, -0.15, 0), (0.0, -0.15, 0), (0.0, 0.0, 0),
                                     (0.3, 0.0, 0), (0.3, 0.17, 0), (0.6, 0.17, 0)]])
        self.add(Line(src, lens.get_bottom() + LEFT * 0.3, stroke_color=DIM, stroke_width=1.5), Circle(radius=0.12, stroke_color=CHALK, stroke_width=2).move_to(src),
                 lens, tiny, hand("+1% each step", 22, TEAL).next_to(lens, UP, buff=0.1))
        # ledger
        hdr = VGroup(hand("day", 26, DIM), hand("value", 26, DIM)).arrange(RIGHT, buff=1.0)
        rows = [("1", "1.01"), ("10", "1.10"), ("100", "2.70"), ("200", "7.32"), ("300", "19.8")]
        tab = VGroup(hdr, *[VGroup(hand(a, 30, CHALK).move_to(hdr[0]), hand(b, 30, TEAL).move_to(hdr[1])) for a, b in rows])
        for i, r in enumerate(tab[1:]):
            r.shift(DOWN * 0.48 * (i + 1))
        rule = Line(hdr.get_corner(DL) + DOWN * 0.08 + LEFT * 0.1, hdr.get_corner(DR) + DOWN * 0.08 + RIGHT * 0.1, stroke_color=DIM, stroke_width=1.5)
        ledger = VGroup(tab, rule).move_to([4.7, 1.0, 0])
        self.add(ledger)
        # readout
        self.add(VGroup(hand("37.78", 96, GOLD), hand("after 365 days", 26, DIM)).arrange(DOWN, aligned_edge=RIGHT, buff=0.18)
                 .to_corner(DR, buff=0.5))
        self.add(Dot(p(365, vmax), radius=0.07, color=GOLD))


# 8 ------------------------------------------------------------------------------------------- motion demo
class StageAnim(Base):
    """Motion demo (~9 s) of the stage grammar: build, act, rest, then light as story.
    Render: manim -qh samples.py StageAnim"""

    def construct(self):
        floor = stage_floor(FLOOR_Y)
        cone = light_cone(top=np.array([-0.2, 4.3, 0]), floor_y=FLOOR_Y, spread=3.6)
        motes = dust(70)
        self.add(floor)
        hero_kw = dict(at=[-4.2, FLOOR_Y, 0], scale=1.25)
        hero = Nu("stand", **hero_kw)
        foil = shade(at=[4.6, FLOOR_Y, 0], height=3.9)
        # 1. light comes up, the cast appears (0.0 - 1.2)
        self.play(FadeIn(cone), FadeIn(motes), FadeIn(hero, shift=UP * 0.15), FadeIn(foil[0]), run_time=1.0)
        self.play(FadeIn(foil[1:]), run_time=0.3)
        # 2. the rule drops in on its strings with a small overshoot (1.3 - 2.1)
        rule = slate("+1% a day", at=np.array([0.4, 2.75, 0]), width=3.0)
        self.play(FadeIn(rule, shift=DOWN * 0.9, rate_func=rate_functions.ease_out_back), run_time=0.8)
        # 3. the counter and the block exist before the event, at their start values
        v = ValueTracker(1.00)
        cnt = always_redraw(lambda: counter(f"${v.get_value():.2f}", "day 0 of 365"))
        hgt = ValueTracker(0.12)
        stack = always_redraw(lambda: block([-2.2, FLOOR_Y, 0], hgt.get_value(), width=1.1))
        self.play(FadeIn(cnt), FadeIn(stack), run_time=0.4)
        # 4. the hero leans in (acting before the event) (0.5 s)
        self.remove(hero)
        hero = pose_tween(self, "stand", "lean_in", run_time=0.5, **hero_kw)
        # 5. the coin falls into the light, spinning, and lands (1.0 s)
        base = coin([0.9, 0.2, 0], r=0.34, kind="gold", label="×1.01")
        c = base.copy().shift(UP * 3.2)

        def spin(m, a):
            m.become(base.copy())
            m.stretch(max(0.06, abs(np.cos(a * 5 * PI))), 0)
            m.shift(UP * 3.2 * (1 - rate_functions.ease_out_bounce(a)))
        self.play(UpdateFromAlphaFunc(c, spin), run_time=1.1)
        lab = hand("heads", 26, GOLD).next_to(base, DOWN, buff=0.25).set_opacity(0.8)
        # 6. the payoff lands in three places at once: label, counter, block (0.6 s)
        self.play(FadeIn(lab, shift=UP * 0.1), v.animate.set_value(1.01), hgt.animate.set_value(0.2), run_time=0.6)
        # 7. rest: nothing moves but the motes (1.6 s)
        self.play(motes.animate.shift(UP * 0.12), run_time=1.6, rate_func=linear)
        # 8. light as story: the room goes dark, only the foil's eyes stay lit (1.2 s + hold)
        dark = Rectangle(width=16, height=9, stroke_width=0, fill_color=BG, fill_opacity=0)
        eyes = foil[1:].copy()
        self.add(dark, eyes)
        self.play(dark.animate.set_fill(opacity=0.94), eyes[0].animate.set_stroke(opacity=0.35), run_time=1.2)
        self.wait(1.4)
