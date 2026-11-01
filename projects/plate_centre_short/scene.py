"""Find the centre of a broken plate (Euclid-series / Thales workflow, with a new object: a rim shard, not a textbook figure).

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py PlateCentreShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py PlateCentreShort

House formula: claim seen on frame 0 (a broken rim piece; three pins; two "fair lines" that cross at one spot; the pins
slide and the crossing stays nailed down; a compass sweeps out the whole plate); one big object (the shard); serif
MathTex headlines; one-move idea (the centre is equally far from every edge point; a probe with two strings shows that
the spots equally far from two pins form one straight line, the fair line = perpendicular bisector; a third pin gives a
second line; the centre is where they cross); a first-person line; the honest limit (flatten the edge: the lines turn
parallel and the centre runs off to infinity); a loop. Geometry is exact (tools/verify_geometry.py).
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
B0 = np.array([-.4, -1.45, 0.]); R = 2.6; C0 = B0 + R * UP; SC = 12 / R; SH = 2.72; BAND = .42; T0 = 1.2      # T0: where the probe joins the fair line
BOX = (-3.95, 3.15, -1.75, 4.05)
HOOK = [(-2.2, -.3, 1.9), (-1.2, .5, 2.5), (-2.5, .4, 1.5), (-2., 0., 2.)]      # pin arc positions (verify_geometry.py)
PINS = HOOK[-1]


def w(lid, word, nth=1):
    """Start time of the nth word in line lid matching `word`; exact matches win over prefix matches."""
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
def swap(old, new, mode='shift'):
    if mode == 'scale' and new.width * 1.35 > 6.9: mode = 'shift'
    kw = dict(shift=UP * .3) if mode == 'shift' else dict(scale=1.35)
    return Succession(FadeOut(old, shift=UP * .3, run_time=.14), FadeIn(new, run_time=.22, **kw))


def pos(s, k):
    th = s * k
    return B0 + (np.array([np.sin(th) / k, (1 - np.cos(th)) / k, 0]) if k > 1e-12 else np.array([s, 0., 0]))
def inward(s, k): th = s * k; return np.array([-np.sin(th), np.cos(th), 0])
def fair(P, Q):
    d = Q - P; n = unit(np.array([-d[1], d[0], 0]))
    return (P + Q) / 2, (n if n[1] >= 0 else -n)
def cross(l1, l2):
    (p, d), (q, e) = l1, l2; M = np.array([d[:2], -e[:2]]).T
    if abs(np.linalg.det(M)) < 1e-12: return None
    t, _ = np.linalg.solve(M, (q - p)[:2]); return p + t * d
def clip(p, d):
    """The part of the infinite line p + t d inside BOX (Liang-Barsky), or None."""
    t0, t1 = -1e9, 1e9
    for i, (lo, hi) in enumerate(((BOX[0], BOX[1]), (BOX[2], BOX[3]))):
        if abs(d[i]) < 1e-12:
            if not lo <= p[i] <= hi: return None
            continue
        a, b = (lo - p[i]) / d[i], (hi - p[i]) / d[i]; t0, t1 = max(t0, min(a, b)), min(t1, max(a, b))
    return (p + t0 * d, p + t1 * d) if t0 < t1 else None
def inbox(p): return BOX[0] < p[0] < BOX[1] and BOX[2] < p[1] < BOX[3]


def shard(k):
    """A broken piece of plate rim: a ceramic band with jagged ends and a painted stripe."""
    ss = np.linspace(-SH, SH, 90)
    outer = [pos(s, k) for s in ss]; inner = [pos(s, k) + BAND * inward(s, k) for s in ss[::-1]]
    def jag(s, sign):
        P, n = pos(s, k), inward(s, k); t = np.array([n[1], -n[0], 0]) * sign
        return [P + f * BAND * n + g * t for f, g in ((.3, .07), (.55, -.05), (.8, .06))]
    pts = outer + jag(SH, 1) + inner + jag(-SH, -1)[::-1]
    body = Polygon(*pts, color=INK, stroke_width=6, fill_color=GOLD, fill_opacity=.38)
    stripe = VMobject(stroke_color=TEAL, stroke_width=7).set_points_smoothly([pos(s, k) + .5 * BAND * inward(s, k) for s in np.linspace(-SH + .22, SH - .22, 40)])
    return VGroup(body, stripe)


def strings(X, pts, size=52, labels=True):
    """Strings from X to each pin with their lengths (x SC, one decimal); teal labels when all lengths agree."""
    L = [np.linalg.norm(X - p) * SC for p in pts]; same = len({f'{v:.1f}' for v in L}) == 1
    g = VGroup(*[Line(X, p, color=INK, stroke_width=5) for p in pts])
    if labels:
        for p, v in zip(pts, L):
            mid = (X + p) / 2; d = p - X; n = unit(np.array([-d[1], d[0], 0]))
            others = [q for q in pts if q is not p]; ref = np.mean(others, 0) if others else X
            lab = tex(f'{v:.1f}' if not same or abs(v - round(v)) > 1e-6 else f'{round(v)}', size, TEAL if same else CORAL) \
                .move_to(mid + .32 * (n if n @ (mid - ref) > 0 else -n))
            g.add(VGroup(BackgroundRectangle(lab, color=BG, fill_opacity=.85, buff=.05), lab))     # readable over the shard
    return g


class PlateCentreShort(Scene):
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

        k = ValueTracker(1 / R)
        sA, sB, sC = [ValueTracker(v) for v in HOOK[0]]
        opA, opB, opC, l1op, l2op, xop = [ValueTracker(1.) for _ in range(6)]
        sw = ValueTracker(0.)                                            # compass sweep, degrees

        piece = always_redraw(lambda: shard(k.get_value()))
        def pins():
            return [pos(s.get_value(), k.get_value()) for s in (sA, sB, sC)]

        def rig():
            A, B, C = pins(); g = VGroup()
            for (P, Q), op, col in (((A, B), l1op, TEAL), ((B, C), l2op, GOLD)):
                if op.get_value() > .01:
                    seg = clip(*fair(P, Q))
                    if seg: g.add(Line(*seg, color=col, stroke_width=8).set_stroke(opacity=op.get_value()))
            X = cross(fair(A, B), fair(B, C))
            if X is not None and xop.get_value() > .01 and inbox(X) and X[1] < BOX[3] - .2:
                g.add(Dot(X, radius=.16, color=CORAL).set_stroke(INK, 3).set_opacity(xop.get_value()))
            elif X is None or X[1] >= BOX[3] - .2:                          # the centre has left the box: point at it
                if xop.get_value() > .01:
                    xc = -.4 if X is None else np.clip(X[0], BOX[0] + .3, BOX[1] - .3)
                    g.add(Arrow([xc, 2.9, 0], [xc, 3.95, 0], color=CORAL, stroke_width=10, buff=0, max_tip_length_to_length_ratio=.35)
                          .set_opacity(xop.get_value()))
            for P, op in ((A, opA), (B, opB), (C, opC)):
                if op.get_value() > .01: g.add(Dot(P, radius=.13, color=INK).set_stroke(BG, 3).set_opacity(op.get_value()))
            return g

        fig = always_redraw(rig)
        def compass():
            a = sw.get_value(); g = VGroup()
            if a > .5:
                g.add(Arc(radius=R, start_angle=-PI / 2, angle=np.radians(min(a, 359.9)), arc_center=C0, color=INK, stroke_width=7))
                if a < 359.5:
                    E = C0 + R * np.array([np.cos(np.radians(a - 90)), np.sin(np.radians(a - 90)), 0])
                    g.add(Line(C0, E, color=CORAL, stroke_width=7), Dot(E, radius=.09, color=CORAL))
            return g
        plate = always_redraw(compass)
        h0 = two('one broken piece:', 'find its centre', INK, CORAL)
        self.add(floor, delta, plate, piece, fig, h0)

        def pins_to(v, rt, extra=()):
            return self.play(*[t.animate.set_value(x) for t, x in zip((sA, sB, sC), v)], *extra, run_time=rt, rate_func=smooth)
        def flash(p, color=CORAL, r=.5): return Flash(p, color=color, line_length=.18, flash_radius=r)

        # ---------------- HOOK (h1): pins slide, the fair lines swing, the crossing never moves; the compass rebuilds the plate ----------------
        pins_to(HOOK[1], w('h1', 'plate') - .05)
        pins_to(HOOK[2], self.left(w('h1', 'exactly') - .05))
        pins_to(HOOK[3], self.left(w('h1', 'centre') - .05), (Indicate(h0[1], color=CORAL, scale_factor=1.08),))
        self.play(sw.animate.set_value(360.), run_time=self.left(LINE['h1']['end'] + .25), rate_func=smooth)

        # ---------------- l1: first-person line; clear back to the bare piece ----------------
        l1 = two('I did it with a compass,', 'never knew why', INK, CORAL, 96, 108)
        self.at(LINE['l1']['start'] - .05)
        self.play(swap(h0, l1), *[t.animate.set_value(0.) for t in (opA, opB, opC, l1op, l2op, xop)], FadeOut(plate), run_time=.6)
        self.remove(plate); sw.set_value(0.)
        self.at(w('l1', 'never') - .05)
        self.play(delta.arm_to(delta.get_top() + UP * .6 + RIGHT * .15), delta.surprised(), run_time=.25)
        self.play(delta.arm_rest(), run_time=.25)

        # ---------------- b1: the centre is equally far from every point on the edge ----------------
        idea = fit(head("here's the idea", 112))
        self.at(LINE['b1']['start'] - .05)
        self.play(swap(l1, idea), run_time=.36)
        rims = [pos(s, 1 / R) for s in (-2.45, -1.25, 0., 1.25, 2.45)]
        spokes = VGroup(*[DashedLine(C0, P, color=INK, stroke_width=5, dash_length=.12) for P in rims])
        ticks = VGroup(*[Line((C0 + P) / 2 - .14 * unit(np.cross(P - C0, OUT)), (C0 + P) / 2 + .14 * unit(np.cross(P - C0, OUT)), color=CORAL, stroke_width=7) for P in rims])
        qm = tex('?', 110, CORAL).move_to(C0)
        eq = two('the centre:', 'equally far from the edge', INK, TEAL, 104, 100)
        self.at(w('b1', 'same') - .05)
        self.play(swap(idea, eq), FadeIn(qm, scale=1.4), LaggedStart(*[Create(s_) for s_ in spokes], lag_ratio=.15), run_time=.9)
        self.play(LaggedStart(*[Create(t_) for t_ in ticks], lag_ratio=.15), run_time=.6)
        self.at(w('b1', 'edge') - .05)
        self.play(Wiggle(qm, scale_value=1.15, rotation_angle=.06 * TAU), run_time=.6)

        # ---------------- b2: pin two points; the probe with two strings finds the fair line ----------------
        A, B, C = [pos(s, 1 / R) for s in PINS]
        pin2 = fit(head('pin two points', 112))
        self.at(LINE['b2']['start'] - .05)
        self.play(swap(eq, pin2), FadeOut(VGroup(spokes, ticks, qm)), opA.animate.set_value(1.), opB.animate.set_value(1.), run_time=.5)
        pe, pt, trail = ValueTracker(-1.), ValueTracker(T0), ValueTracker(0.)
        self.pair = (A, B); self.pcol = TEAL
        def probe():
            P, Q = self.pair; m, d = fair(P, Q); u = unit(Q - P); X = m + pt.get_value() * d + pe.get_value() * u; g = VGroup()
            if trail.get_value() > .01 and pt.get_value() > T0 + .02:
                g.add(Line(m + T0 * d, m + pt.get_value() * d, color=self.pcol, stroke_width=8))
            g.add(strings(X, [P, Q]), Dot(X, radius=.14, color=CORAL).set_stroke(INK, 3))
            return g
        prb = always_redraw(probe)
        self.at(w('b2', 'every') - .05)
        self.play(FadeIn(prb), run_time=.3)
        same = two('equally far', 'from both', INK, TEAL)
        self.play(pe.animate.set_value(0.), swap(pin2, same), run_time=self.left(w('b2', 'both') + .1), rate_func=smooth)
        trail.set_value(1.)
        line1 = two('they all sit on', 'one straight line', INK, TEAL)
        self.play(pt.animate.set_value(4.6), swap(same, line1), run_time=self.left(w('b2', 'call') - .05), rate_func=smooth)
        fl = fit(VGroup(head('the fair line', 116, TEAL), head('(perpendicular bisector)', 70, INK)).arrange(DOWN, buff=.12))
        self.at(w('b2', 'fair') - .05)
        self.play(swap(line1, fl), l1op.animate.set_value(1.), FadeOut(prb), run_time=.5)
        self.remove(prb)

        # ---------------- b3: a third pin, a second fair line ----------------
        third = fit(head('pin a third point', 112))
        self.at(LINE['b3']['start'] - .05)
        self.play(swap(fl, third), opC.animate.set_value(1.), run_time=.45)
        self.pair = (B, C); self.pcol = GOLD; pe.set_value(0.); pt.set_value(T0); trail.set_value(1.)
        prb2 = always_redraw(probe)
        self.play(FadeIn(prb2), run_time=.25)
        self.play(pt.animate.set_value(4.6), run_time=self.left(w('b3', 'second') - .1), rate_func=smooth)
        sec = two('a second', 'fair line', INK, GOLD)
        self.play(swap(third, sec), l2op.animate.set_value(1.), FadeOut(prb2), run_time=.5)
        self.remove(prb2)

        # ---------------- b4: fair to all three: where the lines cross; the whole plate ----------------
        all3 = two('fair to', 'all three', INK, CORAL)
        self.at(w('b4', 'all') - .05)
        self.play(swap(sec, all3), run_time=.36)
        st3 = strings(C0, [A, B, C], size=58)
        crs = two("it's where", 'they cross', INK, CORAL)
        self.at(w('b4', 'cross') - .05)
        self.play(swap(all3, crs), xop.animate.set_value(1.), Create(st3[:3]), FadeIn(st3[3:]), flash(C0), run_time=.6)
        self.bring_to_front(fig)
        whole = two("there's the", 'whole plate', INK, TEAL)
        self.add(plate); self.bring_to_front(piece, st3, fig)
        self.at(w('b4', 'whole') - .05)
        self.play(swap(crs, whole), sw.animate.set_value(360.), run_time=self.left(LINE['b4']['end'] - .1), rate_func=smooth)
        self.play(delta.smile(), run_time=.3)

        # ---------------- r1: flatten the edge: the lines turn parallel; the centre runs off to infinity ----------------
        self.at(LINE['r1']['start'] - .05)
        self.play(FadeOut(VGroup(st3, plate)), run_time=.4)
        self.remove(plate); sw.set_value(0.)
        par = two('flatten the edge:', 'the lines go parallel', INK, CORAL, 104, 108)
        self.at(w('r1', 'flatten') - .05)
        self.play(swap(whole, par), run_time=.36)
        self.play(k.animate.set_value(1 / 80), run_time=self.left(w('r1', 'runs') - .05), rate_func=smooth)
        inf = two('the centre runs', 'off to infinity', INK, CORAL)
        self.play(swap(par, inf), run_time=.36)

        # ---------------- CTA, then loop back to frame 0 ----------------
        self.at(LINE['cta']['start'])
        self.play(delta.arm_to(delta.get_top() + UP * .7 + RIGHT * .3), delta.smile(), run_time=.2)
        self.play(delta.arm_rest(), run_time=.2)
        h0e = two('one broken piece:', 'find its centre', INK, CORAL)
        self.play(k.animate.set_value(1 / R), *[t.animate.set_value(x) for t, x in zip((sA, sB, sC), HOOK[0])],
                  Succession(FadeOut(inf, run_time=.15), FadeIn(h0e, run_time=.25)), run_time=max(.45, TOTAL - self.t - .02), rate_func=smooth)
        (HERE / 'audio' / 'sfx_events.json').write_text(json.dumps({'events': [], 'drift': self.drift, 'end': self.t}))

    @property
    def t(self): return self.renderer.time

    def left(self, t): return max(.3, t - self.t)

    def at(self, t):
        dt = t - self.renderer.time
        if dt > 1e-3: self.wait(dt)
        elif dt < -.06: self.drift.append((round(t, 3), round(-dt, 3)))
