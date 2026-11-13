"""Chasing Pi, Episode 2: "A hexagon proves pi can't be three." (Facebook series, ElevenLabs voice)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep2
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep2
Beats: hook race (hexagon bar 3.00 vs circle bar 3.14) -> recap (one roll) -> a compass steps the radius round the edge:
exactly 6 times -> why: six equilateral triangles, 6 x 60 = 360 -> the hexagon unfolds to 6 radii = 3 diameters -> the
circle bulges outside every side (arc 1.05 r > side 1.00 r) -> the circle unrolls longer: pi > 3 -> your turn (radius 5:
perimeter 30) -> cliffhanger: by how much? (polygons inside and outside) -> part 3.
"""
from manim import *
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from fbkit import *  # noqa: E402,F403

config.frame_height = 16; config.frame_width = 9
O = np.array([-.4, 1.6, 0.]); R = 2.2
def V(k, o=O, r=R): return o + r * np.array([np.cos(np.radians(90 + 60 * k)), np.sin(np.radians(90 + 60 * k)), 0])


class Ep2(FBScene):
    EP = 2
    PHRASES = [('why six', 'Why 6'), ('three diameters', '3 diameters'), ('six times', '6 times'), ('sixty degrees', '60°'),
               ('six sixties', '6 × 60°'), ('six radii of five', '6 radii of 5'), ('six radii', '6 radii'), ('radius of five', 'radius of 5'),
               ('thirty', '30'), ('beats three', 'beats 3'), ('be three', 'be 3'), ('than three', 'than 3'), ('part three', 'part 3'),
               ('two thousand years', '2,000 years')]

    def construct(self):
        self.setup_fb(HERE); w = self.w; L = self.LINE

        # ---------------- HOOK (0 - 2.4 s): hexagon bar vs circle bar race; the circle wins by 0.14 ----------------
        ho = np.array([-.4, 2.35, 0]); hr = 1.25
        circ0 = Circle(radius=hr, color=CORAL, stroke_width=10).move_to(ho)
        hex0 = Polygon(*[V(k, ho, hr) for k in range(6)], color=TEAL, stroke_width=9)
        U = 1.75                                                                         # one diameter on the bars; labels stay left of the buttons
        XL = -3.6
        hb = ValueTracker(.15); cb = ValueTracker(.15)
        def bars():
            g = VGroup()
            g.add(Line([XL, -.15, 0], [XL + hb.get_value() * U, -.15, 0], color=TEAL, stroke_width=22))
            g.add(Line([XL, -.85, 0], [XL + cb.get_value() * U, -.85, 0], color=CORAL, stroke_width=22))
            g.add(tex(f'{hb.get_value():.2f}', 58, TEAL).next_to([XL + hb.get_value() * U, -.15, 0], RIGHT, buff=.15))
            g.add(tex(f'{cb.get_value():.2f}', 58, CORAL).next_to([XL + cb.get_value() * U, -.85, 0], RIGHT, buff=.15))
            return g
        race = always_redraw(bars)
        lab = VGroup(head('hexagon', 50, TEAL).move_to([XL + .9, .3, 0]), head('circle', 50, CORAL).move_to([XL + .75, -1.3, 0]))
        h0 = two('a hexagon proves', tex(r'\pi \neq 3', 130, CORAL))
        self.add(circ0, hex0, race, lab, h0)
        self.play(hb.animate.set_value(3.0), cb.animate.set_value(3.0), run_time=1.5, rate_func=rate_functions.ease_out_sine)
        self.play(cb.animate.set_value(PI), run_time=.6, rate_func=smooth)
        gap = Line([XL + 3 * U, -.85, 0], [XL + PI * U, -.85, 0], color=GOLD, stroke_width=26)
        self.play(FadeIn(gap), Flash(gap.get_center(), color=GOLD, line_length=.15, flash_radius=.35), run_time=.3)
        self.start_captions()

        # ---------------- p1: last time (one roll: 3 diameters and a bit) ----------------
        prev = two('last time:', tex(r'3\ \text{diameters} + \text{a bit}', 100, CORAL))
        self.at(L['p1']['start'] - .05)
        self.play(swap(h0, prev), FadeOut(VGroup(circ0, hex0, race, lab, gap)), run_time=.5)
        self.remove(race)
        xr = ValueTracker(-3.5); rol = roller(xr, -3.5, .7, .4)
        gr = bleed(Line([-4.8, .4, 0], [4.8, .4, 0], color=INK, stroke_width=6))
        self.play(Create(gr), FadeIn(rol), run_time=.3)
        self.play(xr.animate.set_value(-3.5 + TAU * .7), run_time=self.left(w('p1', 'little') - .1), rate_func=smooth)
        rb = VGroup(*[Line([-3.5 + k * 1.4 + .03, .57, 0], [-3.5 + (k + 1) * 1.4 - .03, .57, 0], color=TEAL, stroke_width=11) for k in range(3)])
        rest = Line([-3.5 + 4.2, .57, 0], [-3.5 + TAU * .7, .57, 0], color=GOLD, stroke_width=14)
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * .5) for b in rb], lag_ratio=.3), Create(rest), run_time=.6)

        # ---------------- b1: a compass opened to the radius steps round the edge ----------------
        circ = Circle(radius=R, color=CORAL, stroke_width=10).move_to(O); odot = Dot(O, radius=.08, color=INK)
        proof = fit(head("today: the proof", 112))
        self.at(L['b1']['start'] - .05)
        self.play(swap(prev, proof), FadeOut(VGroup(rol, gr, rb, rest)), Create(circ), FadeIn(odot), run_time=.6)
        self.remove(rol)
        rad = Line(O, V(0), color=TEAL, stroke_width=9)
        rlab = tex('r', 72, TEAL).next_to(rad.get_center(), LEFT, buff=.15)
        def compass(a, b):
            """Two legs from a hinge above the chord a-b; tips at a and b."""
            m = (a + b) / 2; d = b - a; n = unit(np.array([-d[1], d[0], 0]))
            if n @ (m - O) < 0 or (abs(n @ (m - O)) < 1e-6 and n[0] > 0): n = -n     # hinge outward (or to the left on a radius)
            hinge = m + n * 1.15
            return VGroup(Line(hinge, a, color=INK, stroke_width=7), Line(hinge, b, color=INK, stroke_width=7),
                          Dot(hinge, radius=.12, color=GOLD).set_stroke(INK, 3), Line(hinge, hinge + n * .45, color=INK, stroke_width=10))
        comp = compass(O, V(0))
        cmp_h = two('open a compass', 'to the radius', INK, TEAL)
        self.at(w('b1', 'compass') - .05)
        self.play(swap(proof, cmp_h), Create(rad), FadeIn(rlab), FadeIn(comp), run_time=.6)
        # steps: tips at V(k), V(k+1); an arc mark through V(k+1); the chord drawn
        chords, marks, dots = VGroup(), VGroup(), VGroup(Dot(V(0), radius=.11, color=INK))
        self.add(dots)
        count = Integer(0, font_size=150, color=CORAL).move_to(O)
        self.at(w('b1', 'step') - .05)
        self.play(FadeOut(VGroup(rad, rlab)), Transform(comp, compass(V(0), V(1))), run_time=.3)
        step_t = (w('b2', 'six') + .25 - self.t) / 6
        for k in range(6):
            a, b = V(k), V(k + 1)
            ang = np.degrees(np.arctan2(*(b - a)[1::-1]))
            mk = Arc(radius=R, start_angle=np.radians(ang - 12), angle=np.radians(24), arc_center=a, color=GOLD, stroke_width=6)
            ch = Line(a, b, color=TEAL, stroke_width=9)
            self.play(Transform(comp, compass(a, b)), Create(mk), Create(ch), FadeIn(Dot(b, radius=.11, color=INK)),
                      *([count.animate.set_value(k + 1)] if k else []), run_time=step_t * .85)
            chords.add(ch); marks.add(mk)
            if k == 0: count.set_value(1); self.add(count)                     # the counter appears with the first step
            self.wait(step_t * .15)

        # ---------------- b2: exactly six times; every circle; a perfect hexagon ----------------
        six = two('it fits exactly', tex(r'6\ \text{times}', 130, CORAL))
        self.play(swap(cmp_h, six), FadeOut(comp), Flash(O, color=CORAL, line_length=.3, flash_radius=.9), run_time=.45)
        hexa = Polygon(*[V(k) for k in range(6)], color=TEAL, stroke_width=9).set_fill(TEAL, .12)
        allg = VGroup(circ, chords, marks, dots, *[m for m in self.mobjects if isinstance(m, Dot) and m is not odot])
        self.at(w('b2', 'every') - .05)
        self.play(FadeOut(count), allg.animate.scale(.7, about_point=O), run_time=.5)
        self.play(allg.animate.scale(1 / .7, about_point=O), run_time=.5)
        perf = two("that's a perfect", 'hexagon', INK, TEAL)
        self.at(w('b2', 'hexagon') - .1)
        self.play(swap(six, perf), FadeIn(hexa), FadeOut(marks), run_time=.45)

        # ---------------- b3: why six: six equilateral triangles; 6 x 60 = 360 ----------------
        why = fit(head('why 6?', 120))
        self.at(L['b3']['start'] - .05)
        self.play(swap(perf, why), run_time=.36)
        tri = Polygon(O, V(0), V(1), color=GOLD, stroke_width=8).set_fill(GOLD, .35)
        self.at(w('b3', 'triangle') - .05)
        self.play(FadeIn(tri), run_time=.4)
        def tick(a, b):
            m = (a + b) / 2; n = unit(np.cross(b - a, OUT)); return Line(m - .16 * n, m + .16 * n, color=CORAL, stroke_width=7)
        ticks = VGroup(tick(O, V(0)), tick(V(0), V(1)), tick(V(1), O))
        eq = two('all 3 sides', '= the radius', INK, GOLD)
        self.at(w('b3', 'sides') - .05)
        self.play(swap(why, eq), Create(ticks), run_time=.45)
        def corner(P, A, B, r=.42):
            a1, a2 = np.arctan2(*(A - P)[1::-1]), np.arctan2(*(B - P)[1::-1]); d = (a2 - a1 + PI) % TAU - PI
            return Arc(radius=r, start_angle=a1, angle=d, arc_center=P, color=CORAL, stroke_width=7)
        corners = VGroup(corner(O, V(0), V(1)), corner(V(0), V(1), O), corner(V(1), O, V(0)))
        s60 = two('every corner', tex(r'60^\circ', 130, CORAL))
        self.at(w('b3', 'sixty') - .05)
        self.play(swap(eq, s60), Create(corners), run_time=.45)
        pies = VGroup(*[Polygon(O, V(k), V(k + 1), color=GOLD, stroke_width=6).set_fill(GOLD, .3) for k in range(1, 6)])
        full = fit(tex(r'6 \times 60^\circ = 360^\circ', 120))
        self.at(w('b3', 'six', 2) - .05)                                   # 'six sixties', not 'why six'
        self.play(swap(s60, full, 'scale'), FadeOut(VGroup(ticks, corners)), LaggedStart(*[FadeIn(p) for p in pies], lag_ratio=.18), run_time=1.0)

        # ---------------- b4: the hexagon unfolds: 6 radii = 3 diameters ----------------
        so = np.array([-.4, 2.6, 0]); sr = 1.05                                     # small circle above the strips
        XS, YH, YC = -3.6, -.2, -.95
        self.at(L['b4']['start'] - .05)
        small = VGroup(Circle(radius=sr, color=CORAL, stroke_width=9).move_to(so),
                       Polygon(*[V(k, so, sr) for k in range(6)], color=TEAL, stroke_width=8).set_fill(TEAL, .12), Dot(so, radius=.06, color=INK))
        big = VGroup(circ, chords, hexa, tri, pies, odot, dots, *[m for m in self.mobjects if isinstance(m, Dot) and m.get_center()[1] > -2])
        self.play(ReplacementTransform(big, small), run_time=.6)
        sides = VGroup(*[Line(V(k, so, sr), V(k + 1, so, sr), color=TEAL, stroke_width=9) for k in range(6)])
        flat = VGroup(*[Line([XS + k * sr + .02, YH, 0], [XS + (k + 1) * sr - .02, YH, 0], color=TEAL, stroke_width=12) for k in range(6)])
        path6 = two(tex(r'\text{hexagon} = 6\ \text{radii}', 100), tex(r'= 3\ \text{diameters}', 110, TEAL))
        self.add(sides)
        self.at(w('b4', 'path') - .1)
        self.play(swap(full, path6), LaggedStart(*[ReplacementTransform(s_, f_) for s_, f_ in zip(sides, flat)], lag_ratio=.12), run_time=1.1)
        dia = VGroup(*[Brace(Line([XS + 2 * k * sr, YH, 0], [XS + 2 * (k + 1) * sr, YH, 0]), UP, buff=.12, color=INK) for k in range(3)])
        dl = VGroup(*[tex(str(k + 1), 56, INK).next_to(dia[k], UP, buff=.08) for k in range(3)])
        self.at(w('b4', 'three') - .05)
        self.play(FadeIn(dia), FadeIn(dl), run_time=.4)

        # ---------------- b5: the circle bulges outside every side; a straight line is the shortest path ----------------
        arcs = VGroup(*[Arc(radius=sr, start_angle=np.radians(90 + 60 * k), angle=np.radians(60), arc_center=so, color=CORAL, stroke_width=13) for k in range(6)])
        bulge = two('the circle bulges', 'outside every side', INK, CORAL)
        self.at(w('b5', 'bulges') - .1)
        self.play(swap(path6, bulge), LaggedStart(*[Create(a_) for a_ in arcs], lag_ratio=.1), run_time=.8)
        cmp1 = VGroup(tex(r'\text{arc}\ 1.05\,r', 64, CORAL), tex('>', 64), tex(r'\text{side}\ 1.00\,r', 64, TEAL)).arrange(RIGHT, buff=.25).move_to([-.2, 1.15, 0])
        shortest = two('a straight line is', 'the shortest path', INK, TEAL)
        self.at(w('b5', 'straight') - .05)
        self.play(swap(bulge, shortest), FadeIn(cmp1, shift=UP * .2), Indicate(arcs[0], color=CORAL, scale_factor=1.15), run_time=.5)

        # ---------------- b6: so the circle is longer: pi > 3 ----------------
        xs = ValueTracker(XS + .001)
        strip = always_redraw(lambda: Line([XS, YC, 0], [xs.get_value(), YC, 0], color=CORAL, stroke_width=14))
        self.at(L['b6']['start'] - .05)
        self.add(strip)
        self.play(xs.animate.set_value(XS + TAU * sr), FadeOut(cmp1), run_time=self.left(w('b6', 'pi') - .1), rate_func=smooth)
        g6 = Line([XS + 6 * sr, YC, 0], [XS + TAU * sr, YC, 0], color=GOLD, stroke_width=18)
        gt = fit(tex(r'\pi > 3', 170, CORAL))
        self.play(swap(shortest, gt, 'scale'), FadeIn(g6, scale=1.6), run_time=.45)                 # no flash: it would reach the buttons
        self.gesture('up')

        # ---------------- q1: your turn: radius 5, hexagon perimeter? (countdown) ----------------
        qo = np.array([-.4, 1.2, 0]); qr = 1.9
        yt = fit(head('your turn!', 120, CORAL))
        self.at(L['q1']['start'] - .05)
        self.play(swap(gt, yt), FadeOut(VGroup(small, flat, dia, dl, strip, g6, arcs)), run_time=.5)
        self.remove(strip)
        qc = Circle(radius=qr, color=CORAL, stroke_width=9).move_to(qo)
        qh = Polygon(*[V(k, qo, qr) for k in range(6)], color=TEAL, stroke_width=9).set_fill(TEAL, .1)
        qrad = VGroup(Line(qo, V(5, qo, qr), color=TEAL, stroke_width=8), tex('5', 76, TEAL).move_to((qo + V(5, qo, qr)) / 2 + np.array([.32, .22, 0])))
        q = two(tex(r'\text{radius } 5', 104), tex(r'\text{hexagon perimeter} = \ ?', 104, CORAL))
        self.at(w('q1', 'radius') - .05)
        self.play(swap(yt, q), Create(qc), Create(qh), Create(qrad), run_time=.6)
        self.at(w('q1', 'perimeter') - .05)
        self.play(Indicate(qh, color=TEAL, scale_factor=1.05), run_time=.6)
        self.at(w('q1', 'comment') - .05)
        self.gesture('up')
        self.countdown(L['q1']['end'], pos=(2.1, 3.0, 0))

        # ---------------- q2: thirty: six radii of five ----------------
        side_labels = VGroup(*[tex('5', 56, TEAL).move_to((V(k, qo, qr) + V(k + 1, qo, qr)) / 2 * 1.0 + .38 * unit((V(k, qo, qr) + V(k + 1, qo, qr)) / 2 - qo)) for k in range(6)])
        ans = two(tex(r'6 \times 5 = 30', 120, CORAL), head('six radii', 92))
        self.at(L['q2']['start'] - .05)
        self.play(swap(q, ans), LaggedStart(*[FadeIn(s_, scale=1.4) for s_ in side_labels], lag_ratio=.12), run_time=.8)

        # ---------------- c1: by how much? (polygons inside and outside) ... part 3 ----------------
        how = two(tex(r'\pi > 3', 110, CORAL), 'but by how much?', INK, INK)
        self.at(L['c1']['start'] - .05)
        self.play(swap(ans, how), FadeOut(VGroup(side_labels, qrad)), run_time=.5)
        n_in = ValueTracker(6.)
        def polys():
            n = int(round(n_in.get_value())); g = VGroup()
            g.add(Polygon(*[qo + qr * np.array([np.cos(TAU * k / n + PI / 2), np.sin(TAU * k / n + PI / 2), 0]) for k in range(n)], color=TEAL, stroke_width=7))
            ro = qr / np.cos(PI / n)
            g.add(Polygon(*[qo + ro * np.array([np.cos(TAU * k / n + PI / 2 + PI / n), np.sin(TAU * k / n + PI / 2 + PI / n), 0]) for k in range(n)], color=GOLD, stroke_width=7))
            return g
        self.remove(qh)
        pg = always_redraw(polys); self.add(pg); self.front()
        man = two('over 2,000 years ago', 'one man trapped it', INK, CORAL, 96, 108)
        self.at(w('c1', 'over') - .05)
        self.play(swap(how, man), run_time=.36)
        for n in (12, 24):
            self.play(n_in.animate.set_value(n), run_time=.9, rate_func=lambda t: 1. if t > .5 else 0.)
        card = self.next_card(3)
        p3 = two('follow for', 'part 3', INK, CORAL)
        self.at(w('c1', 'follow') - .05)
        self.play(swap(man, p3), FadeIn(card, shift=UP * .4), run_time=.5)
        self.gesture('up')
        self.finish()
