"""P01 proof of concept: Why (a + b)² Isn't a² + b² (ALG-ID-SQUAREBINOM).

Silent PoC on the storyboard timing (07_FIRST_15_SHORTS/P01_square_of_a_sum.md). No narration or sound yet.
    cd 07_FIRST_15_SHORTS/best3/P01_square_of_a_sum
    manim -r 540,960 --fps 30 --disable_caching scene.py SquareOfSum      # proof
Every piece is computed from a and b; the square stays centred on the stage.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'production' / 'manim_components'))
from nn_kit import *  # noqa: E402,F401,F403

CEN = np.array([CX, 1.05, 0]); U = 1.0          # 1 unit of a or b on screen


def kicker(text, color):
    """A kicker row clamped like nn_kit.head(): its top stays 0.18 under the safe edge (room for swap())."""
    k = row((text, 54, color), y=KICK_Y)
    if k.get_top()[1] > SAFE_T - .18: k.shift(DOWN*(k.get_top()[1] - SAFE_T + .18))
    return k


def rect(x0, y0, w, h):
    return [np.array([x0, y0, 0]), np.array([x0 + w, y0, 0]), np.array([x0 + w, y0 + h, 0]), np.array([x0, y0 + h, 0])]


class SquareOfSum(ShortScene):
    def construct(self):
        a, b, fill, grid, letters = (ValueTracker(v) for v in (2., 3., 0., 0., 0.))

        def pieces():
            A, Bv = a.get_value()*U, b.get_value()*U; s = A + Bv
            x0, y0 = CEN[0] - s/2, CEN[1] - s/2
            return A, Bv, s, x0, y0

        def rig():
            A, Bv, s, x0, y0 = pieces(); f = fill.get_value(); L = letters.get_value() > .5
            av, bv = a.get_value(), b.get_value()
            fs = lambda side: 60 if side > 1.5 else 60*max(side, .7)/1.5                # labels never overflow small pieces
            sq_a = Polygon(*rect(x0, y0 + Bv, A, A), stroke_color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=.32)
            sq_b = Polygon(*rect(x0 + A, y0, Bv, Bv), stroke_color=BLUE, stroke_width=4, fill_color=BLUE, fill_opacity=.32)
            g = VGroup(sq_a, sq_b)
            for k, (rx, ry) in enumerate(((x0, y0), (x0 + A, y0 + Bv))):
                w, h = (A, Bv) if k == 0 else (Bv, A)
                fk = np.clip(f - k, 0, 1)
                r = Polygon(*rect(rx, ry, w, h), stroke_width=0, fill_color=YELLOW, fill_opacity=.55*fk)
                g.add(r)
                if fk < 1:
                    g.add(DashedVMobject(Polygon(*rect(rx, ry, w, h), stroke_color=RED, stroke_width=4), num_dashes=28)
                          .set_stroke(opacity=1 - fk))
                if grid.get_value() > 0 and not L:
                    gl = VGroup(*[Line([rx + i*U, ry, 0], [rx + i*U, ry + h, 0]) for i in range(1, int(round(w/U)))],
                                *[Line([rx, ry + j*U, 0], [rx + w, ry + j*U, 0]) for j in range(1, int(round(h/U)))])
                    g.add(gl.set_stroke(INK, 2, .55*grid.get_value()))
                if f > k + .5:
                    g.add(T('ab' if L else str(int(av*bv)), min(56, fs(min(w, h))), BG if not L else INK, fit=False).move_to([rx + w/2, ry + h/2, 0]))
            g.add(glow(Polygon(*rect(x0, y0, s, s)), BLUE, 5, .9))
            g.add(T('a²' if L else str(int(av*av)), fs(A), INK, fit=False).move_to([x0 + A/2, y0 + Bv + A/2, 0]))
            g.add(T('b²' if L else str(int(bv*bv)), fs(Bv), INK, fit=False).move_to([x0 + A + Bv/2, y0 + Bv/2, 0]))
            ta, tb = ('a', 'b') if L else (f'{av:g}', f'{bv:g}')
            g.add(T(ta, 52, MUTE, fit=False).move_to([x0 + A/2, y0 + s + .32, 0]),
                  T(tb, 52, MUTE, fit=False).move_to([x0 + A + Bv/2, y0 + s + .32, 0]),
                  T(tb, 52, MUTE, fit=False).move_to([x0 - .32, y0 + Bv/2, 0]),
                  T(ta, 52, MUTE, fit=False).move_to([x0 - .32, y0 + Bv + A/2, 0]))
            return g

        self.add(always_redraw(rig))
        kick = kicker('MOST PEOPLE WRITE', MUTE)
        big = row(('(a + b)²', 100, RED), ('=', 100, RED), ('a² + b²', 100, RED), y=BIG_Y)   # the myth, in the myth colour
        if big.get_top()[1] > kick.get_bottom()[1] - .12: big.shift(DOWN*(big.get_top()[1] - kick.get_bottom()[1] + .12))
        self.add(kick, big)
        eq = big[1]

        # 0.0-4.6 visual question: the myth is in RED from frame 0 and struck to ≠ at 0.5 s
        self.wait(.5)
        slash = Line(eq.get_corner(DL) + LEFT*.05 + DOWN*.12, eq.get_corner(UR) + RIGHT*.05 + UP*.12, color=RED, stroke_width=9)
        k2 = kicker("IT'S WRONG", RED)
        self.play(Create(slash), swap(kick, k2), run_time=.45); kick = k2
        for _ in range(2):                                                   # live hold: the two gaps pulse
            self.play(fill.animate.set_value(.3), run_time=.8, rate_func=smooth)
            self.play(fill.animate.set_value(0.), run_time=.8, rate_func=smooth)
        self.at(4.6)
        # 4.6-11.0 experiment: the counterexample
        r1 = row(('(2 + 3)² = 25', 76, INK), y=-2.2)
        r2 = row(('2² + 3² = 13', 76, INK), y=-3.25)
        k2 = kicker('12 IS MISSING', YELLOW)
        self.play(FadeIn(r1, shift=UP*.15), run_time=.5); self.wait(1.4)
        self.play(FadeIn(r2, shift=UP*.15), run_time=.5); self.wait(1.4)
        self.play(swap(kick, k2), run_time=.5); kick = k2
        r3 = VGroup()
        self.play(grid.animate.set_value(1.), run_time=self.at_left(11.0))
        # 11.0-20.6 transformation: the two forgotten rectangles fill and are counted
        h1 = head('SIDE a + b', ('The forgotten pieces', 96, INK))
        self.play(FadeOut(VGroup(r1, r2, r3)), FadeOut(kick), FadeOut(big), FadeOut(slash), FadeIn(h1, shift=UP*.18), run_time=.5)
        self.wait(1.6)
        self.play(fill.animate.set_value(1.), run_time=1.4)
        self.wait(1.0)
        self.play(fill.animate.set_value(2.), run_time=1.4)
        cnt = row(('6 + 6 = 12', 80, YELLOW), y=-2.4)
        self.play(FadeIn(cnt, shift=UP*.15), run_time=.5)
        self.play(grid.animate.set_value(.4), run_time=self.at_left(20.6))
        # 20.6-24.6 generality: letters, then morph a and b
        letters.set_value(1.); grid.set_value(0.)
        h2 = head('CHANGE a AND b', ('The gaps never close', 96, INK))
        self.play(swap(h1, h2), FadeOut(cnt), run_time=.45); h1 = h2
        self.play(a.animate.set_value(3.4), b.animate.set_value(1.5), run_time=1.6, rate_func=smooth)
        self.play(a.animate.set_value(1.2), b.animate.set_value(2.6), run_time=self.at_left(24.6), rate_func=smooth)
        # 24.6-31.4 explanation and payoff: the identity, last text on screen
        A, Bv, s, x0, y0 = pieces()
        rects = VGroup(Polygon(*rect(x0, y0, A, Bv)), Polygon(*rect(x0 + A, y0 + Bv, Bv, A))).set_fill(YELLOW, .55).set_stroke(width=0)
        idt = row(('(a + b)² = a² +', 92, INK), ('2ab', 92, YELLOW), ('+ b²', 92, INK), y=-2.6)
        h2 = head('EVERY TIME', ('Plus two ab', 112, YELLOW))
        self.play(swap(h1, h2), FadeIn(idt[0]), FadeIn(idt[2]), run_time=.6); h1 = h2
        self.play(ReplacementTransform(rects, idt[1]), run_time=1.3)
        self.play(a.animate.set_value(2.2), b.animate.set_value(2.0), run_time=self.at_left(31.4), rate_func=smooth)
        # 31.4-33.0 sign-off: breathing morph keeps the hold live
        self.play(a.animate.set_value(2.6), b.animate.set_value(1.7), run_time=1.6, rate_func=smooth)
        self.write_cues(Path(__file__).with_name('cues_poc.json'))

    def at_left(self, t): return max(.3, t - self.t)
