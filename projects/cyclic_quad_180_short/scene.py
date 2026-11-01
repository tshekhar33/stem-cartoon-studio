"""Opposite angles of a cyclic quadrilateral add to 180 degrees (Euclid-series / Thales workflow).

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py CyclicQuadShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py CyclicQuadShort

House formula: claim seen on frame 0 (four corners move on a circle; the opposite pair's live readouts always add to
180); one big object; serif MathTex headlines; one-move proof (each corner looks across at the far arc; the two arcs
are the whole circle, 360 at the centre; an edge angle is half the centre angle, so the pair gets half of 360); numbers
(100, so 80); a first-person line; the honest limit (pull a corner off the circle: the sum breaks); a loop.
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
O = np.array([-.4, 1.15, 0.]); RS = 2.55
SUMY, SUML = -2.5, -2.25                                 # sum line: left edge fixed, clear of Delta
# corner angles (degrees, counter-clockwise A < B < C < D); the same keyframes as tools/verify_geometry.py
F0 = (200, 250, 355, 470); K1 = (190, 290, 365, 440); K2 = (210, 235, 345, 485); E1 = (200, 285, 360, 435); N = (195, 255, 350, 455)


def w(lid, word, nth=1):
    """Start time of the nth word in line lid matching `word`; exact matches win over prefix matches."""
    clean = [(wd.lower().strip(".,?!:'"), t) for wd, t in WT[lid]]
    hits = [t for wd, t in clean if wd == word.lower()] or [t for wd, t in clean if wd.startswith(word.lower())]
    if len(hits) < nth: raise KeyError((lid, word, nth))
    return hits[nth - 1]


def unit(v): return v / np.linalg.norm(v)
def U(f): return np.array([np.cos(np.radians(f)), np.sin(np.radians(f)), 0.])
def P(f, r=1.): return O + RS * r * U(f)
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


def ang(V, X, Y):
    a, b = X - V, Y - V
    return np.degrees(np.arccos(np.clip(a @ b / np.linalg.norm(a) / np.linalg.norm(b), -1, 1)))


def wedge(V, X, Y, color, r=.78):
    """The corner's angle: a filled wedge with a bold rim, in the corner's colour."""
    d1, d2 = np.arctan2(*(X - V)[1::-1]), np.arctan2(*(Y - V)[1::-1])
    diff = (d2 - d1 + PI) % TAU - PI
    rim = [V + r * np.array([np.cos(d1 + s * diff), np.sin(d1 + s * diff), 0]) for s in np.linspace(0, 1, 20)]
    return VGroup(Polygon(V, *rim, stroke_width=0, fill_color=color, fill_opacity=.5),
                  VMobject(stroke_color=color, stroke_width=9).set_points_as_corners(rim))


def sector(f1, f2, color, op):
    pts = [O] + [P(f) for f in np.linspace(f1, f2, max(8, int(abs(f2 - f1) / 3)))]
    return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=op)


def sum_line(a, c, s=None, size=68):
    """Live readout under the circle: teal + gold = total (coral when the total is not 180)."""
    s = a + c if s is None and c is not None else s
    ct = tex('?', size + 6, GOLD) if c is None else tex(f'{c}^\\circ', size, GOLD)
    st = tex(f'{s}^\\circ', size, INK if s == 180 else CORAL)
    g = VGroup(tex(f'{a}^\\circ', size, TEAL), tex('+', size), ct, tex('=', size), st).arrange(RIGHT, buff=.22).move_to([0, SUMY, 0])
    return g.shift(RIGHT * (SUML - g.get_left()[0]))


class CyclicQuadShort(Scene):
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
        fa, fb, fc, fd = [ValueTracker(v) for v in F0]
        rc = ValueTracker(1.)                                            # C's distance from the centre, in radii
        arcT, arcG, sect, cen, arcw = ValueTracker(0.), ValueTracker(0.), ValueTracker(0.), ValueTracker(0.), ValueTracker(18.)
        self.qm = False                                                  # True: C's readout is a question mark

        def corners():
            return P(fa.get_value()), P(fb.get_value()), P(fc.get_value(), rc.get_value()), P(fd.get_value())

        def rig():
            A, B, C, D = corners(); g = VGroup()
            f_b, f_d = fb.get_value(), fd.get_value()
            if sect.get_value() > .01:
                g.add(sector(f_b, f_d, TEAL, .2 * sect.get_value()), sector(f_d, f_b + 360, GOLD, .22 * sect.get_value()))
            if arcT.get_value() > .01:
                g.add(Arc(radius=RS, start_angle=np.radians(f_b), angle=np.radians((f_d - f_b) * arcT.get_value()), arc_center=O,
                          color=TEAL, stroke_width=arcw.get_value()))
            if arcG.get_value() > .01:
                g.add(Arc(radius=RS, start_angle=np.radians(f_d), angle=np.radians((f_b + 360 - f_d) * arcG.get_value()), arc_center=O,
                          color=GOLD, stroke_width=arcw.get_value()))
            if cen.get_value() > .01:
                op = cen.get_value()
                g.add(Line(O, B, color=INK, stroke_width=6, stroke_opacity=op), Line(O, D, color=INK, stroke_width=6, stroke_opacity=op))
                g.add(Dot(O, radius=.1, color=INK).set_opacity(op))
                g.add(tex(f'{round(f_d - f_b)}^\\circ', 64, TEAL).move_to(O + .95 * U((f_b + f_d) / 2)).set_opacity(op))
                g.add(tex(f'{round(f_b + 360 - f_d)}^\\circ', 64, GOLD).move_to(O + .95 * U((f_d + f_b + 360) / 2)).set_opacity(op))
            g.add(wedge(A, B, D, TEAL), wedge(C, B, D, GOLD))
            g.add(Polygon(A, B, C, D, color=INK, stroke_width=10))
            if rc.get_value() > 1.005:
                g.add(Circle(radius=.13, color=INK, stroke_width=4).move_to(P(fc.get_value())).set_stroke(opacity=.45))
            for V, col, r_ in ((A, TEAL, .15), (B, INK, .11), (C, GOLD, .15), (D, INK, .11)):
                g.add(Dot(V, radius=r_, color=col).set_stroke(INK, 3))
            a, c = round(ang(A, B, D)), round(ang(C, B, D))
            g.add(sum_line(a, None if self.qm else c, 180 if self.qm else None))
            return g

        fig = always_redraw(rig)
        h0 = two_deg('opposite corners:', '180', pre='always')
        self.add(floor, delta, circ, fig, h0)

        def move(to, rt, added_anims=()):
            return self.play(*[t.animate.set_value(v) for t, v in zip((fa, fb, fc, fd), to)], *added_anims, run_time=rt, rate_func=smooth)
        def flash_sum():
            s = sum_line(110, 70)[4]
            return Flash(s.get_center(), color=CORAL, line_length=.18, flash_radius=.45)

        # ---------------- HOOK (h1): the corners move; the opposite pair always adds to 180 ----------------
        move(K1, w('h1', 'opposite') - .05)
        move(K2, self.left(w('h1', 'add') - .05))
        move(F0, self.left(w('h1', 'eighty') - .05))
        self.play(flash_sum(), run_time=.5)

        # ---------------- l1: first-person line ----------------
        l1 = two('I memorised it,', 'never asked why', INK, CORAL, 100, 108)
        self.at(LINE['l1']['start'] - .05)
        self.play(swap(h0, l1), run_time=.36)
        self.at(w('l1', 'never') - .05)
        self.play(delta.arm_to(delta.get_top() + UP * .6 + RIGHT * .15), delta.surprised(), run_time=.25)
        self.play(delta.arm_rest(), run_time=.25)

        # ---------------- b1: each corner looks across at the far arc ----------------
        A, B, C, D = corners()
        why = fit(head("here's why", 112))
        self.at(LINE['b1']['start'] - .05)
        self.play(swap(l1, why), run_time=.36)
        sightA = VGroup(Line(A, B, color=TEAL, stroke_width=14), Line(A, D, color=TEAL, stroke_width=14))
        self.at(w('b1', 'looks') - .05)
        self.play(Create(sightA), run_time=.5)
        sees = two('each corner sees', 'the far arc', INK, TEAL)
        self.at(w('b1', 'arc') - .05)
        self.play(swap(why, sees), arcT.animate.set_value(1.), run_time=.9)

        # ---------------- b2: teal arc, gold arc: together the whole circle ----------------
        self.at(w('b2', 'teal') - .05)
        self.play(arcw.animate.set_value(26.), rate_func=there_and_back, run_time=.45)
        sightC = VGroup(Line(C, B, color=GOLD, stroke_width=14), Line(C, D, color=GOLD, stroke_width=14))
        self.at(w('b2', 'opposite') - .05)
        self.play(FadeOut(sightA), Create(sightC), run_time=.45)
        gold = two('its opposite:', 'the gold arc', INK, GOLD)
        self.at(w('b2', 'gold') - .05)
        self.play(swap(sees, gold), arcG.animate.set_value(1.), run_time=.55)
        whole = two('together:', 'the whole circle', INK, CORAL)
        self.at(w('b2', 'together') - .05)
        self.play(swap(gold, whole), FadeOut(sightC), run_time=.36)
        self.play(arcw.animate.set_value(28.), rate_func=there_and_back, run_time=.55)

        # ---------------- b3: 360 at the centre; an edge angle is half the centre angle ----------------
        self.at(w('b3', 'centre') - .05)
        self.play(cen.animate.set_value(1.), sect.animate.set_value(1.), run_time=.6)
        c360 = two_deg('at the centre:', '360', INK, INK)
        self.at(w('b3', 'three') - .05)
        self.play(swap(whole, c360), run_time=.36)
        self.at(w('b3', 'sixty') - .05)
        self.play(sect.animate.set_value(1.9), rate_func=there_and_back, run_time=.8)
        A, B, C, D = corners()
        self.at(w('b3', 'edge') - .05)
        self.play(Flash(A, color=TEAL, line_length=.2, flash_radius=.5), Flash(C, color=GOLD, line_length=.2, flash_radius=.5), run_time=.45)
        half = two('an edge angle is', 'half the centre angle', INK, TEAL, 104, 104)
        self.at(w('b3', 'half') - .05)
        self.play(swap(c360, half), run_time=.36)
        ct = tex('220^\\circ', 64, TEAL).move_to(O + .95 * U((F0[1] + F0[3]) / 2))
        cg = tex('140^\\circ', 64, GOLD).move_to(O + .95 * U((F0[3] + F0[1] + 360) / 2))
        tgt = sum_line(110, 70)
        self.play(Transform(ct, tgt[0].copy()), Transform(cg, tgt[2].copy()), run_time=self.left(LINE['b3']['end'] + .1), rate_func=smooth)
        self.remove(ct, cg)
        self.play(Flash(tgt[0].get_center(), color=TEAL, line_length=.18, flash_radius=.45),
                  Flash(tgt[2].get_center(), color=GOLD, line_length=.18, flash_radius=.45), run_time=.5)

        # ---------------- b4: half of 360 is 180, every time ----------------
        hm = fit(tex(r'\tfrac{1}{2}\times 360^\circ = 180^\circ', 116))
        self.at(w('b4', 'half') - .05)
        self.play(swap(half, hm, 'scale'), run_time=.36)
        self.at(w('b4', 'one') - .05)
        move(E1, self.left(w('b4', 'every') - .05), added_anims=[])
        ev = fit(VGroup(tex(r'180^\circ', 124, CORAL), head('every time', 108)).arrange(RIGHT, buff=.3))
        self.play(swap(hm, ev), flash_sum(), run_time=.45)

        # ---------------- n1: one corner 100, so the other is 80 ----------------
        o100 = two_deg('one corner:', '100', INK, TEAL)
        self.at(LINE['n1']['start'] - .05)
        self.qm = True
        self.play(arcT.animate.set_value(0.), arcG.animate.set_value(0.), sect.animate.set_value(0.), cen.animate.set_value(0.),
                  swap(ev, o100), run_time=.45)
        move(N, self.left(w('n1', 'hundred') + .3))
        o80 = two_deg('the opposite:', '80', INK, GOLD)
        self.at(w('n1', 'eighty') - .05)
        self.qm = False
        self.play(swap(o100, o80, 'scale'), Flash(sum_line(100, 80)[2].get_center(), color=GOLD, line_length=.18, flash_radius=.45), run_time=.45)

        # ---------------- r1: pull a corner off the circle: the rule breaks ----------------
        self.at(w('r1', 'pull') - .05)
        self.play(rc.animate.set_value(1.3), run_time=self.left(w('r1', 'rule') - .1), rate_func=smooth)
        brk = two('off the circle:', 'it breaks', INK, CORAL)
        self.play(swap(o80, brk), run_time=.36)
        work = two('the circle', 'does the work', INK, TEAL)
        self.at(w('r1', 'circle', 2) - .25)
        self.play(rc.animate.set_value(1.), swap(brk, work), run_time=.7, rate_func=smooth)
        self.play(flash_sum(), delta.smile(), run_time=.45)

        # ---------------- CTA, then loop back to frame 0 ----------------
        self.at(LINE['cta']['start'])
        self.play(delta.arm_to(delta.get_top() + UP * .7 + RIGHT * .3), delta.smile(), run_time=.2)
        self.play(delta.arm_rest(), run_time=.2)
        h0e = two_deg('opposite corners:', '180', pre='always')
        self.play(*[t.animate.set_value(v) for t, v in zip((fa, fb, fc, fd), F0)], Succession(FadeOut(work, run_time=.15), FadeIn(h0e, run_time=.25)),
                  run_time=max(.45, TOTAL - self.t - .02), rate_func=smooth)
        (HERE / 'audio' / 'sfx_events.json').write_text(json.dumps({'events': [], 'drift': self.drift, 'end': self.t}))

    @property
    def t(self): return self.renderer.time

    def left(self, t): return max(.3, t - self.t)

    def at(self, t):
        dt = t - self.renderer.time
        if dt > 1e-3: self.wait(dt)
        elif dt < -.06: self.drift.append((round(t, 3), round(-dt, 3)))
