"""Chasing Pi, Episode 7 (finale): "This shape was carved on Archimedes' tomb." (Facebook series, ElevenLabs voice)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py Ep7
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py Ep7
Beats: hook (the tomb's sphere-in-cylinder is carved, then glows) -> recap (the ball fills 2/3 of its can) -> 212 BC:
Rome takes Syracuse; a Roman soldier kills Archimedes (his diagram in the sand is scuffed out) -> his tomb, as he asked:
a sphere inside a cylinder -> brambles: lost for over a century, the year counter runs down -> 75 BC: Cicero searches
the brambles near a city gate and finds the column -> recap montage: edge, area, cone, ball -> pi: 3.14... and the
digits that never end -> your turn: which part surprised you most (comment 1-6)? -> thanks; follow; share. No countdown
and no "next part" card: the series ends here.
History: Plutarch, Life of Marcellus 17 and 19; Cicero, Tusculan Disputations V.64-66 (see FACT-CHECK.md).
"""
from manim import *
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from fbkit import *  # noqa: E402,F403

config.frame_height = 16; config.frame_width = 9
STONE, STONE_D, BRAMBLE, LEAF, SAND = '#E6DFCF', '#9A8F7A', '#3F6E45', '#6E9B5E', '#EAD9AE'
SX, SR = -.4, .95                      # tomb: column centre x, sphere / cylinder radius
SYB = .76 + SR * SQ                    # cylinder base (its front rim sits on the capital at y = .76)


def pi_digits(n):
    """'3.' and n decimals of pi (Machin's formula, integer arithmetic)."""
    def arctan_inv(x, one):
        s = t = one // x; k, x2, sign = 3, x * x, -1
        while t:
            t //= x2; s += sign * (t // k); k += 2; sign = -sign
        return s
    one = 10 ** (n + 10)
    p = 4 * (4 * arctan_inv(5, one) - arctan_inv(239, one)) // 10 ** 10
    s = str(p); return s[0] + '.' + s[1:n + 1]


def column(cx=SX):
    base = Rectangle(width=2.3, height=.32, color=INK, stroke_width=6).set_fill(STONE, 1).move_to([cx, -2.04, 0])
    shaft = Rectangle(width=1.3, height=2.3, color=INK, stroke_width=6).set_fill(STONE, 1).move_to([cx, -.73, 0])
    flutes = VGroup(*[Line([cx + dx, -1.72, 0], [cx + dx, .28, 0], color=STONE_D, stroke_width=3) for dx in (-.33, 0, .33)])
    cap = Rectangle(width=2.1, height=.34, color=INK, stroke_width=6).set_fill(STONE, 1).move_to([cx, .59, 0])
    return VGroup(base, shaft, flutes, cap)


def sculpt(cx=SX):
    """[ball, cylinder]: the sphere inside its cylinder, standing on the capital."""
    return VGroup(ball_mob(cx, SYB + SR, SR), can_mob(cx, SYB, SR, 2 * SR))


def brambles(seed=7):
    """Stems with thorns and leaves over the tomb; each stem is one group (base x stored for the parting)."""
    rng = np.random.default_rng(seed); stems = VGroup(); blobs = VGroup()
    for k in range(30):
        x0 = -2.5 + 4.1 * k / 29 + rng.uniform(-.1, .1)
        top = rng.uniform(1.6, 3.2) if -1.7 < x0 < .7 else rng.uniform(.0, 1.6)
        dx = rng.uniform(-.6, .6); hgt = top + 2.2
        c = CubicBezier([x0, -2.2, 0], [x0 + rng.uniform(-.8, .8), -2.2 + .35 * hgt, 0],
                        [x0 + dx + rng.uniform(-.8, .8), -2.2 + .7 * hgt, 0], [x0 + dx, top, 0], color=BRAMBLE, stroke_width=rng.uniform(5, 8))
        g = VGroup(c)
        for s in rng.uniform(.15, .95, 4):
            pt = c.point_from_proportion(s); sd = rng.choice([-1, 1])
            g.add(Line(pt, pt + .17 * np.array([sd, .55, 0]), color=BRAMBLE, stroke_width=4))
        for s in rng.uniform(.3, .95, 2):
            g.add(Ellipse(width=.36, height=.17, stroke_width=0).set_fill(LEAF, .95).rotate(rng.uniform(-1, 1)).move_to(c.point_from_proportion(s)))
        g.x0 = x0; stems.add(g)
    for x, y, r in ((-.4, 2.0, .95), (-.9, 1.2, .7), (.15, 1.4, .7), (-.4, .2, .8), (-1.1, -.6, .7), (.3, -.6, .7), (-.4, -1.5, .8),
                    (-1.6, -1.6, .6), (.8, -1.5, .6), (-.4, 2.8, .6)):
        blobs.add(Circle(radius=r, stroke_width=0).set_fill(LEAF, .8).move_to([x, y, 0]))
    return stems, blobs


def magnifier():
    lens = Circle(radius=.62, color=INK, stroke_width=9).set_fill('#FFFFFF', .22)
    u = np.array([np.cos(-PI / 4), np.sin(-PI / 4), 0])
    return VGroup(lens, Line(.62 * u, 1.35 * u, color=INK, stroke_width=18))


class Ep7(FBScene):
    EP = 7
    TAIL = 1.0
    PHRASES = [('two hundred and twelve b.c', '212 BC'), ('seventy-five b.c', '75 BC'), ('two thirds', '⅔'), ('a hundred years', '100 years')]

    def construct(self):
        self.setup_fb(HERE); w = self.w; L = self.LINE

        # ---------------- HOOK (0 - 2.3 s): the sphere-in-cylinder is carved, then glows ----------------
        col, sc = column(), sculpt()
        ball, cyl = sc
        h0 = two('this shape was carved', "on Archimedes' tomb", INK, CORAL, 96, 104)
        self.add(h0)
        rng = np.random.default_rng(3)
        dust = VGroup(*[Dot([SX + SR * np.cos(a), SYB + SR + SR * np.sin(a), 0], radius=.05, color=STONE_D) for a in rng.uniform(0, TAU, 12)])
        self.play(Create(VGroup(col, sc), lag_ratio=.12, rate_func=lambda a: .35 + .65 * smooth(a)),
                  LaggedStart(*[d.animate.shift(.6 * (d.get_center() - [SX, SYB + SR, 0])).set_opacity(0) for d in dust], lag_ratio=.08),
                  run_time=1.25)
        self.remove(dust)
        self.play(ball[0].animate.set_fill(GOLD, .9), Flash([SX, SYB + SR, 0], color=GOLD, line_length=.35, flash_radius=SR + .25, num_lines=14),
                  run_time=.6)
        self.start_captions()

        # ---------------- p1: last time: the ball filled 2/3 of its can ----------------
        lvl = ValueTracker(0.)
        water = always_redraw(lambda: can_water(lvl.get_value(), SX, SYB, SR, 2 * SR))
        self.add(water); self.bring_to_front(sc); self.front()
        prev = two('last time: the ball', tex(r'\text{filled } \tfrac{2}{3} \text{ of its can}', 110, CORAL), INK, CORAL, 100)
        self.at(L['p1']['start'] - .05)
        self.play(swap(h0, prev), run_time=.36)
        self.at(w('p1', 'ball') - .05)
        self.play(lvl.animate.set_value(2 / 3), ball.animate.set_opacity(.35), run_time=self.left(w('p1', 'thirds')), rate_func=smooth)
        y23 = SYB + 2 * SR * 2 / 3
        mark = VGroup(DashedLine([SX - SR - .25, y23, 0], [SX + SR + .25, y23, 0], color=CORAL, stroke_width=6, dash_length=.1),
                      tex(r'\tfrac{2}{3}', 72, CORAL).move_to([SX + SR + .6, y23, 0]))
        self.play(Create(mark[0]), FadeIn(mark[1], scale=1.5), run_time=.35)
        self.at(L['p1']['end'] + .12)
        self.play(lvl.animate.set_value(0.), FadeOut(mark), ball.animate.set_opacity(1.), run_time=.35)
        self.remove(water)

        # ---------------- b1: 212 BC: Rome takes Syracuse; a soldier kills Archimedes ----------------
        yr_h = fit(head('212 BC', 150, CORAL))
        wall = Rectangle(width=6.0, height=1.0, color=INK, stroke_width=6).set_fill(STONE, 1).move_to([-.4, -1.7, 0])
        crens = VGroup(*[Square(.34, color=INK, stroke_width=5).set_fill(STONE, 1).move_to([x, -1.03, 0]) for x in np.arange(-3.1, 2.4, .7)])
        towers = VGroup(*[VGroup(Rectangle(width=.95, height=2.2, color=INK, stroke_width=6).set_fill(STONE, 1).move_to([x, -1.1, 0]),
                                 *[Square(.26, color=INK, stroke_width=4).set_fill(STONE, 1).move_to([x + d, .13, 0]) for d in (-.3, 0, .3)])
                          for x in (-2.75, 1.95)])
        temple = VGroup(Rectangle(width=2.6, height=.25, color=INK, stroke_width=5).set_fill(STONE, 1).move_to([-.4, -1.07, 0]),
                        *[Rectangle(width=.17, height=1.3, color=INK, stroke_width=4).set_fill(STONE, 1).move_to([-.4 + d, -.29, 0])
                          for d in np.linspace(-1.0, 1.0, 5)],
                        Rectangle(width=2.6, height=.22, color=INK, stroke_width=5).set_fill(STONE, 1).move_to([-.4, .47, 0]),
                        Polygon([-1.7, .58, 0], [.9, .58, 0], [-.4, 1.3, 0], color=INK, stroke_width=5).set_fill(STONE, 1))
        city = VGroup(temple, wall, crens, towers)
        ground = Line([-3.7, -2.2, 0], [2.9, -2.2, 0], color=INK, stroke_width=6)
        self.at(L['b1']['start'] - .05)
        self.play(swap(prev, yr_h, 'scale'), FadeOut(VGroup(col, sc), shift=DOWN * .4), run_time=.5)
        self.play(FadeIn(ground), LaggedStart(*[FadeIn(m, shift=UP * .3) for m in (wall, crens, towers, temple)], lag_ratio=.2), run_time=.7)
        arrows = bleed(VGroup(*[Arrow([-4.4, y0, 0], [x1, y1, 0], buff=0, color=CORAL, stroke_width=7, max_tip_length_to_length_ratio=.12)
                                for y0, x1, y1 in ((2.6, -1.0, .9), (1.6, -2.4, -.3), (.6, -2.7, -1.3), (3.3, .3, .2), (2.2, -1.6, -1.0))]))
        cap_h = two('Rome captures', 'his city, Syracuse', INK, CORAL)
        self.at(w('b1', 'rome') - .05)
        self.play(swap(yr_h, cap_h), LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=.15), run_time=.9)
        flag = VGroup(Line([1.95, .26, 0], [1.95, 1.35, 0], color=INK, stroke_width=5),
                      Polygon([1.95, 1.35, 0], [2.75, 1.15, 0], [1.95, .95, 0], stroke_width=0).set_fill(CORAL, 1))
        self.at(w('b1', 'syracuse') - .05)
        self.play(Create(flag[0]), FadeIn(flag[1], shift=RIGHT * .2), FadeOut(arrows), city.animate.set_fill('#D3C9B4', 1), run_time=.6)
        sand = RoundedRectangle(corner_radius=.4, width=5.8, height=3.2, stroke_width=0).set_fill(SAND, 1).move_to([-.4, .1, 0])
        hexc = Circle(radius=.9, color=INK, stroke_width=4).move_to([-1.75, .15, 0])
        diagram = VGroup(hexc, RegularPolygon(6, color=INK, stroke_width=4).scale(.9).move_to(hexc),
                         Square(1.5, color=INK, stroke_width=4).move_to([.85, .15, 0]), Circle(radius=.75, color=INK, stroke_width=4).move_to([.85, .15, 0]))
        kill_h = two('a Roman soldier', 'killed Archimedes', INK, CORAL)
        self.at(w('b1', 'and', 2) - .05)
        self.play(swap(cap_h, kill_h), FadeOut(VGroup(city, flag, ground)), FadeIn(sand), Create(diagram), run_time=.55)
        scuff = Line([-3.0, 1.1, 0], [2.2, -.9, 0], color='#C4AE78', stroke_width=46)
        self.at(w('b1', 'killed') - .1)
        self.play(Create(scuff), diagram.animate.set_stroke(opacity=.15), run_time=.5)

        # ---------------- b2: his tomb, as he asked: a sphere inside a cylinder ----------------
        col, sc = column(), sculpt()
        ball, cyl = sc
        tomb_h = two('his tomb, marked', 'just as he asked', INK, CORAL)
        self.at(L['b2']['start'] - .05)
        self.play(swap(kill_h, tomb_h), FadeOut(VGroup(sand, diagram, scuff)), FadeIn(col, shift=UP * .4), run_time=.5)
        self.at(w('b2', 'asked') - .05)
        self.play(Create(sc, lag_ratio=.2), run_time=.65)
        sph_h = two('a sphere', 'inside a cylinder', '#B9861A', TEAL)
        self.at(w('b2', 'sphere') - .22)
        self.play(swap(tomb_h, sph_h), Indicate(ball, color=GOLD, scale_factor=1.08), run_time=.6)
        self.at(w('b2', 'cylinder') - .05)
        self.play(Indicate(cyl, color=TEAL, scale_factor=1.05), run_time=.6)

        # ---------------- b3: lost for over a century; even Syracuse forgot ----------------
        T75 = w('b4', 'seventy-five')
        def year_at(t):
            if t < 19.0: return 212
            if t < 24.6: return int(round(212 - 136 * (t - 19.0) / 5.6))
            return 76 if t < T75 else 75
        def counter():
            t = self.renderer.time
            a = float(np.clip((t - 18.95) / .3, 0, 1) * np.clip((29.8 - t) / .3, 0, 1))
            if a <= 0: return VGroup()
            m = Text(f'{year_at(t)} BC', font='Inter', weight=BOLD, font_size=60, color=CORAL if t >= T75 else INK)
            if m.width > 1.9: m.scale_to_fit_width(1.9)
            if t >= T75: m.scale(1 + .15 * max(0., 1 - (t - T75) / .3))
            return m.move_to([2.05, 3.05, 0]).set_opacity(a)
        clock = always_redraw(counter)
        self.add(clock)
        stems, blobs = brambles()
        lost_h = two('then, for 100+ years,', 'it was lost', INK, CORAL)
        self.at(L['b3']['start'] - .05)
        self.play(swap(sph_h, lost_h), run_time=.36)
        self.play(LaggedStart(*[Create(s) for s in stems], lag_ratio=.04), FadeIn(blobs, lag_ratio=.1), run_time=self.left(w('b3', 'lost')))
        self.front(stems)
        forgot_h = two('even Syracuse', 'forgot where it was', INK, CORAL)
        self.at(w('b3', 'even') - .05)
        self.play(swap(lost_h, forgot_h), run_time=.36)
        qs = VGroup(*[tex('?', 110, CORAL).move_to(p) for p in ([-2.75, 2.3, 0], [1.55, 1.25, 0], [-2.55, -.2, 0])])
        self.at(w('b3', 'forgot') - .05)
        self.play(LaggedStart(*[FadeIn(q, scale=1.6) for q in qs], lag_ratio=.25), run_time=.5)

        # ---------------- b4: 75 BC: Cicero searches the brambles near a gate, and finds it ----------------
        cic_h = two('75 BC: the writer', 'Cicero goes looking', INK, CORAL)
        self.at(L['b4']['start'] - .05)
        self.play(swap(forgot_h, cic_h), FadeOut(qs), run_time=.4)
        mag = magnifier()
        path = VMobject().set_points_smoothly([np.array(p, dtype=float) for p in
                                               ([-2.5, .2, 0], [-1.0, -1.3, 0], [.7, .3, 0], [-1.7, 1.4, 0], [.3, 2.4, 0], [SX, SYB + SR, 0])])
        t0, t1 = w('b4', 'looking') - .4, w('b4', 'spotted')
        mag.add_updater(lambda m: m.shift(path.point_from_proportion(float(smooth(np.clip((self.renderer.time - t0) / (t1 - t0), 0, 1))))
                                          - m[0].get_center()))
        self.at(t0 - .3)
        self.add(mag); mag.set_opacity(0)
        self.play(mag.animate.set_opacity(1), run_time=.3)
        mag[0].set_fill('#FFFFFF', .22)
        gate = VGroup(*[Rectangle(width=.4, height=2.6, color=INK, stroke_width=6).set_fill(STONE, 1).move_to([x, -.9, 0]) for x in (1.75, 2.85)],
                      Arc(radius=.55, start_angle=0, angle=PI, color=INK, stroke_width=8).move_to([2.3, .68, 0]))
        bram_h = two('in the brambles,', 'near a city gate', INK, CORAL)
        self.at(w('b4', 'in', 2) - .05)
        self.play(swap(cic_h, bram_h), run_time=.36)
        self.at(w('b4', 'gate') - .1)
        self.play(FadeIn(gate, shift=UP * .3), run_time=.4)
        self.front(mag)
        spot_h = two('he spotted', r'a small column\ldots', INK, CORAL)
        self.at(w('b4', 'spotted') - .05)
        self.play(swap(bram_h, spot_h), run_time=.36)
        left_ = VGroup(*[s for s in stems if s.x0 < SX]); right_ = VGroup(*[s for s in stems if s.x0 >= SX])
        self.at(w('b4', 'column') - .05)
        self.play(FadeOut(left_, shift=LEFT * 1.2), FadeOut(right_, shift=RIGHT * 1.2), FadeOut(blobs),
                  FadeOut(mag), run_time=.6)
        mag.clear_updaters(); self.remove(mag)
        top_h = two('with a sphere', 'and a cylinder on top', '#B9861A', TEAL)
        self.at(w('b4', 'with') - .05)
        self.play(swap(spot_h, top_h), Indicate(ball, color=GOLD, scale_factor=1.08), run_time=.5)
        self.at(w('b4', 'cylinder') - .05)
        self.play(Indicate(cyl, color=TEAL, scale_factor=1.05), run_time=.5)
        self.at(w('b4', 'top') - .05)
        self.play(Flash([SX, SYB + SR, 0], color=GOLD, line_length=.35, flash_radius=SR + .3, num_lines=14), run_time=.6)

        # ---------------- b5: everything one number gave us: edge, area, cone, ball ----------------
        look_h = two('look at everything', 'one number gave us', INK, CORAL)
        self.at(L['b5']['start'] - .05)
        self.play(swap(top_h, look_h), FadeOut(VGroup(col, sc, gate)), run_time=.5)
        centres = [(-1.95, 2.3), (1.15, 2.3), (-1.95, -.6), (1.15, -.6)]
        frames = VGroup(*[RoundedRectangle(corner_radius=.25, width=2.8, height=2.6, color=INK, stroke_width=3).set_fill('#FFFDF7', .9).move_to([x, y, 0])
                          for x, y in centres])
        tags = ('PART 1–3', 'PART 4', 'PART 5', 'PART 6')
        def form(s): return MathTex(s, font_size=64, color=INK, tex_to_color_map={r'\pi': CORAL})
        shapes = [VGroup(Circle(radius=.62, color=CORAL, stroke_width=11), Line([-.62, 0, 0], [.62, 0, 0], color=INK, stroke_width=4)),
                  Circle(radius=.62, color=TEAL, stroke_width=5).set_fill(TEAL, .45),
                  cone_mob(0, -.55, .55, 1.1, sw=6),
                  ball_mob(0, 0, .6)]
        forms = [form(r'C = \pi d'), form(r'A = \pi r^2'), form(r'\tfrac{1}{3}\pi r^2 h'), form(r'\tfrac{4}{3}\pi r^3')]
        tiles = VGroup()
        for (x, y), shp, fm, tg in zip(centres, shapes, forms, tags):
            shp.move_to([x, y + .35, 0]); fm.move_to([x, y - .78, 0])
            label = Text(tg, font='Inter', weight=BOLD, font_size=20, color=TEAL).move_to([x - 1.4 + .16, y + 1.3 - .2, 0], aligned_edge=UL)
            tiles.add(VGroup(shp, fm, label))
        self.at(w('b5', 'one') - .05)
        self.play(LaggedStart(*[FadeIn(f, scale=.9) for f in frames], lag_ratio=.15), run_time=.6)
        for k, word in enumerate(('edge', 'area', 'cone', 'ball')):
            self.at(w('b5', word) - .05)
            self.play(FadeIn(tiles[k], scale=.8), run_time=.35)

        # ---------------- b6: pi. 3.14... and digits that never end ----------------
        big = tex(r'\pi', 380, CORAL).move_to([CX, 1.0, 0])
        self.at(w('b6', 'pi') - .05)
        self.play(FadeOut(VGroup(frames, tiles), scale=.6), FadeOut(look_h, shift=UP * .3), GrowFromCenter(big), run_time=.5)
        h314 = fit(tex(r'3.14\ldots', 160, CORAL))
        self.at(w('b6', 'three') - .05)
        self.play(FadeIn(h314, scale=1.3), run_time=.4)
        s = pi_digits(102)
        rows = VGroup(*[Text(s[i:i + 13] + ('…' if i + 13 >= len(s) else ''), font='Inter', weight=BOLD, font_size=46, color=INK)
                        for i in range(0, len(s), 13)]).arrange(DOWN, buff=.24, aligned_edge=LEFT)
        if rows.width > 6.0: rows.scale_to_fit_width(6.0)
        rows.move_to([CX, .6, 0])
        for i, r in enumerate(rows): r.set_opacity(1 - .085 * i)
        self.at(w('b6', 'digits') - .12)
        self.play(FadeOut(big, scale=.5), LaggedStart(*[FadeIn(r, shift=UP * .25) for r in rows], lag_ratio=.18), run_time=1.0)

        # ---------------- q1: your turn: which part surprised you most? ----------------
        yt = fit(head('your turn!', 130, CORAL))
        self.at(L['q1']['start'] - .05)
        self.play(swap(h314, yt, 'scale'), FadeOut(rows, shift=UP * .3), run_time=.45)
        names = ('every circle', 'hexagon', '96 sides', 'peel it', 'the cone', 'the ball')
        chips = VGroup()
        for k, nm in enumerate(names):
            x, y = (-1.95, 1.15)[k % 2], (2.6, 1.15, -.3)[k // 2]
            box = RoundedRectangle(corner_radius=.2, width=2.8, height=1.15, color=INK, stroke_width=3).set_fill('#FFFDF7', .95).move_to([x, y, 0])
            num = VGroup(Circle(radius=.34, stroke_width=0).set_fill(CORAL, 1),
                         Text(str(k + 1), font='Inter', weight=BOLD, font_size=34, color='#FFFDF7')).move_to([x - 1.0, y, 0])
            num[1].move_to(num[0])
            lab = Text(nm, font='Inter', weight=BOLD, font_size=30, color=INK)
            if lab.width > 1.8: lab.scale_to_fit_width(1.8)
            lab.move_to([x + .32, y, 0])
            chips.add(VGroup(box, num, lab))
        which_h = two('which part', 'surprised you most?', INK, CORAL)
        self.at(w('q1', 'which') - .05)
        self.play(swap(yt, which_h), run_time=.36)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * .2) for c in chips], lag_ratio=.12), run_time=.8)
        tell_h = two('comment', r'a number: 1--6', INK, CORAL)
        self.at(w('q1', 'tell') - .05)
        self.play(swap(which_h, tell_h), run_time=.36)
        self.at(w('q1', 'comments') - .05)
        self.gesture('up')

        # ---------------- c1: thanks; follow for the next series; share ----------------
        col, sc = column()[3], sculpt()                      # finale: the sculpture on its capital, glowing
        sc[0][0].set_fill(GOLD, .9)
        halo = Circle(radius=1.75, stroke_width=0).set_fill(GOLD, .12).move_to([SX, SYB + SR, 0])
        thanks_h = two('thanks for', tex(r'\text{chasing } \pi \text{ with me}', 116, CORAL), INK, CORAL)
        self.at(L['c1']['start'] - .05)
        self.play(swap(tell_h, thanks_h), FadeOut(chips, shift=DOWN * .3), FadeIn(halo), FadeIn(VGroup(col, sc), shift=UP * .4), run_time=.6)
        halo.add_updater(lambda m: m.set_fill(GOLD, .12 + .07 * np.sin(3.2 * self.renderer.time)).set_stroke(width=0))
        ct_ = Text('FOLLOW  ·  NEXT SERIES SOON', font='Inter', weight=BOLD, font_size=32, color='#FFFDF7')
        card = VGroup(RoundedRectangle(corner_radius=.25, width=ct_.width + .7, height=ct_.height + .45, stroke_width=0).set_fill(CORAL, 1), ct_)
        if card.width > 6.2: card.scale_to_fit_width(6.2)
        card.move_to([CX, -1.3, 0]); card[1].move_to(card[0])
        self.at(w('c1', 'follow') - .05)
        self.play(FadeIn(card, shift=UP * .4), run_time=.5)
        self.gesture('up')
        share_h = two('share it with someone', 'who hated maths', INK, CORAL)
        self.at(w('c1', 'share') - .05)
        self.play(swap(thanks_h, share_h), run_time=.36)
        self.finish()
