"""A tangent meets the radius at 90 degrees (Euclid-series / Thales workflow; "Always 90" for lines).

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py TangentShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py TangentShort

House formula: a claim seen by frame 0 (a straight line rolls around the circle; where it touches, the radius meets it
at a locked 90); one big object (circle, tangent, radius); serif MathTex headlines; one-move proof (walk along the
tangent with a string to the centre: everywhere else is outside the circle, so the touching point is the closest, and
the shortest path to a line is the perpendicular: a slant is the long side of a right triangle); a first-person line;
the converse (square off the end of a radius: a tangent); a loop. Tangents are clipped to the Shorts safe box
(tools/verify_geometry.py).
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
O = np.array([CX, .95, 0.]); R = 2.55
BOX = (-3.95, 3.15, -1.75, 4.05)
PH0 = 125.


def w(lid, word, nth=1):
    """Start time of the nth word in line lid matching `word`; exact matches win over prefix matches."""
    clean = [(wd.lower().strip(".,?!:'"), t) for wd, t in WT[lid]]
    hits = [t for wd, t in clean if wd == word.lower()] or [t for wd, t in clean if wd.startswith(word.lower())]
    if len(hits) < nth: raise KeyError((lid, word, nth))
    return hits[nth - 1]


def unit(v): return v / np.linalg.norm(v)
def U(f): return np.array([np.cos(np.radians(f)), np.sin(np.radians(f)), 0.])
def Tdir(f): return np.array([-np.sin(np.radians(f)), np.cos(np.radians(f)), 0.])
def tex(s, size=72, color=INK): return MathTex(s, font_size=size, color=color)
def head(s, size=100, color=INK): return MathTex(r'\text{' + s + '}', font_size=size, color=color)
def fit(m, wd=7.0, y=HY):
    if m.width > wd: m.scale_to_fit_width(wd)
    return m.move_to([CX, y, 0])
def two(a, b, ca=INK, cb=CORAL, sa=104, sb=116): return fit(VGroup(head(a, sa, ca), head(b, sb, cb)).arrange(DOWN, buff=.1))
def two90(a, b, ca=INK, cb=CORAL, sa=104, sb=120):
    """Two lines whose second line ends in 90 degrees (MathTex \\circ, not a unicode degree sign inside \\text)."""
    l2 = VGroup(head(b, sb, cb), tex(r'90^\circ', sb + 4, cb)).arrange(RIGHT, buff=.25) if b else tex(r'90^\circ', sb + 4, cb)
    return fit(VGroup(head(a, sa, ca), l2).arrange(DOWN, buff=.1))
def swap(old, new, mode='shift'):
    if mode == 'scale' and new.width * 1.35 > 6.9: mode = 'shift'
    kw = dict(shift=UP * .3) if mode == 'shift' else dict(scale=1.35)
    return Succession(FadeOut(old, shift=UP * .3, run_time=.14), FadeIn(new, run_time=.22, **kw))
def corner_mark(V, X, Y, s=.36, color=YELLOW, w_=8, op=1.):
    a_, b_ = unit(X - V) * s, unit(Y - V) * s
    return VMobject(stroke_color=color, stroke_width=w_, stroke_opacity=op).set_points_as_corners([V + a_, V + a_ + b_, V + b_])


def clip(P, d):
    """The part of the line P + s d inside BOX (Liang-Barsky)."""
    lo, hi = -1e9, 1e9
    for p, q in ((-d[0], P[0] - BOX[0]), (d[0], BOX[1] - P[0]), (-d[1], P[1] - BOX[2]), (d[1], BOX[3] - P[1])):
        if abs(p) < 1e-12: continue
        r = q / p
        if p < 0: lo = max(lo, r)
        else: hi = min(hi, r)
    return P + lo * d, P + hi * d


class TangentShort(Scene):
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

        circ = Circle(radius=R, color=INK, stroke_width=10).move_to(O)
        odot = Dot(O, radius=.12, color=INK)
        ph = ValueTracker(PH0); tan_op = ValueTracker(1.); rad_op = ValueTracker(1.); mk_op = ValueTracker(1.)
        def rig():
            f = ph.get_value(); P = O + R * U(f); d = Tdir(f); a, b = clip(P, d)
            g = VGroup(Line(a, b, color=INK, stroke_width=12, stroke_opacity=tan_op.get_value()),
                       Line(O, P, color=TEAL, stroke_width=10, stroke_opacity=rad_op.get_value()))
            if mk_op.get_value() > .01:
                g.add(corner_mark(P, O, P + d, .36, YELLOW, 8, mk_op.get_value()))
                g.add(tex(r'90^\circ', 60, INK).move_to(P - U(f) * .78 + d * .62).set_opacity(mk_op.get_value()))
            g.add(Dot(P, radius=.15, color=CORAL, fill_opacity=tan_op.get_value()).set_stroke(INK, 3, tan_op.get_value()))
            return g
        fig = always_redraw(rig)
        h0 = two90('touch a circle:', 'always')
        self.add(floor, delta, circ, odot, fig, h0)

        # ---------------- HOOK (h1): a straight line rolls around the circle; the right angle stays locked ----------------
        self.play(ph.animate.set_value(20.), run_time=1.6, rate_func=smooth)
        self.play(ph.animate.set_value(-40.), run_time=self.left(w('h1', 'ninety') - .1), rate_func=smooth)
        self.play(Flash(O + R * U(-40), color=YELLOW, line_length=.25, flash_radius=.5), run_time=.4)
        self.play(ph.animate.set_value(90.), run_time=self.left(LINE['h2']['start'] - .05), rate_func=smooth)

        # ---------------- h2: a line that only touches is a tangent ----------------
        h2 = two('only touches:', 'a tangent', INK, INK, 104, 120)
        self.play(swap(h0, h2), run_time=.36)
        self.at(w('h2', 'touches') - .05)
        self.play(Flash(O + R * U(90), color=CORAL, line_length=.25, flash_radius=.5), run_time=.4)

        # ---------------- l1: first-person line ----------------
        l1 = two('never asked', 'why', INK, CORAL, 104, 124)
        self.at(LINE['l1']['start'] - .05)
        self.play(swap(h2, l1), run_time=.36)
        self.at(w('l1', 'never') - .05)
        self.play(delta.arm_to(delta.get_top() + UP * .6 + RIGHT * .15), delta.surprised(), run_time=.25)
        self.play(delta.arm_rest(), run_time=.25)

        # ---------------- b1/b2: walk along the tangent with a string to the centre ----------------
        P = O + R * U(90); d = Tdir(90)                # the top tangent: horizontal, walker moves along it
        s = ValueTracker(-2.6); str_op = ValueTracker(0.); wk_op = ValueTracker(0.)
        def walker():
            if wk_op.get_value() < .01: return VGroup()
            W = P + s.get_value() * d; g = VGroup()
            if str_op.get_value() > .01:
                Q = O + R * unit(W - O)
                g.add(Line(O, Q, color=GOLD, stroke_width=10, stroke_opacity=str_op.get_value()))
                if np.linalg.norm(W - Q) > .02: g.add(Line(Q, W, color=CORAL, stroke_width=12, stroke_opacity=str_op.get_value()))
            g.add(Dot(W, radius=.17, color=GOLD, fill_opacity=wk_op.get_value()).set_stroke(INK, 3, wk_op.get_value()))
            return g
        wk = always_redraw(walker)
        why = fit(head("here's why", 112))
        self.at(LINE['b1']['start'] - .05)
        self.play(swap(l1, why), mk_op.animate.set_value(0.), rad_op.animate.set_value(.0), run_time=.4)
        self.add(wk)
        self.at(w('b1', 'walk') - .05)
        wh = two('walk the', 'tangent', INK, GOLD, 104, 120)
        self.play(swap(why, wh), wk_op.animate.set_value(1.), run_time=.4)
        self.play(s.animate.set_value(-1.6), run_time=.9, rate_func=smooth)
        st = two('keep a string', 'to the centre', INK, GOLD, 100, 108)
        self.at(w('b1', 'string') - .05)
        self.play(swap(wh, st), str_op.animate.set_value(1.), run_time=.4)
        self.play(s.animate.set_value(-2.9), run_time=self.left(LINE['b2']['start'] - .05), rate_func=smooth)
        out = two('outside:', 'longer', INK, CORAL, 104, 124)
        self.play(swap(st, out), run_time=.36)
        self.play(s.animate.set_value(2.9), run_time=self.left(w('b2', 'radius') - .1), rate_func=smooth)
        rad_cmp = Line(O, P, color=TEAL, stroke_width=10)
        self.play(FadeIn(rad_cmp), run_time=.3)
        cl = two('touching point:', 'closest', INK, TEAL, 104, 124)
        self.at(w('b2', 'touching') - .05)
        self.play(swap(out, cl), s.animate.set_value(0.), run_time=self.left(w('b2', 'closest') + .1), rate_func=smooth)
        self.play(Flash(P, color=TEAL, line_length=.25, flash_radius=.5), run_time=.4)

        # ---------------- b3: the shortest path to a line is the perpendicular; a slant is the long side ----------------
        sp = two('shortest path:', 'straight down', INK, TEAL, 100, 116)
        self.at(LINE['b3']['start'] - .05)
        self.play(swap(cl, sp), str_op.animate.set_value(0.), wk_op.animate.set_value(0.), run_time=.4)
        self.remove(wk)
        fan = VGroup(*[DashedLine(O, P + k * d, color=GOLD, stroke_width=6, dash_length=.12) for k in (-2.8, -1.5, 1.5, 2.8)])
        self.at(w('b3', 'path') - .05)
        self.play(LaggedStart(*[Create(x) for x in fan], lag_ratio=.15), run_time=.8)
        self.at(w('b3', 'ninety') - .1)
        mk = corner_mark(P, O, P + d, .36, YELLOW, 8)
        n90 = tex(r'90^\circ', 60).move_to(P - U(90) * .78 + d * .62)
        self.play(Create(mk), FadeIn(n90, scale=1.3), Indicate(rad_cmp, color=TEAL, scale_factor=1.0), run_time=.5)
        W = P + 2.2 * d
        slant = Line(O, W, color=GOLD, stroke_width=12); leg = Line(P, W, color=INK, stroke_width=14)
        tri = Polygon(O, P, W, stroke_width=0, fill_color=GOLD, fill_opacity=.22)
        ls = two('any slant:', 'the long side', INK, GOLD, 100, 116)
        self.at(w('b3', 'any') - .05)
        self.play(swap(sp, ls), FadeOut(fan), FadeIn(tri), Create(slant), run_time=.5)
        self.add(Dot(W, radius=.15, color=GOLD).set_stroke(INK, 3))
        self.at(w('b3', 'long') - .05)
        self.play(Indicate(slant, color=GOLD, scale_factor=1.0), run_time=.5)
        self.at(w('b3', 'triangle') - .1)
        self.play(Indicate(tri, color=GOLD, scale_factor=1.0), run_time=.5)

        # ---------------- b4: so the radius meets the tangent at 90, every time ----------------
        rt = two90('the radius meets it', 'at', INK, CORAL, 104, 120)
        self.at(LINE['b4']['start'] - .05)
        leftovers = [m for m in self.mobjects if isinstance(m, Dot) and m is not odot]
        self.play(swap(ls, rt), FadeOut(VGroup(tri, slant, mk, n90, rad_cmp, *leftovers)), rad_op.animate.set_value(1.), mk_op.animate.set_value(1.), run_time=.45)
        self.play(ph.animate.set_value(210.), run_time=1.3, rate_func=smooth)
        et = two('every', 'time', INK, CORAL, 104, 124)
        self.at(w('b4', 'every') - .05)
        self.play(swap(rt, et, 'scale'), ph.animate.set_value(150.), run_time=self.left(LINE['r1']['start'] - .1), rate_func=smooth)

        # ---------------- r1: backwards: square off the end of a radius, and that line is a tangent ----------------
        bw = two('backwards:', 'square it off', INK, TEAL, 104, 116)
        self.at(LINE['r1']['start'] - .05)
        self.play(swap(et, bw), tan_op.animate.set_value(0.), mk_op.animate.set_value(0.), rad_op.animate.set_value(0.), run_time=.4)
        Q = O + R * U(-35); dq = Tdir(-35)
        rq = Line(O, Q, color=TEAL, stroke_width=10)
        self.play(Create(rq), run_time=.6)
        self.at(w('r1', 'square') - .05)
        mkq = corner_mark(Q, O, Q + dq, .36, YELLOW, 8)
        self.play(Create(mkq), run_time=.4)
        a, b = clip(Q, dq)
        tq = VGroup(Line(Q, a, color=INK, stroke_width=12), Line(Q, b, color=INK, stroke_width=12))
        self.at(w('r1', 'that') - .05)
        self.play(Create(tq[0]), Create(tq[1]), run_time=.6)
        tg = two('that line:', 'a tangent', INK, CORAL, 104, 120)
        self.at(w('r1', 'tangent') - .1)
        self.play(swap(bw, tg, 'scale'), Flash(Q, color=CORAL, line_length=.25, flash_radius=.5), run_time=.4)
        self.play(delta.smile(), run_time=.3)

        # ---------------- CTA, then loop back to frame 0 ----------------
        self.at(LINE['cta']['start'])
        self.play(delta.arm_to(delta.get_top() + UP * .7 + RIGHT * .3), delta.smile(), run_time=.2)
        self.play(delta.arm_rest(), run_time=.2)
        ph.set_value(PH0)
        h0e = two90('touch a circle:', 'always')
        self.play(FadeOut(VGroup(rq, mkq, tq)), tan_op.animate.set_value(1.), rad_op.animate.set_value(1.), mk_op.animate.set_value(1.),
                  Succession(FadeOut(tg, run_time=.15), FadeIn(h0e, run_time=.25)), run_time=max(.45, TOTAL - self.t - .02))
        (HERE / 'audio' / 'sfx_events.json').write_text(json.dumps({'events': [], 'drift': self.drift, 'end': self.t}))

    @property
    def t(self): return self.renderer.time

    def left(self, t): return max(.3, t - self.t)

    def at(self, t):
        dt = t - self.renderer.time
        if dt > 1e-3: self.wait(dt)
        elif dt < -.06: self.drift.append((round(t, 3), round(-dt, 3)))
