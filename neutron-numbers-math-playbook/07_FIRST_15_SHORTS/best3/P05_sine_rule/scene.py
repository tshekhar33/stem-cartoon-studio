"""P05 proof of concept: The Sine Rule Is Hiding in a Circle (TRG-SINERULE).

Silent PoC on the storyboard timing (07_FIRST_15_SHORTS/P05_sine_rule_circle.md). No narration or sound yet.
    cd 07_FIRST_15_SHORTS/best3/P05_sine_rule
    manim -r 540,960 --fps 30 --disable_caching scene.py SineRule      # proof
Every point is generated from the circle; angle A is computed from coordinates every frame.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'production' / 'manim_components'))
from nn_kit import *  # noqa: E402,F401,F403

O = np.array([CX, 1.25, 0]); R = 2.5
TB, TC = 215., 325.                      # B and C fixed; the minor arc BC is at the bottom
TA0 = 112.                               # A on the major arc: angle A = (325 - 215)/2 = 55 degrees
TAP = TB - 180.                          # A' diametrically opposite B (35 degrees, on the major arc)


def P(t): return O + R*ang(np.radians(t))


def turn(u, v): return float(np.arctan2(u[0]*v[1] - u[1]*v[0], u @ v))


def angle_at(p, q, r): return abs(turn(q - p, r - p))


B, C = P(TB), P(TC)


class SineRule(ShortScene):
    def at_left(self, t): return max(.3, t - self.t)

    def construct(self):
        ta, show_lab, vis = ValueTracker(120.), ValueTracker(1.), ValueTracker(1.)
        ghosts = VGroup()
        circ = glow(Circle(radius=R).move_to(O), BLUE, 4, .55)
        self.add(circ)

        def tri():
            A = P(ta.get_value()); v = vis.get_value()
            g = VGroup(glow(Polygon(A, B, C), INK, 5, v))
            d1, d2 = B - A, C - A
            g.add(Arc(radius=.62, start_angle=np.arctan2(d1[1], d1[0]), angle=turn(d1, d2), arc_center=A,
                      color=YELLOW, stroke_width=7, stroke_opacity=v))
            if show_lab.get_value() > 0:
                cen = (A + B + C)/3
                deg = int(round(np.degrees(angle_at(A, B, C))))
                g.add(T(f'{deg}°', 54, YELLOW, fit=False).move_to(A + unit(cen - A)*1.25).set_opacity(show_lab.get_value()*v))
            g.add(gdot(A, YELLOW, .1, v), gdot(B, INK, .08), gdot(C, INK, .08))
            return g

        rig = always_redraw(tri); self.add(rig)
        lb = T('B', 50, MUTE).move_to(O + (R + .42)*ang(np.radians(TB)))
        lc = T('C', 50, MUTE).move_to(O + (R + .42)*ang(np.radians(TC)))
        la = always_redraw(lambda: T('A', 50, MUTE, fit=False).move_to(O + (R + .42)*ang(np.radians(ta.get_value())))
                           .set_opacity(vis.get_value()) if ta.get_value() < 160 else nil())
        self.add(lb, lc, la)
        hd = head('THE SINE RULE IS', ('Hiding in a circle', 108, INK)); self.add(hd)
        lvl = row(('GCSE Higher · Geometry', 54, MUTE), y=CAP_Y); self.add(lvl)

        # 0.0-2.4 visual question: A already drifting
        self.play(ta.animate.set_value(TA0), run_time=2.4, rate_func=smooth)
        # 2.4-6.6 the circumcircle and its radius R
        rad = VGroup(glow(Line(O, P(5)), TEAL, 5), gdot(O, TEAL, .07))
        rl = T('R', 56, TEAL).move_to((O + P(5))/2 + rot(unit(P(5) - O), PI/2)*.32)
        h2 = head('ONE CIRCLE FITS', ('Radius R', 112, INK))
        self.play(swap(hd, h2), FadeOut(lvl), FadeIn(rad), FadeIn(rl), run_time=1.0); hd = h2
        self.play(ta.animate.set_value(118.), run_time=self.at_left(6.6), rate_func=smooth)
        # 6.6-15.8 slide A: the triangle changes, angle A does not (ghosts stay as residue)
        h2 = head('SLIDE THE CORNER', ('Angle A stays', 112, YELLOW)); self.play(swap(hd, h2)); hd = h2
        for t in (150., 80., 125.):
            gh = Polygon(P(ta.get_value()), B, C, stroke_color=INK, stroke_width=3, stroke_opacity=.18)
            ghosts.add(gh); self.add(gh)
            self.play(ta.animate.set_value(t), run_time=2.6, rate_func=smooth)
        self.at(15.8)
        # 15.8-19.6 keep sliding until BA' is a diameter
        h2 = head('KEEP SLIDING', ('Until a diameter', 108, INK)); self.play(swap(hd, h2), FadeOut(rad), FadeOut(rl)); hd = h2
        self.play(ta.animate.set_value(TAP), run_time=2.6, rate_func=smooth)
        self.at(19.6)
        # 19.6-24.4 Thales: right angle at C
        Ap = P(TAP)
        dia = glow(Line(B, Ap), TEAL, 7)
        dl = T('2R', 56, TEAL).move_to((B + Ap)/2 + rot(unit(Ap - B), PI/2)*.38)
        ra = right_angle(C, B - C, Ap - C, s=.36, color=YELLOW, w=6)
        h2 = head('A DIAMETER, SO', ('90° at C', 120, YELLOW))
        self.play(Create(dia), FadeIn(dl), run_time=1.0)
        self.play(swap(hd, h2), Create(ra), run_time=.8); hd = h2
        self.play(Indicate(ra, color=YELLOW, scale_factor=1.35), run_time=1.1)
        self.play(Indicate(dl, color=TEAL, scale_factor=1.25), run_time=1.1)
        self.at(24.4)
        # 24.4-31.6 sin A = opposite / hypotenuse = a / 2R
        side_a = glow(Line(B, C), BLUE, 9)
        al = T('a', 60, BLUE).move_to((B + C)/2 + DOWN*.42)
        self.play(FadeIn(side_a), FadeIn(al), run_time=.6)
        self.play(Indicate(side_a, color=BLUE, scale_factor=1.0), run_time=.9)
        self.play(Indicate(dia, color=TEAL, scale_factor=1.0), run_time=.9)
        c1 = row(('sin A = a / 2R', 92, INK), y=-2.35)
        h2 = head('RIGHT TRIANGLE', ('Opposite ÷ hypotenuse', 92, INK))
        self.play(swap(hd, h2), FadeIn(c1, shift=UP*.15), run_time=.6); hd = h2
        a_len, two_r = np.linalg.norm(B - C), 2*R          # scene units; the check is unit-free
        k1 = row((f'a ≈ {a_len:.2f}   2R = {two_r:.2f}', 60, MUTE), y=-3.3)
        k2 = row((f'{a_len:.2f} ÷ {two_r:.2f} ≈ {a_len/two_r:.3f} ≈ sin 55°', 56, MUTE), y=-3.3)
        self.play(FadeIn(k1, shift=UP*.1), run_time=.5); self.wait(1.0)
        self.play(swap(k1, k2)); self.wait(.8)
        self.play(FadeOut(k2), run_time=.4)
        self.at(31.6)
        # 31.6-38.4 a / sin A = 2R, and the same at every corner (general triangle restored)
        c2 = row(('a / sin A = 2R', 96, YELLOW), y=-2.35)
        self.play(swap(c1, c2), run_time=.5); c1 = c2
        self.play(FadeOut(dia), FadeOut(dl), FadeOut(ra), FadeOut(side_a), FadeOut(al), FadeOut(ghosts), ta.animate.set_value(TA0), run_time=1.4)
        h2 = head('EVERY CORNER', ('Same diameter', 112, INK)); self.play(swap(hd, h2)); hd = h2
        A0 = P(TA0)
        for (p, q), lab in (((C, A0), 'b / sin B = 2R'), ((A0, B), 'c / sin C = 2R')):
            hl = glow(Line(p, q), BLUE, 9)
            c2 = row((lab, 96, YELLOW), y=-2.35)
            self.play(FadeIn(hl), swap(c1, c2), run_time=.6); c1 = c2
            self.wait(.9); self.play(FadeOut(hl), run_time=.4)
        self.at(38.4)
        # 38.4-41.2 obtuse A: on the minor arc, angle 180 - 55 = 125, same sine
        h2 = head('OBTUSE CORNER?', ('Same sine', 112, INK))
        c2 = row(('sin 125° = sin 55°', 84, INK), y=-2.35)
        self.play(swap(hd, h2), swap(c1, c2), vis.animate.set_value(0), run_time=.5); hd, c1 = h2, c2
        ta.set_value(250.)                                 # jump across: a slide would pass through B (degenerate)
        self.play(vis.animate.set_value(1), run_time=.4)
        self.play(ta.animate.set_value(285.), run_time=1.6, rate_func=smooth)
        self.at(41.2)
        # 41.2-46.4 payoff (fade across again, never through B or C)
        self.play(vis.animate.set_value(0), run_time=.4); ta.set_value(TA0); self.play(vis.animate.set_value(1), run_time=.4)
        h2 = head('THE SINE RULE', ('All equal 2R', 116, YELLOW))
        p1 = row(('a/sin A = b/sin B = c/sin C', 72, INK), y=-2.2)
        p2 = row(('= 2R', 96, YELLOW), y=-3.2)
        self.play(swap(hd, h2), FadeOut(c1), FadeIn(p1, shift=UP*.15), run_time=.6); hd = h2
        self.play(FadeIn(p2, shift=UP*.15), run_time=.5)
        self.play(ta.animate.set_value(95.), run_time=2.6, rate_func=smooth)
        self.at(46.4)
        # 46.4-48.0 sign-off: A drifts (live detail)
        self.play(ta.animate.set_value(118.), run_time=1.6, rate_func=smooth)
        self.write_cues(Path(__file__).with_name('cues_poc.json'))
