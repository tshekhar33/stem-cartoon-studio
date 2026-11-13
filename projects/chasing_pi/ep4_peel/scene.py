"""Chasing Pi, Episode 4: "Peel a circle open, and it becomes a triangle." (Facebook series, ElevenLabs voice)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep4
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep4
Beats: hook (the rings peel open into a triangle) -> recap (the edge: pi x width) -> the inside as rings (an onion) ->
cut edge to centre, peel every ring flat -> strips: the outer one is the whole way round, the centre a point -> stacked:
a triangle, base 2 pi r, height r -> area = 1/2 x 2 pi r x r = pi r^2 -> your turn (pizza r = 10 cm: about 314 cm^2) ->
cliffhanger: into 3D, a cone inside a can -> part 5.
The peel keeps every ring's length: ring k unrolls along arcs of growing radius (same arc length 2 pi r_k), so each strip
is exactly 2 pi r_k long.
"""
from manim import *
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from fbkit import *  # noqa: E402,F403

config.frame_height = 16; config.frame_width = 9
N = 12                      # rings
RS = 1.05                   # radius used for the peel (the triangle's base 2 pi r = 6.6 fits the safe width)
OC = np.array([-.4, 2.75, 0.])    # circle centre during the peel
YB = -.45                   # triangle base
CXT = -.4                   # triangle axis


def ring_curve(k, s, lift):
    """Ring k unrolled by s (0 circle .. 1 straight), keeping its length; lift (0..1) moves it from the circle to its
    place in the stack. Returns points of the open curve (cut at the bottom)."""
    t = RS / N; r = (k + .5) * t
    yb0 = OC[1] - r                                          # bottom of the ring on the circle
    yb1 = YB + (N - 1 - k) * t + t / 2                       # its row in the triangle (outer ring at the bottom)
    yb = yb0 + (yb1 - yb0) * lift
    span = PI * (1 - s) + 1e-4; rho = r * PI / span          # arc of radius rho with the same length 2 pi r
    al = np.linspace(-span, span, 90)
    return np.c_[CXT + rho * np.sin(al), yb + rho * (1 - np.cos(al)), np.zeros_like(al)]


def rings_mob(s, lift, op=1.):
    g = VGroup()
    t = RS / N
    for k in range(N):
        col = interpolate_color(ManimColor(TEAL), ManimColor('#BFE8E6'), (k % 2) * .55 + .45 * k / N)
        g.add(VMobject(stroke_color=col, stroke_width=t * 100 * 1.02).set_points_smoothly(ring_curve(k, s, lift)).set_stroke(opacity=op))
    return g


class Ep4(FBScene):
    EP = 4
    TAIL = 1.0
    PHRASES = [('two pi r', '2πr'), ('pi r squared', 'πr²'), ('half of 2πr', '½ × 2πr'), ('radius of ten centimetres', 'radius of 10 cm'),
               ('three hundred and fourteen square centimetres', '314 cm²'), ('three D', '3D'), ('part five', 'part 5')]

    def construct(self):
        self.setup_fb(HERE); w = self.w; L = self.LINE
        s_t, l_t, op_t = ValueTracker(.12), ValueTracker(0.), ValueTracker(1.)
        rings = always_redraw(lambda: rings_mob(s_t.get_value(), l_t.get_value(), op_t.get_value()))

        # ---------------- HOOK (0 - 2.5 s): the rings are already peeling on frame 0; a triangle by 2.2 s ----------------
        h0 = two('peel a circle open:', 'it becomes a triangle', INK, TEAL, 100, 104)
        self.add(rings, h0)
        self.play(s_t.animate.set_value(1.), run_time=1.1, rate_func=rate_functions.ease_out_sine)
        self.play(l_t.animate.set_value(1.), run_time=.9, rate_func=smooth)
        tri0 = Polygon([CXT - PI * RS, YB, 0], [CXT + PI * RS, YB, 0], [CXT, YB + RS, 0], color=INK, stroke_width=6)
        self.play(Create(tri0), run_time=.3)
        self.start_captions()

        # ---------------- p1: last time: the edge = pi x width ----------------
        big = Circle(radius=2.0, color=CORAL, stroke_width=12).move_to([-.4, 1.9, 0])
        prev = two('last time: the edge', tex(r'\pi \times \text{width}', 116, CORAL))
        self.at(L['p1']['start'] - .05)
        self.play(swap(h0, prev), FadeOut(VGroup(rings, tri0)), Create(big), run_time=.6)
        self.remove(rings)
        dia = Line([-2.4, 1.9, 0], [1.6, 1.9, 0], color=TEAL, stroke_width=9)
        self.at(w('p1', 'pi') - .05)
        self.play(Create(dia), Indicate(big, color=CORAL, scale_factor=1.04), run_time=.6)

        # ---------------- b1: now the inside: rings, like an onion ----------------
        disc = Circle(radius=2.0, stroke_width=0).set_fill(TEAL, .5).move_to([-.4, 1.9, 0])
        ins = two('now the', 'inside', INK, TEAL)
        self.at(L['b1']['start'] - .05)
        self.play(swap(prev, ins), FadeOut(dia), FadeIn(disc), run_time=.5)
        big_rings = VGroup(*[Circle(radius=2.0 * (k + 1) / N, color=INK, stroke_width=2.5).move_to([-.4, 1.9, 0]) for k in range(N)])
        onion = two('think of rings', 'like an onion', INK, TEAL)
        self.at(w('b1', 'rings') - .1)
        self.play(swap(ins, onion), LaggedStart(*[Create(r_) for r_ in big_rings], lag_ratio=.08), run_time=.9)

        # ---------------- b2: cut edge to centre; peel every ring flat ----------------
        s_t.set_value(0.); l_t.set_value(0.)
        cut = Line([-.4, 1.9 - 2.0, 0], [-.4, 1.9, 0], color=CORAL, stroke_width=9)
        cut_h = two('cut from the edge', 'to the centre', INK, CORAL)
        self.at(L['b2']['start'] - .05)
        self.play(swap(onion, cut_h), Create(cut), run_time=.6)
        self.play(FadeOut(VGroup(big, disc, big_rings, cut)), FadeIn(rings), run_time=.5)         # scaled down for the peel
        self.front()
        peel = two('peel every ring', 'out flat', INK, TEAL)
        self.at(w('b2', 'peel') - .05)
        self.play(swap(cut_h, peel), s_t.animate.set_value(1.), run_time=self.left(L['b2']['end'] + .2), rate_func=smooth)

        # ---------------- b3: straight strips; the outer one is the whole way around; the centre a point ----------------
        strip_h = two('each ring:', 'a straight strip', INK, TEAL)
        self.at(L['b3']['start'] - .05)
        self.play(swap(peel, strip_h), run_time=.36)
        self.play(l_t.animate.set_value(1.), run_time=1.2, rate_func=smooth)
        outer = Line([CXT - PI * (N - .5) / N * RS, YB + RS / N / 2, 0], [CXT + PI * (N - .5) / N * RS, YB + RS / N / 2, 0], color=CORAL, stroke_width=RS / N * 100)
        out_h = two('the outer ring:', 'the whole way around', INK, CORAL, 104, 100)
        self.at(w('b3', 'outer') - .05)
        self.play(swap(strip_h, out_h), FadeIn(outer), run_time=.45)
        apex = Dot([CXT, YB + RS, 0], radius=.12, color=CORAL)
        pt_h = two('the centre:', 'just a point', INK, CORAL)
        self.at(w('b3', 'centre') - .05)
        self.play(swap(out_h, pt_h), FadeIn(apex, scale=2), FadeOut(outer), run_time=.45)
        self.play(Flash(apex, color=CORAL, line_length=.15, flash_radius=.35), run_time=.4)

        # ---------------- b4: a triangle: base 2 pi r, height r ----------------
        tri = Polygon([CXT - PI * RS, YB, 0], [CXT + PI * RS, YB, 0], [CXT, YB + RS, 0], color=INK, stroke_width=6)
        tri_h = two('stack them:', 'a triangle', INK, TEAL)
        self.at(L['b4']['start'] - .05)
        self.play(swap(pt_h, tri_h), Create(tri), FadeOut(apex), run_time=.6)
        bbrace = Brace(Line([CXT - PI * RS, YB, 0], [CXT + PI * RS, YB, 0]), DOWN, buff=.12, color=CORAL)
        blab = tex(r'2\pi r', 76, CORAL).next_to(bbrace, DOWN, buff=.1)
        base_h = two('its base:', tex(r'2\pi r', 130, CORAL))
        self.at(w('b4', 'base') - .05)
        self.play(swap(tri_h, base_h), FadeIn(bbrace), FadeIn(blab), run_time=.5)
        hline = DashedLine([CXT, YB, 0], [CXT, YB + RS, 0], color=TEAL, stroke_width=6, dash_length=.08)
        hbrace = Brace(Line([CXT + .05, YB, 0], [CXT + .05, YB + RS, 0]), RIGHT, buff=.1, color=TEAL)
        hlab = tex('r', 76, TEAL).next_to(hbrace, RIGHT, buff=.1)
        h_h = two('its height:', 'the radius', INK, TEAL)
        self.at(w('b4', 'height') - .05)
        self.play(swap(base_h, h_h), Create(hline), FadeIn(hbrace), FadeIn(hlab), run_time=.5)

        # ---------------- b5: half base x height = pi r^2 ----------------
        f1 = fit(tex(r'\text{area} = \tfrac{1}{2} \times \text{base} \times \text{height}', 92))
        self.at(L['b5']['start'] - .05)
        self.play(swap(h_h, f1), run_time=.4)
        f2 = fit(tex(r'\tfrac{1}{2} \times 2\pi r \times r', 116))
        self.at(w('b5', 'half', 2) - .05)
        self.play(swap(f1, f2), Indicate(blab, color=CORAL), Indicate(hlab, color=TEAL), run_time=.6)
        f3 = fit(VGroup(tex(r'=', 130), tex(r'\pi r^2', 170, CORAL)).arrange(RIGHT, buff=.3))
        disc2 = Circle(radius=RS, stroke_width=0).set_fill(TEAL, .5).move_to(OC)
        ring2 = Circle(radius=RS, color=CORAL, stroke_width=8).move_to(OC)
        self.at(w('b5', 'is', 2) - .05)                                        # '... is pi r squared'
        self.play(swap(f2, f3, 'scale'), FadeIn(disc2), Create(ring2), run_time=.6)
        area_lab = tex(r'\pi r^2', 80, INK).move_to(OC)
        self.play(FadeIn(area_lab, scale=1.4), run_time=.3)
        self.gesture('up')

        # ---------------- q1: your turn: pizza, radius 10 cm (countdown) ----------------
        po = np.array([-.4, 1.6, 0]); pr = 2.1
        pizza = VGroup(Circle(radius=pr, color='#B9861A', stroke_width=16).set_fill('#F3D27A', 1).move_to(po),
                       *[Dot(po + rr * np.array([np.cos(a), np.sin(a), 0]), radius=.17, color=CORAL)
                         for rr, a in ((.9, .3), (1.4, 1.5), (.6, 2.6), (1.5, 3.6), (1.1, 4.6), (1.5, 5.5), (.3, 5.0), (1.6, .9))])
        prad = VGroup(Line(po, po + pr * RIGHT, color=INK, stroke_width=7),
                      tex(r'10\ \text{cm}', 70, INK).move_to(po + pr / 2 * RIGHT + UP * .35))
        yt = fit(head('your turn!', 120, CORAL))
        self.at(L['q1']['start'] - .05)
        self.play(swap(f3, yt), FadeOut(VGroup(rings, tri, bbrace, blab, hline, hbrace, hlab, disc2, ring2, area_lab)), FadeIn(pizza, scale=.8), run_time=.6)
        self.remove(rings)
        q = two(tex(r'\text{radius } 10\ \text{cm}', 104), tex(r'\text{area} \approx\ ?', 120, CORAL))
        self.at(w('q1', 'radius') - .05)
        self.play(swap(yt, q), Create(prad[0]), FadeIn(prad[1]), run_time=.5)
        self.at(w('q1', 'comment') - .05)
        self.gesture('up')
        self.countdown(L['q1']['end'], pos=(2.45, 2.2, 0))                      # beside the pizza, clear of the headline

        # ---------------- q2: about 314 cm^2 ----------------
        a_h = two(tex(r'\pi \times 10^2', 92), tex(r'\approx 314\ \text{cm}^2', 116, CORAL))      # short enough to clear the top band as it leaves
        self.at(L['q2']['start'] - .05)
        self.play(swap(q, a_h), Indicate(pizza[0], color=CORAL, scale_factor=1.03), run_time=.6)

        # ---------------- c1: edges and areas; next: into 3D, a cone inside a can -> part 5 ----------------
        ea = two(tex(r'\pi', 130, CORAL), 'edges and areas', INK, INK)
        self.at(L['c1']['start'] - .05)
        self.play(swap(a_h, ea), FadeOut(VGroup(pizza, prad)), run_time=.5)
        cyl = VGroup(Line([-2.0, -.3, 0], [-2.0, 2.9, 0], color=INK, stroke_width=8), Line([1.2, -.3, 0], [1.2, 2.9, 0], color=INK, stroke_width=8),
                     Ellipse(width=3.2, height=.8, color=INK, stroke_width=8).move_to([-.4, 2.9, 0]),
                     Arc(radius=1, start_angle=PI, angle=PI, color=INK, stroke_width=8).stretch(1.6, 0).stretch(.4, 1).move_to([-.4, -.5, 0]))
        cone = VGroup(Line([-2.0, -.3, 0], [-.4, 2.9, 0], color=CORAL, stroke_width=8), Line([1.2, -.3, 0], [-.4, 2.9, 0], color=CORAL, stroke_width=8),
                      Ellipse(width=3.2, height=.8, color=CORAL, stroke_width=6).move_to([-.4, -.3, 0]).set_fill(CORAL, .15))
        nx = two('next: into 3D', 'a cone inside a can', INK, CORAL)
        self.at(w('c1', 'next') - .05)
        self.play(swap(ea, nx), Create(cyl), run_time=.8)
        self.at(w('c1', 'cone') - .05)
        self.play(Create(cone), run_time=.7)
        card = self.next_card(5)
        p5 = two('follow for', 'part 5', INK, CORAL)
        self.at(w('c1', 'follow') - .05)
        self.play(swap(nx, p5), FadeIn(card, shift=UP * .4), run_time=.5)
        self.gesture('up')
        self.finish()
