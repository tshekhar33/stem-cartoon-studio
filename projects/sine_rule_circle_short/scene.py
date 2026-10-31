"""The sine rule is just one circle (same-object follow-up to the Thales Short; Euclid-series house workflow).

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py SineRuleShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py SineRuleShort

House formula (Thales / Thales-converse Shorts): impossible claim against a known rule, seen on screen by ~2 s
(the three sides, each divided by the sine of the angle across, become three diameters of one circle); one big
object; no letters; serif MathTex headlines; one-move proof (slide a corner along its arc until a side is a
diameter: Thales gives the right angle); a first-person line; an honest limit (an obtuse corner); a loop.

Geometry is exact. Every corner is generated on the circle P(t) = O + R(cos t, sin t). With corners at 112, 216 and
324 degrees the angles are 54, 74 and 52 degrees (half the arcs they stand on). A corner slides only along its own
arc, never through another corner, so the triangle never degenerates on screen. Layout keeps everything inside the
Shorts safe zone (right 14 %, bottom 25 % free): the circle is centred on the safe box, Delta stands above the
bottom band.
"""
from manim import *
import json
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'src'))
from characters.delta import DeltaCharacter  # noqa: E402

config.frame_height = 16; config.frame_width = 9
BG = '#F7F3E8'; INK = '#16243A'; TEAL = '#18A6A6'; YELLOW = '#F4C542'; CORAL = '#EF6A67'; GOLD = '#D9A21B'
TL = json.loads((HERE / 'audio' / 'timeline.json').read_text())
WT = json.loads((HERE / 'audio' / 'word_times.json').read_text())
TOTAL = TL['duration'] + .3

CX = -.405                                   # centre of the Shorts safe box (x -4.05 .. 3.24)
HY = 5.1                                     # headline centre (safe top is y 6.4; room for a swap's upward exit)
O = np.array([CX, .75, 0.]); R = 3.15
TA0, TB0, TC0 = 112., 216., 324.             # corners: angles 54, 74, 52 degrees


def w(lid, word, nth=1):
    """Start time of the nth word in line lid that starts with `word` (audio/word_times.json)."""
    k = 0
    for wd, t in WT[lid]:
        if wd.lower().strip(".,?!'").startswith(word.lower()):
            k += 1
            if k == nth: return t
    raise KeyError((lid, word))


def P(t): return O + R * np.array([np.cos(np.radians(t)), np.sin(np.radians(t)), 0.])
def unit(v): return v / np.linalg.norm(v)
def ang(V, X, Y): return np.degrees(np.arccos(np.clip(np.dot(unit(X - V), unit(Y - V)), -1, 1)))
def tex(s, size=72, color=INK): return MathTex(s, font_size=size, color=color)
def head(s, size=100, color=INK): return MathTex(r'\text{' + s + '}', font_size=size, color=color)


def fit(m, wd=7.0, y=HY):
    if m.width > wd: m.scale_to_fit_width(wd)
    return m.move_to([CX, y, 0])


def frac(num, den, size=84, nc=INK, dc=INK):
    """A word fraction built from parts (no glyph indexing): num over a rule over den. den may be a mobject."""
    n = head(num, size, nc); d = den if isinstance(den, Mobject) else head(den, size, dc)
    bar = Line(LEFT, RIGHT, color=INK, stroke_width=6).set_width(max(n.width, d.width) + .2)
    return VGroup(n, bar, d).arrange(DOWN, buff=.14)


def iarc(V, X, Y, r=.62, color=CORAL, w_=8):
    """The interior angle arc at V between rays VX and VY (signed sweep, always < 180 degrees)."""
    u, v = unit(X - V), unit(Y - V)
    return Arc(radius=r, start_angle=np.arctan2(u[1], u[0]), angle=float(np.arctan2(u[0]*v[1] - u[1]*v[0], u @ v)),
               arc_center=V, color=color, stroke_width=w_)


def swap(old, new, mode='shift'):
    if mode == 'scale' and new.width * 1.35 > 6.9: mode = 'shift'      # a scale-in must stay inside the safe box
    kw = dict(shift=UP * .3) if mode == 'shift' else dict(scale=1.35)
    return Succession(FadeOut(old, shift=UP * .3, run_time=.14), FadeIn(new, run_time=.22, **kw))


def corner_mark(V, X, Y, s=.38, color=INK, w_=7):
    a_, b_ = unit(X - V) * s, unit(Y - V) * s
    return VMobject(stroke_color=color, stroke_width=w_).set_points_as_corners([V + a_, V + a_ + b_, V + b_])


class SineRuleShort(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.drift = []
        # ---------------- cast ----------------
        floor = Line([-4.0, -3.72, 0], [-2.75, -3.72, 0], color=INK, stroke_width=16)
        delta = DeltaCharacter().scale(.95); delta.move_to([-3.35, 0, 0]); delta.shift(UP * (-3.72 + .1 - delta.get_bottom()[1]))
        eyes_h = [e.height for e in delta.eyes]
        def blink(m):
            t = self.renderer.time % 3.3
            for e, h in zip(m, eyes_h): e.stretch_to_fit_height(h * (.15 if 3.14 < t < 3.26 else 1.))
        delta.eyes.add_updater(blink)

        circ = Circle(radius=R, color=INK, stroke_width=10).move_to(O)
        ta, tb, tc = ValueTracker(TA0), ValueTracker(TB0), ValueTracker(TC0)
        vis = ValueTracker(1.)                        # triangle opacity (fade across arcs, never slide through a corner)
        rd_op = ValueTracker(0.)                      # angle readout at the sliding corner
        def tri():
            A, B, C = P(ta.get_value()), P(tb.get_value()), P(tc.get_value()); o = vis.get_value()
            g = VGroup(Polygon(A, B, C, stroke_color=INK, stroke_width=9, stroke_opacity=o, fill_color=TEAL, fill_opacity=.10 * o))
            for X in (A, B, C): g.add(Dot(X, radius=.15, color=CORAL, fill_opacity=o).set_stroke(INK, 3, o))
            return g
        triangle = always_redraw(tri)
        def readout():
            A, B, C = P(ta.get_value()), P(tb.get_value()), P(tc.get_value()); o = rd_op.get_value() * vis.get_value()
            if o < .01: return VGroup()
            a = ang(A, B, C); bis = unit(unit(B - A) + unit(C - A))
            arc = iarc(A, B, C)
            pos = A + bis * 1.25 if a < 100 else A - bis * .8          # a wide corner: label outside the thin triangle
            lab = tex(f'{a:.0f}^\\circ', 64, CORAL).move_to(pos)
            return VGroup(arc, lab).set_opacity(o)
        rd = always_redraw(readout)
        h0 = fit(head('the sine rule', 112))
        self.add(floor, delta, circ, triangle, rd, h0)

        # ---------------- HOOK (h1): every side / sine of the angle across = a diameter: one circle ----------------
        A0, B0, C0 = P(TA0), P(TB0), P(TC0)
        sides = [(B0, C0, CORAL), (C0, A0, TEAL), (A0, B0, GOLD)]
        dirs = [0., 60., 120.]
        cps = [Line(p, q, color=col, stroke_width=14) for p, q, col in sides]
        targets = [Line(O - R * np.array([np.cos(np.radians(d)), np.sin(np.radians(d)), 0]),
                        O + R * np.array([np.cos(np.radians(d)), np.sin(np.radians(d)), 0]), color=col, stroke_width=14)
                   for d, (_, _, col) in zip(dirs, sides)]
        self.add(*cps)
        self.play(LaggedStart(*[Transform(c, t_) for c, t_ in zip(cps, targets)], lag_ratio=.18), run_time=1.0, rate_func=smooth)
        h1 = fit(VGroup(head('the sine rule', 104), VGroup(tex(r'\to', 116, CORAL), head('one circle', 116, CORAL)).arrange(RIGHT, buff=.25)).arrange(DOWN, buff=.12))
        self.at(w('h1', 'one') - .08)
        self.play(swap(h0, h1, 'scale'), circ.animate.set_stroke(width=15), Flash(O, color=YELLOW, line_length=.35, flash_radius=.55), run_time=.4)
        self.play(circ.animate.set_stroke(width=10), run_time=.35)

        # ---------------- h2: divide any side by the sine of the angle across: the circle's width ----------------
        self.at(TL['lines'][1]['start'] - .05)
        self.play(*[FadeOut(c) for c in cps], run_time=.3)
        side_a = Line(B0, C0, color=CORAL, stroke_width=14)
        rule = fit(frac('side', tex(r'\sin(\text{angle})', 104), 110, CORAL))
        self.at(w('h2', 'side') - .1)
        self.play(swap(h1, rule), Create(side_a), run_time=.45)
        self.at(w('h2', 'angle') - .1)
        self.play(rd_op.animate.set_value(1.), Indicate(rule[2], color=CORAL, scale_factor=1.08), run_time=.5)
        self.at(w('h2', 'across') - .05)
        self.play(Flash(A0, color=CORAL, line_length=.3, flash_radius=.55), run_time=.45)
        wid = fit(VGroup(frac('side', tex(r'\sin(\text{angle})', 96), 100, CORAL), tex('=', 104), head('width', 112, GOLD)).arrange(RIGHT, buff=.25))
        dia_h = Line(O + LEFT * R, O + RIGHT * R, color=GOLD, stroke_width=14)
        self.at(w('h2', 'always') - .05)
        self.play(Transform(side_a, dia_h), swap(rule, wid), run_time=.75, rate_func=smooth)
        self.at(w('h2', 'width') - .05)
        self.play(Indicate(wid[2], color=GOLD, scale_factor=1.0), circ.animate.set_stroke(width=14), run_time=.5)
        self.play(circ.animate.set_stroke(width=10), run_time=.3)

        # ---------------- l1: first-person line ----------------
        neve = fit(VGroup(head('I never saw', 104), head('the circle', 116, CORAL)).arrange(DOWN, buff=.1))
        self.at(TL['lines'][2]['start'] - .05)
        self.play(FadeOut(side_a), swap(wid, neve), run_time=.4)
        self.at(w('l1', 'never') - .05)
        self.play(delta.arm_to(delta.get_top() + UP * .6 + RIGHT * .15), delta.surprised(), run_time=.25)
        self.play(delta.arm_rest(), run_time=.25)
        self.at(w('l1', 'circle') - .05)
        self.play(circ.animate.set_stroke(color=CORAL, width=14), run_time=.3)
        self.play(circ.animate.set_stroke(color=INK, width=10), run_time=.4)

        # ---------------- b1a/b1b: slide the corner; the triangle changes, the angle does not ----------------
        why = fit(head("here's why", 108))
        self.at(TL['lines'][3]['start'] - .05)
        self.play(swap(neve, why), run_time=.36)
        sl = fit(head('slide the corner', 104))
        self.at(w('b1a', 'slide') - .05)
        self.play(swap(why, sl), Flash(A0, color=CORAL, line_length=.3, flash_radius=.55), run_time=.45)
        self.at(w('b1a', 'along') - .05)
        ghosts = VGroup()
        def ghost():
            g = Polygon(P(ta.get_value()), P(tb.get_value()), P(tc.get_value()), stroke_color=INK, stroke_width=4, stroke_opacity=.22, fill_opacity=0)
            ghosts.add(g); self.add(g); self.bring_to_front(triangle, rd)
        ghost()
        self.play(ta.animate.set_value(150.), run_time=1.0, rate_func=smooth)
        ch = fit(VGroup(head('the triangle', 104), head('changes', 116, TEAL)).arrange(DOWN, buff=.1))
        self.at(TL['lines'][4]['start'] - .05)
        ghost(); self.play(swap(sl, ch), ta.animate.set_value(78.), run_time=1.25, rate_func=smooth)
        st = fit(VGroup(head('the angle', 104), head("doesn't", 116, CORAL)).arrange(DOWN, buff=.1))
        self.at(w('b1b', 'angle') - .1)
        ghost(); self.play(swap(ch, st, 'scale'), ta.animate.set_value(132.), run_time=.8, rate_func=smooth)
        arc_bc = Arc(radius=R, start_angle=np.radians(TB0), angle=np.radians(TC0 - TB0), arc_center=O, color=TEAL, stroke_width=16)
        sa = fit(VGroup(head('same arc,', 108, TEAL), head('same angle', 108, CORAL)).arrange(DOWN, buff=.1))
        self.at(w('b1b', 'same') - .05)
        self.play(swap(st, sa), Create(arc_bc), run_time=.5)
        ghost(); self.play(ta.animate.set_value(100.), run_time=.75, rate_func=smooth)

        # ---------------- b1c: keep sliding until this side runs through the middle ----------------
        kg = fit(head('keep sliding', 108))
        self.at(TL['lines'][5]['start'] - .05)
        self.play(swap(sa, kg), FadeOut(arc_bc), FadeOut(ghosts), run_time=.4)
        side_c = always_redraw(lambda: Line(P(ta.get_value()), P(tb.get_value()), color=GOLD, stroke_width=13, stroke_opacity=vis.get_value()))
        self.at(w('b1c', 'this') - .1)
        self.add(side_c); self.bring_to_front(triangle, rd)
        TAP = TB0 - 180.                             # 36 degrees: the corner opposite B on the circle
        self.play(ta.animate.set_value(TAP), run_time=max(.6, w('b1c', 'middle') + .15 - self.t), rate_func=smooth)
        mdot = Dot(O, radius=.14, color=GOLD).set_stroke(INK, 3)
        self.play(FadeIn(mdot, scale=2.2), Flash(O, color=GOLD, line_length=.3, flash_radius=.5), run_time=.4)

        # ---------------- b1d: a diameter, so 90 degrees at the far corner: Thales ----------------
        Ap = P(TAP)
        dh = fit(head('a diameter', 110, GOLD))
        self.at(TL['lines'][6]['start'] - .05)
        self.play(swap(kg, dh), run_time=.36)
        ra = corner_mark(C0, B0, Ap, s=.42, color=YELLOW, w_=9)
        n90 = tex(r'90^\circ', 68, INK).move_to(C0 + unit(unit(B0 - C0) + unit(Ap - C0)) * 1.05)
        th = fit(VGroup(tex(r'90^\circ', 124, TEAL), head('Thales', 108)).arrange(RIGHT, buff=.35))
        self.at(w('b1d', 'here') - .1)
        self.play(Create(ra), FadeIn(n90, scale=1.3), Flash(C0, color=YELLOW, line_length=.3, flash_radius=.55), run_time=.5)
        self.at(w('b1d', 'ninety') - .05)
        self.play(swap(dh, th, 'scale'), run_time=.36)
        self.play(delta.smile(), run_time=.3)

        # ---------------- b1e: sine = opposite / longest side = this side / the diameter ----------------
        sop = fit(VGroup(tex(r'\sin', 112), tex('=', 112), frac('opposite', 'longest side', 100, CORAL, GOLD)).arrange(RIGHT, buff=.25))
        self.at(w('b1e', 'sine') - .1)
        self.play(swap(th, sop), run_time=.36)
        opp = Line(B0, C0, color=CORAL, stroke_width=15)
        self.at(w('b1e', 'opposite') - .05)
        self.play(Create(opp), Indicate(sop[2][0], color=CORAL, scale_factor=1.0), run_time=.5)
        self.at(w('b1e', 'longest') - .05)
        self.play(Indicate(side_c, color=GOLD, scale_factor=1.0), Indicate(sop[2][2], color=GOLD, scale_factor=1.0), run_time=.6)
        sd = fit(VGroup(tex(r'\sin(\text{angle})', 104), tex('=', 108), frac('side', 'diameter', 100, CORAL, GOLD)).arrange(RIGHT, buff=.25))
        self.at(w('b1e', 'this') - .1)
        self.play(swap(sop, sd), opp.animate.set_stroke(width=19), run_time=.4)
        self.play(opp.animate.set_stroke(width=15), run_time=.3)

        # ---------------- b1f: so side / sine = diameter; same move at every corner ----------------
        fin = fit(VGroup(frac('side', tex(r'\sin(\text{angle})', 100), 104, CORAL), tex('=', 108), head('diameter', 108, GOLD)).arrange(RIGHT, buff=.22), wd=7.2)
        self.at(TL['lines'][8]['start'] - .05)
        self.play(swap(sd, fin), FadeOut(VGroup(ra, n90, opp, mdot)), ta.animate.set_value(TA0), run_time=.7, rate_func=smooth)
        self.remove(side_c)
        self.at(w('b1f', 'diameter') - .1)
        self.play(Indicate(fin[2], color=GOLD, scale_factor=1.0), circ.animate.set_stroke(width=14), run_time=.5)
        self.play(circ.animate.set_stroke(width=10), run_time=.25)
        em = fit(head('every corner', 108, TEAL))
        self.at(w('b1f', 'same') - .05)
        self.play(swap(fin, em), rd_op.animate.set_value(0.), run_time=.36)
        # corner B slides to the point opposite C: right angle at A; then back. Corner C slides opposite A: right angle at B.
        for trk, home, tgt, R_at, far in ((tb, TB0, TC0 - 180., A0, C0), (tc, TC0, TA0 + 180., B0, A0)):
            dl = always_redraw(lambda trk=trk, far=far: Line(P(trk.get_value()), far, color=GOLD, stroke_width=12))
            self.add(dl); self.bring_to_front(triangle)
            self.play(trk.animate.set_value(tgt), run_time=.36, rate_func=smooth)
            mk = corner_mark(R_at, P(tgt), far, s=.4, color=YELLOW, w_=9)
            self.play(Create(mk), Flash(R_at, color=YELLOW, line_length=.25, flash_radius=.45), run_time=.22)
            self.play(trk.animate.set_value(home), FadeOut(mk), FadeOut(dl), run_time=.3, rate_func=smooth)
            self.remove(dl)

        # ---------------- r1/b2: honest limit, an obtuse corner: sin(180 - x) = sin x ----------------
        wc = fit(VGroup(head('a wide corner', 96), tex('?', 110, CORAL)).arrange(RIGHT, buff=.2))
        self.at(TL['lines'][9]['start'] - .05)
        self.play(swap(em, wc), vis.animate.set_value(0.), run_time=.4)
        ta.set_value(270.)                            # jump to the short arc: an obtuse corner (126 degrees)
        self.play(vis.animate.set_value(1.), rd_op.animate.set_value(1.), run_time=.4)
        self.play(delta.surprised(), run_time=.25)
        A2 = P(TA0)
        gh = DashedVMobject(Polygon(A2, B0, C0, stroke_color=TEAL, stroke_width=6), num_dashes=60)
        g_arc = iarc(A2, B0, C0, color=TEAL)
        g_lab = tex(r'54^\circ', 64, TEAL).move_to(A2 + unit(unit(B0 - A2) + unit(C0 - A2)) * 1.25)
        eq = fit(VGroup(tex(r'\sin 126^\circ', 104, CORAL), tex('=', 104), tex(r'\sin 54^\circ', 104, TEAL)).arrange(RIGHT, buff=.25))
        self.at(w('b2', 'sine') - .1)
        self.play(swap(wc, eq), run_time=.4)
        self.at(w('b2', 'one-eighty') - .1)
        self.play(Create(gh), FadeIn(g_arc), FadeIn(g_lab, scale=1.3), run_time=.6)
        sd2 = fit(VGroup(head('still the', 104), head('diameter', 116, GOLD)).arrange(DOWN, buff=.1))
        dia2 = Line(B0, P(TB0 - 180.), color=GOLD, stroke_width=12)
        self.at(w('b2', 'still') - .05)
        self.play(swap(eq, sd2, 'scale'), Create(dia2), run_time=.5)
        self.play(delta.smile(), run_time=.3)

        # ---------------- CTA, then loop back to frame 0 ----------------
        self.at(TL['lines'][11]['start'])
        self.play(delta.arm_to(delta.get_top() + UP * .7 + RIGHT * .3), delta.smile(), run_time=.2)
        self.play(delta.arm_rest(), run_time=.2)
        h0e = fit(head('the sine rule', 112))
        self.play(FadeOut(VGroup(gh, g_arc, g_lab, dia2)), rd_op.animate.set_value(0.), vis.animate.set_value(0.), run_time=.3)
        ta.set_value(TA0)
        cps_end = [Line(p, q, color=col, stroke_width=14) for p, q, col in sides]      # frame 0 shows the coloured sides
        self.play(vis.animate.set_value(1.), *[FadeIn(c) for c in cps_end], Succession(FadeOut(sd2, run_time=.15), FadeIn(h0e, run_time=.25)),
                  run_time=max(.45, TOTAL - self.t - .02), rate_func=smooth)
        (HERE / 'audio' / 'sfx_events.json').write_text(json.dumps({'events': [], 'drift': self.drift, 'end': self.t}))

    @property
    def t(self): return self.renderer.time

    def at(self, t):
        dt = t - self.renderer.time
        if dt > 1e-3: self.wait(dt)
        elif dt < -.06: self.drift.append((round(t, 3), round(-dt, 3)))
