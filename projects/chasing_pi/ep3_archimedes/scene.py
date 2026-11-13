"""Chasing Pi, Episode 3: "One man trapped pi with no calculator." (Facebook series, ElevenLabs voice)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep3
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep3
Beats: hook (polygons inside and outside double to 96 sides; the bounds close on pi) -> recap (hexagon inside: pi > 3)
-> Archimedes adds an outside hexagon (inside shorter, outside longer) -> pi stuck between 3 and 3.46 (number line) ->
12, 24, 48, 96 sides -> both hug the circle, the gap shrinks (the line zooms) -> 3 10/71 < pi < 3 1/7, by hand ->
your turn (the two decimals they share) -> 3.14 -> cliffhanger: the space inside; peel a circle -> part 4.
Perimeters are in diameters: inside n sin(pi/n), outside n tan(pi/n), computed every frame.
"""
from manim import *
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from fbkit import *  # noqa: E402,F403

config.frame_height = 16; config.frame_width = 9
O = np.array([-.4, 1.95, 0.]); R = 2.0
NL_Y, NL_X0, NL_X1 = -1.75, -2.3, 2.85                       # number line, right of Delta and left of the buttons


def inner(n): return n * np.sin(PI / n)
def outer(n): return n * np.tan(PI / n)


class Ep3(FBScene):
    EP = 3
    TAIL = 1.2
    PHRASES = [('than three', 'than 3'), ('between three', 'between 3'), ('three point four six', '3.46'),
               ('three point one four zero eight', '3.1408'), ('three point one four two nine', '3.1429'),
               ('ninety-six sides', '96 sides'), ('ninety-six', '96'), ('twelve', '12'), ('twenty-four', '24'), ('forty-eight', '48'),
               ('two decimals', '2 decimals'), ('two thousand years', '2,000 years'), ('part four', 'part 4')]

    def construct(self):
        self.setup_fb(HERE); w = self.w; L = self.LINE
        n_t = ValueTracker(6.); show_out = ValueTracker(1.); show_in = ValueTracker(1.)

        def polys():
            n = int(round(n_t.get_value())); g = VGroup()
            g.add(Circle(radius=R, color=CORAL, stroke_width=9).move_to(O))
            if show_in.get_value() > .01:
                g.add(Polygon(*[O + R * np.array([np.cos(TAU * k / n + PI / 2), np.sin(TAU * k / n + PI / 2), 0]) for k in range(n)],
                              color=TEAL, stroke_width=7 if n < 40 else 5).set_stroke(opacity=show_in.get_value()))
            if show_out.get_value() > .01:
                ro = R / np.cos(PI / n)
                g.add(Polygon(*[O + ro * np.array([np.cos(TAU * k / n + PI / 2 + PI / n), np.sin(TAU * k / n + PI / 2 + PI / n), 0]) for k in range(n)],
                              color=GOLD, stroke_width=7 if n < 40 else 5).set_stroke(opacity=show_out.get_value()))
            return g

        def readouts():
            n = int(round(n_t.get_value())); g = VGroup()
            row = VGroup(tex(f'{inner(n):.4f}', 66, TEAL).set_opacity(show_in.get_value()), tex('<', 66), tex(r'\pi', 74, CORAL), tex('<', 66).set_opacity(show_out.get_value()),
                         tex(f'{outer(n):.4f}', 66, GOLD).set_opacity(show_out.get_value())).arrange(RIGHT, buff=.22)
            g.add(row.move_to([.15, -.55, 0]))
            g.add(head(f'{n} sides', 54, INK).move_to([.15, -1.12, 0]))
            return g

        lo, hi = ValueTracker(2.9), ValueTracker(3.55)               # the number line's window
        nl_op = ValueTracker(0.)
        def numline():
            if nl_op.get_value() < .01: return VGroup()
            a, b = lo.get_value(), hi.get_value(); n = int(round(n_t.get_value()))
            X = lambda v: NL_X0 + (v - a) / (b - a) * (NL_X1 - NL_X0)
            op = nl_op.get_value(); g = VGroup(Line([NL_X0, NL_Y, 0], [NL_X1, NL_Y, 0], color=INK, stroke_width=5).set_opacity(op))
            vi, vo = (inner(n), outer(n)) if self.nl_mode == 'poly' else (3 + 10 / 71, 3 + 1 / 7)
            if show_out.get_value() < .5: vo = b
            x0, x1 = max(NL_X0, X(vi)), min(NL_X1, X(vo))
            g.add(Line([x0, NL_Y, 0], [x1, NL_Y, 0], color=GOLD, stroke_width=18).set_opacity(.55 * op))
            for v, c in ((vi, TEAL), (vo, GOLD)):
                if NL_X0 <= X(v) <= NL_X1: g.add(Line([X(v), NL_Y - .2, 0], [X(v), NL_Y + .2, 0], color=c, stroke_width=7).set_opacity(op))
            g.add(Dot([X(PI), NL_Y, 0], radius=.1, color=CORAL).set_opacity(op))
            step = 10 ** np.floor(np.log10((b - a) / 3)); first = np.ceil(a / step) * step
            for v in np.arange(first, b + 1e-9, step):
                if NL_X0 + .2 < X(v) < NL_X1 - .2:
                    g.add(Line([X(v), NL_Y - .1, 0], [X(v), NL_Y + .1, 0], color=INK, stroke_width=3).set_opacity(op))
                    dec = max(0, int(-np.log10(step) + .5))
                    g.add(tex(f'{v:.{dec}f}', 36, INK).move_to([X(v), NL_Y - .42, 0]).set_opacity(op))
            return g

        self.nl_mode = 'poly'
        pg, ro_, nl = always_redraw(polys), always_redraw(readouts), always_redraw(numline)
        h0 = two('he trapped', tex(r'\pi\ \text{with no calculator}', 104, CORAL))

        # ---------------- HOOK (0 - 2.2 s): 6 -> 96 sides at once; the bounds close on pi ----------------
        self.add(pg, ro_, h0)
        for n in (12, 24, 48, 96):
            self.play(n_t.animate.set_value(n), run_time=.5, rate_func=lambda t: 1. if t > .15 else 0.)
        self.start_captions()

        # ---------------- p1: last time: a hexagon inside proved pi > 3 ----------------
        prev = two('last time:', tex(r'\pi > 3', 120, CORAL))
        self.at(L['p1']['start'] - .05)
        n_t.set_value(6); show_out.set_value(0.)
        self.play(swap(h0, prev), run_time=.4)
        self.at(w('p1', 'hexagon') - .05)
        self.play(show_in.animate.set_value(.25), rate_func=there_and_back, run_time=.6)

        # ---------------- b1: Archimedes adds an outside hexagon: inside shorter, outside longer ----------------
        arch = two('Archimedes added', 'a second hexagon', INK, GOLD)
        self.at(L['b1']['start'] - .05)
        self.play(swap(prev, arch), run_time=.4)
        self.at(w('b1', 'second') - .05)
        self.play(show_out.animate.set_value(1.), run_time=.6)
        ins = two('inside:', 'shorter', INK, TEAL)
        self.at(w('b1', 'inside') - .05)
        self.play(swap(arch, ins), show_in.animate.set_value(.2), rate_func=there_and_back, run_time=.5)
        outs = two('outside:', 'longer', INK, GOLD)
        self.at(w('b1', 'outside', 2) - .05)
        self.play(swap(ins, outs), run_time=.36)
        self.play(show_out.animate.set_value(.2), rate_func=there_and_back, run_time=.5)

        # ---------------- b2: pi stuck between 3 and 3.46 (number line) ----------------
        stuck = fit(tex(r'3 < \pi < 3.46', 130, CORAL))
        self.at(L['b2']['start'] - .05)
        self.add(nl); self.front()
        self.play(swap(outs, stuck, 'scale'), nl_op.animate.set_value(1.), run_time=.6)
        self.at(w('b2', 'three', 2) - .05)
        self.play(Indicate(ro_, color=GOLD, scale_factor=1.05), run_time=.5)

        # ---------------- b3: doubled: 12, 24, 48, 96 ----------------
        dbl = two('then he doubled', 'the sides', INK, CORAL)
        self.at(L['b3']['start'] - .05)
        self.play(swap(stuck, dbl), run_time=.36)
        for word, n in (('twelve', 12), ('twenty-four', 24), ('forty-eight', 48), ('ninety-six', 96)):
            self.at(w('b3', word) - .05)
            self.play(n_t.animate.set_value(n), Flash(O + UP * R, color=CORAL, line_length=.15, flash_radius=.3), run_time=.4,
                      rate_func=lambda t: 1. if t > .1 else 0.)

        # ---------------- b4: both shapes hug the circle tighter; the gap shrinks (zoom the line) ----------------
        hug = two('both hug the circle,', 'the gap shrinks', INK, GOLD)
        self.at(L['b4']['start'] - .05)
        self.play(swap(dbl, hug), run_time=.36)
        self.play(lo.animate.set_value(3.12), hi.animate.set_value(3.165), run_time=self.left(L['b4']['end'] + .2), rate_func=smooth)

        # ---------------- b5: 3 10/71 < pi < 3 1/7, all by hand, over 2,000 years ago ----------------
        frac = two(tex(r'3\tfrac{10}{71} < \pi < 3\tfrac{1}{7}', 116, CORAL), tex(r'3.1408 \qquad\qquad 3.1429', 80, INK))
        self.at(L['b5']['start'] - .05)
        self.play(swap(hug, frac), run_time=.4)
        self.nl_mode = 'archimedes'
        self.at(w('b5', 'three') - .05)
        self.play(Indicate(frac[1], color=TEAL, scale_factor=1.0), run_time=.6)       # colour only: the line is full width
        hand = two('all by hand,', 'over 2,000 years ago', INK, CORAL, 104, 100)
        self.at(w('b5', 'all') - .05)
        self.play(swap(frac, hand), run_time=.36)
        self.gesture('up')

        # ---------------- q1: your turn: the two decimals both numbers share (countdown) ----------------
        nums = VGroup(tex('3.1408', 120, TEAL), tex('3.1429', 120, GOLD)).arrange(DOWN, buff=.35).move_to(O)
        box = SurroundingRectangle(VGroup(nums[0][0][:4], nums[1][0][:4]), color=CORAL, buff=.12, stroke_width=7)
        yt = fit(head('your turn!', 120, CORAL))
        self.at(L['q1']['start'] - .05)
        self.play(swap(hand, yt), FadeOut(VGroup(pg, ro_, nl)), FadeIn(nums, shift=UP * .3), run_time=.5)
        self.remove(pg, ro_, nl)
        q = two('same first', tex(r'2\ \text{decimals?}', 120, CORAL))
        self.at(w('q1', 'same') - .05)
        self.play(swap(yt, q), run_time=.36)
        self.at(w('q1', 'comment') - .05)
        self.gesture('up')
        self.countdown(L['q1']['end'], pos=(2.2, 3.4, 0))

        # ---------------- q2: 3.14: the pi we still use ----------------
        a314 = two(tex(r'3.14', 150, CORAL), 'the pi we still use', INK, INK, 104, 96)
        self.at(L['q2']['start'] - .05)
        self.play(swap(q, a314), Create(box), run_time=.5)

        # ---------------- c1: the edge, then the space inside; peel a circle -> part 4 ----------------
        cc = Circle(radius=R, color=CORAL, stroke_width=12).move_to(O)
        edge = two('now: any', "circle's edge", INK, CORAL)
        self.at(L['c1']['start'] - .05)
        self.play(swap(a314, edge), FadeOut(VGroup(nums, box)), Create(cc), run_time=.7)
        rings = VGroup(*[Circle(radius=R * (k + .5) / 8, color=TEAL, stroke_width=26 * R / 8 * 6).move_to(O).set_stroke(opacity=.35 + .06 * k) for k in range(8)])
        inside = two('but the space', 'inside?', INK, TEAL)
        self.at(w('c1', 'space') - .05)
        self.play(swap(edge, inside), LaggedStart(*[Create(r_) for r_ in rings], lag_ratio=.1), run_time=.9)
        self.front()
        peel = two('next episode:', 'peel a circle', INK, TEAL)
        flat = Line([-3.0, -1.4, 0], [-3.0 + TAU * R * 7.5 / 8 * .45, -1.4, 0], color=TEAL, stroke_width=26 * R / 8 * 6).set_stroke(opacity=.77)
        self.at(w('c1', 'next') - .05)
        self.play(swap(inside, peel), ReplacementTransform(rings[-1].copy(), flat), run_time=1.0)
        card = self.next_card(4)
        p4 = two('follow for', 'part 4', INK, CORAL)
        self.at(w('c1', 'follow') - .05)
        self.play(swap(peel, p4), FadeIn(card, shift=UP * .4), run_time=.5)
        self.gesture('up')
        self.finish()
