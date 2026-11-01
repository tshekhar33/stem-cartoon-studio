"""The alternate segment theorem (Euclid-series / Thales workflow; uses the Thales and tangent Shorts).

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py AltSegmentShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py AltSegmentShort

House formula: claim seen on frame 0 (a point on the far arc sees the chord at a locked 50 degrees; it slides down to the
touching point and its triangle collapses onto the tangent, still 50); one big object; serif MathTex headlines; one-move
proof (the diameter from the touching point: Thales gives 90 at A, the tangent rule gives 90 at T, and the chord splits
that 90 into 50 + 40, so both 50s are 90 - 40); a first-person line; the honest limit (the near side sees 130); a loop.
Geometry is exact; every path stays inside the safe box (tools/verify_geometry.py).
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
O = np.array([-.4, 1.25, 0.]); RS = 2.45
FT, FA, FT2, F0 = 270., 370., 90., 150.          # touching point, chord end, far end of the diameter, frame-0 point
TAN = np.array([1., 0., 0.])                    # the tangent ray at T on A's side
XL, XR, YB = -3.9, 3.1, -1.75                   # tangent ends; box bottom


def w(lid, word, nth=1):
    """Start time of the nth word in line lid matching `word`; exact matches win over prefix matches."""
    clean = [(wd.lower().strip(".,?!:'"), t) for wd, t in WT[lid]]
    hits = [t for wd, t in clean if wd == word.lower()] or [t for wd, t in clean if wd.startswith(word.lower())]
    if len(hits) < nth: raise KeyError((lid, word, nth))
    return hits[nth - 1]


def unit(v): return v / np.linalg.norm(v)
def U(f): return np.array([np.cos(np.radians(f)), np.sin(np.radians(f)), 0.])
def P(f): return O + RS * U(f)
T, A, T2 = P(FT), P(FA), P(FT2)
def tex(s, size=72, color=INK): return MathTex(s, font_size=size, color=color)
def head(s, size=100, color=INK): return MathTex(r'\text{' + s + '}', font_size=size, color=color)
def fit(m, wd=7.0, y=HY):
    if m.width > wd: m.scale_to_fit_width(wd)
    return m.move_to([CX, y, 0])
def two(a, b, ca=INK, cb=CORAL, sa=104, sb=116): return fit(VGroup(head(a, sa, ca), head(b, sb, cb)).arrange(DOWN, buff=.1))
def two_deg(a, deg, ca=INK, cb=CORAL, sa=104, sb=124, pre=''):
    """Two lines; the second is an optional word plus a degree value in MathTex (never a unicode degree inside \\text)."""
    l2 = tex(deg + r'^\circ', sb, cb)
    if pre: l2 = VGroup(head(pre, sb - 8, cb), l2).arrange(RIGHT, buff=.25)
    return fit(VGroup(head(a, sa, ca), l2).arrange(DOWN, buff=.1))
def swap(old, new, mode='shift'):
    if mode == 'scale' and new.width * 1.35 > 6.9: mode = 'shift'
    kw = dict(shift=UP * .3) if mode == 'shift' else dict(scale=1.35)
    return Succession(FadeOut(old, shift=UP * .3, run_time=.14), FadeIn(new, run_time=.22, **kw))
def corner_mark(V, X, Y, s=.34, color=YELLOW, w_=8):
    a_, b_ = unit(X - V) * s, unit(Y - V) * s
    return VMobject(stroke_color=color, stroke_width=w_).set_points_as_corners([V + a_, V + a_ + b_, V + b_])


def angd(a, b): return np.degrees(np.arccos(np.clip(a @ b / np.linalg.norm(a) / np.linalg.norm(b), -1, 1)))


def angle_mark(V, d1, d2, color, txt=None, r=.62, lab=None, size=70, ri=0.):
    """Filled wedge (a ring segment when ri > 0) with a bold rim between directions d1 and d2 at V, plus an optional
    label: on the bisector, 0.486 / sin(half angle) out (1.15 for 50 degrees), unless lab is given."""
    a1, a2 = np.arctan2(d1[1], d1[0]), np.arctan2(d2[1], d2[0]); diff = (a2 - a1 + PI) % TAU - PI
    arc = lambda rr: [V + rr * np.array([np.cos(a1 + s * diff), np.sin(a1 + s * diff), 0]) for s in np.linspace(0, 1, 20)]
    rim = arc(r); inner = arc(ri)[::-1] if ri > 0 else [V]
    g = VGroup(Polygon(*inner, *rim, stroke_width=0, fill_color=color, fill_opacity=.45), VMobject(stroke_color=color, stroke_width=9).set_points_as_corners(rim))
    if txt is not None:
        if lab is None:
            th = np.radians(angd(d1, d2)); lab = V + np.clip(.486 / np.sin(th / 2), .8, 1.4) * unit(unit(d1) + unit(d2))
        g.add(tex(txt + r'^\circ', size, color).move_to(lab))
    return g


class AltSegmentShort(Scene):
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

        circ = Circle(radius=RS, color=INK, stroke_width=10).move_to(O)
        tan_op = ValueTracker(.28)
        tangent = always_redraw(lambda: Line([XL, T[1], 0], [XR, T[1], 0], color=INK, stroke_width=10).set_stroke(opacity=tan_op.get_value()))
        chord = Line(T, A, color=INK, stroke_width=10)
        dots = VGroup(Dot(T, radius=.14, color=TEAL).set_stroke(INK, 3), Dot(A, radius=.12, color=INK))
        fp = ValueTracker(F0); ext = ValueTracker(1.)               # ext: opacity of the line P-T continued past T (hook and loop)

        def rig():
            Pp = P(fp.get_value()); d1 = T - Pp; g = VGroup()
            at_t = np.linalg.norm(d1) < 1e-3
            if at_t: d1 = TAN
            if not at_t:
                g.add(Polygon(Pp, T, A, stroke_width=0, fill_color=CORAL, fill_opacity=.13))
                g.add(Line(Pp, T, color=INK, stroke_width=9), Line(Pp, A, color=INK, stroke_width=9))
            if ext.get_value() > .01:                                  # the line through P and T, continued past T
                dd = unit(d1); s = min((XR - T[0]) / dd[0] if dd[0] > 1e-6 else 99, (YB + .05 - T[1]) / dd[1] if dd[1] < -1e-6 else 99)
                g.add(Line(T, T + s * dd, color=INK, stroke_width=9).set_stroke(opacity=ext.get_value()))
            g.add(angle_mark(Pp, d1, A - Pp, CORAL, f'{round(angd(d1, A - Pp))}'))
            g.add(Dot(Pp, radius=.15, color=CORAL).set_stroke(INK, 3))
            return g

        fig = always_redraw(rig)
        h0 = two_deg('this angle:', '50', pre='always')
        self.add(floor, delta, tangent, circ, chord, fig, dots, h0)

        def flash(p, color=CORAL, r=.5): return Flash(p, color=color, line_length=.18, flash_radius=r)
        def p_label():
            Pp = P(fp.get_value()); d1 = T - Pp
            return angle_mark(Pp, d1 if np.linalg.norm(d1) > 1e-3 else TAN, A - Pp, CORAL, '50')[2].get_center()

        # ---------------- HOOK (h1): the point slides down the far arc; 50 stays 50; the triangle collapses onto the tangent ----------------
        self.play(fp.animate.set_value(205.), run_time=w('h1', 'even') - .05, rate_func=smooth)
        self.play(fp.animate.set_value(FT), tan_op.animate.set_value(1.), run_time=self.left(w('h1', 'tangent') + .1), rate_func=smooth)
        h1b = two_deg('even on the tangent:', '50', pre='still')
        self.play(swap(h0, h1b), flash(p_label()), run_time=.45)

        # ---------------- l1: name it; first-person line ----------------
        nm = two('the alternate', 'segment theorem', INK, TEAL, 104, 112)
        tmark = angle_mark(T, TAN, A - T, CORAL, '50')                     # the tangent-chord angle stays behind at T
        self.at(LINE['l1']['start'] - .05)
        self.add(tmark); self.bring_to_front(fig, dots)
        self.play(swap(h1b, nm), run_time=.36)
        self.play(fp.animate.set_value(205.), ext.animate.set_value(0.), run_time=self.left(w('l1', 'hated') - .1), rate_func=smooth)
        hate = two('I hated it,', 'until I saw why', INK, CORAL, 104, 108)
        self.at(w('l1', 'hated') - .05)
        self.play(swap(nm, hate), delta.arm_to(delta.get_top() + UP * .6 + RIGHT * .15), delta.surprised(), run_time=.36)
        self.play(delta.arm_rest(), run_time=.25)

        # ---------------- b1: the diameter from T; slide the point to its far end: still 50 ----------------
        why = fit(head("here's why", 112))
        self.at(LINE['b1']['start'] - .05)
        self.play(swap(hate, why), run_time=.36)
        diam = Line(T, T2, color=GOLD, stroke_width=10); odot = Dot(O, radius=.1, color=INK)
        dm = two('draw the diameter', 'from the touching point', INK, GOLD, 100, 96)
        self.at(w('b1', 'diameter') - .05)
        self.play(swap(why, dm), Create(diam), FadeIn(odot), run_time=.6)
        self.bring_to_front(fig, dots)
        self.at(w('b1', 'slide') - .05)
        self.play(fp.animate.set_value(FT2), run_time=self.left(w('b1', 'still') - .05), rate_func=smooth)
        st = two_deg('at the far end:', '50', pre='still')
        self.play(swap(dm, st), flash(p_label()), run_time=.45)

        # ---------------- b2: Thales: 90 at A; tangent rule: 90 at T ----------------
        amark = corner_mark(A, T, T2)
        th = two_deg('Thales:', '90', INK, TEAL, 108, 124, pre='this corner is')
        self.at(w('b2', 'thales') - .05)
        self.play(swap(st, th), Create(amark), flash(A, YELLOW, .45), run_time=.5)
        tsq = corner_mark(T, T + TAN, T2, s=.3)
        tring = angle_mark(T, TAN, A - T, CORAL, '50', ri=.45)
        tr = two_deg('the tangent rule:', '90', INK, TEAL, 104, 124, pre='also')
        self.at(w('b2', 'tangent') - .05)
        self.play(swap(th, tr), Transform(tmark, tring), Create(tsq), run_time=.6)
        self.at(w('b2', 'meets') - .05)
        self.play(Indicate(diam, color=GOLD, scale_factor=1.0), flash(T, YELLOW, .45), run_time=.5)
        self.at(w('b2', 'ninety', 2) - .05)
        self.play(Indicate(tsq, color=YELLOW, scale_factor=1.6), run_time=.5)

        # ---------------- b3: both 50s are 90 - 40: they have to match ----------------
        self.at(w('b3', 'both') - .05)
        self.play(flash(tmark[2].get_center()), flash(p_label()), run_time=.45)
        eq = fit(tex(r'90^\circ - 40^\circ = 50^\circ', 120))
        self.at(w('b3', 'ninety') - .05)
        self.play(swap(tr, eq, 'scale'), run_time=.36)
        g40 = angle_mark(T, A - T, T2 - T, GOLD, '40', lab=T + 1.3 * U(68), size=66, ri=.45)
        self.at(w('b3', 'forty') - .05)
        self.play(FadeIn(g40, scale=1.3), Indicate(diam, color=GOLD, scale_factor=1.0), run_time=.5)
        self.bring_to_front(chord, tsq, fig, dots)
        mt = two('so they', 'have to match', INK, CORAL)
        self.at(w('b3', 'match') - .05)
        self.play(swap(eq, mt), flash(tmark[2].get_center()), flash(p_label()), delta.smile(), run_time=.5)

        # ---------------- r1: the honest limit: the near side sees 130 ----------------
        Q = P(320.)
        qg = VGroup(Polygon(Q, T, A, stroke_width=0, fill_color=CORAL, fill_opacity=.13),
                    Line(Q, T, color=INK, stroke_width=9), Line(Q, A, color=INK, stroke_width=9),
                    angle_mark(Q, T - Q, A - Q, CORAL, r=.5),
                    Dot(Q, radius=.15, color=CORAL).set_stroke(INK, 3))
        self.at(LINE['r1']['start'] - .05)
        self.play(FadeOut(VGroup(tsq, g40, amark, diam, odot)), run_time=.4)
        nr = two_deg('near side:', '130', INK, CORAL)
        self.at(w('r1', 'near') - .05)
        self.play(swap(mt, nr), FadeIn(qg), run_time=.5)
        self.bring_to_front(dots)
        self.at(w('r1', 'one', 2) - .05)
        self.play(Indicate(qg[3], color=CORAL, scale_factor=1.35), run_time=.45)
        far = Polygon(*[P(f) for f in np.linspace(10, 270, 80)], stroke_width=0, fill_color=TEAL, fill_opacity=.13)
        opp = two('so it\'s the', 'opposite segment', INK, TEAL)
        self.at(w('r1', 'opposite') - .05)
        self.add(far); self.bring_to_front(tangent, circ, chord, tmark, fig, dots)
        self.play(swap(nr, opp), FadeOut(qg), far.animate.set_fill(opacity=.2), fp.animate.set_value(200.),
                  run_time=self.left(LINE['r1']['end'] + .25), rate_func=smooth)

        # ---------------- CTA, then loop back to frame 0 ----------------
        self.at(LINE['cta']['start'])
        self.play(delta.arm_to(delta.get_top() + UP * .7 + RIGHT * .3), delta.smile(), run_time=.2)
        self.play(delta.arm_rest(), run_time=.2)
        h0e = two_deg('this angle:', '50', pre='always')
        self.play(fp.animate.set_value(F0), ext.animate.set_value(1.), tan_op.animate.set_value(.28), FadeOut(VGroup(far, tmark)),
                  Succession(FadeOut(opp, run_time=.15), FadeIn(h0e, run_time=.25)), run_time=max(.45, TOTAL - self.t - .02), rate_func=smooth)
        (HERE / 'audio' / 'sfx_events.json').write_text(json.dumps({'events': [], 'drift': self.drift, 'end': self.t}))

    @property
    def t(self): return self.renderer.time

    def left(self, t): return max(.3, t - self.t)

    def at(self, t):
        dt = t - self.renderer.time
        if dt > 1e-3: self.wait(dt)
        elif dt < -.06: self.drift.append((round(t, 3), round(-dt, 3)))
