"""P02 proof of concept: Every Polygon Turns You Exactly Once (GEO-ANG-POLYSUM).

Silent PoC on the storyboard timing (07_FIRST_15_SHORTS/P02_polygon_turns_once.md). No narration or sound yet.
    cd 07_FIRST_15_SHORTS/best3/P02_polygon_turns
    manim -r 540,960 --fps 30 --disable_caching scene.py PolygonTurns      # proof
All geometry is computed from vertex lists; convexity is asserted at import.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'production' / 'manim_components'))
from nn_kit import *  # noqa: E402,F401,F403

C0 = np.array([CX, 1.3, 0])


def polygon(degs, radii, c=C0):
    P = [c + r*ang(np.radians(d)) for d, r in zip(degs, radii)]
    for i in range(len(P)):
        a, b, q = P[i - 1], P[i], P[(i + 1) % len(P)]
        assert (b - a)[0]*(q - b)[1] - (b - a)[1]*(q - b)[0] > 0, 'polygon must be convex and counter-clockwise'
    return P


PENT = polygon([25, 100, 172, 228, 300], [2.45, 2.25, 2.55, 2.3, 2.5])
OCT = polygon([10, 52, 95, 140, 180, 215, 262, 310], [2.4, 2.2, 2.5, 2.3, 2.45, 2.2, 2.5, 2.3])
DEC = polygon([90 + 36*k for k in range(10)], [2.3]*10)


def turn(d_in, d_out):
    return float(np.arctan2(d_in[0]*d_out[1] - d_in[1]*d_out[0], d_in @ d_out))


class PolygonTurns(ShortScene):
    def construct(self):
        self.P = PENT
        s, wr, nshow, op, rot, u, walk = (ValueTracker(v) for v in (1., .8, 0., 1., 0., 0., 1.))
        self.hi = None                                         # index of a highlighted wedge (decagon payoff)

        def corners():
            c = sum(self.P)/len(self.P)
            return c, [c + s.get_value()*(p - c) for p in self.P]

        def rig():
            c, Q = corners(); n = len(Q); o = op.get_value()
            g = VGroup(glow(Polygon(*Q), BLUE, 6, o*min(1., 3*s.get_value())))
            for k in range(n):
                i = (k + 1) % n                                    # the walker turns at V1, V2, ..., V0
                a = np.clip(nshow.get_value() - k, 0, 1)
                if a <= 0: continue
                d_in, d_out = Q[i] - Q[i - 1], Q[(i + 1) % n] - Q[i]
                d_in, d_out = unit(d_in), unit(d_out)
                a0 = np.arctan2(d_in[1], d_in[0]); t = turn(d_in, d_out)
                hi = self.hi is not None and k == self.hi
                fo = (.95 if hi else (.62 if k % 2 == 0 else .36))*a*o
                g.add(Sector(radius=wr.get_value(), angle=t, start_angle=a0, arc_center=Q[i], fill_color=YELLOW,
                             fill_opacity=fo, stroke_width=0))
                eo = a*o*min(1., 3*s.get_value() - .2) if s.get_value() > .1 else 0
                if eo > 0:
                    g.add(DashedLine(Q[i], Q[i] + d_in*.95, color=MUTE, stroke_width=3, dash_length=.09).set_opacity(eo))
            if rot.get_value(): g.rotate(rot.get_value(), about_point=c)
            return g

        def walker():
            if walk.get_value() <= 0: return nil()
            c, Q = corners(); n = len(Q); x = u.get_value() % n
            i = int(x); f = x - i
            p, q = Q[i], Q[(i + 1) % n]; d = unit(q - p); d_prev = unit(p - Q[i - 1])
            h = np.arctan2(d[1], d[0])
            if f < .12 and u.get_value() >= 1: h = np.arctan2(d_prev[1], d_prev[0]) + turn(d_prev, d)*smooth(f/.12)
            tri = Triangle(fill_color=INK, fill_opacity=walk.get_value(), stroke_width=0).scale(.32)
            tri.stretch(.75, 0).rotate(h - PI/2).move_to(p + f*(q - p))
            return tri

        self.add(always_redraw(rig), always_redraw(walker))
        hd = head('ANY POLYGON', ('One full turn', 112, INK)); self.add(hd)

        # 0.0-3.0 visual question: the walker is moving on frame 0
        self.play(u.animate.set_value(.9), run_time=3.0, rate_func=linear)
        # 3.0-9.8 experiment: turn at each corner, wedges stay
        h2 = head('AT EVERY CORNER', ('Add the turns', 112, INK)); self.play(swap(hd, h2)); hd = h2
        for k in range(1, 6):
            self.play(u.animate.set_value(k + .9), nshow.animate.set_value(k), run_time=1.24, rate_func=linear)
        self.at(9.8)
        # 9.8-17.6 transformation: shrink to a point, turns keep their size
        self.play(walk.animate.set_value(0), run_time=.4)
        h2 = head('SHRINK IT', ('Turns stay the same', 104, INK)); self.play(swap(hd, h2)); hd = h2
        self.play(s.animate.set_value(.012), run_time=6.2, rate_func=smooth)
        self.at(17.6)
        # 17.6-24.8 discovery: one full circle
        self.play(wr.animate.set_value(1.3), run_time=1.4, rate_func=smooth)
        ring = Circle(radius=1.3, color=YELLOW, stroke_width=7).move_to(sum(PENT)/5)
        self.play(Create(ring), run_time=1.0)
        cap = row(('360°', 124, YELLOW), y=CAP_Y)
        h2 = head('ALL THE TURNS', ('One full circle', 112, INK)); self.play(swap(hd, h2), FadeIn(cap, shift=UP*.15)); hd = h2
        self.play(rot.animate.set_value(.35), run_time=3.2, rate_func=smooth)
        self.at(24.8)
        # 24.8-32.0 generality: a different polygon, same result
        self.play(op.animate.set_value(0), FadeOut(ring), FadeOut(cap), run_time=.5)
        self.P = OCT; s.set_value(1.); wr.set_value(.7); nshow.set_value(8); rot.set_value(0)
        h2 = head('8 SIDES?', ('Same again', 112, INK)); self.play(swap(hd, h2), op.animate.set_value(1), run_time=.6); hd = h2
        self.wait(.8)
        self.play(s.animate.set_value(.012), run_time=3.2, rate_func=smooth)
        self.play(wr.animate.set_value(1.3), run_time=.9)
        ring = Circle(radius=1.3, color=YELLOW, stroke_width=7).move_to(sum(OCT)/8)
        cap = row(('convex: always 360°', 72, YELLOW), y=CAP_Y)
        self.play(Create(ring), FadeIn(cap, shift=UP*.15), run_time=.9)
        self.at(32.0)
        # 32.0-38.6 payoff: regular decagon
        self.play(op.animate.set_value(0), FadeOut(ring), FadeOut(cap), run_time=.5)
        self.P = DEC; s.set_value(1.); wr.set_value(.8); nshow.set_value(10); self.hi = 0
        lab = T('36°', 64, YELLOW).move_to(DEC[1] - unit(DEC[1] - C0)*.78)      # inside, next to its wedge, clear of the headline
        h2 = head('REGULAR DECAGON', ('36° each', 124, YELLOW)); self.play(swap(hd, h2), op.animate.set_value(1), run_time=.6); hd = h2
        c1 = row(('360° ÷ 10 = 36°', 76, INK), y=-2.15)
        c2 = row(('inside: 180° − 36° = 144°', 64, MUTE), y=-3.2)
        self.play(FadeIn(c1, shift=UP*.15), FadeIn(lab, scale=.8), run_time=.5)
        u.set_value(0); walk.set_value(1)
        self.play(FadeIn(c2, shift=UP*.15), u.animate.set_value(3), run_time=2.4, rate_func=linear)
        self.play(u.animate.set_value(7.4), run_time=2.6, rate_func=linear)
        self.at(38.6)
        # 38.6-40.2 sign-off: walker keeps circling (live detail for the freeze gate)
        self.play(u.animate.set_value(10.5), run_time=1.6, rate_func=linear)
        self.write_cues(Path(__file__).with_name('cues_poc.json'))
