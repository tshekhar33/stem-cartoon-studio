"""Pythagoras for every triangle: the cosine rule from one shadow (Euclid-series / Thales workflow).

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py CosineRuleShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py CosineRuleShort

House formula: impossible claim against a known rule, seen by ~2 s (open the right angle of a 5-4 triangle and the
squares stop adding up: 25 + 16 = 41, but the big square becomes 61); one big object (the triangle with its three
squares); serif MathTex headlines; one-move proof (drop a shadow: the missing piece is 5 x shadow, twice); a
first-person line; the honest other case (close the angle: the shadow falls inside and 20 is taken away, 21); the
link back to Pythagoras (at 90 there is no shadow); a loop. Every number on screen is an exact integer at the angles
where it is shown (tools/verify_geometry.py). Layout stays inside the Shorts safe zone for every angle 60..120.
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
K = .4; C0 = np.array([-1.0, -.32, 0.]); RT = np.array([1., 0, 0])
SA, SB = 5., 4.                                 # bottom side (teal square 25) and hinged side (gold square 16)


def w(lid, word, nth=1):
    """Start time of the nth word in line lid matching `word`: exact matches win over prefix matches
    ('twenty' must not hit 'Twenty-five'; 'a' must not hit 'angle')."""
    clean = [(wd.lower().strip(".,?!:'"), t) for wd, t in WT[lid]]
    hits = [t for wd, t in clean if wd == word.lower()] or [t for wd, t in clean if wd.startswith(word.lower())]
    if len(hits) < nth: raise KeyError((lid, word, nth))
    return hits[nth - 1]


def unit(v): return v / np.linalg.norm(v)
def tex(s, size=72, color=INK): return MathTex(s, font_size=size, color=color)
def head(s, size=100, color=INK): return MathTex(r'\text{' + s + '}', font_size=size, color=color)
def fit(m, wd=7.0, y=HY):
    if m.width > wd: m.scale_to_fit_width(wd)
    return m.move_to([CX, y, 0])
def two(a, b, ca=INK, cb=CORAL, sa=104, sb=116): return fit(VGroup(head(a, sa, ca), head(b, sb, cb)).arrange(DOWN, buff=.1))
def eq(*parts, size=116): return fit(VGroup(*[tex(s, size, c) for s, c in parts]).arrange(RIGHT, buff=.22))
def swap(old, new, mode='shift'):
    if mode == 'scale' and new.width * 1.35 > 6.9: mode = 'shift'
    kw = dict(shift=UP * .3) if mode == 'shift' else dict(scale=1.35)
    return Succession(FadeOut(old, shift=UP * .3, run_time=.14), FadeIn(new, run_time=.22, **kw))
def corner_mark(V, X, Y, s=.3, color=INK, w_=6, op=1.):
    a_, b_ = unit(X - V) * s, unit(Y - V) * s
    return VMobject(stroke_color=color, stroke_width=w_, stroke_opacity=op).set_points_as_corners([V + a_, V + a_ + b_, V + b_])


def verts(th):
    C = C0; B = C + K * SA * RT; A = C + K * SB * np.array([np.cos(np.radians(th)), np.sin(np.radians(th)), 0])
    return C, B, A


def square_on(P, Q, R):
    d = Q - P; n = np.array([-d[1], d[0], 0]); n = n if n @ (R - P) < 0 else -n
    return [P, Q, Q + n, P + n]


class CosineRuleShort(Scene):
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

        th = ValueTracker(90.); sq_op = ValueTracker(1.); sh_op = ValueTracker(0.); drop = ValueTracker(0.); lab_op = ValueTracker(0.)
        def figure():
            C, B, A = verts(th.get_value()); o = sq_op.get_value()
            g = VGroup()
            for (P, Q, R), col in (((C, B, A), TEAL), ((C, A, B), GOLD), ((A, B, C), CORAL)):
                g.add(Polygon(*square_on(P, Q, R), stroke_color=col, stroke_width=5, stroke_opacity=.35 + .65 * o, fill_color=col, fill_opacity=.30 * o))
            g.add(Polygon(C, B, A, stroke_color=INK, stroke_width=9, fill_color=BG, fill_opacity=1))
            ra = max(0., 1 - abs(th.get_value() - 90) / 1.5)
            if ra > 0: g.add(corner_mark(C, B, A, .34, YELLOW, 8, ra))
            for X in (C, B, A): g.add(Dot(X, radius=.13, color=CORAL).set_stroke(INK, 3))
            # readouts: the two small squares are fixed, the big square is live (rounded; exact at 60, 90, 120)
            for (P, Q, R), txt in (((C, B, A), '25'), ((C, A, B), '16'), ((A, B, C), f'{np.sum((A - B) ** 2) / K / K:.0f}')):
                sq = square_on(P, Q, R); g.add(tex(txt, 66 if txt in ('25', '16') else 78, INK).move_to(sum(sq) / 4).set_opacity(.45 + .55 * o if txt in ('25', '16') else 1))
            # side labels (5 and the hinge angle) only when asked
            if lab_op.get_value() > .01:
                g.add(tex('5', 62, TEAL).move_to((C + B) / 2 + UP * .3).set_opacity(lab_op.get_value()))
            return g
        fig = always_redraw(figure)
        def shadow():
            o = sh_op.get_value()
            if o < .01: return VGroup()
            C, B, A = verts(th.get_value()); F = np.array([A[0], C[1], 0]); dr = drop.get_value()
            g = VGroup()
            if dr > .01: g.add(DashedLine(A, A + (F - A) * dr, color=INK, stroke_width=6, dash_length=.12).set_opacity(o))
            if dr > .98:
                if F[0] < C[0] - .02: g.add(DashedLine(C, F, color=INK, stroke_width=4, dash_length=.1).set_opacity(.5 * o))
                if abs(F[0] - C[0]) > .02:
                    g.add(Line(C, F, color=GOLD, stroke_width=14).set_opacity(o))
                    if abs(F[1] - A[1]) > .3: g.add(corner_mark(F, A, B if F[0] < B[0] - .2 else C, .22, INK, 5, o))
            return g
        sh = always_redraw(shadow)
        h0 = eq(('25', TEAL), ('+', INK), ('16', GOLD), ('=', INK), ('41', CORAL))
        self.add(floor, delta, fig, sh, h0)

        # ---------------- HOOK (h1): open the right angle; the squares stop adding up ----------------
        self.play(th.animate.set_value(120.), run_time=w('h1', 'breaks') - .05, rate_func=smooth)
        h1 = two('Pythagoras', 'breaks', INK, CORAL, 108, 124)
        self.play(swap(h0, h1, 'scale'), run_time=.36)

        # ---------------- h2: 25 + 16 was 41; now the big square is 61; 20 is missing ----------------
        h2 = eq(('25', TEAL), ('+', INK), ('16', GOLD), ('=', INK), ('41', CORAL))
        self.at(w('h2', 'twenty-five') - .05)
        self.play(swap(h1, h2), run_time=.36)
        h2b = fit(VGroup(head('big square', 104), tex('61', 124, CORAL)).arrange(RIGHT, buff=.3))
        self.at(w('h2', 'now') - .05)
        self.play(swap(h2, h2b), run_time=.36)
        self.at(w('h2', 'sixty-one') - .05)
        self.flash_big(120.)
        h2c = fit(VGroup(head('missing:', 104), tex('20', 124, GOLD)).arrange(RIGHT, buff=.3))
        self.at(w('h2', 'twenty') - .05)
        self.play(swap(h2b, h2c, 'scale'), run_time=.36)

        # ---------------- l1: first-person line ----------------
        l1 = two('one extra', 'piece', INK, GOLD, 108, 124)
        self.at(LINE['l1']['start'] - .05)
        self.play(swap(h2c, l1), run_time=.36)
        self.at(w('l1', 'whole') - .05)
        self.play(delta.arm_to(delta.get_top() + UP * .6 + RIGHT * .15), delta.surprised(), run_time=.25)
        self.play(delta.arm_rest(), run_time=.25)

        # ---------------- b1: drop a shadow from the top corner ----------------
        b1 = two('drop a', 'shadow', INK, GOLD, 108, 124)
        self.at(LINE['b1']['start'] - .05)
        self.play(swap(l1, b1), sq_op.animate.set_value(.15), run_time=.5)
        self.at(w('b1', 'top') - .05)
        self.play(Flash(verts(120.)[2], color=GOLD, line_length=.25, flash_radius=.45), run_time=.4)
        sh_op.set_value(1.)
        self.at(w('b1', 'straight') - .05)
        self.play(drop.animate.set_value(1.), run_time=max(.4, w('b1', 'line') - self.t), rate_func=smooth)

        # ---------------- b2: this side is 5, its shadow is 2; 5 x 2, twice = 20 ----------------
        self.at(w('b2', 'side') - .05)
        self.play(lab_op.animate.set_value(1.), run_time=.4)
        C, B, A = verts(120.); F = np.array([A[0], C[1], 0])
        l2 = tex('2', 62, GOLD).move_to((C + F) / 2 + DOWN * .32)
        self.at(w('b2', 'shadow') - .05)
        self.play(FadeIn(l2, scale=1.4), run_time=.35)
        rw, rh = K * 5, K * 2
        rects = VGroup(*[VGroup(Rectangle(width=rw, height=rh, stroke_color=TEAL, stroke_width=6, fill_color=GOLD, fill_opacity=.45),
                                tex(r'5\times 2', 48, INK)) for _ in range(2)]).arrange(RIGHT, buff=.3)
        for r in rects: r[1].move_to(r[0])
        tot = tex('=20', 84, GOLD)
        row = VGroup(rects, tot).arrange(RIGHT, buff=.22).move_to([.3, -3.05, 0])
        if row.width > 5.55: row.scale_to_fit_width(5.55).move_to([.3, -3.05, 0])
        assert row.get_left()[0] > -2.6 and row.get_right()[0] < 3.12, (row.get_left(), row.get_right())   # clear of Delta and the right safe edge
        h3 = fit(VGroup(tex(r'5\times 2', 116), head('twice', 104)).arrange(RIGHT, buff=.3))
        self.at(w('b2', 'five', 2) - .05)                 # "Five times two" (the first 'five' is "This side is five")
        self.play(swap(b1, h3), FadeIn(rects[0], shift=UP * .2), run_time=.45)
        self.at(w('b2', 'twice') - .05)
        self.play(FadeIn(rects[1], shift=UP * .2), run_time=.35)
        self.at(w('b2', 'twenty') - .05)
        self.play(FadeIn(tot, scale=1.3), run_time=.35)
        mp = fit(VGroup(tex('41', 116, CORAL), tex('+', 116), tex('20', 116, GOLD), tex('=', 116), tex('61', 116, CORAL)).arrange(RIGHT, buff=.22))
        self.at(w('b2', "that's") - .05)
        self.play(swap(h3, mp), run_time=.36)

        # ---------------- b3: close the angle: the shadow falls inside; take 20 away: 21 ----------------
        self.at(LINE['b3']['start'] - .05)
        cl = two('close', 'the angle', INK, TEAL, 108, 116)
        self.play(swap(mp, cl), FadeOut(VGroup(rects, tot, l2)), run_time=.36)
        self.play(th.animate.set_value(60.), run_time=max(.6, w('b3', 'falls') - self.t), rate_func=smooth)
        C, B, A = verts(60.); F = np.array([A[0], C[1], 0])
        l2b = tex('2', 62, GOLD).move_to((C + F) / 2 + DOWN * .32)
        ins = two('shadow falls', 'inside', INK, GOLD, 104, 120)
        self.play(swap(cl, ins), FadeIn(l2b, scale=1.4), run_time=.4)
        tk = fit(VGroup(tex('41', 116, CORAL), tex('-', 116), tex('20', 116, GOLD), tex('=', 116), tex('21', 116, CORAL)).arrange(RIGHT, buff=.22))
        self.at(w('b3', 'take') - .05)
        self.play(swap(ins, tk), run_time=.36)
        self.at(w('b3', 'twenty-one') - .05)
        self.flash_big(60., sq_op.animate.set_value(.5))

        # ---------------- b4: at 90 there is no shadow: Pythagoras ----------------
        self.at(LINE['b4']['start'] - .05)
        self.play(FadeOut(l2b), th.animate.set_value(90.), sq_op.animate.set_value(1.), run_time=max(.6, w('b4', 'shadow') - self.t), rate_func=smooth)
        ns = two('no shadow:', 'Pythagoras', INK, TEAL, 104, 120)
        self.at(w('b4', "that's") - .05)
        self.play(swap(tk, ns, 'scale'), run_time=.36)
        self.play(delta.smile(), run_time=.3)

        # ---------------- b5: the shadow is 4 cos(angle): the cosine rule ----------------
        s4 = fit(VGroup(VGroup(head('shadow', 108, GOLD), tex('=', 112)).arrange(RIGHT, buff=.25), tex(r'4\cos(\text{angle})', 112)).arrange(DOWN, buff=.12))
        self.at(LINE['b5']['start'] - .05)
        self.play(swap(ns, s4), sq_op.animate.set_value(.4), run_time=.4)
        self.play(th.animate.set_value(112.), run_time=.95, rate_func=smooth)
        self.play(th.animate.set_value(68.), run_time=1.05, rate_func=smooth)
        self.play(th.animate.set_value(90.), run_time=max(.4, w('b5', 'so') - .1 - self.t), rate_func=smooth)
        r1 = VGroup(tex('c^2', 124, CORAL), tex('=', 124), tex('a^2', 124, TEAL), tex('+', 124), tex('b^2', 124, GOLD)).arrange(RIGHT, buff=.2)
        r2 = VGroup(tex('-', 124), tex(r'2ab\cos C', 124)).arrange(RIGHT, buff=.2)
        rule = fit(VGroup(r1, r2).arrange(DOWN, buff=.15))
        rule = VGroup(r1[0], r1[1], r1[2], r1[3], r1[4], r2[0], r2[1])     # flat order for the indicates below
        self.at(w('b5', 'so') - .05)
        self.play(swap(s4, rule), sq_op.animate.set_value(1.), sh_op.animate.set_value(0.), lab_op.animate.set_value(0.), run_time=.45)
        self.play(Indicate(rule[0], color=CORAL, scale_factor=1.0), run_time=.4)
        self.at(w('b5', 'a', 1) - .05)
        self.play(Indicate(rule[2], color=TEAL, scale_factor=1.0), run_time=.35)
        self.at(w('b5', 'b', 1) - .05)
        self.play(Indicate(rule[4], color=GOLD, scale_factor=1.0), run_time=.35)
        self.at(w('b5', 'minus') - .05)
        self.play(Indicate(rule[6], color=GOLD, scale_factor=1.0), run_time=.45)

        # ---------------- CTA, then loop back to frame 0 ----------------
        cr = two('the cosine', 'rule', INK, TEAL, 108, 124)
        self.at(LINE['cta']['start'] - .02)
        self.play(swap(rule, cr, 'scale'), run_time=.36)
        self.at(w('cta', 'follow') - .05)
        self.play(delta.arm_to(delta.get_top() + UP * .7 + RIGHT * .3), delta.smile(), run_time=.2)
        self.play(delta.arm_rest(), run_time=.2)
        h0e = eq(('25', TEAL), ('+', INK), ('16', GOLD), ('=', INK), ('41', CORAL))
        self.play(Succession(FadeOut(cr, run_time=.15), FadeIn(h0e, run_time=.25)), run_time=max(.45, TOTAL - self.t - .02))
        (HERE / 'audio' / 'sfx_events.json').write_text(json.dumps({'events': [], 'drift': self.drift, 'end': self.t}))

    def flash_big(self, th, *extra):
        """Pulse the big square's outline with a temporary polygon (Indicate on a new mobject would leave it on screen)."""
        C, B, A = verts(th); p = Polygon(*square_on(A, B, C), stroke_color=CORAL, stroke_width=12, fill_opacity=0)
        self.play(FadeIn(p), *extra, run_time=.22); self.play(FadeOut(p), run_time=.3)

    @property
    def t(self): return self.renderer.time

    def at(self, t):
        dt = t - self.renderer.time
        if dt > 1e-3: self.wait(dt)
        elif dt < -.06: self.drift.append((round(t, 3), round(-dt, 3)))
