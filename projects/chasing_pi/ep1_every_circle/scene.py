"""Chasing Pi, Episode 1: "Every circle on Earth hides the same number." (Facebook series, ElevenLabs voice)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep1
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep1
Text-only proof for the safe-zone check: FB_TEXT_ONLY=1 manim ... (hides objects that are meant to run off the frame)

Facebook rules (../SERIES_PLAN.md): full-bleed paper, no flat margins; frame 0 already moving with the claim on screen;
3.14 by 2.5 s; burned-in captions from 2.6 s; at least 61 s; text inside the UI-safe area.
Beats: hook roll -> "I thought pi was a button" -> coin, plate, wheel each roll one turn -> 3 diameters and a bit ->
why: every circle is a zoomed copy (double the width, double the way around, ratio stuck at 3.14) -> the name, digits
-> your turn (1 m bike wheel, countdown, 3.14 m) -> cliffhanger: is it exactly 3? the hexagon, part 2.
"""
from manim import *
import json
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'src')); sys.path.insert(0, str(HERE.parent))
from characters.delta import DeltaCharacter  # noqa: E402
from fbkit import *  # noqa: E402,F403

config.frame_height = 16; config.frame_width = 9
TL, WT, LINE = load_audio(HERE)
w = make_w(WT)
TOTAL = TL['duration'] + .3
O = np.array([-.4, 1.7, 0.])
DIGITS = '3.14159265358979323846264338327950288419716939937510582097494459'


def roller(xt, x0, r, gy, kind, paint=CORAL):
    """A circle rolling right along y = gy from centre x0; the rim's paint is laid on the ground as it turns."""
    def f():
        if TEXT_ONLY: return VGroup()                                   # runs off the frame by design
        x = xt.get_value(); c = np.array([x, gy + r, 0]); turn = (x - x0) / r; g = VGroup()
        if kind == 'coin':
            g.add(Circle(radius=r, color=INK, stroke_width=7).set_fill(GOLD, 1).move_to(c), Circle(radius=r * .72, color='#B9861A', stroke_width=4).move_to(c))
        elif kind == 'plate':
            g.add(Circle(radius=r, color=INK, stroke_width=7).set_fill('#FFFDF7', 1).move_to(c), Circle(radius=r * .78, color=TEAL, stroke_width=5).move_to(c))
        else:
            g.add(Circle(radius=r, color=INK, stroke_width=9).set_fill(BG, 1).move_to(c))
        left = TAU - turn
        if left > 1e-3:
            g.add(Arc(radius=r, start_angle=-PI / 2, angle=-left, arc_center=c, color=paint, stroke_width=12 if r < .8 else 15).rotate(-turn, about_point=c))
        if kind in ('wheel', 'bike'):
            for k in range(12 if kind == 'bike' else 6):
                a = -turn + k * TAU / (12 if kind == 'bike' else 6)
                g.add(Line(c, c + r * .93 * np.array([np.cos(a), np.sin(a), 0]), color=INK, stroke_width=3 if kind == 'bike' else 5))
            g.add(Dot(c, radius=.09, color=INK))
        else:                                                              # a mark so the turning shows
            a = -turn + PI / 2; g.add(Dot(c + r * .45 * np.array([np.cos(a), np.sin(a), 0]), radius=.06, color=INK))
        if x - x0 > 1e-3: g.add(Line([x0, gy, 0], [x, gy, 0], color=paint, stroke_width=12 if r < .8 else 15))
        return g
    return always_redraw(f)


def diam_bars(x0, d, gy, n=3, lift=.17, sw=11):
    bars = VGroup(*[Line([x0 + k * d + .03, gy + lift, 0], [x0 + (k + 1) * d - .03, gy + lift, 0], color=TEAL, stroke_width=sw) for k in range(n)])
    rest = Line([x0 + n * d, gy + lift, 0], [x0 + PI * d, gy + lift, 0], color=GOLD, stroke_width=sw + 3)
    return bars, rest


class Ep1(Scene):
    def construct(self):
        self.drift = []
        self.always_update_mobjects = True          # captions and redraws must update during waits too
        self.add(paper())
        floor = Line([-4.0, -3.72, 0], [-2.75, -3.72, 0], color=INK, stroke_width=16)
        delta = DeltaCharacter().scale(.95); delta.move_to([-3.35, 0, 0]); delta.shift(UP * (-3.72 + .1 - delta.get_bottom()[1]))
        eyes_h = [e.height for e in delta.eyes]
        def blink(m):
            t = self.renderer.time % 3.3
            for e, h in zip(m, eyes_h): e.stretch_to_fit_height(h * (.15 if 3.14 < t < 3.26 else 1.))
        delta.eyes.add_updater(blink)

        # ---------------- HOOK (0 - 2.6 s): the wheel is already rolling on frame 0; 3.14 lands by 2.5 s ----------------
        R0, GY0, X0 = 1.1, .3, -3.9
        ground0 = bleed(Line([-4.8, GY0, 0], [4.8, GY0, 0], color=INK, stroke_width=8))
        xh = ValueTracker(X0); wheel0 = roller(xh, X0, R0, GY0, 'wheel')
        h0 = two('every circle hides', 'the same number', INK, CORAL, 100, 116)
        self.add(ground0, wheel0, floor, delta, h0)
        self.play(xh.animate.set_value(X0 + TAU * R0), run_time=1.65, rate_func=rate_functions.ease_out_sine)
        bars0, rest0 = diam_bars(X0, 2 * R0, GY0, sw=14)
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * .8) for b in bars0], lag_ratio=.35), run_time=.5)
        pi0 = tex(r'3.14\ldots', 170, CORAL).move_to([CX, 3.1, 0])
        self.play(Create(rest0), FadeIn(pi0, scale=1.6), run_time=.3)
        caps = captions(self, caption_chunks(WT, LINE, [l['id'] for l in TL['lines'] if l['id'] != 'h1']))
        tag = series_tag(1)
        self.add(caps)

        # ---------------- l1: "Honestly? I used to think pi was just a button on my calculator." ----------------
        self.at(w('l1', 'honestly') - .05)
        self.play(delta.arm_to(delta.get_top() + UP * .5 + RIGHT * .35), delta.surprised(), FadeIn(tag, shift=DOWN * .2), run_time=.3)
        self.play(delta.arm_rest(), run_time=.3)
        key = VGroup(RoundedRectangle(corner_radius=.3, width=2.3, height=2.1, color=INK, stroke_width=8).set_fill('#FFFDF7', 1),
                     tex(r'\pi', 170, INK)).move_to(O + DOWN * .5)
        screen = VGroup(RoundedRectangle(corner_radius=.15, width=5.0, height=1.0, color=INK, stroke_width=6).set_fill('#DDE8D5', 1),
                        Text('3.14159265', font='DejaVu Sans Mono', font_size=40, color=INK)).move_to(O + UP * 1.55)
        hb = two(tex(r'\text{I thought }\pi\text{ was}', 100), 'just a button', INK, CORAL, 100, 116)
        self.at(w('l1', 'i') - .05)
        self.play(swap(h0, hb), FadeOut(VGroup(wheel0, bars0, rest0, pi0), shift=DOWN * .4), FadeIn(key, scale=.8), FadeIn(screen[0]), run_time=.5)
        self.remove(wheel0)
        self.at(w('l1', 'button') - .05)
        self.play(key.animate.scale(.86).set_fill(YELLOW, 1), rate_func=there_and_back, run_time=.3)
        self.play(FadeIn(screen[1], shift=LEFT * .3), run_time=.3)

        # ---------------- b1: a coin, a plate, a giant wheel each roll one full turn ----------------
        rows = [('coin', .5, 3.0), ('plate', .8, 1.3), ('wheel', 1.1, -1.25)]
        XS = -3.9
        grounds = VGroup(*[bleed(Line([-4.8, gy, 0], [4.8, gy, 0], color=INK, stroke_width=6)) for _, _, gy in rows])
        xts = [ValueTracker(XS) for _ in rows]
        rolls = [roller(xt, XS, r, gy, k) for xt, (k, r, gy) in zip(xts, rows)]
        roll_h = two('roll it', 'one full turn', INK, CORAL)
        self.at(LINE['b1']['start'] - .05)
        self.play(swap(hb, roll_h), FadeOut(VGroup(key, screen), shift=UP * .3), FadeOut(ground0), Create(grounds), run_time=.6)
        self.play(*[FadeIn(r_) for r_ in rolls], run_time=.3)
        self.at(w('b1', 'coin') - .05)
        self.play(xts[0].animate.set_value(XS + TAU * .5), run_time=self.left(w('b1', 'then') - .1), rate_func=smooth)
        self.at(w('b1', 'plate') - .05)
        self.play(xts[1].animate.set_value(XS + TAU * .8), run_time=self.left(w('b1', 'then', 2) - .05), rate_func=smooth)
        self.at(w('b1', 'wheel') - .3)
        self.play(xts[2].animate.set_value(XS + TAU * 1.1), run_time=self.left(w('b2', 'three') - .15), rate_func=smooth)

        # ---------------- b2: three diameters ... and a little bit more ----------------
        rb = [diam_bars(XS, 2 * r, gy, sw=10 if r < .8 else 12) for _, r, gy in rows]
        h3 = two(tex(r'3\ \text{diameters}', 108), '+ a little bit', INK, GOLD, 108, 116)
        self.play(swap(roll_h, h3), run_time=.36)
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * .6) for bars, _ in rb for b in bars], lag_ratio=.07), run_time=.6)
        self.at(w('b2', 'little') - .05)
        self.play(*[Create(rest) for _, rest in rb], *[Flash(rest.get_center(), color=GOLD, line_length=.15, flash_radius=.35) for _, rest in rb[:2]], run_time=.5)

        # ---------------- b3: 3.14, every single circle ----------------
        h314 = fit(VGroup(tex(r'3.14', 160, CORAL), head('every time', 92)).arrange(RIGHT, buff=.35))
        self.at(w('b3', 'three') - .05)
        self.play(swap(h3, h314, 'scale'), run_time=.4)
        self.at(w('b3', 'every') - .05)
        self.play(*[Indicate(rest, color=CORAL, scale_factor=1.6) for _, rest in rb], run_time=.6)

        # ---------------- b4: why it can't change: every circle is a zoomed copy ----------------
        why = fit(head("here's why", 116))
        self.at(LINE['b4']['start'] - .05)
        statics = [bleed(Circle(radius=r, color=INK, stroke_width=8).set_fill(f, 1).move_to([XS + TAU * r, gy + r, 0]))
                   for (k, r, gy), f in zip(rows, (GOLD, '#FFFDF7', BG))]
        self.add(*statics[::-1]); self.bring_to_front(caps)                 # largest at the back
        self.remove(*rolls)
        self.play(swap(h314, why), FadeOut(VGroup(grounds, *[VGroup(b, rs) for b, rs in rb])), run_time=.5)
        self.at(w('b4', 'every') - .05)
        self.play(*[s_.animate.move_to(O) for s_ in statics], run_time=.8, rate_func=smooth)
        zc = two('every circle is', 'a zoomed copy', INK, CORAL)
        self.at(w('b4', 'zoomed') - .1)
        self.play(swap(why, zc), *[s_.animate.scale_to_fit_width(2.0).set_fill(opacity=0).set_stroke(INK, 9) for s_ in statics], run_time=.8)
        self.at(w('b4', 'other') - .05)
        self.play(Flash(O + RIGHT * 1.0, color=CORAL, line_length=.2, flash_radius=.4), run_time=.45)

        # ---------------- b5: double the width, double the way around; the ratio is stuck at 3.14 ----------------
        rr = ValueTracker(1.)
        def gauge():
            r = rr.get_value(); g = VGroup()
            g.add(Circle(radius=r, color=CORAL, stroke_width=11).move_to(O))
            g.add(Line(O + LEFT * r, O + RIGHT * r, color=TEAL, stroke_width=9), Dot(O, radius=.07, color=INK))
            row1 = VGroup(head('across', 56, TEAL), tex(f'{2 * r:.2f}', 62, TEAL), head('around', 56, CORAL), tex(f'{TAU * r:.2f}', 62, CORAL)).arrange(RIGHT, buff=.2)
            row2 = VGroup(tex(r'\text{around}\div\text{across}=', 62), tex('3.14', 72, INK)).arrange(RIGHT, buff=.2)
            for row in (row1, row2):
                if row.width > 6.0: row.scale_to_fit_width(6.0)                 # stays left of the button column
            g.add(row1.move_to([-.2, -.8, 0]), row2.move_to([-.2, -1.45, 0]))       # clear of Delta's head
            return g
        self.at(w('b5', 'double') - .05)
        gg = always_redraw(gauge)
        self.remove(*statics); self.add(gg)
        dbl = two('double the width,', 'double the way around', INK, CORAL, 100, 100)
        self.play(swap(zc, dbl), run_time=.36)
        self.play(rr.animate.set_value(2.), run_time=self.left(w('b5', 'too') + .2), rate_func=smooth)
        stuck = fit(VGroup(head('ratio stuck at', 96), tex('3.14', 150, CORAL)).arrange(RIGHT, buff=.3))
        self.at(w('b5', 'so') - .05)
        self.play(swap(dbl, stuck), run_time=.36)
        self.play(rr.animate.set_value(1.25), run_time=self.left(w('b5', 'three') - .05), rate_func=smooth)
        self.play(Indicate(stuck[1], color=CORAL, scale_factor=1.08), run_time=.5)

        # ---------------- b6: its name; the digits never end ----------------
        nm = two('that number', 'has a name', INK, CORAL)
        self.at(LINE['b6']['start'] - .05)
        self.play(swap(stuck, nm), run_time=.36)
        big_pi = tex(r'\pi', 330, CORAL).move_to(O)
        self.at(w('b6', 'pi') - .05)
        gstat = gauge(); self.remove(gg); self.add(gstat)
        name_h = two('its name:', tex(r'\pi', 150, CORAL))
        self.play(FadeOut(gstat), FadeIn(big_pi, scale=1.8), swap(nm, name_h), run_time=.4)
        ribbon = bleed(Text(DIGITS, font='DejaVu Sans Mono', font_size=56, color=INK))
        ribbon.move_to([0, -1.4, 0]).align_to([-1.2, 0, 0], LEFT)
        ribbon.add_updater(lambda m, dt: m.shift(LEFT * 3.2 * dt))          # keeps streaming during the swaps
        dig_h = two('its digits', 'never end', INK, CORAL)
        self.at(w('b6', 'digits') - .05)
        self.add(ribbon); self.bring_to_front(caps)
        self.play(swap(name_h, dig_h), run_time=.36)
        self.wait(self.left(LINE['q1']['start'] - .05))

        # ---------------- q1: your turn: a 1 m bike wheel, one full turn: how far? (countdown) ----------------
        XB, GB, RB = -3.4, .1, 1.0
        groundb = bleed(Line([-4.8, GB, 0], [4.8, GB, 0], color=INK, stroke_width=7))
        xb = ValueTracker(XB); bike = roller(xb, XB, RB, GB, 'bike')
        yt = fit(head('your turn!', 120, CORAL))
        self.play(FadeOut(VGroup(big_pi, ribbon)), swap(dig_h, yt), Create(groundb), FadeIn(bike), run_time=.5)
        ribbon.clear_updaters(); self.remove(ribbon); self.bring_to_front(caps)
        bike_d = VGroup(Line([XB, GB + .02, 0], [XB, GB + 2 * RB - .02, 0], color=TEAL, stroke_width=9),
                        tex(r'1\ \text{m}', 70, TEAL).move_to([XB + .62, GB + 2 * RB + .45, 0]))
        q = two(tex(r'\text{wheel: } 1\ \text{m across}', 100), tex(r'\text{one turn} = \ ?', 116, CORAL))
        self.at(w('q1', 'metre') - .05)
        self.play(swap(yt, q), Create(bike_d[0]), FadeIn(bike_d[1]), run_time=.5)
        turn_arrow = bleed(Arc(radius=RB + .35, start_angle=PI / 2, angle=-TAU * .85, arc_center=[XB, GB + RB, 0], color=CORAL, stroke_width=8).add_tip(tip_length=.25))
        self.at(w('q1', 'one', 2) - .05)
        self.play(Create(turn_arrow), run_time=.7)
        qmark = VGroup(DashedLine([XB, GB - .35, 0], [XB + TAU * RB, GB - .35, 0], color=CORAL, dash_length=.15, stroke_width=6),
                       tex('?', 110, CORAL).move_to([XB + TAU * RB, GB - .95, 0]))
        self.at(w('q1', 'how') - .05)
        self.play(Create(qmark[0]), FadeIn(qmark[1], scale=1.5), run_time=.6)
        self.at(w('q1', 'drop') - .05)
        self.play(delta.arm_to(delta.get_top() + UP * .6 + RIGHT * .3), run_time=.3)
        self.play(delta.arm_rest(), run_time=.3)
        for k, n in enumerate(('3', '2', '1')):
            self.at(LINE['q1']['end'] + .02 + k)
            num = tex(n, 230, CORAL).move_to([1.2, 2.6, 0])
            self.play(FadeIn(num, scale=1.6), run_time=.25)
            self.play(FadeOut(num, scale=.6), run_time=.6)

        # ---------------- q2: about 3.14 metres ----------------
        self.at(LINE['q2']['start'] - .05)
        self.play(FadeOut(VGroup(turn_arrow, bike_d)), run_time=.2)
        self.play(xb.animate.set_value(XB + TAU * RB), run_time=self.left(w('q2', 'four') - .05), rate_func=smooth)
        ans = tex(r'3.14\ \text{m}', 96, CORAL).move_to([XB + TAU * RB - 1.6, GB - .95, 0])     # left of the button column
        a_h = two('one turn =', tex(r'3.14\ \text{m}', 130, CORAL))
        self.play(Transform(qmark[1], ans), swap(q, a_h), run_time=.4)
        self.at(w('q2', 'did') - .05)
        self.play(delta.arm_to(delta.get_top() + UP * .7 + RIGHT * .3), delta.smile(), run_time=.3)
        self.play(delta.arm_rest(), run_time=.3)

        # ---------------- c1: a little more than 3 ... but is it exactly 3? next: the hexagon ----------------
        big = Circle(radius=2.0, color=CORAL, stroke_width=11).move_to(O)
        gt3 = fit(tex(r'\pi > 3', 160, CORAL))
        self.at(LINE['c1']['start'] - .05)
        sweep = ValueTracker(0.)
        radius = always_redraw(lambda: Line(O, O + 2.0 * np.array([np.cos(sweep.get_value()), np.sin(sweep.get_value()), 0]), color=TEAL, stroke_width=8))
        self.play(FadeOut(VGroup(bike, groundb, qmark)), swap(a_h, gt3, 'scale'), Create(big), run_time=.7)
        self.remove(bike); self.add(sweep, radius, Dot(O, radius=.08, color=INK))
        sweep.add_updater(lambda m, dt: m.increment_value(1.1 * dt))            # a radius keeps sweeping while the question hangs
        ex3 = fit(tex(r'\pi = 3\ ?', 160, INK))
        self.at(w('c1', 'but') - .05)
        self.play(swap(gt3, ex3, 'scale'), run_time=.4)
        hexa = Polygon(*[O + 2.0 * np.array([np.cos(k * PI / 3), np.sin(k * PI / 3), 0]) for k in range(6)], color=TEAL, stroke_width=10)
        nx = two('next episode:', 'the hexagon', INK, TEAL)
        self.at(w('c1', 'next') - .05)
        self.play(swap(ex3, nx), Create(hexa), FadeOut(radius), run_time=1.0)
        sweep.clear_updaters()
        self.at(w('c1', 'hexagon') - .05)
        self.play(Indicate(hexa, color=TEAL, scale_factor=1.06), run_time=.6)
        p2 = two('follow for', 'part 2', INK, CORAL)
        ct_ = Text('PART 2  ·  TOMORROW', font='Inter', weight=BOLD, font_size=34, color='#FFFDF7')
        card = VGroup(RoundedRectangle(corner_radius=.25, width=ct_.width + .7, height=ct_.height + .45, stroke_width=0).set_fill(CORAL, 1), ct_).move_to([CX, -1.3, 0])
        card[1].move_to(card[0])
        self.at(w('c1', 'follow') - .05)
        self.play(swap(nx, p2), FadeIn(card, shift=UP * .4), delta.arm_to(delta.get_top() + UP * .7 + RIGHT * .3), run_time=.5)
        self.play(delta.arm_rest(), run_time=.3)
        self.wait(max(.1, TOTAL - self.t))
        (HERE / 'audio' / 'sfx_events.json').write_text(json.dumps({'events': [], 'drift': self.drift, 'end': self.t}))

    @property
    def t(self): return self.renderer.time

    def left(self, t): return max(.3, t - self.t)

    def at(self, t):
        dt = t - self.renderer.time
        if dt > 1e-3: self.wait(dt)
        elif dt < -.06: self.drift.append((round(t, 3), round(-dt, 3)))
