"""Same two sides, same angle, two different triangles (side-side-angle is not a congruence rule).

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py SSAShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py SSAShort

House formula (Euclid series / Thales workflow): impossible claim against a known rule, seen by ~2 s (a side of 6
swings from the top of a side of 10 and lands on the bottom arm twice: two triangles with the same two sides and the
same 30 degree angle); one big object; no letters; serif MathTex headlines; one-move proof (the compass swing);
a first-person line; the fix (put the angle between the sides: one triangle) and the honest exception (right angle,
hypotenuse, side: the swing reaches the arm only once); a loop. Layout keeps everything inside the Shorts safe zone.

Geometry is exact (tools/verify_geometry.py): the swing points are the intersections of the circle of radius 6 about
the top with the bottom line, at 10 cos 30 -+ sqrt(36 - 25) = 5.344 and 11.977 from the corner (drawn at scale 0.55).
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
LINE = {l['id']: l for l in TL['lines']}
TOTAL = TL['duration'] + .3
CX, HY = -.405, 5.1

# ---- SSA figure (scale S: 1 problem unit = 0.55 scene units) ----
S = .55
V = np.array([-3.75, -.3, 0.]); U30 = np.array([np.cos(np.radians(30)), np.sin(np.radians(30)), 0.]); RT = np.array([1., 0, 0])   # never shadow manim's UP
T = V + 10 * S * U30
def on_base(d): return V + d * S * RT
D1, D2 = 10 * np.cos(np.radians(30)) - np.sqrt(11), 10 * np.cos(np.radians(30)) + np.sqrt(11)     # 5.344, 11.977
X1, X2 = on_base(D1), on_base(D2)
PH1 = np.degrees(np.arctan2(*(X1 - T)[1::-1])) % 360        # 236.4: the swing points at X1
PH2 = np.degrees(np.arctan2(*(X2 - T)[1::-1])) % 360        # 303.6: the swing points at X2
PH0 = 195.
# ---- RHS figure (scale 0.4): right angle at V2, side 10 up, hypotenuse 12 ----
S2 = .4
V2 = np.array([-.3, -1.0, 0.]); T2 = V2 + np.array([0, 10 * S2, 0])
H = np.sqrt(144 - 100) * S2                                   # 2.653: the hypotenuse meets the line at V2 -+ H
Y1, Y2 = V2 - H * RT, V2 + H * RT


def w(lid, word, nth=1):
    k = 0
    for wd, t in WT[lid]:
        if wd.lower().strip(".,?!:'").startswith(word.lower()):
            k += 1
            if k == nth: return t
    raise KeyError((lid, word))


def unit(v): return v / np.linalg.norm(v)
def polar(c, r, deg): return c + r * np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg)), 0])
def tex(s, size=72, color=INK): return MathTex(s, font_size=size, color=color)
def head(s, size=100, color=INK): return MathTex(r'\text{' + s + '}', font_size=size, color=color)
def fit(m, wd=7.0, y=HY):
    if m.width > wd: m.scale_to_fit_width(wd)
    return m.move_to([CX, y, 0])
def two(a, b, ca=INK, cb=CORAL, sa=104, sb=116): return fit(VGroup(head(a, sa, ca), head(b, sb, cb)).arrange(DOWN, buff=.1))
def swap(old, new, mode='shift'):
    if mode == 'scale' and new.width * 1.35 > 6.9: mode = 'shift'
    kw = dict(shift=UP * .3) if mode == 'shift' else dict(scale=1.35)
    return Succession(FadeOut(old, shift=UP * .3, run_time=.14), FadeIn(new, run_time=.22, **kw))
def corner_mark(Vx, X, Y, s=.38, color=INK, w_=7):
    a_, b_ = unit(X - Vx) * s, unit(Y - Vx) * s
    return VMobject(stroke_color=color, stroke_width=w_).set_points_as_corners([Vx + a_, Vx + a_ + b_, Vx + b_])
def side_label(P, Q, s, color=INK, size=66, off=.36, flip=False):
    m = (P + Q) / 2; d = unit(Q - P); n = np.array([-d[1], d[0], 0]) * (-1 if flip else 1)
    return tex(s, size, color).move_to(m + n * off)


class SSAShort(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.drift = []
        floor = Line([-4.0, -3.72, 0], [-2.75, -3.72, 0], color=INK, stroke_width=16)
        delta = DeltaCharacter().scale(.95); delta.move_to([-3.35, 0, 0]); delta.shift(UP * (-3.72 + .1 - delta.get_bottom()[1]))
        eyes_h = [e.height for e in delta.eyes]
        def blink(m):
            t = self.renderer.time % 3.3
            for e, h in zip(m, eyes_h): e.stretch_to_fit_height(h * (.15 if 3.14 < t < 3.26 else 1.))
        delta.eyes.add_updater(blink)

        # ---------------- the SSA figure ----------------
        base_arm = Line(V, on_base(12.5), color=INK, stroke_width=8)          # ends at x 3.12, past the far swing point
        top_arm = Line(V, V + 12 * S * U30, color=INK, stroke_width=8)
        ang30 = Arc(radius=.85, start_angle=0, angle=np.radians(30), arc_center=V, color=CORAL, stroke_width=8)
        side10 = Line(V, T, color=INK, stroke_width=14)
        pivot = Dot(T, radius=.15, color=CORAL).set_stroke(INK, 3)
        vdot = Dot(V, radius=.13, color=INK)
        fig = VGroup(base_arm, top_arm, ang30, side10, vdot)
        ph = ValueTracker(PH0); sw_op = ValueTracker(1.)
        swing = always_redraw(lambda: Line(T, polar(T, 6 * S, ph.get_value()), color=CORAL, stroke_width=14, stroke_opacity=sw_op.get_value()))
        h0 = two('same two sides,', 'same angle', INK, INK, 104, 104)
        self.add(floor, delta, fig, swing, pivot, h0)

        tri1 = Polygon(V, T, X1, stroke_width=0, fill_color=TEAL, fill_opacity=.38)
        tri2 = Polygon(V, T, X2, stroke_width=0, fill_color=GOLD, fill_opacity=.30)
        seg1 = Line(T, X1, color=CORAL, stroke_width=14); seg2 = Line(T, X2, color=CORAL, stroke_width=14)
        dot1 = Dot(X1, radius=.15, color=TEAL).set_stroke(INK, 3); dot2 = Dot(X2, radius=.15, color=GOLD).set_stroke(INK, 3)

        # ---------------- HOOK (h1): the swing lands twice: two triangles by ~2 s ----------------
        self.play(ph.animate.set_value(PH1), run_time=.9, rate_func=smooth)
        self.add(tri1, seg1, dot1); self.bring_to_front(fig, swing, pivot, dot1)
        self.play(FadeIn(tri1), Flash(X1, color=TEAL, line_length=.25, flash_radius=.45), run_time=.3)
        self.play(ph.animate.set_value(PH2), run_time=self.left(w('h1', 'two', 2) - .08), rate_func=smooth)
        self.add(seg2, dot2); self.bring_to_front(fig, swing, pivot, dot1, dot2)
        h1 = two('two different', 'triangles', INK, CORAL, 104, 120)
        self.play(FadeIn(tri2), swap(h0, h1, 'scale'), FadeIn(dot2, scale=2), run_time=.4)          # no flash: X2 is near the right safe edge
        self.bring_to_front(fig, seg1, seg2, swing, pivot, dot1, dot2)

        # ---------------- h2: a 30 degree angle and a side of 10 ----------------
        l30 = tex(r'30^\circ', 66, CORAL).move_to(V + 1.42 * np.array([np.cos(np.radians(15)), np.sin(np.radians(15)), 0]))
        l10 = side_label(V, T, '10', INK, 70, .38)
        self.at(LINE['h2']['start'] - .05)
        self.play(FadeOut(VGroup(tri1, tri2, seg1, seg2, dot1, dot2)), ph.animate.set_value(PH0), run_time=.45, rate_func=smooth)
        h2 = fit(VGroup(tex(r'30^\circ', 120, CORAL), head('angle', 108)).arrange(RIGHT, buff=.3))
        self.at(w('h2', 'thirty') - .05)
        self.play(swap(h1, h2), FadeIn(l30, scale=1.3), Indicate(ang30, color=CORAL, scale_factor=1.0), run_time=.45)
        h2b = fit(VGroup(head('side', 108), tex('10', 124)).arrange(RIGHT, buff=.3))
        self.at(w('h2', 'ten') - .1)
        self.play(swap(h2, h2b), FadeIn(l10, scale=1.3), side10.animate.set_stroke(width=18), run_time=.4)
        self.play(side10.animate.set_stroke(width=14), run_time=.3)

        # ---------------- h3: hinge a side of 6 at the top; swing it like a compass ----------------
        l6 = always_redraw(lambda: side_label(T, polar(T, 6 * S, ph.get_value()), '6', CORAL, 70, .38,
                                              flip=ph.get_value() > 270))
        h3 = fit(VGroup(head('side', 108), tex('6', 124, CORAL)).arrange(RIGHT, buff=.3))
        self.at(w('h3', 'six') - .1)
        self.play(swap(h2b, h3), FadeIn(l6), run_time=.4)
        self.at(w('h3', 'top') - .1)
        self.play(Flash(T, color=CORAL, line_length=.25, flash_radius=.45), run_time=.35)
        trace = always_redraw(lambda: DashedVMobject(Arc(radius=6 * S, start_angle=np.radians(PH0), angle=np.radians(max(.5, ph.get_value() - PH0)),
                                                         arc_center=T, color=CORAL, stroke_width=6), num_dashes=max(2, int((ph.get_value() - PH0) / 4))))
        self.add(trace); self.bring_to_front(fig, swing, pivot)
        hc = fit(head('swing it', 112, CORAL))
        self.at(w('h3', 'swing') - .05)
        self.play(swap(h3, hc), ph.animate.set_value(310.), run_time=self.left(LINE['b1']['start'] + .3), rate_func=smooth)   # tip stays inside x 3.24

        # ---------------- b1: it hits the bottom arm twice: here, and here ----------------
        tri1 = Polygon(V, T, X1, stroke_width=0, fill_color=TEAL, fill_opacity=.38)      # fresh copies (the hook's were faded out)
        tri2 = Polygon(V, T, X2, stroke_width=0, fill_color=GOLD, fill_opacity=.30)
        seg1 = Line(T, X1, color=CORAL, stroke_width=14); seg2 = Line(T, X2, color=CORAL, stroke_width=14)
        dot1 = Dot(X1, radius=.15, color=TEAL).set_stroke(INK, 3); dot2 = Dot(X2, radius=.15, color=GOLD).set_stroke(INK, 3)
        tw = fit(VGroup(head('hits it', 108), head('twice', 120, CORAL)).arrange(RIGHT, buff=.3))
        self.at(w('b1', 'twice') - .1)
        self.play(swap(hc, tw, 'scale'), run_time=.36)
        self.at(w('b1', 'here') - .05)
        self.play(ph.animate.set_value(PH1), run_time=.3, rate_func=smooth)
        self.add(tri1, seg1, dot1); self.bring_to_front(fig, trace, swing, pivot, dot1)
        self.play(FadeIn(tri1), FadeIn(dot1, scale=2), run_time=.25)
        self.at(w('b1', 'here', 2) - .05)
        self.play(ph.animate.set_value(PH2), run_time=.3, rate_func=smooth)
        self.add(tri2, seg2, dot2); self.bring_to_front(fig, trace, seg1, swing, pivot, dot1, dot2)
        self.remove(l6)
        l6a = side_label(T, X1, '6', CORAL, 70, .38); l6b = side_label(T, X2, '6', CORAL, 70, .38, flip=True)
        self.add(l6a, l6b)
        self.play(FadeIn(tri2), FadeIn(dot2, scale=2), FadeOut(trace), sw_op.animate.set_value(0.), run_time=.3)
        self.bring_to_front(fig, seg1, seg2, pivot, dot1, dot2, l6a, l6b, l10, l30)

        # ---------------- l1: first-person line ----------------
        li = two('I thought it was', 'locked in', INK, TEAL, 100, 116)
        self.at(LINE['l1']['start'] - .05)
        self.play(swap(tw, li), run_time=.36)
        self.at(w('l1', 'locked') - .05)
        self.play(delta.arm_to(delta.get_top() + UP * .6 + RIGHT * .15), delta.surprised(), run_time=.25)
        self.play(delta.arm_rest(), run_time=.25)

        # ---------------- b2: same 10, same 6, same 30: two different shapes ----------------
        sm = fit(VGroup(head('same', 104), tex('10', 116)).arrange(RIGHT, buff=.3))
        self.at(w('b2', 'same') - .05)
        self.play(swap(li, sm), Indicate(l10, color=INK, scale_factor=1.4), run_time=.45)
        sm6 = fit(VGroup(head('same', 104), tex('6', 116, CORAL)).arrange(RIGHT, buff=.3))
        self.at(w('b2', 'six') - .15)
        self.play(swap(sm, sm6), Indicate(l6a, color=CORAL, scale_factor=1.4), Indicate(l6b, color=CORAL, scale_factor=1.4), run_time=.4)
        sm30 = fit(VGroup(head('same', 104), tex(r'30^\circ', 116, CORAL)).arrange(RIGHT, buff=.3))
        self.at(w('b2', 'thirty') - .1)
        self.play(swap(sm6, sm30), Indicate(l30, color=CORAL, scale_factor=1.4), run_time=.4)
        ds = two('two different', 'shapes', INK, GOLD, 104, 120)
        self.at(w('b2', 'two') - .05)
        self.play(swap(sm30, ds), tri1.animate.set_fill(opacity=.6), tri2.animate.set_fill(opacity=.12), run_time=.4)
        self.play(tri1.animate.set_fill(opacity=.12), tri2.animate.set_fill(opacity=.5), run_time=.45)
        self.play(tri1.animate.set_fill(opacity=.38), tri2.animate.set_fill(opacity=.30), run_time=.4)

        # ---------------- b3: the catch: the angle isn't between the two sides ----------------
        ct = two("the angle isn't", 'between them', INK, CORAL, 104, 116)
        self.at(LINE['b3']['start'] - .05)
        self.play(swap(ds, ct), tri1.animate.set_fill(opacity=.1), tri2.animate.set_fill(opacity=.1), run_time=.4)
        self.at(w('b3', 'angle') - .1)
        self.play(Indicate(ang30, color=CORAL, scale_factor=1.25), Indicate(vdot, color=CORAL, scale_factor=2.0), run_time=.55)
        self.at(w('b3', 'between') - .1)
        self.play(side10.animate.set_stroke(color=TEAL), seg1.animate.set_stroke(color=GOLD), seg2.animate.set_stroke(color=GOLD), run_time=.35)
        self.play(side10.animate.set_stroke(color=INK), seg1.animate.set_stroke(color=CORAL), seg2.animate.set_stroke(color=CORAL), run_time=.35)

        # ---------------- b4: put it between them: side, angle, side: one triangle ----------------
        Xs = on_base(6)
        seg_s = Line(V, Xs, color=CORAL, stroke_width=14)
        l6s = side_label(V, Xs, '6', CORAL, 70, .38, flip=True)
        self.at(w('b4', 'put') - .05)
        self.play(FadeOut(VGroup(tri1, tri2, dot1, dot2, l6a, l6b, seg1)), ReplacementTransform(seg2, seg_s), run_time=.7, rate_func=smooth)
        self.play(FadeIn(l6s), run_time=.25)
        join = Line(T, Xs, color=INK, stroke_width=10)
        tri_s = Polygon(V, T, Xs, stroke_width=0, fill_color=TEAL, fill_opacity=.4)
        nc = two('no choice', 'left', INK, TEAL, 104, 116)
        self.at(w('b4', 'choice') - .1)
        self.play(swap(ct, nc), Create(join), run_time=.45)
        self.add(tri_s); self.bring_to_front(fig, seg_s, join, pivot, l10, l30, l6s)
        self.play(FadeIn(tri_s), run_time=.3)
        sas = two('side, angle, side:', 'one triangle', INK, TEAL, 100, 116)
        self.at(w('b4', 'side') - .05)
        self.play(swap(nc, sas), Indicate(seg_s, color=CORAL, scale_factor=1.0), run_time=.4)
        self.at(w('b4', 'angle') - .1)
        self.play(Indicate(ang30, color=CORAL, scale_factor=1.25), run_time=.4)
        self.at(w('b4', 'side', 2) - .1)
        self.play(Indicate(side10, color=INK, scale_factor=1.0), run_time=.4)

        # ---------------- r1/b5: the exception: right angle, hypotenuse, side ----------------
        ssa_all = VGroup(fig, seg_s, join, tri_s, pivot, l10, l30, l6s)
        ra_h = fit(VGroup(head('a right angle', 104), tex('?', 116, CORAL)).arrange(RIGHT, buff=.2))
        self.at(LINE['r1']['start'] - .05)
        self.play(FadeOut(ssa_all), swap(sas, ra_h), run_time=.45)
        arm2 = Line(V2, Y2 + RT * .7, color=INK, stroke_width=8)
        ext2 = DashedLine(V2, Y1 - RT * .6, color=INK, stroke_width=5, dash_length=.14).set_opacity(.45)
        up2 = Line(V2, T2, color=INK, stroke_width=14)
        rm = corner_mark(V2, T2, Y2, s=.42, color=CORAL, w_=8)
        l10b = side_label(V2, T2, '10', INK, 70, .38)
        piv2 = Dot(T2, radius=.15, color=CORAL).set_stroke(INK, 3)
        self.play(FadeIn(VGroup(arm2, ext2, up2, l10b, piv2)), Create(rm), run_time=.5)
        ph2 = ValueTracker(225.)
        hyp = always_redraw(lambda: Line(T2, polar(T2, 12 * S2, ph2.get_value()), color=CORAL, stroke_width=14))
        trace2 = always_redraw(lambda: DashedVMobject(Arc(radius=12 * S2, start_angle=np.radians(225), angle=np.radians(max(.5, ph2.get_value() - 225)),
                                                          arc_center=T2, color=CORAL, stroke_width=6), num_dashes=max(2, int((ph2.get_value() - 225) / 4))))
        self.at(w('b5', 'swing') - .05)
        self.add(trace2, hyp); self.bring_to_front(piv2)
        lh = fit(VGroup(head('longest side', 104), tex('12', 120, CORAL)).arrange(RIGHT, buff=.3))
        self.play(swap(ra_h, lh), FadeIn(hyp), run_time=.4)
        PHY1 = np.degrees(np.arctan2(*(Y1 - T2)[1::-1])) % 360
        PHY2 = np.degrees(np.arctan2(*(Y2 - T2)[1::-1])) % 360
        self.play(ph2.animate.set_value(PHY1), run_time=self.left(w('b5', 'top') + .1), rate_func=smooth)
        miss = VGroup(Line(Y1 + UL * .2, Y1 + DR * .2, color=CORAL, stroke_width=8), Line(Y1 + UR * .2, Y1 + DL * .2, color=CORAL, stroke_width=8))
        self.play(FadeIn(miss, scale=1.6), run_time=.25)
        on = two('reaches the arm', 'only once', INK, TEAL, 100, 116)
        self.at(w('b5', 'reaches') - .05)
        self.play(swap(lh, on), ph2.animate.set_value(PHY2), run_time=self.left(w('b5', 'only') - .02), rate_func=smooth)
        tri_r = Polygon(V2, T2, Y2, stroke_width=0, fill_color=GOLD, fill_opacity=.35)
        dotY = Dot(Y2, radius=.15, color=GOLD).set_stroke(INK, 3)
        self.add(tri_r); self.bring_to_front(arm2, up2, hyp, piv2, rm, l10b)
        self.play(FadeIn(tri_r), FadeIn(dotY, scale=2), Flash(Y2, color=GOLD, line_length=.25, flash_radius=.45), run_time=.35)
        lab12 = side_label(T2, Y2, '12', CORAL, 70, .4)
        self.play(FadeIn(lab12), FadeOut(trace2), run_time=.3)
        rhs = fit(VGroup(head('right angle,', 100), head('hypotenuse, side:', 100), head('works', 116, TEAL)).arrange(DOWN, buff=.08), y=4.72)
        assert rhs.get_bottom()[1] > T2[1] + .25 and rhs.get_top()[1] < 6.1      # clear of the figure and the top safe edge
        self.at(w('b5', 'right') - .05)
        self.play(swap(on, rhs), run_time=.4)
        self.play(delta.smile(), run_time=.3)

        # ---------------- CTA, then loop back to frame 0 ----------------
        self.at(LINE['cta']['start'])
        self.play(delta.arm_to(delta.get_top() + UP * .7 + RIGHT * .3), delta.smile(), run_time=.2)
        self.play(delta.arm_rest(), run_time=.2)
        rhs_all = VGroup(arm2, ext2, up2, rm, l10b, piv2, tri_r, dotY, lab12, miss)
        self.remove(hyp); hyp_s = Line(T2, Y2, color=CORAL, stroke_width=14); self.add(hyp_s)
        self.play(FadeOut(VGroup(rhs_all, hyp_s)), run_time=.35)
        ph.set_value(PH0); sw_op.set_value(0.)
        h0e = two('same two sides,', 'same angle', INK, INK, 104, 104)
        self.play(FadeIn(fig), FadeIn(pivot), sw_op.animate.set_value(1.), Succession(FadeOut(rhs, run_time=.15), FadeIn(h0e, run_time=.25)),
                  run_time=max(.45, TOTAL - self.t - .02), rate_func=smooth)
        (HERE / 'audio' / 'sfx_events.json').write_text(json.dumps({'events': [], 'drift': self.drift, 'end': self.t}))

    @property
    def t(self): return self.renderer.time

    def left(self, t): return max(.25, t - self.t)

    def at(self, t):
        dt = t - self.renderer.time
        if dt > 1e-3: self.wait(dt)
        elif dt < -.06: self.drift.append((round(t, 3), round(-dt, 3)))
