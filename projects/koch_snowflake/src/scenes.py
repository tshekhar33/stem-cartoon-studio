"""The Koch snowflake film: seven narration-locked chapters. Nu does every step of the maths himself.

Colour = meaning: GOLD border/perimeter, TEAL inside/area, GREEN finite/exact, PINK the wrong intuition.
"""
from manim import *
import numpy as np

from film import *
from actors import Actor
from kit import PAPER, SERIF, serif
from koch import (EDGE, FILL, tri_pts, step, flake_pts, curve_pts, poly, flake, morph_pair, hexagon_pts, inf_sym,
                  times_sym, div_sym, tri_sym, arrow_sym, fr, row, clipped, densify, globe, atom)

FY = FLOOR_Y   # -2.2


def stage(scene, cone_x=0.0, spread=4.6, strength=0.08, seed=4):
    floor = stage_floor(FY)
    cone = light_cone(top=np.array([cone_x, 4.3, 0]), floor_y=FY, spread=spread, strength=strength)
    motes = dust(40, seed=seed, box=(-7, 7, -2, 3.6))
    return floor, cone, motes


def styled(pts, like, closed=True):
    m = poly(pts, closed=closed)
    m.set_stroke(like.get_stroke_color(), like.get_stroke_width(), like.get_stroke_opacity())
    m.set_fill(like.get_fill_color(), like.get_fill_opacity())
    m.set_z_index(like.z_index)
    return m


def grow(scene, t, mob, pts, rt=0.4, sfx=None, gain=FX_TICK, closed=True, sign=-1, extra=(), also=()):
    """Spikes grow out of every edge of mob (whose corner points are pts). Returns (new mob, new pts).
    also = [(mob2, pts2, closed2, sign2), ...] grow in the same beat; their results are appended to the return."""
    jobs = [(mob, pts, closed, sign)] + list(also)
    outs, anims = [], []
    for m, p, c, sg in jobs:
        a, b = morph_pair(p, c, sg)
        A = styled(a, m, c)
        scene.snap(t, A, remove=[m])
        anims.append(Transform(A, styled(b, m, c)))
        outs += [A, b]
    scene.go(t, *anims, *extra, rt=rt, sfx=sfx, gain=gain)
    return tuple(outs)


def card(tag, text, w=4.0, color=CHALK, size=38):
    box = RoundedRectangle(width=w, height=0.8, corner_radius=0.14, stroke_color=DIM, stroke_width=2.5,
                           fill_color="#101419", fill_opacity=1)
    t = H(tag, 28, DIM).move_to(box.get_left() + RIGHT * 0.34)
    x = H(text, size, color).next_to(t, RIGHT, buff=0.3)
    g = VGroup(box, t, x)
    g.box, g.txt = box, x
    return g


def bar(x, h, color, w=0.72):
    return Rectangle(width=w, height=max(h, 0.01), stroke_color=color, stroke_width=2.5, fill_color=color,
                     fill_opacity=0.55).move_to([x, FY + max(h, 0.01) / 2, 0])


def bar_to(b, h):
    return b.animate.stretch_to_fit_height(max(h, 0.01), about_edge=DOWN)


def pause_icon(at, r=0.36):
    ring = Circle(radius=r, stroke_color=CHALK, stroke_width=3)
    bars = VGroup(*[RoundedRectangle(width=r * 0.22, height=r * 0.95, corner_radius=0.03, stroke_width=0,
                                     fill_color=CHALK, fill_opacity=1).shift(RIGHT * s * r * 0.24) for s in (-1, 1)])
    return VGroup(ring, bars).move_to(at)


def section(n, name, color):
    return VGroup(H(str(n), 40, color), tracked(name, 13, color)).arrange(RIGHT, buff=0.22)


# =====================================================================================
class S01Hook(Film):
    def construct(self):
        floor, cone, motes = stage(self, cone_x=0.9)
        self.add(floor, cone, motes)
        C, R = np.array([0.9, 0.62, 0]), 2.05
        pts = tri_pts(C, R)
        fl = poly(pts, GOLD, 5, fill=TEAL, fill_opacity=0.0)
        nu = Actor(self, "stand", [-4.5, FY, 0], facing=1)
        self.add(fl)

        # Imagine I give you this shape and I keep adding tiny spikes to every side.
        nu.to(self.w("give you"), "present", rt=0.45, sfx="n2", gain=FX_NOTE)
        nu.to(self.w("and I keep"), "point", rt=0.3)
        for k, ph in enumerate(("adding", "tiny", "spikes", "every side")):
            fl, pts = grow(self, self.w(ph), fl, pts, rt=0.28, sfx=f"t{k + 1}", gain=FX_TICK)

        # Here's my question: What grows faster - the border, or the inside?
        q = H("what grows faster?", 46, CHALK).move_to([0.9, 3.3, 0])
        nu.to(self.w("Here's my question"), "think", rt=0.4)
        self.go(self.w("What grows faster"), Write(q), rt=0.6)
        lb = H("the border", 38, GOLD).move_to([4.75, 2.2, 0])
        lb_line = Line(lb.get_bottom() + DOWN * 0.05 + LEFT * 0.3, C + np.array([1.38, 0.95, 0]), stroke_color=GOLD,
                       stroke_width=2)
        nu.to(self.w("the border"), "point", StrokePulse(fl, factor=2.2), FadeIn(lb, shift=LEFT * 0.15), Create(lb_line),
              rt=0.5, sfx="n3", gain=FX_NOTE)
        li = H("the inside", 38, TEAL).move_to(C + DOWN * 0.15)
        nu.to(self.w("the inside"), "present", fl.animate.set_fill(TEAL, 0.32), FadeIn(li), rt=0.5, sfx="n5",
              gain=FX_NOTE)

        # Most people would say both keep growing forever. And that sounds reasonable.
        C2, R2 = np.array([-0.7, 0.62, 0]), 1.45
        pts = tri_pts(C2, R2)
        small = poly(pts, GOLD, 4, fill=TEAL, fill_opacity=0.32)
        t = self.w("Most people would say")
        self.go(t, FadeOut(q), FadeOut(lb), FadeOut(lb_line), FadeOut(li), ReplacementTransform(fl, small), rt=0.4)
        fl = small
        u = 0.72
        BX, IX = 3.7, 5.5
        bb, ib = bar(BX, u, GOLD), bar(IX, u, TEAL)
        bl, il = H("border", 34, GOLD).move_to([BX, FY - 0.42, 0]), H("inside", 34, TEAL).move_to([IX, FY - 0.42, 0])
        self.go(t + 0.42, GrowFromEdge(bb, DOWN), GrowFromEdge(ib, DOWN), FadeIn(bl), FadeIn(il), rt=0.45, sfx="swish",
                gain=FX_MOVE)
        guess = VGroup()
        for x, b in ((BX, bb), (IX, ib)):
            d = DashedLine([x, b.get_top()[1] + 0.12, 0], [x, 3.0, 0], stroke_color=PINK, stroke_width=3,
                           dash_length=0.12)
            tip = Triangle(stroke_width=0, fill_color=PINK, fill_opacity=1).scale(0.1).move_to([x, 3.08, 0])
            guess.add(VGroup(d, tip))
        gq = H("forever?", 32, PINK).move_to([(BX + IX) / 2, 3.45, 0])
        self.go(self.w("both keep growing forever"), Create(guess), FadeIn(gq), rt=0.7, sfx="rise", gain=FX_MOVE - 3)
        nu.to(self.w("sounds reasonable"), "shrug", rt=0.4)

        # Because every time I add more edges, the perimeter gets longer... and since I'm adding more pieces,
        # the area should also keep growing forever too.
        area = [1, 4 / 3, 40 / 27, 376 / 243, 3448 / 2187]
        self.go(self.w("Because every time"), FadeOut(guess), FadeOut(gq), rt=0.35)
        nu.to(self.now, "point", rt=0.3)
        for k, ph in enumerate(("add more edges", "perimeter gets longer", "adding more pieces", "keep growing forever too")):
            t = self.w(ph, after=14.5)
            if k == 3:
                self.go(self.w("the area should"), pulse(il, 1.2), rt=0.5)
            fl, pts = grow(self, t, fl, pts, rt=0.4, sfx=f"n{k + 2}", gain=FX_NOTE - 2,
                           extra=[bar_to(bb, u * (4 / 3) ** (k + 1)), bar_to(ib, u * area[k + 1])])

        # But here's the weird part. For this shape, one of those things really does go to infinity.
        # The other one doesn't.
        t = self.w("But here's the weird part")
        nu.to(t, "lean_in", FadeOut(VGroup(bb, ib, bl, il)), rt=0.45)
        self.go(self.w("weird part") + 0.3, StrokePulse(fl, factor=2.2), rt=0.6, sfx="t2", gain=FX_TICK - 4)
        nu.to(self.w("For this shape"), "point", pulse(fl, 1.06), rt=0.45)
        A1 = Arrow([BX, FY, 0], [BX, 4.6, 0], buff=0, stroke_width=7, color=CHALK, tip_length=0.3,
                   max_tip_length_to_length_ratio=0.1)
        A2 = Arrow([IX, FY, 0], [IX, 0.75, 0], buff=0, stroke_width=7, color=CHALK, tip_length=0.3,
                   max_tip_length_to_length_ratio=0.15)
        q1, q2 = H("?", 44, CHALK).move_to([BX, FY - 0.42, 0]), H("?", 44, CHALK).move_to([IX, FY - 0.42, 0])
        self.go(self.w("one of those things"), FadeIn(q1), FadeIn(q2), rt=0.35)
        inf = inf_sym(0.7, GOLD, 6).move_to([BX + 0.85, 3.25, 0])
        nu.to(self.w("really does go"), "shock", GrowArrow(A1), rt=1.1, sfx="rise", gain=FX_MOVE)
        self.go(self.w("infinity"), Create(inf), rt=0.5, sfx="sparkle", gain=FX_NOTE - 2)
        lid = DashedLine([IX - 0.6, 0.9, 0], [IX + 0.6, 0.9, 0], stroke_color=GREEN, stroke_width=4, dash_length=0.1)
        self.go(self.w("The other one"), FadeIn(lid), rt=0.3)
        nu.to(self.w("doesn't"), "think", GrowArrow(A2), rt=0.45)
        self.sfx(self.now - 0.05, "thud", FX_BREAK)

        # So pause for a second: Which one becomes infinite? The perimeter? The area? Or both?...
        t = self.w("So pause")
        pz = pause_icon([0.9, 3.25, 0])
        self.go(t, FadeIn(pz, scale=0.8), FadeOut(VGroup(A1, A2, q1, q2, inf, lid)), rt=0.45, sfx="click", gain=FX_TICK)
        cards = [card("A", "the perimeter"), card("B", "the area"), card("C", "both")]
        for c_, y in zip(cards, (1.75, 0.7, -0.35)):
            c_.move_to([3.75, y, 0])
        nu.to(self.w("Which one becomes"), "point", rt=0.4)
        for c_, ph in zip(cards, ("The perimeter?", "The area?", "Or both?")):
            self.go(self.w(ph, after=34.0), FadeIn(c_, shift=LEFT * 0.25), rt=0.35, sfx="k3", gain=FX_TICK - 2)
        timer = Arc(radius=0.46, start_angle=PI / 2, angle=-TAU, stroke_color=GOLD, stroke_width=5).move_to(pz)
        t_end = self.w("both", after=37.0, end=True)
        self.go(t_end, Create(timer), rt=round(self.w("The perimeter becomes") - t_end - 0.1, 2), rate_func=linear,
                sfx="tick", gain=FX_TICK - 4)

        # The perimeter becomes infinite. But the area stays finite.
        t = self.w("The perimeter becomes")
        c1, c2, c3 = cards
        i1 = inf_sym(0.55, GOLD, 5).next_to(c1.box, RIGHT, buff=0.3)
        self.go(t, FadeOut(timer), FadeOut(pz), c1.box.animate.set_stroke(GOLD, 4), c1.txt.animate.set_color(GOLD),
                StrokePulse(fl, factor=2.0), rt=0.5)
        nu.to(self.w("infinite", after=t), "cheer", Create(i1), rt=0.45, sfx="bell1", gain=FX_KEY)
        fin = H("finite", 32, GREEN).next_to(c2.box, RIGHT, buff=0.3)
        cross = Line(c3.box.get_left() + RIGHT * 0.15, c3.box.get_right() + LEFT * 0.15, stroke_color=PINK, stroke_width=5)
        nu.to(self.w("But the area"), "present", c2.box.animate.set_stroke(GREEN, 4), c2.txt.animate.set_color(TEAL),
              rt=0.4)
        self.go(self.w("stays finite"), FadeIn(fin, scale=0.9), pulse(fl, 1.08), rt=0.45, sfx="chime", gain=FX_KEY - 3)
        self.go(self.now + 0.1, Create(cross), c3.animate.set_opacity(0.45), rt=0.35)

        # And today I want to show you exactly how that can happen.
        t = self.w("And today")
        self.go(t, FadeOut(VGroup(*cards, i1, fin, cross)), rt=0.4)
        nu.to(self.w("show you"), "present", fl.animate.scale(1.35).move_to([0.9, 0.62, 0]), rt=0.8, sfx="whoosh",
              gain=FX_MOVE)
        ic = dock_icon()
        flc = fl.copy()
        self.go(self.w("that can happen"), Transform(flc, ic[0]), FadeIn(ic[1]), fl.animate.set_opacity(0.0), rt=0.5)
        self.anchor = VGroup(flc, ic[1])
        self.clear_out(self.END - 0.5, keep=[self.anchor, floor], rt=0.4)
        self.finish()


# =====================================================================================
class S02Build(Film):
    def construct(self):
        self.dock()
        floor, cone, motes = stage(self, cone_x=0.0, spread=6.0, strength=0.07, seed=5)
        self.add(floor)
        nu = Actor(self, "stand", [-6.4, FY, 0], facing=1, add=False)
        self.go(self.START + 0.03, FadeIn(cone), FadeIn(motes), FadeIn(nu.fig), rt=0.3)
        rule = tracked("THE RULE", 14, CHALK).move_to([0.4, 3.45, 0])
        t = self.w("Here is the rule")
        nu.to(t, "present", FadeIn(rule), rt=0.4)

        # Start with a triangle with three equal sides.
        C, R = np.array([3.75, 0.8, 0]), 1.75
        pts = tri_pts(C, R)
        tri = poly(pts, GOLD, 4.5)
        self.go(self.w("Start with a triangle"), Create(tri), rt=0.8, sfx="swish", gain=FX_MOVE)
        eq_ticks = VGroup()
        for i, ph in enumerate(("three", "equal", "sides")):
            a, b = pts[i], pts[(i + 1) % 3]
            mid, d = (a + b) / 2, (b - a) / np.linalg.norm(b - a)
            nrm = np.array([-d[1], d[0], 0])
            tk = Line(mid - nrm * 0.14, mid + nrm * 0.14, stroke_color=CHALK, stroke_width=3)
            eq_ticks.add(tk)
            self.go(self.w(ph, after=49.0), Create(tk), rt=0.25, sfx=f"n{i + 1}", gain=FX_NOTE - 2)

        # Cut every side into three equal parts.  (Nu takes one side down to the floor and walks it.)
        A, B = np.array([-6.0, FY + 0.03, 0]), np.array([-0.6, FY + 0.03, 0])
        P1, P2 = A + (B - A) / 3, A + 2 * (B - A) / 3
        side = Line(pts[1], pts[2], stroke_color=GOLD, stroke_width=4.5)
        segs = VGroup(*[Line(p, q, stroke_color=GOLD, stroke_width=6) for p, q in ((A, P1), (P1, P2), (P2, B))])
        self.go(self.w("sides", after=49.5, end=True), Transform(side, segs), rt=0.55, sfx="whoosh", gain=FX_MOVE - 2)
        self.remove(side)
        self.add(segs)
        cut = VGroup()
        for i in range(3):
            a, b = pts[i], pts[(i + 1) % 3]
            d = (b - a) / np.linalg.norm(b - a)
            nrm = np.array([-d[1], d[0], 0])
            for f in (1 / 3, 2 / 3):
                p = a + (b - a) * f
                cut.add(Line(p - nrm * 0.16, p + nrm * 0.16, stroke_color=CHALK, stroke_width=3))
        nu.walk(self.w("Cut every side"), P1 + DOWN * 0.03, end_pose="point", speed=3.4)
        mk1 = Line(P1 + DOWN * 0.2, P1 + UP * 0.25, stroke_color=CHALK, stroke_width=4)
        self.go(self.now, Create(mk1), FadeOut(eq_ticks), rt=0.15, sfx="k3", gain=FX_TICK)
        nu.walk(self.now, P2 + DOWN * 0.03, end_pose="point", speed=3.4, sfx=False)
        mk2 = Line(P2 + DOWN * 0.2, P2 + UP * 0.25, stroke_color=CHALK, stroke_width=4)
        self.go(self.now, Create(mk2), LaggedStart(*[Create(c_) for c_ in cut], lag_ratio=0.1), rt=0.35, sfx="k4",
                gain=FX_TICK)
        nu.walk(self.now + 0.05, [0.0, FY, 0], end_pose="stand", speed=3.6, sfx=False)
        nu.to(self.now, "point", rt=0.25, facing=-1)

        # On the middle part, build a smaller triangle pointing outward, and rub out its base.
        mids = VGroup()
        tips = []
        for i in range(3):
            a, b = pts[i], pts[(i + 1) % 3]
            p, q = a + (b - a) / 3, a + 2 * (b - a) / 3
            mids.add(Line(p, q, stroke_color=PINK, stroke_width=7))
            tips.append(p + np.array([*(np.array([[0.5, np.sqrt(3) / 2], [-np.sqrt(3) / 2, 0.5]]) @ (q - p)[:2]), 0]))
        self.go(self.w("On the middle part"), segs[1].animate.set_stroke(PINK, 8), FadeIn(mids), rt=0.4, sfx="n3",
                gain=FX_NOTE)
        apex = (P1 + P2) / 2 + UP * np.linalg.norm(P2 - P1) * np.sqrt(3) / 2
        tent = VGroup(Line(P1, apex, stroke_color=GOLD, stroke_width=6), Line(apex, P2, stroke_color=GOLD, stroke_width=6))
        spikes = VGroup()
        for i in range(3):
            a, b = pts[i], pts[(i + 1) % 3]
            p, q = a + (b - a) / 3, a + 2 * (b - a) / 3
            spikes.add(VMobject(stroke_color=GOLD, stroke_width=4.5).set_points_as_corners([p, tips[i], q]))
        nu.to(self.w("build a smaller"), "lean_in", Create(tent), *[Create(s_) for s_ in spikes], rt=0.9, sfx="rise",
              gain=FX_MOVE - 3)
        out_arrow = Arrow(apex + UP * 0.1, apex + UP * 0.75, buff=0, stroke_width=4, color=CHALK, tip_length=0.16)
        self.go(self.w("pointing outward"), GrowArrow(out_arrow), rt=0.35)
        eraser = RoundedRectangle(width=0.55, height=0.28, corner_radius=0.06, stroke_color="#8A949A", stroke_width=2,
                                  fill_color="#3A434C", fill_opacity=1).move_to(P1 + UP * 0.16)
        star_pts = step(pts)
        star = poly(star_pts, GOLD, 4.5)
        t = self.w("rub out its base")
        nu.to(t, "present", FadeIn(eraser), FadeOut(out_arrow), rt=0.25)
        self.go(self.now, eraser.animate.move_to(P2 + UP * 0.16), FadeOut(segs[1]), FadeOut(mids), rt=0.55, sfx="swish",
                gain=FX_MOVE)
        self.snap(self.now, star, remove=[tri, *spikes, *cut])
        self.go(self.now, FadeOut(eraser), FadeOut(mk1), FadeOut(mk2), rt=0.3)

        # Now every side has a spike.
        cur = VMobject(stroke_color=GOLD, stroke_width=5).set_points_as_corners([A, P1, apex, P2, B])
        cpts = [A, P1, apex, P2, B]
        self.snap(self.now, cur, remove=[segs[0], segs[2], tent])
        nu.to(self.w("Now every side"), "cheer", StrokePulse(star, factor=2.0), rt=0.5, sfx="bell2", gain=FX_KEY - 2)

        # Then do the same to every new edge. And again. And again, forever.
        rc = row("round", H("1", 44, GOLD)).scale(0.8).next_to(rule, DOWN, buff=0.22)
        self.go(self.w("Then do the same"), FadeIn(rc), rt=0.3)
        nu.to(self.now, "point", rt=0.3)
        for k, (ph, af) in enumerate((("every new edge", 61.0), ("And again", 63.5), ("And again", 64.8),
                                      ("forever", 66.0))):
            t = self.w(ph, after=af)
            new_rc = row("round", H(str(k + 2), 44, GOLD)).scale(0.8).move_to(rc)
            star, star_pts, cur, cpts = grow(self, t, star, star_pts, rt=0.4, sfx=f"t{k + 2}", gain=FX_TICK,
                                             extra=[Transform(rc, new_rc)], also=[(cur, cpts, False, 1)])
        rinf = row("round", inf_sym(0.42, GOLD, 4)).scale(0.8).move_to(rc)
        nu.to(self.now, "shock", Transform(rc, rinf), rt=0.35, sfx="sparkle", gain=FX_NOTE - 2)

        # This is the Koch snowflake.
        SC, SR = np.array([-2.3, 0.65, 0]), 1.9
        t = self.w("This is the Koch")
        title = H("the Koch snowflake", 54, GOLD).move_to([-1.2, 3.25, 0])
        self.go(t, FadeOut(cur), FadeOut(rc), FadeOut(rule), star.animate.scale(SR / R).move_to(SC), rt=0.6)
        self.go(self.w("snowflake", after=t), Write(title), rt=0.6, sfx="chime", gain=FX_KEY - 3)
        nu.walk(self.now, [0.9, FY, 0], end_pose="present", speed=3.0)

        # Its edge is a curve the Swedish mathematician Helge von Koch published in nineteen oh four.
        n5 = len(star_pts) // 3
        side_pts = [star_pts[i] for i in range(n5 + 1)]
        side_pts = [SC + (np.array(p) - C) * (SR / R) for p in side_pts]
        hl = VMobject(stroke_color=GOLD, stroke_width=8).set_points_as_corners(side_pts)
        self.go(self.w("Its edge"), FadeIn(hl), StrokePulse(hl, factor=1.6), rt=0.6, sfx="n4", gain=FX_NOTE)
        paper = RoundedRectangle(width=3.7, height=4.3, corner_radius=0.08, stroke_color="#BDB3A0", stroke_width=2,
                                 fill_color=PAPER, fill_opacity=0.96).move_to([4.75, 0.55, 0])
        ink = "#2B2620"
        head = tracked("ARKIV FÖR MATEMATIK · 1904", 9, "#6E6556").move_to(paper.get_top() + DOWN * 0.35)
        lines_ = VGroup(*[Text(s_, font=SERIF, font_size=24, color=ink, slant=ITALIC if i == 0 else NORMAL)
                          for i, s_ in enumerate(("Sur une courbe continue", "sans tangente, obtenue par",
                                                  "une construction", "géométrique élémentaire"))])
        lines_.arrange(DOWN, buff=0.1).next_to(head, DOWN, buff=0.25)
        by = Text("par Helge von Koch", font=SERIF, font_size=22, color="#5A5045").next_to(lines_, DOWN, buff=0.22)
        cA, cB = paper.get_bottom() + UP * 0.55 + LEFT * 1.45, paper.get_bottom() + UP * 0.55 + RIGHT * 1.45
        drawn = VMobject(stroke_color=ink, stroke_width=2.2).set_points_as_corners(curve_pts(4, cA, cB, sign=1))
        doc = VGroup(paper, head, lines_, by)
        self.go(self.w("the Swedish"), FadeIn(doc, shift=LEFT * 0.3), rt=0.5, sfx="riffle", gain=FX_TICK)
        nu.to(self.w("published"), "point", ReplacementTransform(hl, drawn), rt=0.5, sfx="swish", gain=FX_MOVE)
        yr = H("1904", 40, GOLD).next_to(paper, DOWN, buff=0.12)
        self.go(self.w("nineteen oh four"), FadeIn(yr, shift=UP * 0.1), rt=0.4, sfx="n5", gain=FX_NOTE)

        # Zoom in anywhere on it, and you never find a straight piece.
        deep = flake_pts(7, SC, SR)
        V = np.array(tri_pts(SC, SR)[2])       # a corner of the starting triangle: zooming about it is exact
        LC, LR = np.array([4.6, 0.55, 0]), 1.75

        u = (SC - V) / np.linalg.norm(SC - V)   # into the corner's wedge, so the wedge fills the lens

        def lens_content(rs):
            k = LR / rs
            Z = V + 0.55 * rs * u
            runs = clipped([LC + (np.array(p) - Z) * k for p in deep if np.linalg.norm(np.array(p) - Z) <= rs * 1.3],
                           LC, LR - 0.02)
            return VGroup(*[VMobject(stroke_color=GOLD, stroke_width=3.5).set_points_as_corners(r_) for r_ in runs])

        rs1 = 0.42
        ring_s = Circle(radius=rs1, stroke_color=CHALK, stroke_width=2.5).move_to(V + 0.55 * rs1 * u)
        lens = Circle(radius=LR, stroke_color=CHALK, stroke_width=3.5, fill_color=BG, fill_opacity=1).move_to(LC)
        conn = VGroup(Line(ring_s.get_top(), LC + UP * LR, stroke_color=DIM, stroke_width=1.5),
                      Line(ring_s.get_bottom(), LC + DOWN * LR, stroke_color=DIM, stroke_width=1.5))
        z1 = lens_content(rs1)
        t = self.w("Zoom in")
        nu.to(t, "lean_in", FadeOut(VGroup(doc, drawn, yr)), FadeIn(ring_s), rt=0.4, facing=-1)
        self.go(self.now, Create(conn), FadeIn(lens), FadeIn(z1), rt=0.5, sfx="whoosh", gain=FX_MOVE - 2)
        z2 = lens_content(rs1 / 3)
        lbl = H("same wiggles, every zoom", 30, CHALK).next_to(lens, DOWN, buff=0.15)
        self.go(self.w("never find"), ring_s.animate.scale(1 / 3).move_to(V + 0.55 * rs1 / 3 * u), FadeTransform(z1, z2),
                rt=0.6, sfx="t5", gain=FX_TICK)
        self.go(self.w("straight piece"), FadeIn(lbl), rt=0.35)
        nu.to(self.now, "shrug", rt=0.35)
        self.end_chapter(keep=[floor])


# =====================================================================================
class S03Border(Film):
    def construct(self):
        self.dock()
        floor, cone, motes = stage(self, cone_x=0.5, spread=6.0, strength=0.07, seed=6)
        self.add(floor)
        nu = Actor(self, "stand", [5.6, FY, 0], facing=-1)
        self.remove(nu.fig)
        sec = section(1, "THE BORDER", GOLD).move_to([0.4, 3.35, 0])
        SC = np.array([0.6, 0.55, 0])
        sf = flake(3, SC, 1.8, GOLD, 5)
        t = self.w("Start with the border")
        self.go(t, FadeIn(cone), FadeIn(motes), FadeIn(nu.fig), FadeIn(sec, shift=DOWN * 0.1), FadeIn(sf), rt=0.3)
        nu.to(self.w("border", after=t), "point", StrokePulse(sf, factor=2.2), rt=0.45, sfx="n3", gain=FX_NOTE)

        # Watch one edge. One straight piece becomes four pieces, each a third as long.
        A, B = np.array([-3.0, 0.75, 0]), np.array([3.0, 0.75, 0])
        edge = Line(A, B, stroke_color=GOLD, stroke_width=6)
        one = H("1", 44, CHALK).next_to(edge, DOWN, buff=0.2)
        self.go(self.w("Watch one edge"), FadeOut(sf), FadeIn(edge), FadeIn(one), rt=0.5, sfx="swish", gain=FX_MOVE)
        P1, P2 = A + (B - A) / 3, A + 2 * (B - A) / 3
        apex = (P1 + P2) / 2 + UP * 2 * np.sqrt(3) / 2
        corners = [A, P1, apex, P2, B]
        pieces = VGroup(*[Line(corners[i], corners[i + 1], stroke_color=GOLD if i % 2 == 0 else "#F6D98C",
                               stroke_width=6) for i in range(4)])
        flat = VGroup(*[Line(A + (B - A) * i / 4, A + (B - A) * (i + 1) / 4, stroke_color=GOLD, stroke_width=6)
                        for i in range(4)])
        flat = VGroup(Line(A, P1), Line(P1, (P1 + P2) / 2), Line((P1 + P2) / 2, P2), Line(P2, B)).set_stroke(GOLD, 6)
        self.snap(self.w("One straight piece"), flat, remove=[edge])
        self.go(self.w("becomes four"), Transform(flat, pieces), FadeOut(one), rt=0.32, sfx="rise", gain=FX_MOVE - 3)
        nums = VGroup()
        for i in range(4):
            m = (corners[i] + corners[i + 1]) / 2
            d = corners[i + 1] - corners[i]
            nrm = np.array([-d[1], d[0], 0]) / np.linalg.norm(d)
            nums.add(H(str(i + 1), 34, CHALK).move_to(m + nrm * 0.32))
        self.go(self.w("four pieces"), LaggedStart(*[FadeIn(n_) for n_ in nums], lag_ratio=0.3), rt=0.6, sfx="count",
                gain=FX_TICK - 2)
        thirds = VGroup(*[fr(1, 3, 28, CHALK).move_to(n_) for n_ in nums])
        self.go(self.w("each a third"), *[Transform(n_, t_) for n_, t_ in zip(nums, thirds)], rt=0.45, sfx="n2",
                gain=FX_NOTE - 2)

        # Four thirds. (Nu lays the four pieces end to end on the floor: a third longer than the old edge.)
        L0 = np.array([-3.0, FY + 0.03, 0])
        laid = VGroup(*[Line(L0 + RIGHT * 2 * i, L0 + RIGHT * 2 * (i + 1), stroke_color=GOLD if i % 2 == 0 else "#F6D98C",
                             stroke_width=7) for i in range(4)])
        ref = VGroup(Line([-3.0, FY - 0.38, 0], [3.0, FY - 0.38, 0], stroke_color=DIM, stroke_width=3),
                     Line([-3.0, FY - 0.5, 0], [-3.0, FY - 0.26, 0], stroke_color=DIM, stroke_width=3),
                     Line([3.0, FY - 0.5, 0], [3.0, FY - 0.26, 0], stroke_color=DIM, stroke_width=3))
        ref_l = H("old edge: 1", 30, DIM).next_to(ref, DOWN, buff=0.08)
        extra = VGroup(Line([3.0, FY - 0.38, 0], [5.0, FY - 0.38, 0], stroke_color=GOLD, stroke_width=4),
                       Line([5.0, FY - 0.5, 0], [5.0, FY - 0.26, 0], stroke_color=GOLD, stroke_width=4))
        extra_l = row("+", fr(1, 3, 26, GOLD)).set_color(GOLD).next_to(extra, DOWN, buff=0.06)
        t = self.w("Four thirds.")
        self.go(t - 0.35, *[ReplacementTransform(p_.copy(), l_) for p_, l_ in zip(flat, laid)], FadeIn(ref), FadeIn(ref_l),
                rt=0.6, sfx="swish", gain=FX_MOVE)
        ft = fr(4, 3, 44, GOLD).move_to([4.0, -1.25, 0])
        self.go(self.now, Create(extra), FadeIn(extra_l), FadeIn(ft, scale=0.9), rt=0.4, sfx="n5", gain=FX_NOTE)
        nu.to(self.now, "point", pulse(ft, 1.12), rt=0.35)

        # So every round, the whole border gets multiplied by four thirds.
        rule = row("border", times_sym(0.26, GOLD), fr(4, 3, 40, GOLD), H("every round", 38, CHALK), buff=0.22)
        rule[0].set_color(GOLD)
        rule.move_to([0.2, 0.12, 0])
        self.go(self.w("So every round"), FadeOut(nums), FadeIn(rule, shift=DOWN * 0.1), rt=0.5)
        nu.to(self.w("multiplied"), "present", pulse(rule, 1.08), rt=0.5, sfx="bell1", gain=FX_KEY)
        nu.walk(self.w("thirds.", after=90.5) + 0.1, [-4.8, FY, 0], end_pose="point", speed=7.0)

        # Make it real. Draw the first triangle with sides of one centimetre, so it fits between two fingers.
        t = self.w("Make it real")
        nu.to(t, "point", FadeOut(VGroup(flat, laid, ref, ref_l, extra, extra_l, ft, rule)), rt=0.45, facing=1)
        U = 2.4                                 # 1 cm on screen
        r0 = np.array([-1.0, -1.05, 0])
        ruler = VGroup(Rectangle(width=2.5 * U, height=0.42, stroke_color="#BDB3A0", stroke_width=2, fill_color="#2A2620",
                                 fill_opacity=1).move_to(r0 + RIGHT * 1.25 * U))
        for mm in range(26):
            x = r0[0] + 0.05 * U + mm * U / 10
            h = 0.22 if mm % 10 == 0 else (0.15 if mm % 5 == 0 else 0.09)
            ruler.add(Line([x, r0[1] + 0.21, 0], [x, r0[1] + 0.21 - h, 0], stroke_color="#E9DFC8", stroke_width=1.6))
        for c_ in range(3):
            ruler.add(H(str(c_), 22, "#E9DFC8").move_to([r0[0] + 0.05 * U + c_ * U, r0[1] - 0.06, 0]))
        cm = H("cm", 22, "#E9DFC8").move_to([r0[0] + 2.35 * U, r0[1] - 0.06, 0])
        ruler.add(cm)
        b0 = np.array([r0[0] + 0.05 * U, r0[1] + 0.24, 0])
        tri = Polygon(b0, b0 + RIGHT * U, b0 + RIGHT * U / 2 + UP * U * np.sqrt(3) / 2, stroke_color=GOLD, stroke_width=4)
        self.go(self.w("Draw the first"), FadeIn(ruler, shift=UP * 0.1), rt=0.4, sfx="riffle", gain=FX_TICK)
        self.go(self.w("triangle", after=94.0), Create(tri), rt=0.7, sfx="n2", gain=FX_NOTE - 2)
        onecm = H("1 cm", 32, GOLD).next_to(tri, UP, buff=0.12)
        self.go(self.w("one centimetre"), FadeIn(onecm), StrokePulse(tri), rt=0.45)
        fc = tri.get_center_of_mass()
        Rt = U / np.sqrt(3)
        fpts = tri_pts(fc, Rt)
        fl = poly(fpts, GOLD, 4)
        self.snap(self.w("so the finished"), fl, remove=[tri])
        for k in range(3):
            fl, fpts = grow(self, self.now, fl, fpts, rt=0.22, sfx=f"t{k + 1}", gain=FX_TICK - 3)
        hand_at = nu.hand("present")
        tiny = flake(4, ORIGIN, 0.2, GOLD, 2.5, fill=TEAL, fill_opacity=0.4)
        glow = VGroup(*[Circle(radius=0.2 * (1.4 + 0.5 * i), stroke_width=0, fill_color=GOLD, fill_opacity=0.12 - 0.035 * i)
                        for i in range(3)])
        held = VGroup(glow, tiny).move_to(hand_at + UP * 0.22 + RIGHT * 0.05)
        nu.to(self.w("between two fingers"), "present", ReplacementTransform(fl, held), FadeOut(onecm), FadeOut(ruler),
              rt=0.6, sfx="sparkle", gain=FX_NOTE - 3)
        hl = H("about 1 cm", 28, CHALK).next_to(held, UP, buff=0.12)
        self.go(self.now, FadeIn(hl), rt=0.3)

        # The border starts at three centimetres. After 10 rounds ~53 cm. After 37, > 1 km. After 74, around the Earth.
        panel_r = H("round 0", 40, CHALK).move_to([3.4, 2.75, 0])
        panel_b = H("border = 3 cm", 46, GOLD).next_to(panel_r, DOWN, buff=0.2)
        ph = nu.hand("point")
        nu.to(self.w("The border starts") - 0.3, "point", held.animate.move_to(ph + UP * 0.05 + RIGHT * 0.12), FadeOut(hl),
              rt=0.3)
        start = held.get_center() + RIGHT * 0.3
        tape = Line(start, start + RIGHT * 0.6, stroke_color=GOLD, stroke_width=5)
        self.go(self.now, FadeIn(panel_r), FadeIn(tape), rt=0.4)
        self.go(self.w("three centimetres"), FadeIn(panel_b, shift=UP * 0.1), rt=0.4, sfx="n3", gain=FX_NOTE)

        def roll(t, n, txt, rt=0.9, steps=6):
            rr = H(f"round {n}", 40, CHALK).move_to(panel_r)
            bb_ = H(txt, 46, GOLD).move_to(panel_b)
            for j in range(steps):
                self.sfx(t + rt * j / steps, "count", FX_TICK - 6)
            return [Transform(panel_r, rr), Transform(panel_b, bb_)]

        t = self.w("After ten rounds")
        self.go(t, *roll(t, 10, "about 53 cm"), tape.animate.put_start_and_end_on(start, [6.4, start[1], 0]), rt=0.9)
        self.go(self.w("centimetres.", after=104.5), pulse(panel_b, 1.08), StrokePulse(tape, factor=1.8), rt=0.6)
        self.go(self.now + 0.15, pulse(held, 1.25), rt=0.6)
        # zoom out: Nu and his tape shrink to the left, the tape runs to a 1 km post
        t = self.w("After thirty-seven")
        post = VGroup(Line([5.6, FY, 0], [5.6, FY + 1.4, 0], stroke_color="#8A949A", stroke_width=5),
                      RoundedRectangle(width=1.3, height=0.55, corner_radius=0.06, stroke_color="#8A949A", stroke_width=2,
                                       fill_color="#15191F", fill_opacity=1).move_to([5.6, FY + 1.55, 0]))
        post.add(H("1 km", 30, CHALK).move_to(post[1]))
        small_nu = nu.fig.copy()
        grp = VGroup(nu.fig, held)
        self.go(t, *roll(t, 37, "more than 1 km", rt=1.2, steps=8), grp.animate.scale(0.45, about_point=[-4.8, FY, 0]),
                tape.animate.put_start_and_end_on([-4.8 + (start[0] + 4.8) * 0.45, FY + (start[1] - FY) * 0.45, 0],
                                                  [7.2, FY + (start[1] - FY) * 0.45, 0]),
                FadeIn(post, shift=LEFT * 0.4), rt=1.2)
        # around the Earth
        t = self.w("After seventy-four")
        G, RE = np.array([1.2, -0.4, 0]), 1.42
        earth = globe(G, RE)
        self.go(t, *roll(t, 74, "more than 40,075 km", rt=1.0, steps=8), FadeOut(post), FadeOut(tape), FadeOut(grp),
                FadeIn(earth, scale=0.9), rt=1.0)
        topn = Actor(self, "present", G + UP * RE, facing=1, scale=0.24, add=False)
        wrap = Circle(radius=RE + 0.16, stroke_color=GOLD, stroke_width=5).rotate(PI / 2).move_to(G)
        eq = tracked("THE EQUATOR · 40,075 KM", 11, DIM).next_to(earth, RIGHT, buff=0.5).shift(DOWN * 0.9)
        self.go(self.w("would wrap"), FadeIn(topn.fig), Create(wrap), rt=1.3, sfx="whoosh", gain=FX_MOVE)
        self.go(self.w("the Earth"), FadeIn(eq), pulse(wrap, 1.04), rt=0.4, sfx="chime", gain=FX_KEY - 3)
        nu.fig = topn.fig

        # Multiply by four thirds again and again, and there is no ceiling.
        t = self.w("Multiply by four thirds")
        nu = Actor(self, "think", [-5.6, FY, 0], facing=1, add=False)
        self.go(t, FadeOut(VGroup(earth, wrap, eq, topn.fig, panel_r, panel_b, sec)), FadeIn(nu.fig), rt=0.4)
        bars, x0 = [], -3.9
        for k in range(13):
            h = 0.2 * (4 / 3) ** k
            b_ = Rectangle(width=0.4, height=h, stroke_width=0, fill_color=GOLD, fill_opacity=0.35 + 0.04 * k)
            b_.move_to([x0 + 0.6 * k, FY + h / 2, 0])
            bars.append(b_)
        ceil = DashedLine([-4.3, 2.2, 0], [4.4, 2.2, 0], stroke_color=PINK, stroke_width=3, dash_length=0.15)
        ceil_l = H("ceiling?", 30, PINK).next_to(ceil, RIGHT, buff=0.12)
        t0 = self.now
        for k in range(11):
            self.go(t0 + 0.13 * k, GrowFromEdge(bars[k], DOWN), rt=0.12, sfx="riffle" if k % 2 == 0 else None,
                    gain=FX_TICK - 3)
        self.go(self.w("no ceiling") - 0.5, Create(ceil), FadeIn(ceil_l), rt=0.4)
        crack = VGroup(*[Line([x0 + 0.6 * 11 + dx, 2.2, 0], [x0 + 0.6 * 11 + dx * 2.5, 2.2 + dy, 0], stroke_color=PINK,
                              stroke_width=3) for dx, dy in ((-0.15, 0.25), (0.15, 0.3), (0.2, -0.2), (-0.2, -0.25))])
        nu.to(self.w("no ceiling"), "shock", GrowFromEdge(bars[11], DOWN), rt=0.4, sfx="thud", gain=FX_BREAK)
        self.go(self.now, FadeIn(crack, scale=0.5), ceil.animate.set_opacity(0.35), ceil_l.animate.set_opacity(0.35), rt=0.3)

        # Pick any length you like, and some round goes past it.
        flag_y = 3.55
        flag = DashedLine([-4.3, flag_y, 0], [4.6, flag_y, 0], stroke_color=CHALK, stroke_width=3, dash_length=0.12)
        flag_l = H("any length you pick", 28, CHALK).next_to(flag, DOWN, buff=0.08).align_to(flag, LEFT).shift(RIGHT * 0.1)
        nu.to(self.w("Pick any length"), "point", Create(flag), FadeIn(flag_l), rt=0.5, sfx="n2", gain=FX_NOTE)
        self.go(self.w("some round goes"), GrowFromEdge(bars[12], DOWN), rt=0.7, sfx="rise", gain=FX_MOVE - 2)
        self.go(self.w("past it"), flag.animate.set_color(GOLD), rt=0.3, sfx="t4", gain=FX_TICK)

        # In the limit, the perimeter is infinite.
        lim = row(H("perimeter", 52, GOLD), arrow_sym(0.6, GOLD), inf_sym(0.75, GOLD, 7), buff=0.3).move_to([-1.3, 1.0, 0])
        box = BackgroundRectangle(lim, color=BG, fill_opacity=0.85, buff=0.25)
        nu.to(self.w("In the limit"), "present", FadeIn(box), FadeIn(lim, scale=0.92), rt=0.5)
        nu.to(self.w("is infinite"), "cheer", pulse(lim, 1.1), rt=0.45, sfx="bell2", gain=FX_KEY)
        self.end_chapter(keep=[floor])


# =====================================================================================
class S04Inside(Film):
    def construct(self):
        self.dock()
        floor, cone, motes = stage(self, cone_x=-0.4, spread=6.0, strength=0.07, seed=8)
        self.add(floor)

        # One honest note. You could never actually build this.
        nu = Actor(self, "think", [-5.0, FY, 0], facing=1, add=False)
        note = tracked("ONE HONEST NOTE", 13, DIM).move_to([0.4, 3.35, 0])
        t = self.w("One honest note")
        self.go(t, FadeIn(cone), FadeIn(motes), FadeIn(nu.fig), FadeIn(note, shift=DOWN * 0.1), rt=0.4)
        sf = flake(3, [-2.3, 0.55, 0], 1.25, GOLD, 3.5)
        nu.to(self.w("You could never"), "present", FadeIn(sf, scale=0.9), rt=0.45, sfx="n2", gain=FX_NOTE - 2)

        # By round twenty, each little edge would be smaller than an atom.
        rows_txt = [("round 1", "3.3 mm"), ("round 5", "0.04 mm"), ("round 10", "0.00017 mm"),
                    ("round 20", "0.000000003 mm")]
        hdr = tracked("ONE LITTLE EDGE, FROM A 1 CM TRIANGLE", 10, DIM).move_to([1.6, 2.6, 0])
        rows = VGroup()
        for i, (a_, b_) in enumerate(rows_txt):
            y = 1.95 - 0.62 * i
            ra = H(a_, 34, CHALK).move_to([-0.55, y, 0], aligned_edge=LEFT)
            rb = H(b_, 38, GOLD).move_to([1.35, y, 0], aligned_edge=LEFT)
            rows.add(VGroup(ra, rb))
        self.go(self.w("build this") + 0.15, FadeIn(hdr),
                LaggedStart(*[FadeIn(r_, shift=LEFT * 0.15) for r_ in rows], lag_ratio=0.25), rt=0.7, sfx="riffle",
                gain=FX_TICK)
        hl = SurroundingRectangle(rows[3].copy().scale(1.06), color=GOLD, buff=0.12, corner_radius=0.08, stroke_width=2.5)
        nu.to(self.w("twenty"), "point", Create(hl), rows[3].animate.scale(1.06), rt=0.4, sfx="t3", gain=FX_TICK)
        at_ = atom([-0.15, -0.95, 0], 0.45)
        at_l = H("one atom: about 0.0000001 mm", 32, CHALK).next_to(at_, RIGHT, buff=0.25)
        self.go(self.w("smaller than"), FadeIn(at_, scale=0.6), FadeIn(at_l), rt=0.5, sfx="pop", gain=FX_TICK)
        lt = VGroup()
        nu.to(self.w("atom"), "shock", pulse(at_, 1.15), pulse(rows[3][1], 1.08), rt=0.4, sfx="thud", gain=FX_BREAK - 4)

        # This snowflake lives in mathematics, not on paper.
        paper = RoundedRectangle(width=2.3, height=2.6, corner_radius=0.06, stroke_width=0, fill_color=PAPER,
                                 fill_opacity=1).move_to([-2.3, 0.4, 0]).rotate(0.05)
        pencil = flake(2, [-2.3, 0.4, 0], 0.85, "#5E5547", 2.2).rotate(0.05)
        pl = H("on paper", 30, DIM).next_to(paper, DOWN, buff=0.15)
        grid = NumberPlane(x_range=[-3, 3, 0.5], y_range=[-2.5, 2.5, 0.5],
                           background_line_style={"stroke_color": "#1F3340", "stroke_width": 1, "stroke_opacity": 0.6},
                           axis_config={"stroke_opacity": 0}).scale(0.62).move_to([2.6, 0.45, 0])
        mf = flake(6, [2.6, 0.45, 0], 1.45, GOLD, 2.2, fill=TEAL, fill_opacity=0.15)
        mglow = VGroup(*[Circle(radius=1.5 + 0.25 * i, stroke_width=0, fill_color=GOLD, fill_opacity=0.05)
                         .move_to([2.6, 0.45, 0]) for i in range(3)])
        ml = H("in mathematics", 30, GOLD).next_to(mf, DOWN, buff=0.3)
        t = self.w("This snowflake lives")
        self.go(t, FadeOut(VGroup(rows, hdr, hl, lt, at_, at_l)), ReplacementTransform(sf, pencil), FadeIn(paper),
                FadeIn(pl), rt=0.5, sfx="swish", gain=FX_MOVE)
        self.bring_to_front(pencil)
        nu.to(self.w("mathematics"), "present", FadeIn(grid), FadeIn(mglow), Create(mf), FadeIn(ml), rt=0.9,
              sfx="shimmer", gain=FX_NOTE - 3)
        self.go(self.w("not on paper"), VGroup(paper, pencil, pl).animate.set_opacity(0.25).shift(DOWN * 0.15), rt=0.5)

        # Now the inside. The border explodes, so surely the area explodes too.
        sec = section(2, "THE INSIDE", TEAL).move_to([0.4, 3.35, 0])
        t = self.w("Now the inside")
        self.go(t, FadeOut(VGroup(paper, pencil, pl, grid, mglow, ml, note)), mf.animate.move_to([-1.6, 0.4, 0]),
                FadeIn(sec, shift=DOWN * 0.1), rt=0.3)
        self.go(self.w("inside.", after=t), mf.animate.set_fill(TEAL, 0.55), rt=0.4, sfx="n4", gain=FX_NOTE)
        BX, IX = 3.3, 4.6
        bb = bar(BX, 0.6, GOLD, 0.7)
        ib = bar(IX, 0.6, TEAL, 0.7)
        bl = H("border", 28, GOLD).next_to(bb, DOWN, buff=0.1)
        il = H("area", 28, TEAL).next_to(ib, DOWN, buff=0.1)
        self.go(self.w("The border explodes") - 0.3, FadeIn(VGroup(bb, ib, bl, il)), rt=0.3)
        inf = inf_sym(0.6, GOLD, 5).move_to([BX, 3.25, 0]).shift(LEFT * 0.9)
        nu.to(self.w("explodes"), "shock", bar_to(bb, 6.6), FadeIn(inf), rt=0.6, sfx="rise", gain=FX_MOVE)
        q = DashedLine([IX, FY + 0.75, 0], [IX, 2.9, 0], stroke_color=PINK, stroke_width=3, dash_length=0.12)
        qm = H("?", 60, PINK).next_to(q, UP, buff=0.05)
        nu.to(self.w("surely"), "think", Create(q), FadeIn(qm), rt=0.5)
        self.go(self.w("explodes too"), bar_to(ib, 1.6), rt=0.5, sfx="n2", gain=FX_NOTE - 3)

        # One picture settles it: corners + tips of the first spikes make a hexagon.
        C, R = np.array([-0.6, 0.2, 0]), 1.85
        star_pts = flake_pts(1, C, R)
        star = poly(star_pts, GOLD, 3.5, fill=TEAL, fill_opacity=0.5)
        hx = hexagon_pts(C, R)
        t = self.w("One picture")
        self.go(t, FadeOut(VGroup(bb, ib, bl, il, inf, q, qm)), ReplacementTransform(mf, star), rt=0.5, sfx="swish",
                gain=FX_MOVE)
        small = Actor(self, "stand", hx[0], facing=1, scale=0.3, add=False)
        self.go(self.w("settles it") + 0.05, ReplacementTransform(nu.fig, small.fig, path_arc=-PI / 3), rt=0.6,
                sfx="k3", gain=FX_TICK - 2)
        nu = small
        cdots = VGroup(*[Dot(hx[i], radius=0.07, color=CHALK) for i in (0, 2, 4)])
        tdots = [Dot(hx[i], radius=0.07, color=GOLD) for i in (1, 3, 5)]
        self.go(self.w("corners"), LaggedStart(*[FadeIn(d_, scale=2) for d_ in cdots], lag_ratio=0.3), rt=0.4,
                sfx="t1", gain=FX_TICK - 2)
        edges = []
        t0 = self.now + 0.02
        for i in range(6):
            a_, b_ = hx[i], hx[(i + 1) % 6]
            e_ = Line(a_, b_, stroke_color=GREEN, stroke_width=4)
            edges.append(e_)
            ex = [Create(e_)]
            if i % 2 == 0:
                ex.append(FadeIn(tdots[i // 2], scale=2))
            nu.jump(t0 + 0.52 * i, b_, h=0.3, rt=0.5, sfx=f"k{i + 1}", gain=FX_TICK - 4, extra=ex)
        hexf = Polygon(*hx, stroke_width=0, fill_color=GREEN, fill_opacity=0.12).set_z_index(-1)
        hlab = H("hexagon", 36, GREEN).move_to(C + RIGHT * 2.75 + UP * 1.25)
        self.bring_to_front(nu.fig)
        nu.to(self.w("hexagon"), "cheer", FadeIn(hexf), FadeIn(hlab, shift=LEFT * 0.1), rt=0.4, sfx="bell1", gain=FX_KEY)

        # Every spike you will ever add, and every spike on a spike, stays inside this hexagon.
        pts = star_pts
        sh = star
        for k, (ph_, af) in enumerate((("Every spike", None), ("add", None), ("every spike", 150.9), ("on a spike", None))):
            tt = self.w(ph_, after=af) if af else self.w(ph_)
            sh, pts = grow(self, tt, sh, pts, rt=0.35, sfx=f"t{k + 2}", gain=FX_TICK - 3)
        hexline = VGroup(*edges)
        nu.to(self.w("stays inside"), "point", StrokePulse(hexline, factor=2.0), rt=0.6, sfx="n5", gain=FX_NOTE)
        self.go(self.w("this hexagon", after=153.5), pulse(hexf, 1.04), rt=0.4)

        # And this hexagon is exactly twice the area of the triangle.
        big = Actor(self, "stand", [-5.0, FY, 0], facing=1, add=False)
        tri = Polygon(*tri_pts(C, R), stroke_color=TEAL, stroke_width=3.5, fill_color=TEAL, fill_opacity=0.55)
        caps = VGroup(*[Polygon(hx[(2 * i) % 6], hx[(2 * i + 1) % 6], hx[(2 * i + 2) % 6], stroke_color=TEAL,
                                stroke_width=2.5, fill_color=TEAL, fill_opacity=0.18) for i in range(3)])
        self.go(self.w("And this hexagon") - 0.15, ReplacementTransform(nu.fig, big.fig, path_arc=PI / 3),
                sh.animate.set_stroke(opacity=0.0).set_fill(opacity=0.0), FadeIn(tri), FadeIn(caps), rt=0.6, sfx="k2",
                gain=FX_TICK - 2)
        self.remove(sh)
        nu = big
        eqn = row("hexagon", "=", "2", tri_sym(0.34), buff=0.16).move_to([4.2, 2.35, 0])
        eqn[0].set_color(GREEN)
        nu.to(self.w("twice"), "present", FadeIn(eqn, shift=DOWN * 0.1), rt=0.45, sfx="n3", gain=FX_NOTE)
        self.go(self.w("triangle.", after=158.0), StrokePulse(tri), rt=0.4)

        # Its three caps are each a third of the triangle (fold the three thirds out onto the caps).
        nu.to(self.w("three caps"), "point", *[StrokePulse(c_) for c_ in caps], rt=0.45, sfx="t2", gain=FX_TICK)
        tp = tri_pts(C, R)
        spokes = VGroup(*[DashedLine(C, p_, stroke_color=CHALK, stroke_width=2, dash_length=0.08) for p_ in tp])
        self.go(self.w("are each"), Create(spokes), rt=0.3)
        subs = VGroup(*[Polygon(C, tp[i], tp[(i + 1) % 3], stroke_color=TEAL, stroke_width=2.5, fill_color=TEAL,
                                fill_opacity=0.6) for i in range(3)])
        self.add(subs)
        flips = []
        for i, s_ in enumerate(subs):
            a_, b_ = tp[i], tp[(i + 1) % 3]
            flips.append(Rotate(s_, PI, axis=b_ - a_, about_point=a_))
        nu.to(self.w("a third of the triangle") + 0.05, "present", *flips, rt=0.6, sfx="whoosh", gain=FX_MOVE - 3)
        thirds = VGroup(*[fr(1, 3, 26, CHALK).move_to(C + 0.78 * R * np.array([np.cos(PI / 2 + PI / 3 * (2 * i + 1)),
                                                                                 np.sin(PI / 2 + PI / 3 * (2 * i + 1)), 0]))
                          for i in range(3)])
        self.go(self.now, FadeIn(thirds), rt=0.3, sfx="n2", gain=FX_NOTE - 2)

        # So together they add one more whole triangle.
        T2 = np.array([4.2, -0.35, 0])
        ghosts = VGroup(*[Polygon(T2, tp[i] - C + T2, tp[(i + 1) % 3] - C + T2, stroke_color=TEAL, stroke_width=2.5,
                                  fill_color=TEAL, fill_opacity=0.6) for i in range(3)])
        moving = subs.copy()
        self.add(moving)
        self.go(self.w("together"), *[Transform(m_, g_, path_arc=-PI / 4) for m_, g_ in zip(moving, ghosts)],
                rt=0.8, sfx="swish", gain=FX_MOVE)
        plus = row("+ 1", tri_sym(0.3), buff=0.12).next_to(ghosts, DOWN, buff=0.25)
        nu.to(self.w("one more whole"), "cheer", FadeIn(plus), pulse(moving, 1.06), rt=0.45, sfx="bell2", gain=FX_KEY)
        self.go(self.w("triangle.", after=163.9), eqn.animate.set_color(GREEN), pulse(eqn, 1.1), rt=0.4, sfx="chime",
                gain=FX_KEY - 4)

        # So the area can never pass two triangles. It's trapped.
        full = poly(pts, GOLD, 2.2, fill=TEAL, fill_opacity=0.55)
        cap_l = row(H("area", 48, TEAL), H("<", 48, CHALK), H("2", 48, GREEN), tri_sym(0.36), buff=0.18)
        cap_l.move_to([4.2, 0.3, 0])
        self.go(self.w("So the area"), FadeOut(VGroup(moving, plus, subs, spokes, thirds, tri, caps)), FadeIn(full),
                rt=0.5)
        nu.to(self.w("never pass"), "point", FadeIn(cap_l, shift=UP * 0.1), rt=0.45, sfx="n4", gain=FX_NOTE)
        lock = VGroup(*edges).copy().set_stroke(GREEN, 8)
        nu.to(self.w("trapped"), "present", Create(lock), pulse(cap_l, 1.08), rt=0.26, sfx="thud", gain=FX_BREAK)
        self.end_chapter(keep=[floor])


def step_note(x, y1, y2, label, color=CHALK):
    """A small curved arrow from one ledger row down to the next, with its multiplier beside it."""
    a = CurvedArrow([x, y1, 0], [x, y2, 0], angle=-PI / 1.6, stroke_width=2.5, color=color, tip_length=0.12)
    label.next_to(a, RIGHT, buff=0.06)
    return VGroup(a, label)


def third_pt(a, b, f):
    return np.array(a) + (np.array(b) - np.array(a)) * f


# =====================================================================================
class S05Count(Film):
    def construct(self):
        self.dock()
        floor, cone, motes = stage(self, cone_x=-1.0, spread=6.5, strength=0.07, seed=10)
        self.add(floor)
        C, R = np.array([-2.7, 0.5, 0]), 1.6
        V = tri_pts(C, R)
        nu = Actor(self, "stand", [-5.6, FY, 0], facing=1, add=False)
        sec = section(3, "THE EXACT AREA", GREEN).move_to([0.4, 3.35, 0])
        base = poly(V, GOLD, 3, fill=TEAL, fill_opacity=0.55)
        one = H("1", 52, CHALK).move_to(C + DOWN * 0.1)
        t = self.w("Now the exact")
        self.go(t, FadeIn(cone), FadeIn(motes), FadeIn(nu.fig), FadeIn(sec, shift=DOWN * 0.1), FadeIn(base), rt=0.4)
        nu.to(self.w("answer", after=170.0), "point", FadeIn(one, scale=0.8), rt=0.4, sfx="n3", gain=FX_NOTE)

        # the ledger
        CX = [0.4, 1.9, 3.5, 5.3]
        RY = [1.75, 0.8, -0.15]
        hdr = VGroup(*[tracked(s_, 11, DIM).move_to([x, 2.55, 0]) for s_, x in
                       zip(("ROUND", "NEW", "EACH", "ADDS"), CX)])
        rule_l = Line([-0.2, 2.3, 0], [6.4, 2.3, 0], stroke_color="#2A3038", stroke_width=2)

        def cell(i, j, m):
            return m.move_to([CX[j], RY[i], 0])

        nu.to(self.w("count"), "present", FadeIn(hdr), Create(rule_l), rt=0.4, sfx="riffle", gain=FX_TICK)

        # Round one adds three small triangles.
        mids = []
        sp1, sp1_flat = VGroup(), VGroup()
        for i in range(3):
            a_, b_ = V[i], V[(i + 1) % 3]
            p_, q_ = third_pt(a_, b_, 1 / 3), third_pt(a_, b_, 2 / 3)
            d = (q_ - p_)
            tip = p_ + np.array([d[0] * 0.5 + d[1] * np.sqrt(3) / 2, -d[0] * np.sqrt(3) / 2 + d[1] * 0.5, 0])
            mids.append((p_, q_, tip))
            sp1.add(Polygon(p_, tip, q_, stroke_color=GOLD, stroke_width=2.5, fill_color=TEAL, fill_opacity=0.8))
            sp1_flat.add(Polygon(p_, (p_ + q_) / 2, q_, stroke_color=GOLD, stroke_width=2.5, fill_color=TEAL,
                                 fill_opacity=0.8))
        r1 = cell(0, 0, H("1", 38, CHALK))
        self.go(self.w("Round one"), FadeIn(r1), rt=0.3, sfx="click", gain=FX_TICK)
        self.add(sp1_flat)
        self.go(self.w("adds"), Transform(sp1_flat, sp1), rt=0.4, sfx="rise", gain=FX_MOVE - 3)
        cnt = VGroup()
        for i, (p_, q_, tip) in enumerate(mids):
            out = (tip - C) / np.linalg.norm(tip - C)
            cnt.add(H(str(i + 1), 30, CHALK).move_to(tip + out * 0.28))
        tt = self.w("three", after=175.0)
        for i in range(3):
            self.go(tt + 0.22 * i, FadeIn(cnt[i], scale=1.6), StrokePulse(sp1_flat[i], factor=2.5), rt=0.2, sfx="count",
                    gain=FX_TICK - 3)
        n1 = cell(0, 1, H("3", 38, CHALK))
        nu.to(self.w("triangles", after=175.5), "point", FadeIn(n1, shift=LEFT * 0.1), rt=0.3)

        # Each is a third as wide as the big one and a third as tall, so it has one ninth of the area.
        M = (V[1] + V[2]) / 2
        T = mids[1][2]
        P1, P2 = mids[1][0], mids[1][1]
        ticks = VGroup(*[Line(third_pt(V[1], V[2], f) + UP * 0.1, third_pt(V[1], V[2], f) + DOWN * 0.1,
                              stroke_color=CHALK, stroke_width=3) for f in (0, 1 / 3, 2 / 3, 1)])
        wseg = Line(P1, P2, stroke_color=CHALK, stroke_width=7)
        wl = fr(1, 3, 26, CHALK).move_to(M + UP * 0.42)
        self.go(self.w("a third as wide"), FadeOut(cnt), FadeOut(one), FadeIn(ticks), Create(wseg), FadeIn(wl), rt=0.45,
                sfx="t2", gain=FX_TICK)
        hline = DashedLine(V[0], M, stroke_color=DIM, stroke_width=2.5, dash_length=0.08)
        hseg = Line(M, T, stroke_color=CHALK, stroke_width=7)
        hl = fr(1, 3, 26, CHALK).next_to(T, RIGHT, buff=0.25).shift(UP * 0.35)
        self.go(self.w("a third as tall"), Create(hline), Create(hseg), FadeIn(hl), rt=0.45, sfx="t3", gain=FX_TICK)
        g1 = [third_pt(V[0], V[1], k / 3) for k in range(4)]
        g2 = [third_pt(V[0], V[2], k / 3) for k in range(4)]
        g3 = [third_pt(V[1], V[2], k / 3) for k in range(4)]
        grid = VGroup(*[Line(g1[k], g2[k]) for k in (1, 2)], *[Line(g1[k], g3[3 - k]) for k in (1, 2)],
                      *[Line(g2[k], g3[k]) for k in (1, 2)]).set_stroke(CHALK, 1.8, 0.75)
        tile = Polygon(V[0], g1[1], g2[1], stroke_width=0, fill_color=CHALK, fill_opacity=0.45)
        e1 = cell(0, 2, fr(1, 9, 30, TEAL))
        self.go(self.w("one ninth"), FadeOut(VGroup(wseg, wl, hseg, hl, hline, ticks)), Create(grid), rt=0.4)
        nu.to(self.w("area", after=181.5), "present", FadeIn(tile), FadeIn(e1, shift=LEFT * 0.1), rt=0.35, sfx="n2",
              gain=FX_NOTE - 2)
        tiles3 = VGroup(tile, Polygon(V[1], g1[2], g3[1], stroke_width=0, fill_color=CHALK, fill_opacity=0.45),
                        Polygon(V[2], g2[2], g3[2], stroke_width=0, fill_color=CHALK, fill_opacity=0.45))
        a1 = cell(0, 3, fr(3, 9, 30, GREEN))
        self.go(self.w("Three ninths"), FadeIn(tiles3[1:]), FadeIn(a1, shift=LEFT * 0.1), rt=0.35, sfx="n3",
                gain=FX_NOTE - 2)
        a1b = cell(0, 3, fr(1, 3, 30, GREEN))
        nu.to(self.w("One third of"), "point", Transform(a1, a1b), pulse(tiles3, 1.05), rt=0.4, sfx="bell1",
              gain=FX_KEY - 3)

        # Round two. Twelve edges, twelve new triangles, each one ninth the area of the ones before.
        pts = flake_pts(1, C, R)
        sh = poly(pts, GOLD, 3, fill=TEAL, fill_opacity=0.55)
        r2 = cell(1, 0, H("2", 38, CHALK))
        self.go(self.w("Round two"), FadeOut(VGroup(grid, tiles3)), FadeIn(r2), rt=0.35, sfx="click", gain=FX_TICK)
        self.snap(self.now, sh, remove=[base, sp1_flat])
        e12 = H("12 edges", 30, GOLD).move_to(C + DOWN * 2.05)
        tt = self.w("twelve edges")
        for k in range(12):
            self.sfx(tt + 0.04 * k, "riffle", FX_TICK - 6)
        nu.to(tt, "point", StrokePulse(sh, factor=2.6), FadeIn(e12), rt=0.5)
        sh, pts = grow(self, self.w("twelve new"), sh, pts, rt=0.4, sfx="rise", gain=FX_MOVE - 3)
        n2 = cell(1, 1, H("12", 38, CHALK))
        self.go(self.w("triangles", after=189.9), FadeIn(n2, shift=LEFT * 0.1), FadeOut(e12), rt=0.3)
        e2 = cell(1, 2, fr(1, 81, 30, TEAL))
        self.go(self.w("one ninth", after=191.0), FadeIn(e2, shift=LEFT * 0.1), rt=0.35, sfx="t2", gain=FX_TICK)
        self.go(self.w("ones before"), pulse(e1, 1.15), rt=0.45)
        self.go(self.now + 0.25, pulse(e2, 1.15), StrokePulse(sh, factor=1.8), rt=0.5)
        x4 = step_note(CX[1] + 0.45, RY[0] - 0.1, RY[1] + 0.15, row(times_sym(0.16), H("4", 30), buff=0.06))
        d9 = step_note(CX[2] + 0.45, RY[0] - 0.1, RY[1] + 0.15, row(div_sym(0.2, TEAL), H("9", 30, TEAL), buff=0.06),
                       TEAL)
        nu.to(self.w("Four times as many"), "present", FadeIn(x4), rt=0.4, sfx="n4", gain=FX_NOTE - 2)
        self.go(self.w("one ninth the size"), FadeIn(d9), rt=0.4, sfx="n2", gain=FX_NOTE - 2)
        a2 = cell(1, 3, fr(4, 27, 30, GREEN))
        self.go(self.w("adds", after=198.0), FadeIn(a2, shift=LEFT * 0.1), rt=0.3, sfx="n3", gain=FX_NOTE - 2)
        k49 = step_note(CX[3] + 0.45, RY[0] - 0.1, RY[1] + 0.15,
                        row(times_sym(0.16, GREEN), fr(4, 9, 24, GREEN), buff=0.06), GREEN)
        nu.to(self.w("four ninths"), "point", FadeIn(k49), rt=0.4, sfx="bell2", gain=FX_KEY - 3)
        self.go(self.w("what the last"), pulse(a1, 1.15), rt=0.45)
        self.go(self.w("added", after=200.3), pulse(a2, 1.15), rt=0.45)

        # And that's true every round. Count up four times; size down nine times.
        nu.to(self.w("true every round"), "present", pulse(k49, 1.15), rt=0.45)
        self.go(self.w("goes up"), pulse(x4, 1.2), rt=0.4, sfx="t3", gain=FX_TICK)
        self.go(self.w("goes down"), pulse(d9, 1.2), rt=0.4, sfx="t1", gain=FX_TICK)

        # One third, then four twenty-sevenths, then sixteen two hundred forty-thirds.
        self.go(self.w("One third", after=207.0), pulse(a1, 1.2), rt=0.4, sfx="n1", gain=FX_NOTE - 3)
        self.go(self.w("four twenty-sevenths"), pulse(a2, 1.2), rt=0.4, sfx="n2", gain=FX_NOTE - 3)
        r3 = VGroup(cell(2, 0, H("3", 38, CHALK)), cell(2, 1, H("48", 38, CHALK)), cell(2, 2, fr(1, 729, 30, TEAL)))
        a3 = cell(2, 3, fr(16, 243, 30, GREEN))
        k49b = step_note(CX[3] + 0.45, RY[1] - 0.1, RY[2] + 0.15,
                         row(times_sym(0.16, GREEN), fr(4, 9, 24, GREEN), buff=0.06), GREEN)
        sh, pts = grow(self, self.w("then sixteen"), sh, pts, rt=0.45, sfx="t4", gain=FX_TICK - 2,
                       extra=[FadeIn(r3, shift=LEFT * 0.1)])
        self.go(self.w("forty-thirds"), FadeIn(a3, shift=LEFT * 0.1), FadeIn(k49b), rt=0.4, sfx="n4", gain=FX_NOTE - 2)

        # Add all of them, forever: Nu hops along the pieces laid on the floor, and never passes three fifths.
        UNIT = 7.5
        X0 = -1.2
        ws = [UNIT / 3 * (4 / 9) ** k for k in range(9)]
        xs = np.concatenate([[X0], X0 + np.cumsum(ws)])
        blocks = [Rectangle(width=max(w_ - 0.03, 0.01), height=0.34, stroke_color=GOLD, stroke_width=1.5,
                            fill_color=TEAL, fill_opacity=0.75 - 0.05 * k).move_to([(xs[k] + xs[k + 1]) / 2,
                                                                                     FY + 0.17, 0])
                  for k, w_ in enumerate(ws)]
        labs = [fr(1, 3, 22, GREEN), fr(4, 27, 22, GREEN), fr(16, 243, 22, GREEN)]
        for k, l_ in enumerate(labs):
            l_.move_to([(xs[k] + xs[k + 1]) / 2, FY - 0.5, 0])
        side = VGroup(hdr[:3], r1, n1, e1, r2, n2, e2, x4, d9, r3)
        nu.walk(self.w("Add all"), [X0 - 0.35, FY, 0], end_pose="stand", speed=8.5,
                extra=[FadeIn(blocks[0]), FadeIn(labs[0]), FadeOut(side)])
        tt = self.now + 0.02
        rts = [0.42, 0.36, 0.3, 0.26, 0.22, 0.2, 0.18, 0.16]
        for k in range(8):
            land = [(xs[k] + xs[k + 1]) / 2, FY + 0.34, 0]
            ex = [FadeIn(blocks[k + 1])] + ([FadeIn(labs[k + 1])] if k + 1 < 3 else [])
            nu.jump(tt, land, h=0.35 * (0.8 ** k) + 0.08, rt=rts[k], sfx=f"k{min(k + 1, 7)}", gain=FX_TICK - 4, extra=ex)
            tt = self.now
        PX = X0 + UNIT * 3 / 5
        post = VGroup(Line([PX, FY - 0.1, 0], [PX, FY + 1.0, 0], stroke_color=GREEN, stroke_width=5),
                      DashedLine([PX, FY + 1.0, 0], [PX, FY + 2.55, 0], stroke_color=GREEN, stroke_width=3,
                                 dash_length=0.08)).set_z_index(-1)
        pl = fr(3, 5, 36, GREEN).next_to(post, UP, buff=0.08)
        nu.to(self.w("three fifths"), "point", FadeIn(post, shift=DOWN * 0.2), FadeIn(pl, scale=0.8), rt=0.4,
              sfx="bell2", gain=FX_KEY)
        self.go(self.w("triangle.", after=216.2), pulse(pl, 1.15), rt=0.35)

        # So the full snowflake is one plus three fifths: 1.6 times the triangle.
        ledger = VGroup(hdr[3], rule_l, a1, a2, k49, a3, k49b)
        t = self.w("So the full")
        nu.jump(t, [5.4, FY, 0], h=0.5, rt=0.45, sfx="k3", extra=[FadeOut(ledger), FadeOut(VGroup(*blocks, *labs, post, pl))])
        nu.to(self.now, "point", rt=0.15, facing=-1)
        sh, pts = grow(self, self.now, sh, pts, rt=0.3, sfx="t5", gain=FX_TICK - 3)
        eq1 = row(H("area", 46, TEAL), "=", H("1", 46), "+", fr(3, 5, 40, GREEN), buff=0.2).move_to([1.6, 2.25, 0])
        self.go(self.w("one plus"), FadeIn(eq1[:4]), rt=0.4, sfx="n2", gain=FX_NOTE - 2)
        self.go(self.w("three fifths.", after=220.3), FadeIn(eq1[4]), rt=0.3)
        eq2 = row("=", H("1.6", 52, GREEN), tri_sym(0.4), buff=0.18).next_to(eq1, DOWN, buff=0.35).align_to(eq1[1], LEFT)
        sixl = row(H("1.6", 40, GREEN), tri_sym(0.3), buff=0.1).move_to(C + DOWN * 2.0)
        nu.to(self.w("One point six"), "present", FadeIn(eq2, shift=UP * 0.1), FadeIn(sixl), rt=0.45, sfx="bell3",
              gain=FX_KEY)
        self.go(self.w("started with"), pulse(sh, 1.04), rt=0.4)

        # Inside the hexagon, just as the picture promised. It fills exactly eighty percent of it.
        hx = hexagon_pts(C, R)
        hexo = Polygon(*hx, stroke_color=GREEN, stroke_width=4, fill_color=GREEN, fill_opacity=0.08).set_z_index(-1)
        hexl = row(H("2", 34, GREEN), tri_sym(0.26, GREEN), buff=0.08).next_to(hexo, UP, buff=0.12).shift(RIGHT * 1.2)
        self.go(self.w("Inside the hexagon"), Create(hexo), FadeIn(hexl), rt=0.6, sfx="n5", gain=FX_NOTE)
        GW, GC = 4.6, np.array([1.6, 0.2, 0])
        gbox = RoundedRectangle(width=GW, height=0.55, corner_radius=0.08, stroke_color=GREEN, stroke_width=3)
        gbox.move_to(GC)
        gfill = Rectangle(width=0.01, height=0.47, stroke_width=0, fill_color=TEAL, fill_opacity=0.85)
        gfill.move_to(GC + LEFT * (GW / 2 - 0.05), aligned_edge=LEFT)
        gcap = tracked("SHARE OF THE HEXAGON", 10, DIM).next_to(gbox, UP, buff=0.12).align_to(gbox, LEFT)
        self.go(self.w("promised"), FadeIn(gbox), FadeIn(gcap), FadeIn(gfill), rt=0.4)
        g80 = H("80%", 44, TEAL).next_to(gbox, DOWN, buff=0.15)
        nu.to(self.w("eighty"), "point",
              gfill.animate.stretch_to_fit_width((GW - 0.1) * 0.8).move_to(GC + LEFT * (GW / 2 - 0.05), aligned_edge=LEFT),
              FadeIn(g80), rt=0.6, sfx="rise", gain=FX_MOVE - 3)
        self.go(self.w("of it.", after=229.0), pulse(g80, 1.12), rt=0.35)

        # After only three rounds, over 96% of its final area, while the border keeps climbing forever.
        gcap2 = tracked("SHARE OF ITS FINAL AREA", 10, DIM).move_to(gcap, aligned_edge=LEFT)
        rd = H("round 0", 32, CHALK).next_to(gbox, DOWN, buff=0.15).align_to(gbox, LEFT)
        pc = H("62.5%", 44, TEAL).next_to(gbox, DOWN, buff=0.15).align_to(gbox, RIGHT)
        W = GW - 0.1
        L = GC + LEFT * (GW / 2 - 0.05)
        t = self.w("After only")
        self.go(t, Transform(gcap, gcap2), FadeOut(g80), FadeIn(rd), FadeIn(pc),
                gfill.animate.stretch_to_fit_width(W * 0.625).move_to(L, aligned_edge=LEFT), gbox.animate.set_stroke(TEAL),
                rt=0.35, sfx="click", gain=FX_TICK)
        for k, (ph_, val, txt) in enumerate((("only", 0.8333, "83.3%"), ("three rounds", 0.9259, "92.6%"),
                                              ("rounds,", 0.9670, "96.7%"))):
            tt = self.w(ph_, after=231.0)
            self.go(tt, gfill.animate.stretch_to_fit_width(W * val).move_to(L, aligned_edge=LEFT),
                    Transform(rd, H(f"round {k + 1}", 32, CHALK).move_to(rd, aligned_edge=LEFT)),
                    Transform(pc, H(txt, 44, TEAL).move_to(pc, aligned_edge=RIGHT)), rt=0.24, sfx=f"t{k + 2}",
                    gain=FX_TICK - 2)
        nu.to(self.w("ninety-six"), "present", pulse(pc, 1.15), rt=0.45, sfx="n5", gain=FX_NOTE)
        bb = bar(6.55, 0.4, GOLD, 0.5)
        bl = H("border", 26, GOLD).next_to(bb, DOWN, buff=0.08)
        self.go(self.w("while the border"), FadeIn(bb), FadeIn(bl), rt=0.3)
        inf = inf_sym(0.5, GOLD, 5).move_to([5.9, 3.3, 0])
        nu.to(self.w("keeps climbing"), "shock", bar_to(bb, 6.6), FadeIn(inf), rt=0.65, sfx="rise", gain=FX_MOVE - 2,
              facing=1)
        self.end_chapter(keep=[floor])


def neq_sym(size=0.42, color=PINK, slash=GREEN, width=4):
    h = size / 2
    eqs = VGroup(Line([-h, 0.09, 0], [h, 0.09, 0]), Line([-h, -0.09, 0], [h, -0.09, 0])).set_stroke(color, width)
    sl = Line([h * 0.55, h * 1.1, 0], [-h * 0.55, -h * 1.1, 0], stroke_color=slash, stroke_width=width + 1)
    g = VGroup(eqs, sl)
    g.eqs, g.sl = eqs, sl
    return g


def arc_trail(a, b, h, color, width=2.5):
    """Dashed hop arc from feet point a to b."""
    pts = [np.array(a) + (np.array(b) - np.array(a)) * s + UP * h * 4 * s * (1 - s) for s in np.linspace(0, 1, 24)]
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=0.7).set_points_smoothly(pts)
    return DashedVMobject(m, num_dashes=max(4, int(np.linalg.norm(np.array(b) - np.array(a)) * 4)))


# =====================================================================================
class S06Why(Film):
    def construct(self):
        self.dock()
        floor, cone, motes = stage(self, cone_x=0.0, spread=6.5, strength=0.07, seed=12)
        self.add(floor)

        # The area never actually stops growing: Nu hops toward 1.6 and never passes it.
        def X(v):
            return -5.0 + (v - 1.0) * 13.0
        vals = [1.0]
        for k in range(1, 9):
            vals.append(vals[-1] + (1 / 3) * (4 / 9) ** (k - 1))
        nl = Line([X(1.0) - 0.3, FY + 0.02, 0], [X(1.6) + 1.4, FY + 0.02, 0], stroke_color="#3A424C", stroke_width=3)
        tk = VGroup(*[Line([X(v), FY - 0.12, 0], [X(v), FY + 0.12, 0], stroke_color=CHALK, stroke_width=3)
                      for v in (1.0, 1.6)])
        tl = VGroup(H("1", 30, CHALK).move_to([X(1.0), FY - 0.42, 0]), H("1.6", 30, GREEN).move_to([X(1.6), FY - 0.42, 0]))
        post = DashedLine([X(1.6), FY, 0], [X(1.6), FY + 2.6, 0], stroke_color=GREEN, stroke_width=3,
                          dash_length=0.1).set_z_index(-1)
        nu = Actor(self, "stand", [X(1.0), FY, 0], facing=1, add=False)
        cap = tracked("TOTAL AREA, IN TRIANGLES", 11, DIM).move_to([-0.6, 2.75, 0])
        num = H("1.000", 72, TEAL).next_to(cap, DOWN, buff=0.2)
        t = self.w("The area never")
        self.go(t, FadeIn(cone), FadeIn(motes), FadeIn(nu.fig), Create(nl), FadeIn(tk), FadeIn(tl), FadeIn(post),
                FadeIn(cap), FadeIn(num), rt=0.4)
        times = [self.w("actually"), self.w("growing"), self.w("Each round"), self.w("adds", after=241.5),
                 self.w("little"), self.w("less", after=242.5), self.w("so the total"), self.w("closes")]
        trails = VGroup()
        for k in range(1, 9):
            a_, b_ = [X(vals[k - 1]), FY, 0], [X(vals[k]), FY, 0]
            h = 0.25 + 0.5 * (vals[k] - vals[k - 1]) / (1 / 3)
            tr_ = arc_trail(a_, b_, h, TEAL)
            trails.add(tr_)
            rt = min(0.45, 0.2 + 0.5 * (vals[k] - vals[k - 1]))
            nu.jump(times[k - 1], b_, h=h, rt=rt, sfx=f"k{min(k, 7)}", gain=FX_TICK - 4,
                    extra=[Create(tr_), Transform(num, H(f"{vals[k]:.3f}", 72, TEAL).move_to(num))])
        nu.to(self.w("one point six"), "point", pulse(tl[1], 1.25), post.animate.set_stroke(width=5), rt=0.45,
              sfx="bell2", gain=FX_KEY - 2)
        nu.jump(self.w("never goes"), [X(1.5995), FY, 0], h=0.12, rt=0.25, sfx="k7")
        nu.to(self.w("past it"), "think", Transform(num, H("1.599...", 72, TEAL).move_to(num)), rt=0.4)

        # So why do the same spikes push the border to infinity but not the area?
        A, B = np.array([-2.6, 0.2, 0]), np.array([2.6, 0.2, 0])
        P1, P2 = A + (B - A) / 3, A + 2 * (B - A) / 3
        apex = (P1 + P2) / 2 + UP * (B - A)[0] / 3 * np.sqrt(3) / 2
        bump = Polygon(P1, apex, P2, stroke_width=0, fill_color=TEAL, fill_opacity=0.6)
        gen = VMobject(stroke_color=GOLD, stroke_width=6).set_points_as_corners([A, P1, apex, P2, B])
        ginf = row(arrow_sym(0.45, GOLD), inf_sym(0.55, GOLD, 5), buff=0.12).next_to(B, RIGHT, buff=0.25)
        g16 = row(arrow_sym(0.45, TEAL), H("1.6", 40, TEAL), buff=0.12).next_to(apex, UP, buff=0.15)
        t = self.w("So why")
        nu.walk(t, [-5.6, FY, 0], end_pose="shrug", speed=9.0,
                extra=[FadeOut(VGroup(nl, tk, tl, post, cap, num, trails)), Create(gen), FadeIn(bump)])
        self.sfx(self.w("same spikes"), "n3", FX_NOTE - 2)
        self.go(self.w("infinity", after=250.0), FadeIn(ginf, shift=RIGHT * 0.1), StrokePulse(gen), rt=0.4, sfx="t4",
                gain=FX_TICK)
        why = H("why?", 56, CHALK).move_to([-5.0, 0.4, 0])
        nu.to(self.w("not the area"), "shrug", FadeIn(g16, shift=UP * 0.1), FadeIn(why, scale=0.8), rt=0.45,
              sfx="n1", gain=FX_NOTE - 2)

        # Here's the key. Shrink a shape to a third of its width: length / 3, area / 9.
        sec = section(4, "THE KEY", CHALK).move_to([0.4, 3.35, 0])
        S = 3.0
        b0 = np.array([-4.7, -1.45, 0])
        BT = [b0, b0 + RIGHT * S, b0 + RIGHT * S / 2 + UP * S * np.sqrt(3) / 2]
        big = Polygon(*BT, stroke_color=GOLD, stroke_width=5, fill_color=TEAL, fill_opacity=0.45)
        t = self.w("Here's the key")
        self.go(t, FadeOut(VGroup(gen, bump, ginf, g16, why)), FadeIn(sec, shift=DOWN * 0.1), rt=0.25)
        nu.to(self.w("key.", after=253.3), "point", FadeIn(big, scale=0.95), rt=0.4, sfx="n2", gain=FX_NOTE - 2)
        sm = big.copy()
        sm_at = np.array([0.6, -0.6, 0])
        self.add(sm)
        nu.to(self.w("Shrink"), "present", sm.animate.scale(1 / 3).move_to(sm_at), rt=0.7, sfx="swish", gain=FX_MOVE)
        wl = row(times_sym(0.16), fr(1, 3, 26), buff=0.06).next_to(sm, DOWN, buff=0.12)
        self.go(self.w("width"), FadeIn(wl), rt=0.3)
        # length: three small edges cover the big edge
        segs = VGroup(*[Line(b0 + RIGHT * (k + 0.04) + DOWN * 0.16, b0 + RIGHT * (k + 0.96) + DOWN * 0.16,
                             stroke_color=GOLD if k % 2 == 0 else "#F6D98C", stroke_width=7) for k in range(3)])
        bot = Line(sm.get_vertices()[0], sm.get_vertices()[1], stroke_color="#F6D98C", stroke_width=7)
        self.add(bot)
        Lq = row(H("length", 44, GOLD), div_sym(0.26, GOLD), H("3", 44, GOLD), buff=0.16).move_to([3.9, 1.6, 0])
        self.go(self.w("its length"), *[ReplacementTransform(bot.copy(), s_) for s_ in segs], FadeIn(Lq), rt=0.6,
                sfx="t2", gain=FX_TICK)
        self.remove(bot)
        tt = self.w("third.", after=257.9)
        for k in range(3):
            self.go(tt + 0.16 * k, StrokePulse(segs[k], factor=2.5), rt=0.15, sfx="count", gain=FX_TICK - 5)
        # area: nine small triangles fill the big one
        u = S / 3
        tiles = VGroup()
        for i in range(3):
            for j in range(3 - i):
                o = b0 + RIGHT * (j * u + i * u / 2) + UP * i * u * np.sqrt(3) / 2
                tiles.add(Polygon(o, o + RIGHT * u, o + RIGHT * u / 2 + UP * u * np.sqrt(3) / 2))
                if j < 2 - i:
                    tiles.add(Polygon(o + RIGHT * u, o + RIGHT * u * 1.5 + UP * u * np.sqrt(3) / 2,
                                      o + RIGHT * u / 2 + UP * u * np.sqrt(3) / 2))
        tiles.set_stroke(CHALK, 1.6, 0.8).set_fill(TEAL, 0.0)
        Aq = row(H("area", 44, TEAL), div_sym(0.26, TEAL), H("9", 44, TEAL), buff=0.16).move_to([3.9, 0.55, 0])
        Aq.align_to(Lq, LEFT)
        tt = self.w("its area")
        self.go(tt, FadeOut(segs), Create(tiles), rt=0.45)
        for k in range(9):
            self.go(self.now + 0.0, tiles[k].animate.set_fill(TEAL, 0.75), rt=0.1, sfx="count" if k % 3 == 0 else None,
                    gain=FX_TICK - 5)
        nu.to(self.w("ninth", after=260.0), "point", FadeIn(Aq), rt=0.3, sfx="n4", gain=FX_NOTE)
        # two directions at once
        smv = sm.get_vertices()
        ha = DoubleArrow(smv[0] + DOWN * 0.42, smv[1] + DOWN * 0.42, buff=0, stroke_width=3, tip_length=0.12,
                         color=CHALK)
        va = DoubleArrow(smv[1] + RIGHT * 0.3, [smv[1][0] + 0.3, smv[2][1], 0], buff=0, stroke_width=3,
                         tip_length=0.12, color=CHALK)
        two = row(div_sym(0.2), H("3", 34), times_sym(0.16), div_sym(0.2), H("3", 34), buff=0.13).next_to(Aq, DOWN,
                                                                                                         buff=0.3)
        two.align_to(Aq, LEFT)
        self.go(self.w("two directions"), FadeOut(wl), GrowFromCenter(ha), GrowFromCenter(va), rt=0.45, sfx="t3",
                gain=FX_TICK)
        nu.to(self.w("at once"), "present", FadeIn(two, shift=UP * 0.1), rt=0.35, sfx="n2", gain=FX_NOTE - 2)

        # Every round makes four copies.
        G0, G1 = np.array([-2.4, 1.2, 0]), np.array([2.4, 1.2, 0])
        q1, q2 = G0 + (G1 - G0) / 3, G0 + 2 * (G1 - G0) / 3
        gap_ = (q1 + q2) / 2 + UP * (G1 - G0)[0] / 3 * np.sqrt(3) / 2
        gc = [G0, q1, gap_, q2, G1]
        pieces = VGroup(*[Line(gc[i], gc[i + 1], stroke_color=GOLD if i % 2 == 0 else "#F6D98C", stroke_width=6)
                          for i in range(4)])
        t = self.w("Every round makes")
        self.go(t, FadeOut(VGroup(big, sm, tiles, ha, va, two)), Lq.animate.scale(0.8).move_to([-4.2, 1.3, 0]),
                Aq.animate.scale(0.8).move_to([3.9, 1.3, 0]), rt=0.4)
        cps = VGroup(*[H(str(i + 1), 30, CHALK).move_to((gc[i] + gc[i + 1]) / 2 + UP * 0.32 + (LEFT if i < 2 else RIGHT) * 0.12)
                       for i in range(4)])
        nu.to(self.w("four copies"), "point", Create(pieces), LaggedStart(*[FadeIn(c_) for c_ in cps], lag_ratio=0.25),
              rt=0.6, sfx="n4", gain=FX_NOTE - 2)

        # For length, four copies of one third is four thirds. More than one: the border keeps growing, forever.
        Leq = row("4", times_sym(0.2, GOLD), fr(1, 3, 36, GOLD), "=", fr(4, 3, 36, GOLD), buff=0.16)
        Leq.set_color(GOLD).next_to(Lq, DOWN, buff=0.35).align_to(Lq, LEFT)
        self.go(self.w("For length"), pulse(Lq, 1.12), StrokePulse(pieces), rt=0.4)
        self.go(self.w("four copies of one third"), FadeIn(Leq[:3], shift=UP * 0.1), rt=0.45, sfx="t2", gain=FX_TICK)
        self.go(self.w("four thirds.", after=268.5), FadeIn(Leq[3:]), rt=0.35, sfx="n3", gain=FX_NOTE - 2)
        gt1 = row(">", "1", buff=0.1).set_color(GOLD).next_to(Leq, RIGHT, buff=0.2)
        self.go(self.w("More than one"), FadeIn(gt1, shift=LEFT * 0.1), rt=0.35, sfx="t4", gain=FX_TICK)
        LX = [-5.6 + 2.0 * (4 / 3) ** k for k in range(6)]
        LX[0] = -5.6
        hops_t = [self.w("so the border", after=271.0), self.w("keeps", after=271.5), self.w("growing", after=271.9),
                  self.w("forever.", after=272.5)]
        Ltr = VGroup()
        nu.to(hops_t[0] - 0.25, "stand", rt=0.2)
        xs_ = [-5.6, -3.6, -0.9, 2.6, 8.8]
        for k in range(4):
            a_, b_ = [xs_[k], FY, 0], [xs_[k + 1], FY, 0]
            h = 0.3 + 0.17 * k
            tr_ = arc_trail(a_, b_, h, GOLD)
            Ltr.add(tr_)
            nu.jump(hops_t[k], b_, h=h, rt=0.36 if k < 3 else 0.5, sfx=f"k{k + 3}", gain=FX_TICK - 3, extra=[Create(tr_)])
        self.remove(nu.fig)
        linf = inf_sym(0.5, GOLD, 5).move_to([6.3, FY + 0.6, 0])
        self.go(self.now, FadeIn(linf), rt=0.3)

        # For area, four copies of one ninth is four ninths. Less than one: each round adds less; total stays finite.
        Aeq = row("4", times_sym(0.2, TEAL), fr(1, 9, 36, TEAL), "=", fr(4, 9, 36, TEAL), buff=0.16)
        Aeq.set_color(TEAL).next_to(Aq, DOWN, buff=0.35).align_to(Aq, LEFT)
        nu = Actor(self, "stand", [-5.9, FY, 0], facing=1, add=False)
        t = self.w("For area")
        self.go(t, FadeOut(VGroup(Ltr, linf)), FadeIn(nu.fig, shift=RIGHT * 0.3), pulse(Aq, 1.12), rt=0.4)
        self.go(self.w("four copies of one ninth"), FadeIn(Aeq[:3], shift=UP * 0.1), rt=0.45, sfx="t2", gain=FX_TICK)
        self.go(self.w("four ninths.", after=276.5), FadeIn(Aeq[3:]), rt=0.35, sfx="n2", gain=FX_NOTE - 2)
        lt1 = row("<", "1", buff=0.1).set_color(TEAL).next_to(Aeq, RIGHT, buff=0.2)
        self.go(self.w("Less than one"), FadeIn(lt1, shift=LEFT * 0.1), rt=0.35, sfx="t1", gain=FX_TICK)
        hop0 = 3.0
        ax_ = [-5.9]
        for k in range(7):
            ax_.append(ax_[-1] + hop0 * (4 / 9) ** k)
        AX_END = -5.9 + hop0 / (1 - 4 / 9)
        apost = DashedLine([AX_END + 0.32, FY, 0], [AX_END + 0.32, FY + 2.2, 0], stroke_color=GREEN, stroke_width=4,
                           dash_length=0.1).set_z_index(-1)
        Atr = VGroup()
        hts = [self.w("each round adds", after=279.0), self.w("adds less", after=279.5) + 0.25, self.w("than the last"),
               self.w("last", after=280.8) + 0.12, self.w("and the total", after=281.5), self.w("total", after=281.9)]
        for k in range(6):
            a_, b_ = [ax_[k], FY, 0], [ax_[k + 1], FY, 0]
            h = 0.12 + 0.45 * (4 / 9) ** k
            tr_ = arc_trail(a_, b_, h, TEAL)
            Atr.add(tr_)
            nu.jump(hts[k], b_, h=h, rt=max(0.16, 0.42 * (0.75 ** k)), sfx=f"k{7 - k}", gain=FX_TICK - 4,
                    extra=[Create(tr_)])
        fin = H("finite", 40, GREEN).next_to(apost, UP, buff=0.1)
        nu.to(self.w("stays finite"), "present", FadeIn(apost, shift=DOWN * 0.2), FadeIn(fin), rt=0.45, sfx="bell1",
              gain=FX_KEY)

        # That's the whole secret. Infinity in count does not automatically mean infinity in size.
        neq = neq_sym(0.5)
        sec_l = row(inf_sym(0.6, CHALK, 5), H("in count", 52, CHALK), neq, inf_sym(0.6, TEAL, 5), H("in size", 52, TEAL),
                    buff=0.28).move_to([0.6, 0.9, 0])
        neq.sl.set_opacity(0)
        t = self.w("That's the whole")
        nu.to(t, "point", FadeOut(VGroup(pieces, cps, Lq, Leq, gt1, Aq, Aeq, lt1, Atr, apost, fin)), rt=0.45)
        self.go(self.w("Infinity in count"), FadeIn(sec_l[:2], shift=UP * 0.1), rt=0.45, sfx="n2", gain=FX_NOTE - 2)
        self.go(self.w("does not"), FadeIn(neq.eqs), rt=0.25)
        nu.to(self.w("automatically"), "present", neq.sl.animate.set_opacity(1), rt=0.35, sfx="t5", gain=FX_TICK)
        self.go(self.w("infinity in size"), FadeIn(sec_l[3:], shift=UP * 0.1), rt=0.45, sfx="n4", gain=FX_NOTE - 2)
        nu.to(self.w("size.", after=289.0), "cheer", pulse(sec_l, 1.06), rt=0.3, sfx="bell2", gain=FX_KEY)
        self.end_chapter(keep=[floor])


def sierpinski(c, s, depth, color=CHALK):
    out = VGroup()

    def rec(p, s_, d):
        if d == 0:
            out.add(Polygon(p, p + RIGHT * s_, p + RIGHT * s_ / 2 + UP * s_ * np.sqrt(3) / 2, stroke_width=1.2,
                            stroke_color=color, fill_color=color, fill_opacity=0.55))
            return
        h = s_ / 2
        rec(p, h, d - 1)
        rec(p + RIGHT * h, h, d - 1)
        rec(p + RIGHT * h / 2 + UP * h * np.sqrt(3) / 2, h, d - 1)
    rec(np.array(c, float) + LEFT * s / 2 + DOWN * s * np.sqrt(3) / 4, s, depth)
    return out


def tree(base, length, ang, depth, color=GREEN):
    out = VGroup()

    def rec(p, L, a, d):
        q = p + L * np.array([np.cos(a), np.sin(a), 0])
        out.add(Line(p, q, stroke_color=color, stroke_width=1 + d * 0.6))
        if d > 0:
            rec(q, L * 0.7, a + 0.45, d - 1)
            rec(q, L * 0.7, a - 0.45, d - 1)
    rec(np.array(base, float), length, ang, depth)
    return out


def coastline(x0, x1, y, seed=3, depth=9, rough=0.55):
    rng = np.random.default_rng(seed)
    pts = [np.array([x0, y, 0.0]), np.array([x1, y, 0.0])]
    amp = (x1 - x0) * 0.16
    for _ in range(depth):
        new = []
        for a, b in zip(pts[:-1], pts[1:]):
            m = (a + b) / 2
            m[1] += rng.normal(0, amp)
            new += [a, m]
        new.append(pts[-1])
        pts = new
        amp *= rough
    return pts


def divider(pts, L):
    """Walk a pair of dividers of span L along the polyline; returns the touch points."""
    out = [np.array(pts[0])]
    cur = np.array(pts[0])
    i = 0
    while True:
        j = i + 1
        while j < len(pts) and np.linalg.norm(pts[j] - cur) < L:
            j += 1
        if j >= len(pts):
            break
        a, b = np.array(pts[j - 1]), np.array(pts[j])
        lo, hi = 0.0, 1.0
        for _ in range(40):
            mid = (lo + hi) / 2
            if np.linalg.norm(a + (b - a) * mid - cur) < L:
                lo = mid
            else:
                hi = mid
        cur = a + (b - a) * lo
        out.append(cur)
        i = j - 1
    return out


# =====================================================================================
class S07Wall(Film):
    def construct(self):
        self.dock()
        floor, cone, motes = stage(self, cone_x=0.0, spread=6.5, strength=0.07, seed=14)
        self.add(floor)

        # You already know this from walking to a wall.
        WX = 5.0
        wall = VGroup(Rectangle(width=0.9, height=3.7, stroke_color="#5B6670", stroke_width=2.5, fill_color="#15191F",
                                fill_opacity=1).move_to([WX + 0.45, FY + 1.85, 0]))
        for r_ in range(1, 8):
            y = FY + r_ * 3.7 / 8
            wall.add(Line([WX, y, 0], [WX + 0.9, y, 0], stroke_color="#3A424C", stroke_width=1.5))
            xo = WX + (0.3 if r_ % 2 else 0.6)
            wall.add(Line([xo, y, 0], [xo, y - 3.7 / 8, 0], stroke_color="#3A424C", stroke_width=1.5))
        S0, END_ = -5.2, WX - 0.36
        D = END_ - S0
        nu = Actor(self, "stand", [S0, FY, 0], facing=1, add=False)
        t = self.w("You already know")
        self.go(t, FadeIn(cone), FadeIn(motes), FadeIn(nu.fig), rt=0.4)
        self.go(self.w("wall.", after=292.0), FadeIn(wall, shift=LEFT * 0.2), rt=0.4, sfx="thud", gain=FX_BREAK - 6)

        def brace_(a, b, lab=None, y=FY - 0.3):
            g = VGroup(Line([a, y, 0], [b, y, 0]), Line([a, y - 0.1, 0], [a, y + 0.1, 0]),
                       Line([b, y - 0.1, 0], [b, y + 0.1, 0])).set_stroke(CHALK, 2.5)
            if lab is not None:
                lab.next_to(g, DOWN, buff=0.08)
                g.add(lab)
            return g

        stops = [S0 + D * (1 - 0.5 ** k) for k in range(1, 10)]
        prev = S0
        braces = VGroup()
        for k, (ph_, after_, rt_) in enumerate((("half the way", None, 0.6), ("half of what's", None, 0.5),
                                               ("half again", None, 0.38))):
            tt = self.w(ph_)
            nu.walk(tt, [stops[k], FY, 0], rt=rt_, end_pose="stand")
            b_ = brace_(prev, stops[k], fr(1, 2 ** (k + 1), 26, CHALK))
            braces.add(b_)
            self.go(self.now, FadeIn(b_), rt=0.2, sfx=f"n{k + 1}", gain=FX_NOTE - 3)
            prev = stops[k]
        tt = self.w("Infinitely many")
        for k in range(3, 9):
            b_ = brace_(prev, stops[k])
            braces.add(b_)
            nu.jump(tt + 0.14 * (k - 3), [stops[k], FY, 0], h=0.12, rt=0.13, sfx=f"k{k - 1}", gain=FX_TICK - 6,
                    extra=[FadeIn(b_)])
            prev = stops[k]
        nu.to(self.w("never pass"), "lean_in", rt=0.35)
        self.go(self.w("wall.", after=300.0), pulse(wall, 1.03), rt=0.3, sfx="thud", gain=FX_BREAK - 4)
        ser = row(fr(1, 2, 36), "+", fr(1, 4, 36), "+", fr(1, 8, 36), "+", H("...", 40), buff=0.16).move_to([-0.4, 1.6, 0])
        nu.to(self.w("They add up"), "point", FadeIn(ser, shift=UP * 0.1), rt=0.5, sfx="n3", gain=FX_NOTE - 2,
              facing=-1)
        res = row("=", H("1", 52, GREEN), H("trip", 40, GREEN), buff=0.18).next_to(ser, RIGHT, buff=0.2)
        res[0].set_color(GREEN)
        whole = brace_(S0, END_, H("1 trip", 30, GREEN), y=FY - 1.05).set_color(GREEN)
        self.go(self.w("exactly one"), FadeIn(res, scale=0.9), FadeIn(whole), rt=0.45, sfx="bell2", gain=FX_KEY)

        # Shapes like this are called fractals (Mandelbrot, 1975).
        sf = flake(5, [0.2, 0.55, 0], 1.55, GOLD, 2.2, fill=TEAL, fill_opacity=0.3)
        sp = sierpinski([-3.9, 0.2, 0], 2.6, 4, CHALK)
        tr_ = tree([4.2, -1.6, 0], 1.05, PI / 2, 8, GREEN)
        word = H("fractals", 64, CHALK).move_to([0.2, 2.85, 0])
        t = self.w("Shapes like this")
        nu.walk(t, [-6.1, FY, 0], end_pose="present", speed=12, sfx=False,
                extra=[FadeOut(VGroup(wall, braces, ser, res, whole)), FadeIn(sf, scale=0.9), FadeIn(sp, scale=0.9),
                       Create(tr_)])
        nu.to(self.w("fractals", after=305.0), "present", FadeIn(word, shift=DOWN * 0.1), rt=0.4, sfx="shimmer",
              gain=FX_NOTE - 3)
        lt1 = tracked("BENOIT MANDELBROT", 14, CHALK)
        lt2 = tracked("COINED THE WORD FRACTAL · 1975", 10, DIM).next_to(lt1, DOWN, buff=0.12, aligned_edge=LEFT)
        lbar = Line(ORIGIN, DOWN * 0.55, stroke_color=GOLD, stroke_width=3)
        lower = VGroup(lbar, VGroup(lt1, lt2).next_to(lbar, RIGHT, buff=0.18)).move_to([0.4, -2.95, 0])
        self.go(self.w("Benoit"), FadeIn(lower, shift=RIGHT * 0.2), rt=0.45, sfx="click", gain=FX_TICK)
        nu.to(self.w("nineteen seventy-five"), "point", pulse(sf, 1.05), rt=0.5)
        self.go(self.now + 0.3, Rotate(tr_, 0.04, about_point=[4.2, -1.6, 0]), Rotate(sf, PI / 18), rt=0.8)

        # Between a line and a surface: dimension about 1.26.
        def DX(d):
            return -4.0 + (d - 1.0) * 8.0
        dl = Line([DX(0.85), FY + 0.02, 0], [DX(2.15), FY + 0.02, 0], stroke_color="#3A424C", stroke_width=3)
        dt = VGroup(*[Line([DX(d), FY - 0.12, 0], [DX(d), FY + 0.12, 0], stroke_color=CHALK, stroke_width=3) for d in (1, 2)])
        dtl = VGroup(H("1", 32).move_to([DX(1), FY - 0.42, 0]), H("2", 32).move_to([DX(2), FY - 0.42, 0]))
        cap = tracked("DIMENSION", 11, DIM).move_to([DX(1.5), FY - 0.85, 0])
        ln_ = Line([DX(1) - 0.7, 0.2, 0], [DX(1) + 0.7, 0.2, 0], stroke_color=CHALK, stroke_width=5)
        ln_l = H("line", 34, CHALK).next_to(ln_, UP, buff=0.2)
        sq = Square(1.3, stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.45).move_to([DX(2), 0.25, 0])
        sq_l = H("surface", 34, TEAL).next_to(sq, UP, buff=0.2)
        t = self.w("The snowflake's border")
        self.go(t, FadeOut(VGroup(sp, tr_, word, lower)), sf.animate.scale(0.55).move_to([DX(1.26), 0.75, 0]), rt=0.5)
        self.go(self.w("crinkled"), sf.animate.set_fill(opacity=0), StrokePulse(sf, factor=2.4), rt=0.4)
        self.go(self.w("between"), Create(dl), FadeIn(dt), FadeIn(dtl), FadeIn(cap), rt=0.35)
        self.go(self.w("a line"), Create(ln_), FadeIn(ln_l), rt=0.35, sfx="t1", gain=FX_TICK)
        self.go(self.w("a surface"), FadeIn(sq), FadeIn(sq_l), rt=0.35, sfx="t3", gain=FX_TICK)
        nu.walk(self.w("Its dimension") - 0.2, [DX(1.0), FY, 0], rt=0.6, end_pose="stand")
        mark = Line([DX(1.26), FY - 0.12, 0], [DX(1.26), FY + 0.12, 0], stroke_color=GOLD, stroke_width=4)
        v126 = H("1.26", 40, GOLD).move_to([DX(1.26), FY - 0.45, 0])
        logq = tracked("LOG 4 / LOG 3 = 1.2619...", 10, GOLD).next_to(sf, UP, buff=0.25)
        nu.walk(self.w("about one point"), [DX(1.26), FY, 0], rt=0.55, end_pose="cheer",
                )
        self.go(self.w("two six"), FadeIn(mark), FadeIn(v126, scale=0.9), FadeIn(logq), rt=0.4, sfx="bell1", gain=FX_KEY)

        # It's also why a coastline gets longer when you measure it with a shorter ruler.
        cpts = coastline(-5.6, 5.6, -0.6, seed=11, rough=0.68)
        coast = poly(cpts, GOLD, 3, closed=False)
        land = Polygon(*cpts, [5.6, -1.95, 0], [-5.6, -1.95, 0], stroke_width=0, fill_color="#16302B", fill_opacity=0.6)
        sea = Polygon(*cpts, [5.6, 1.55, 0], [-5.6, 1.55, 0], stroke_width=0, fill_color="#0E2230", fill_opacity=0.7)
        land = VGroup(sea, land, tracked("SEA", 11, "#5FA8C8").move_to([-4.9, 1.25, 0]),
                      tracked("LAND", 11, "#6E8F7A").move_to([-4.9, -1.75, 0]))
        L1, L2 = 2.4, 0.4
        d1, d2 = divider(cpts, L1), divider(cpts, L2)
        t = self.w("It's also why")
        self.go(t, FadeOut(VGroup(sf, dl, dt, dtl, cap, ln_, ln_l, sq, sq_l, mark, v126, logq)), rt=0.4)
        small = Actor(self, "stand", d1[0], facing=1, scale=0.28, add=False)
        self.go(self.w("a coastline"), FadeIn(land), Create(coast), nu.fig.animate.set_opacity(0),
                FadeIn(small.fig), rt=0.45, sfx="whoosh", gain=FX_MOVE - 3)
        self.remove(nu.fig)
        nu = small
        r1l = H(f"long ruler: {len(d1) - 1} steps", 34, CHALK).move_to([-1.9, 2.55, 0], aligned_edge=LEFT)
        r1v = H(f"= {(len(d1) - 1) * 120:,} km", 34, CHALK).next_to(r1l, RIGHT, buff=0.25)
        rl = VGroup(Line(ORIGIN, RIGHT * L1, stroke_color=CHALK, stroke_width=5),
                    *[Line(RIGHT * x + UP * 0.08, RIGHT * x + DOWN * 0.08, stroke_color=CHALK, stroke_width=2.5)
                      for x in (0, L1)]).next_to(r1l, LEFT, buff=0.3)
        chords1 = VGroup()
        n1 = len(d1) - 1
        self.go(self.now, FadeIn(rl), FadeIn(r1l), rt=0.25)
        step_t = min(0.36, (self.w("shorter ruler") - 0.32 - self.now) / n1)
        for k in range(n1):
            c_ = Line(d1[k], d1[k + 1], stroke_color=CHALK, stroke_width=4)
            chords1.add(c_)
            nu.jump(self.now, d1[k + 1], h=0.25, rt=step_t, sfx="k3" if k % 2 == 0 else "k5", gain=FX_TICK - 5,
                    extra=[Create(c_)])
        self.go(self.now, FadeIn(r1v), rt=0.25, sfx="n2", gain=FX_NOTE - 3)
        r2l = H(f"short ruler: {len(d2) - 1} steps", 34, "#F6D98C").move_to([-1.9, 1.9, 0], aligned_edge=LEFT)
        r2v = H(f"= {(len(d2) - 1) * 20:,} km", 40, "#F6D98C").next_to(r2l, RIGHT, buff=0.25)
        rs = VGroup(Line(ORIGIN, RIGHT * L2, stroke_color="#F6D98C", stroke_width=5),
                    *[Line(RIGHT * x + UP * 0.08, RIGHT * x + DOWN * 0.08, stroke_color="#F6D98C", stroke_width=2.5)
                      for x in (0, L2)]).next_to(r2l, LEFT, buff=0.3).align_to(rl, RIGHT)
        chords2 = VGroup(*[Line(d2[k], d2[k + 1], stroke_color="#F6D98C", stroke_width=3) for k in range(len(d2) - 1)])
        tt = self.w("shorter ruler")
        self.go(tt, FadeIn(rs), FadeIn(r2l), chords1.animate.set_opacity(0.25), rt=0.3)
        self.add(chords2[0])
        # Nu runs the short ruler along the coast
        path_pts = d2
        trk = ValueTracker(0)
        kw = dict(nu.kw)

        def runner():
            s_ = trk.get_value() * (len(path_pts) - 1)
            i_ = min(int(s_), len(path_pts) - 2)
            f_ = s_ - i_
            p_ = path_pts[i_] + (path_pts[i_ + 1] - path_pts[i_]) * f_
            kk = dict(kw)
            kk["at"] = p_
            return Nu(pose_mix("walk_a", "walk_b", (np.sin(s_ * PI) + 1) / 2), **kk)
        fig = always_redraw(runner)
        self.snap(self.now, trk, fig, remove=[nu.fig])
        self.go(self.now, trk.animate.set_value(1), LaggedStart(*[Create(c_) for c_ in chords2], lag_ratio=1.0),
                rt=2.0, rate_func=linear)
        for k in range(0, len(d2) - 1, 3):
            self.sfx(self.now - 2.0 + 2.0 * k / (len(d2) - 1), "riffle", FX_TICK - 7)
        self.remove(fig, trk)
        nu.kw["at"] = path_pts[-1]
        nu.pose = "cheer"
        nu.fig = Nu("cheer", **nu.kw)
        self.add(nu.fig)
        self.go(self.w("wiggles"), FadeIn(r2v, scale=0.9), pulse(chords2, 1.02), rt=0.4, sfx="n4", gain=FX_NOTE - 2)

        # A real coastline can't keep that up forever. The snowflake can.
        LC, LR = np.array([4.3, 2.3, 0]), 0.95
        lens = VGroup(Circle(radius=LR, stroke_color=CHALK, stroke_width=3, fill_color=BG, fill_opacity=1).move_to(LC),
                      Line(LC + np.array([-0.67, -0.67, 0]), LC + np.array([-1.05, -1.05, 0]), stroke_color=CHALK,
                           stroke_width=6))
        smooth_ = VGroup(Arc(radius=2.2, start_angle=PI / 2 - 0.42, angle=0.84, stroke_color=GOLD, stroke_width=4)
                         .move_to(LC + DOWN * 0.1))
        grains = VGroup(*[Circle(radius=r_, stroke_color="#C9B78E", stroke_width=1.5, fill_color="#C9B78E",
                                 fill_opacity=0.35).move_to(LC + np.array([x_, y_, 0]))
                          for x_, y_, r_ in ((-0.5, -0.35, 0.1), (-0.2, -0.45, 0.13), (0.15, -0.38, 0.09), (0.45, -0.5, 0.12),
                                             (-0.05, -0.7, 0.1), (0.3, -0.72, 0.08), (-0.4, -0.65, 0.09))])
        rlab = H("real coast: the wiggles run out", 32, CHALK).next_to(lens, LEFT, buff=0.4).shift(UP * 0.1)
        t = self.w("A real coastline")
        self.go(t, FadeOut(VGroup(rl, r1l, r1v, rs, r2l, r2v)), FadeIn(lens), FadeIn(smooth_), FadeIn(grains),
                rt=0.45, sfx="click", gain=FX_TICK)
        self.go(self.w("can't keep"), FadeIn(rlab, shift=UP * 0.1), rt=0.35)
        kc = poly(curve_pts(4, LC + LEFT * 1.6 + DOWN * 0.25, LC + RIGHT * 1.6 + DOWN * 0.25), GOLD, 3, closed=False)
        kruns = VGroup(*[poly(r_, GOLD, 3, closed=False) for r_ in clipped(densify(kc.get_anchors(), 0.02), LC, LR - 0.04)])
        slab = H("snowflake: wiggles forever", 32, GOLD).next_to(lens, LEFT, buff=0.4).shift(UP * 0.1)
        mini = flake(4, ORIGIN, 0.26, GOLD, 1.8, fill=TEAL, fill_opacity=0.3).next_to(slab, LEFT, buff=0.2)
        self.go(self.w("The snowflake can"), FadeOut(VGroup(smooth_, grains)), FadeIn(kruns), Transform(rlab, slab),
                FadeIn(mini), rt=0.45, sfx="sparkle", gain=FX_NOTE - 3)
        nu.to(self.w("can.", after=329.0), "cheer", pulse(mini, 1.3), rt=0.3)

        # A border can be infinitely long and still wrap around a perfectly finite space.
        FC, FR = np.array([0.3, 0.25, 0]), 2.0
        fin_pts = flake_pts(6, FC, FR)
        border = poly(fin_pts, GOLD, 3)
        body = poly(fin_pts, GOLD, 0, fill=TEAL, fill_opacity=0.55).set_z_index(-1)
        big = Actor(self, "present", [-5.8, FY, 0], facing=1, add=False)
        t = self.w("A border can")
        self.go(t - 0.25, FadeOut(VGroup(coast, land, chords1, chords2, lens, kruns, rlab, mini)),
                ReplacementTransform(nu.fig, big.fig), rt=0.4)
        nu = big
        self.go(self.now, Create(border), rt=0.7, sfx="rise", gain=FX_MOVE - 4)
        binf = row(H("border", 40, GOLD), arrow_sym(0.45, GOLD), inf_sym(0.5, GOLD, 5), buff=0.15).move_to([-4.2, 1.6, 0])
        nu.to(self.w("infinitely long"), "point", FadeIn(binf, shift=RIGHT * 0.1), StrokePulse(border), rt=0.45,
              sfx="n5", gain=FX_NOTE)
        self.go(self.w("wrap around"), FadeIn(body), rt=0.8, sfx="shimmer", gain=FX_NOTE - 4)
        afin = row(H("area", 40, TEAL), H("=", 40), H("1.6", 44, GREEN), tri_sym(0.3), buff=0.15).move_to([4.5, 1.6, 0])
        nu.to(self.w("finite space"), "present", FadeIn(afin, shift=LEFT * 0.1), rt=0.45, sfx="bell3", gain=FX_KEY)

        # Infinite detail does not require infinite space.
        last = row(H("Infinite detail", 46, GOLD), H("does not require", 46, CHALK), H("infinite space.", 46, TEAL),
                   buff=0.28).move_to([0.3, -2.95, 0])
        self.go(self.w("Infinite detail"), FadeIn(last[0], shift=UP * 0.1), rt=0.45)
        self.go(self.w("does not require"), FadeIn(last[1], shift=UP * 0.1), rt=0.4)
        nu.to(self.w("infinite space", after=338.5), "cheer", FadeIn(last[2], shift=UP * 0.1), rt=0.45, sfx="chime",
              gain=FX_KEY - 2)
        # tail: the snowflake turns slowly; Nu waves
        flake_all = VGroup(border, body)
        t0 = self.now + 0.2
        for k in range(3):
            self.go(t0 + 1.9 * k, Rotate(flake_all, PI / 30, about_point=FC), rt=1.9, rate_func=linear)
        nu.to(self.now, "present", rt=0.6)
        self.end_chapter(keep_anchor=False, rt=0.6)
