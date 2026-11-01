"""Two tangents from one point are always equal (Euclid-series / Thales workflow; follow-up to the tangent Short).

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py TwoTangentsShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py TwoTangentsShort

House formula: claim seen on frame 0 (a point moves around outside the circle; its two tangents carry tick marks and
live lengths that always agree); one big object; serif MathTex headlines; one-move proof (radii make 90 degrees, the
line to the centre is a shared long side, fold along it: one right triangle lands exactly on the other); numbers
(radius 3, distance 5: both 4); a first-person line; the honest limit (slide the point onto the circle: both shrink
to nothing together); a loop. Geometry is exact; every path stays inside the safe box (tools/verify_geometry.py).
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
K = .767; O = np.array([-1.3, 1.2, 0.]); RU = 3.         # radius 3 units
RHO0, A0 = 5.4, 15.                                       # frame-0 point


def w(lid, word, nth=1):
    """Start time of the nth word in line lid matching `word`; exact matches win over prefix matches."""
    clean = [(wd.lower().strip(".,?!:'"), t) for wd, t in WT[lid]]
    hits = [t for wd, t in clean if wd == word.lower()] or [t for wd, t in clean if wd.startswith(word.lower())]
    if len(hits) < nth: raise KeyError((lid, word, nth))
    return hits[nth - 1]


def unit(v): return v / np.linalg.norm(v)
def U(a): return np.array([np.cos(np.radians(a)), np.sin(np.radians(a)), 0.])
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
def corner_mark(V, X, Y, s=.34, color=YELLOW, w_=8):
    a_, b_ = unit(X - V) * s, unit(Y - V) * s
    return VMobject(stroke_color=color, stroke_width=w_).set_points_as_corners([V + a_, V + a_ + b_, V + b_])


def pts(rho, a):
    E = O + K * rho * U(a); b = np.degrees(np.arccos(min(1., RU / rho)))
    return E, O + K * RU * U(a + b), O + K * RU * U(a - b)


def label_pos(E, T, off=.48):
    d = T - E; L = np.linalg.norm(d)
    if L < 1e-9: return E
    n = np.array([-d[1], d[0], 0]) / L; m = (E + T) / 2
    return m + off * (n if n @ (m - O) > 0 else -n)


def fmt(L):
    return f'{L:.0f}' if abs(L - round(L)) < 5e-4 else f'{L:.1f}'


class TwoTangentsShort(Scene):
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

        circ = Circle(radius=K * RU, color=INK, stroke_width=10).move_to(O)
        odot = Dot(O, radius=.11, color=INK)
        rho, al, lab_op = ValueTracker(RHO0), ValueTracker(A0), ValueTracker(1.)
        def rig():
            E, T1, T2 = pts(rho.get_value(), al.get_value()); g = VGroup()
            for T in (T1, T2):
                L = np.linalg.norm(T - E)
                if L > 1e-3:
                    g.add(Line(E, T, color=INK, stroke_width=11))
                    m = (E + T) / 2; n = np.array([-(T - E)[1], (T - E)[0], 0]) / L
                    if L > .45: g.add(Line(m - n * .17, m + n * .17, color=CORAL, stroke_width=8))
                g.add(Dot(T, radius=.12, color=TEAL).set_stroke(INK, 3))
                op = lab_op.get_value() * np.clip((L / K - .4) / .8, 0, 1)   # tiny tangents: the label fades instead of piling up
                if op > .01:
                    g.add(tex(fmt(L / K), 66, INK).move_to(label_pos(E, T)).set_opacity(op))
            g.add(Dot(E, radius=.16, color=CORAL).set_stroke(INK, 3))
            return g
        fig = always_redraw(rig)
        h0 = two('both tangents:', 'always equal', INK, CORAL, 104, 120)
        self.add(floor, delta, circ, odot, fig, h0)

        # ---------------- HOOK (h1): the point moves; the two lengths always agree ----------------
        self.play(rho.animate.set_value(6.0), al.animate.set_value(-28.), run_time=w('h1', 'draw') - .05, rate_func=smooth)
        self.play(rho.animate.set_value(4.5), al.animate.set_value(40.), run_time=self.left(w('h1', "they're") - .05), rate_func=smooth)
        self.play(rho.animate.set_value(5.), al.animate.set_value(-30.), run_time=self.left(w('h1', 'same') - .05), rate_func=smooth)
        E, T1, T2 = pts(5., -30.)
        self.play(Flash(label_pos(E, T1), color=CORAL, line_length=.2, flash_radius=.45),
                  Flash(label_pos(E, T2), color=CORAL, line_length=.2, flash_radius=.45), run_time=.5)

        # ---------------- l1: first-person line ----------------
        l1 = two("I didn't believe it,", 'until I saw why', INK, CORAL, 100, 108)
        self.at(LINE['l1']['start'] - .05)
        self.play(swap(h0, l1), run_time=.36)
        self.at(w('l1', 'believe') - .05)
        self.play(delta.arm_to(delta.get_top() + UP * .6 + RIGHT * .15), delta.surprised(), run_time=.25)
        self.play(delta.arm_rest(), run_time=.25)

        # ---------------- b1: radii to the touching points: both 90 (the tangent rule) ----------------
        why = fit(head("here's why", 112))
        self.at(LINE['b1']['start'] - .05)
        self.play(swap(l1, why), run_time=.36)
        r1 = Line(O, T1, color=TEAL, stroke_width=10); r2 = Line(O, T2, color=TEAL, stroke_width=10)
        self.at(w('b1', 'join') - .05)
        self.play(Create(r1), Create(r2), run_time=.7)
        self.bring_to_front(fig)
        m1, m2 = corner_mark(T1, O, E), corner_mark(T2, O, E)
        n90 = fit(VGroup(head('both', 108), tex(r'90^\circ', 124, TEAL)).arrange(RIGHT, buff=.3))
        self.at(w('b1', 'ninety') - .1)
        self.play(swap(why, n90, 'scale'), Create(m1), Create(m2), run_time=.45)
        tr = two("that's the", 'tangent rule', INK, TEAL, 104, 116)
        self.at(w('b1', "that's") - .05)
        self.play(swap(n90, tr), run_time=.36)

        # ---------------- b2: join the point to the centre: two right triangles, same long side ----------------
        oe = Line(O, E, color=GOLD, stroke_width=12)
        self.at(w('b2', 'join') - .05)
        self.play(Create(oe), run_time=.6)
        self.bring_to_front(fig)
        t1 = Polygon(O, T1, E, stroke_width=0, fill_color=TEAL, fill_opacity=.32)
        t2 = Polygon(O, T2, E, stroke_width=0, fill_color=GOLD, fill_opacity=.28)
        rt = two('two right', 'triangles', INK, TEAL, 104, 120)
        self.at(w('b2', 'two') - .05)
        self.play(swap(tr, rt), FadeIn(t1), FadeIn(t2), run_time=.45)
        self.bring_to_front(r1, r2, oe, m1, m2, fig)
        ls = two('same', 'long side', INK, GOLD, 104, 120)
        self.at(w('b2', 'sharing') - .05)
        self.play(swap(rt, ls), Indicate(oe, color=GOLD, scale_factor=1.0), run_time=.5)

        # ---------------- b3: fold along that line: one triangle lands exactly on the other ----------------
        fd = fit(head('fold it', 116, TEAL))
        self.at(LINE['b3']['start'] - .05)
        self.play(swap(ls, fd, 'scale'), run_time=.36)
        flap = VGroup(Polygon(O, T1, E, stroke_color=TEAL, stroke_width=6, fill_color=TEAL, fill_opacity=.55))
        self.add(flap); self.bring_to_front(oe, fig)
        self.at(w('b3', 'along') - .05)
        self.play(Rotate(flap, PI, axis=unit(E - O), about_point=O), run_time=self.left(w('b3', 'lands') - .1), rate_func=smooth)
        ex = two('lands', 'exactly', INK, TEAL, 104, 124)
        self.play(swap(fd, ex, 'scale'), Flash(T2, color=TEAL, line_length=.25, flash_radius=.5), run_time=.4)
        self.at(w('b3', 'other') - .05)
        self.play(FadeOut(flap), run_time=.4)

        # ---------------- b4: same long side, same radius, so the tangents match. 3, 5: both 4 ----------------
        ss = two('same long side,', 'same radius', GOLD, TEAL, 104, 108); ssa, ssb = ss
        self.at(LINE['b4']['start'] - .05)
        self.play(Succession(FadeOut(ex, shift=UP * .3, run_time=.14), FadeIn(ssa, shift=UP * .3, run_time=.22)),
                  Indicate(oe, color=GOLD, scale_factor=1.0), run_time=.5)
        self.at(w('b4', 'radius') - .05)
        self.play(FadeIn(ssb, shift=UP * .3), Indicate(r1, color=TEAL, scale_factor=1.0),
                  Indicate(r2, color=TEAL, scale_factor=1.0), run_time=.5)
        mt = two('so the tangents', 'must match', INK, CORAL, 104, 116)
        self.at(w('b4', 'tangents') - .05)
        self.play(swap(ss, mt), run_time=.36)
        def off_side(A, B, away, d):
            n = unit(np.array([-(B - A)[1], (B - A)[0], 0]))
            return (A + B) / 2 + d * (n if n @ ((A + B) / 2 - away) > 0 else -n)
        l3 = tex('3', 70, TEAL).move_to(off_side(O, T1, E, .36))           # outside the teal triangle
        l5 = tex('5', 72, INK).move_to((O + E) / 2 - unit(E - O) * .45)         # inside the circle, clear of the arc
        l5 = VGroup(SurroundingRectangle(l5, color=GOLD, buff=.09, stroke_width=5).set_fill(BG, 1), l5)   # on the shared side
        self.at(w('b4', 'radius', 2) - .05)
        self.play(FadeIn(l3, scale=1.4), Indicate(r1, color=TEAL, scale_factor=1.0), run_time=.4)
        self.at(w('b4', 'distance') - .05)
        self.play(FadeIn(l5, scale=1.4), Indicate(oe, color=GOLD, scale_factor=1.0), run_time=.4)
        b4n = fit(VGroup(head('both', 108), tex('4', 124, CORAL)).arrange(RIGHT, buff=.3))
        self.at(w('b4', 'are') - .05)                                        # the 4 lands on "four"
        self.play(swap(mt, b4n, 'scale'), Flash(label_pos(E, T1), color=CORAL, line_length=.2, flash_radius=.45),
                  Flash(label_pos(E, T2), color=CORAL, line_length=.2, flash_radius=.45), run_time=.5)
        self.play(delta.smile(), run_time=.3)

        # ---------------- r1: slide the point onto the circle: both shrink to nothing together ----------------
        sh = two('both shrink', 'together', INK, CORAL, 104, 120)
        self.at(LINE['r1']['start'] - .05)
        self.play(swap(b4n, sh), FadeOut(VGroup(r1, r2, m1, m2, oe, t1, t2, l3, l5)), run_time=.45)
        self.play(rho.animate.set_value(RU), run_time=self.left(w('r1', 'together') + .25), rate_func=smooth)
        self.play(Flash(pts(RU, -30.)[0], color=CORAL, line_length=.25, flash_radius=.5), run_time=.4)

        # ---------------- CTA, then loop back to frame 0 ----------------
        self.at(LINE['cta']['start'])
        self.play(delta.arm_to(delta.get_top() + UP * .7 + RIGHT * .3), delta.smile(), run_time=.2)
        self.play(delta.arm_rest(), run_time=.2)
        h0e = two('both tangents:', 'always equal', INK, CORAL, 104, 120)
        self.play(rho.animate.set_value(RHO0), al.animate.set_value(A0), Succession(FadeOut(sh, run_time=.15), FadeIn(h0e, run_time=.25)),
                  run_time=max(.45, TOTAL - self.t - .02), rate_func=smooth)
        (HERE / 'audio' / 'sfx_events.json').write_text(json.dumps({'events': [], 'drift': self.drift, 'end': self.t}))

    @property
    def t(self): return self.renderer.time

    def left(self, t): return max(.3, t - self.t)

    def at(self, t):
        dt = t - self.renderer.time
        if dt > 1e-3: self.wait(dt)
        elif dt < -.06: self.drift.append((round(t, 3), round(-dt, 3)))
