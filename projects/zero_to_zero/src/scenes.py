"""The 0^0 film, eight narration-locked chapters (dark style, host Nu)."""
from manim import *
import numpy as np

from film import *
from kit import shade


# =====================================================================================
class S01Hook(Film):
    """0^0 at frame zero (the thumbnail), its three answers, then it docks top-left."""

    def construct(self):
        big = zz(230, CHALK).move_to(UP * 1.55)
        self.add(big)
        self.go(0.0, FadeIn(big, scale=0.92), rt=0.6)

        # Python says it is one
        L = np.array([-4.4, -1.55, 0])
        prompt = H(">>> 0 ** 0", 34, DIM).move_to(L + UP * 0.55)
        one = H("1", 96, GREEN).move_to(L + DOWN * 0.45)
        cap_py = tracked("PYTHON", 12, DIM).next_to(one, DOWN, buff=0.25)
        a1 = CurvedArrow(big.get_left() + DOWN * 0.6 + LEFT * 0.1, prompt.get_top() + UP * 0.15, angle=0.5,
                         color="#8A949A", stroke_width=3, tip_length=0.18)
        self.go(self.w("Python says"), Create(a1), FadeIn(prompt, shift=UP * 0.1), rt=0.5)
        self.go(self.w("it is one"), FadeIn(cap_py), Write(one), rt=0.5, sfx="bell1", gain=FX_KEY)

        # Many school calculators say error
        C = np.array([0.0, -1.85, 0])
        calc = calculator(C, 0.95)
        err = fitw(H("Math ERROR", 26, PINK), 1.15).move_to(calc.screen)
        cap_c = tracked("CALCULATOR", 12, DIM).next_to(calc, DOWN, buff=0.18)
        self.go(self.w("Many school calculators"), FadeIn(calc, shift=UP * 0.15), FadeIn(cap_c), rt=0.5,
                sfx="swish", gain=FX_MOVE)
        self.go(self.w("say error"), FadeIn(err), rt=0.3, sfx="thud", gain=FX_BREAK)

        # calculus: zero, or one, or a number you would never guess
        R = np.array([4.4, -1.55, 0])
        a3 = CurvedArrow(big.get_right() + DOWN * 0.6 + RIGHT * 0.1, R + UP * 1.1, angle=-0.5,
                         color="#8A949A", stroke_width=3, tip_length=0.18)
        cap_l = tracked("CALCULUS", 12, DIM).move_to(R + DOWN * 1.25)
        z = H("0", 80, PINK)
        o = H("1", 80, GREEN)
        q = H("?", 80, GOLD)
        trio = VGroup(z, o, q).arrange(RIGHT, buff=0.55).move_to(R + DOWN * 0.25)
        self.go(self.w("And calculus says"), Create(a3), FadeIn(cap_l), rt=0.5)
        self.go(self.w("be zero"), FadeIn(z, scale=0.8), rt=0.35, sfx="n1", gain=FX_NOTE)
        self.go(self.w("or one"), FadeIn(o, scale=0.8), rt=0.35, sfx="n3", gain=FX_NOTE)
        self.go(self.w("or a number"), FadeIn(q, scale=0.8), rt=0.35, sfx="n5", gain=FX_NOTE)
        self.go(self.w("never guess"), pulse(q, 1.25), rt=0.6)

        # All of these are right, about different things.
        self.go(self.w("All of these are right"), pulse(one, 1.15), pulse(err, 1.1), pulse(trio, 1.1), rt=0.8,
                sfx="chime", gain=FX_KEY - 2)
        # And one picture shows exactly where each answer comes from: the answers clear, the question docks.
        t = self.w("And one picture")
        rest = [a1, prompt, one, cap_py, calc, err, cap_c, a3, cap_l, trio]
        self.go(t, *[FadeOut(m) for m in rest], rt=0.5)
        a = zz(52, CHALK)
        cap = tracked("THE QUESTION", 10, DIM).next_to(a, DOWN, buff=0.1, aligned_edge=LEFT)
        target = VGroup(a, cap).move_to(ANCHOR_AT)
        self.go(self.w("exactly where"), Transform(big, a), FadeIn(cap), rt=1.0, sfx="whoosh", gain=FX_MOVE)
        self.finish()


# =====================================================================================
XS = [-4.6, -2.4, -0.2, 2.0]       # pillar positions on the stage
PW = 0.95


def pillar(x, h, color="#E9DFC8", lit=False):
    b = Rectangle(width=PW, height=max(h, 0.02), stroke_color="#FFF6E0", stroke_width=1.5,
                  fill_color=color, fill_opacity=0.92)
    b.move_to([x, FLOOR_Y + max(h, 0.02) / 2, 0])
    side = Rectangle(width=PW * 0.18, height=max(h, 0.02), stroke_width=0, fill_color="#B9AA88",
                     fill_opacity=0.6).align_to(b, RIGHT).align_to(b, DOWN)
    g = VGroup(b, side)
    if lit:
        g.add(*[Rectangle(width=PW * (1.2 + 0.25 * i), height=h + 0.25 * i, stroke_width=0, fill_color=GREEN,
                          fill_opacity=0.08).move_to(b) for i in range(3)])
    return g


class S02One(Film):
    """The case for one: the halving staircase 8, 4, 2, 1; tiny bases; then the step that needs / 0."""

    def construct(self):
        self.dock()
        floor = stage_floor(FLOOR_Y)
        cone = light_cone(top=np.array([-1.3, 4.3, 0]), floor_y=FLOOR_Y, spread=4.4, strength=0.08)
        motes = dust(40, seed=5, box=(-7, 7, -2, 3.6))
        t0 = self.w("Start with the case for one")
        self.go(t0, FadeIn(floor), FadeIn(cone), FadeIn(motes), rt=0.6)
        title = H("the case for 1", 44, GREEN).move_to([2.6, 3.15, 0])
        self.go(t0 + 0.2, Write(title), rt=0.7)

        hs = [3.2, 1.6, 0.8, 0.4]
        labels = [("2", "3", "8"), ("2", "2", "4"), ("2", "1", "2"), ("2", "0", "1")]
        cues = ["Two cubed", "two squared", "two to the one", "two to the zero"]
        P, Lb = [], []
        for i in range(4):
            P.append(pillar(XS[i], hs[i], lit=(i == 3)))
            b, e, v = labels[i]
            Lb.append(eq(pw(b, e, 40), v, size=40, rcolor=GREEN if i == 3 else CHALK).move_to([XS[i], FLOOR_Y - 0.5, 0]))

        # Each time the exponent drops by one, you divide by the base.
        self.place_nu("stand", [XS[0], FLOOR_Y + hs[0], 0], scale=0.62)
        self.remove(self.nu)
        t = self.w("Powers follow one pattern")
        self.go(t, GrowFromEdge(P[0], DOWN), FadeIn(Lb[0]), rt=0.6, sfx="n1", gain=FX_NOTE)
        self.go(t + 0.7, FadeIn(self.nu, shift=DOWN * 0.3), rt=0.4)
        divs = []
        for i in range(3):
            d = H("÷ 2", 34, GOLD).move_to([(XS[i] + XS[i + 1]) / 2, FLOOR_Y + 0.35, 0])
            divs.append(d)
        self.go(self.w("you divide by the base"), FadeIn(divs[0], shift=UP * 0.1), rt=0.4, sfx="t2", gain=FX_TICK)
        self.go(self.w("Two cubed"), pulse(Lb[0]), rt=0.4)
        for i in range(1, 4):
            t = self.w(cues[i])
            anims = [GrowFromEdge(P[i], DOWN), FadeIn(Lb[i])]
            if i < 3:
                anims.append(FadeIn(divs[i]))
            self.go(t, *anims, rt=0.45, sfx=f"n{i + 1}" if i < 3 else None, gain=FX_NOTE)
            self.nu_hop(self.now, [XS[i], FLOOR_Y + hs[i], 0], rt=0.5)
        self.nu_to(self.w("equals one"), "cheer", rt=0.4, sfx="bell2", gain=FX_KEY)
        self.go(self.now, pulse(Lb[3], 1.2), rt=0.5)

        # That works for a half, for a thousandth, for a millionth.
        t = self.w("That works for a half")
        self.clear_out(t - 0.05, keep=[self.anchor, floor, cone, motes, title], rt=0.4)
        rows = [None,
                eq(pw("0.001", "0", 50), "1", 50, rcolor=GREEN),
                eq(pw("0.000001", "0", 50), "1", 50, rcolor=GREEN)]
        rows[0] = eq(pw("(½)", "0", 50), "1", 50, rcolor=GREEN)
        for k, r in enumerate(rows):
            r.move_to([3.4, 1.75 - 1.05 * k, 0])
        cw = ["for a half", "for a thousandth", "for a millionth"]
        for k in range(3):
            self.go(self.w(cw[k]), FadeIn(rows[k], shift=LEFT * 0.2), rt=0.4, sfx=f"n{k + 2}", gain=FX_NOTE)

        # Slide the base toward zero with the exponent fixed at zero: the answer sits at one.
        nl0, nl1 = np.array([-6.2, -0.9, 0]), np.array([-0.6, -0.9, 0])
        nline = Line(nl0, nl1, color=CHALK, stroke_width=3)
        t0l = H("0", 30, DIM).next_to(nl0, DOWN, buff=0.15)
        t1l = H("1", 30, DIM).next_to(nl1, DOWN, buff=0.15)
        bcap = H("base", 30, TEAL).next_to(nline, DOWN, buff=0.45)
        tr = ValueTracker(1.0)
        dot = always_redraw(lambda: Dot(nl0 + (nl1 - nl0) * tr.get_value(), radius=0.11, color=TEAL))
        read = always_redraw(lambda: eq(pw(f"{tr.get_value():.2f}", "0", 52, TEAL, CHALK), "1", 52,
                                        rcolor=GREEN).move_to([-3.4, 0.9, 0]))
        t = self.w("Slide the base toward zero")
        self.go(t, Create(nline), FadeIn(t0l), FadeIn(t1l), FadeIn(bcap), rt=0.5)
        self.add(tr)
        self.go(self.now, FadeIn(dot), FadeIn(read), rt=0.3)
        self.go(self.w("with the exponent fixed"), tr.animate.set_value(0.01), rt=3.2, rate_func=smooth,
                sfx="rise", gain=FX_MOVE - 2)
        self.go(self.w("sits at one"), pulse(read, 1.12), rt=0.5, sfx="chime", gain=FX_KEY)

        # But look at the last step for base zero.
        t = self.w("But look at the last step")
        read_static = eq(pw("0.01", "0", 52, TEAL, CHALK), "1", 52, rcolor=GREEN).move_to([-3.4, 0.9, 0])
        self.snap(t - 0.1, read_static, remove=[read, dot])
        self.clear_out(t - 0.1, keep=[self.anchor, floor, cone, motes, title], rt=0.4)
        self.remove(tr)
        title2 = H("base 0", 44, PINK).move_to([2.6, 3.15, 0])
        self.go(self.now, ReplacementTransform(title, title2), rt=0.5)
        Z, ZL = [], []
        zl = [("0", "3"), ("0", "2"), ("0", "1")]
        for i in range(3):
            Z.append(Line([XS[i] - PW / 2, FLOOR_Y + 0.02, 0], [XS[i] + PW / 2, FLOOR_Y + 0.02, 0],
                          color=PINK, stroke_width=7))
            b, e = zl[i]
            ZL.append(eq(pw(b, e, 40), "0", size=40, rcolor=PINK).move_to([XS[i], FLOOR_Y - 0.5, 0]))
        self.go(self.now + 0.1, *[Create(z) for z in Z], *[FadeIn(l) for l in ZL], rt=0.7, sfx="t1", gain=FX_TICK)
        self.place_nu("stand", [5.2, FLOOR_Y, 0], facing=-1, scale=0.72)
        self.remove(self.nu)
        self.go(self.now, FadeIn(self.nu), rt=0.4)
        # Zero to the one is zero, and to get zero to the zero you would divide by zero.
        self.go(self.w("Zero to the one is zero"), pulse(ZL[2], 1.2), rt=0.5)
        dz = H("÷ 0", 40, PINK).move_to([(XS[2] + XS[3]) / 2, FLOOR_Y + 0.45, 0])
        q4 = eq(pw("0", "0", 40), "0 ÷ 0", size=40, rcolor=PINK).move_to([XS[3] + 0.3, FLOOR_Y - 0.5, 0])
        qm = H("?", 90, PINK).move_to([XS[3], FLOOR_Y + 0.8, 0])
        self.go(self.w("to get zero to the zero"), FadeIn(q4), rt=0.4)
        self.go(self.w("divide by zero"), FadeIn(dz, scale=1.3), FadeIn(qm, scale=0.7), rt=0.4, sfx="thud", gain=FX_BREAK)
        # The pattern that proves "power zero gives one" breaks at exactly the one base we care about.
        self.nu_to(self.w("breaks at exactly"), "shock", rt=0.4)
        self.go(self.w("we care about"), StrokePulse(VGroup(*Z), PINK), pulse(qm, 1.15), rt=0.7)
        self.end_chapter()


# =====================================================================================
class S03Zero(Film):
    """The case for zero: base fixed at zero, the exponent slides down; the answer stays at zero."""

    def construct(self):
        self.dock()
        t0 = self.w("Now the case for zero")
        title = H("the case for 0", 44, PINK).move_to([2.6, 3.15, 0])
        self.go(t0, Write(title), rt=0.7)

        # vertical exponent slider on the left
        s0, s1 = np.array([-4.2, -2.3, 0]), np.array([-4.2, 1.9, 0])
        sl = Line(s0, s1, color=CHALK, stroke_width=3)
        l0 = H("0", 30, DIM).next_to(s0, LEFT, buff=0.2)
        l1 = H("1", 30, DIM).next_to(s1, LEFT, buff=0.2)
        ecap = H("exponent", 30, TEAL).next_to(s1, UP, buff=0.2)
        self.go(self.w("Fix the base at zero"), Create(sl), FadeIn(l0), FadeIn(l1), FadeIn(ecap), rt=0.6)

        rows = [eq(pw("0", "2", 52), "0", 52, rcolor=PINK),
                eq(pw("0", "½", 52), "0", 52, rcolor=PINK),
                eq(pw("0", "0.0001", 52), "0", 52, rcolor=PINK)]
        for k, r in enumerate(rows):
            r.move_to([3.0, 1.75 - 1.1 * k, 0])
        sq = H("√0", 34, DIM).next_to(rows[1], RIGHT, buff=0.5)
        cue = ["Zero squared", "Zero to the power one half", "Zero to the power zero point"]
        for k in range(3):
            self.go(self.w(cue[k]), FadeIn(rows[k], shift=LEFT * 0.2), rt=0.4, sfx=f"n{k + 1}", gain=FX_NOTE)
            if k == 1:
                self.go(self.w("the square root of zero"), FadeIn(sq), rt=0.3)
        every = H("every exponent above 0 gives 0", 34, PINK).move_to([3.0, -1.6, 0])
        self.go(self.w("Every positive exponent"), Write(every), rt=0.8)

        # Slide the exponent toward zero along this edge
        tr = ValueTracker(1.0)
        dot = always_redraw(lambda: Dot(s0 + (s1 - s0) * tr.get_value(), radius=0.11, color=TEAL))
        read = always_redraw(lambda: eq(pw("0", f"{tr.get_value():.2f}", 52, CHALK, TEAL), "0", 52,
                                        rcolor=PINK).next_to(s0 + (s1 - s0) * tr.get_value(), RIGHT, buff=0.45))
        self.add(tr)
        t = self.w("Slide the exponent toward zero")
        self.go(t, FadeIn(dot), FadeIn(read), rt=0.35)
        self.go(self.now, tr.animate.set_value(0.02), rt=3.0, rate_func=smooth, sfx="rise", gain=FX_MOVE - 2)
        self.go(self.w("sits at zero"), pulse(read, 1.12), rt=0.5, sfx="chime", gain=FX_KEY - 1)
        self.end_chapter()


# =====================================================================================
MAP = MapView(O=(-6.2, -0.95), xmax=1.0, ymin=-0.6, ymax=1.0, width=5.2, height=4.4)
LX = 3.5


def map_set(m):
    img = m.image()
    axes, labels = m.axes()
    return img, axes, labels


class S04Map(Film):
    """Both slides on one picture: the field of base^exponent, the torn corner, the diagonal."""

    def construct(self):
        self.dock()
        img, axes, labels = map_set(MAP)
        t = self.w("Now put both on one picture")
        self.go(t, Create(axes[0]), rt=0.6)
        self.go(self.w("The base runs along the floor"), Write(labels[0]), StrokePulse(axes[0], TEAL), rt=0.6)
        self.go(self.w("the exponent runs up"), Create(axes[1]), Write(labels[1]), rt=0.6)
        legend = VGroup(H("brightness = height =", 30, DIM), pw("base", "exponent", 34, CHALK)).arrange(DOWN, buff=0.12)
        legend.move_to([LX, 2.75, 0])
        img.set_z_index(-1)
        self.go(self.w("and the height of this surface"), FadeIn(img), rt=0.8, sfx="shimmer", gain=FX_MOVE - 2)
        self.go(self.w("is the base raised"), FadeIn(legend), rt=0.5)

        # Both slides you just did end at the same corner
        corner = MAP.p(0, 0)
        trA = ValueTracker(1.0)
        trB = ValueTracker(1.0)
        A = always_redraw(lambda: Dot(MAP.p(trA.get_value(), 0), radius=0.12, color=GREEN))
        B = always_redraw(lambda: Dot(MAP.p(0, trB.get_value()), radius=0.12, color=PINK))
        self.add(trA, trB)
        t = self.w("Both slides you just did")
        self.go(t, FadeIn(A), FadeIn(B), rt=0.3)
        self.go(self.now, trA.animate.set_value(0.0), trB.animate.set_value(0.0), rt=1.5, rate_func=smooth,
                sfx="swish", gain=FX_MOVE)
        r = ring(corner, CHALK, 0.14, 4)
        self.add(r)
        self.go(self.w("same corner"), r.animate(rate_func=rush_from).scale(2.8).set_stroke(opacity=0), rt=0.7,
                sfx="t3", gain=FX_TICK)
        self.remove(r)
        cl = H("both 0", 30, CHALK).next_to(corner, DR, buff=0.15)
        self.go(self.w("where the base and the exponent are both zero"), FadeIn(cl), rt=0.4)

        # Along one edge the height is one. Along the other it is zero. The surface tears at that corner.
        e1 = Line(MAP.p(0.03, 0), MAP.p(1, 0), color=GREEN, stroke_width=8)
        e0 = Line(MAP.p(0, 0.03), MAP.p(0, 1), color=PINK, stroke_width=8)
        v1 = H("height 1", 34, GREEN).next_to(MAP.p(0.75, 0), UP, buff=0.15)
        v0 = H("height 0", 34, PINK).rotate(PI / 2).next_to(MAP.p(0, 0.65), RIGHT, buff=0.18)
        self.go(self.w("Along one edge"), Create(e1), FadeIn(v1), rt=0.6, sfx="n3", gain=FX_NOTE)
        self.go(self.w("Along the other"), Create(e0), FadeIn(v0), rt=0.6, sfx="n1", gain=FX_NOTE)
        rip = tear(corner + UR * 0.05, 0.42)
        self.remove(A, B)
        self.go(self.w("The surface tears"), FadeOut(cl), Create(rip), rt=0.5, sfx="thud", gain=FX_BREAK)

        # The diagonal
        diag = DashedLine(MAP.p(1, 1), corner, color=TEAL, stroke_width=4, dash_length=0.12)
        self.go(self.w("So walk in along the diagonal"), Create(diag), rt=0.9)
        self.place_nu("point", [6.4, -3.45, 0], facing=-1, scale=0.55)
        self.remove(self.nu)
        self.go(self.now, FadeIn(self.nu), rt=0.4)
        vals = [("0.1", "0.79"), ("0.01", "0.95"), ("0.001", "0.993")]
        cues = ["Zero point one to the", "Zero point zero one to the", "Zero point zero zero one to the"]
        res = ["zero point seven nine", "zero point nine five", "zero point nine nine three"]
        led = []
        trD = ValueTracker(1.0)
        D = always_redraw(lambda: Dot(MAP.p(trD.get_value(), trD.get_value()), radius=0.12, color=TEAL))
        self.add(trD)
        self.go(self.now, FadeIn(D), rt=0.2)
        for k, (b, v) in enumerate(vals):
            r = eq(pw(b, b, 46, TEAL, TEAL), v, 46, rcolor=GOLD if k < 2 else GREEN).move_to([LX, 1.0 - 1.0 * k, 0])
            led.append(r)
            t = self.w(cues[k])
            self.go(t, trD.animate.set_value(float(b) if k < 2 else 0.0035), FadeIn(r[0]), FadeIn(r[1]), rt=1.0,
                    rate_func=smooth)
            self.go(self.w(res[k]), FadeIn(r[2], scale=0.8), rt=0.35, sfx=f"n{k + 2}", gain=FX_NOTE)
        arrow1 = line(H("→", 52, GREEN), H("1", 64, GREEN)).move_to([LX, -1.9, 0])
        self.go(self.w("The diagonal climbs to one"), FadeIn(arrow1, shift=UP * 0.1), rt=0.5, sfx="bell2", gain=FX_KEY)
        self.nu_to(self.now + 0.1, "present", rt=0.4)
        # S05 opens on this same picture; only the ledger and the travellers leave.
        t = self.END - 0.6
        self.go(t, *[FadeOut(m) for m in led], FadeOut(arrow1), FadeOut(D), FadeOut(diag), rt=0.4)
        self.finish()


# =====================================================================================
ZOOM = MapView(O=(-6.2, -0.45), xmax=0.25, ymin=-0.6, ymax=0.6, width=5.2, height=4.4)


class S05Bend(Film):
    """Bend the path: exponent = 1/ln(base) holds the answer at e; ln 5 gives 5; every number has a path."""

    def construct(self):
        self.dock()
        img, axes, labels = map_set(MAP)
        img.set_z_index(-1)
        corner = MAP.p(0, 0)
        e1 = Line(MAP.p(0.03, 0), MAP.p(1, 0), color=GREEN, stroke_width=8)
        e0 = Line(MAP.p(0, 0.03), MAP.p(0, 1), color=PINK, stroke_width=8)
        v1 = H("height 1", 34, GREEN).next_to(MAP.p(0.75, 0), UP, buff=0.15)
        v0 = H("height 0", 34, PINK).rotate(PI / 2).next_to(MAP.p(0, 0.65), RIGHT, buff=0.18)
        rip = tear(corner + UR * 0.05, 0.42)
        legend = VGroup(H("brightness = height =", 30, DIM), pw("base", "exponent", 34, CHALK)).arrange(DOWN, buff=0.12)
        legend.move_to([LX, 2.75, 0])
        nu = Nu("present", at=[6.4, -3.45, 0], facing=-1, scale=0.55)
        old = Group(img, axes, labels, e1, e0, v1, v0, rip)
        self.add(old, legend, nu)
        self.nu, self.nu_pose = nu, "present"
        self.nu_kw = dict(at=np.array([6.4, -3.45, 0]), facing=-1, scale=0.55)

        # zoom into the corner (x4 on the base) so the bent paths have room
        t = self.w("But you can bend the path")
        img2, axes2, labels2 = map_set(ZOOM)
        img2.set_z_index(-1)
        c2 = ZOOM.p(0, 0)
        e1b = Line(ZOOM.p(0.006, 0), ZOOM.p(0.25, 0), color=GREEN, stroke_width=6)
        e0b = Line(ZOOM.p(0, 0.012), ZOOM.p(0, 0.6), color=PINK, stroke_width=6)
        rip2 = tear(c2 + UR * 0.05, 0.36)
        zcap = tracked("ZOOMED INTO THE CORNER  x4", 11, DIM).next_to(ZOOM.p(0.25, ZOOM.ymin), DOWN, buff=0.15).align_to(ZOOM.p(0, 0), LEFT)
        self.go(t, FadeOut(old), FadeIn(Group(img2, axes2, labels2, e1b, e0b, rip2)), FadeIn(zcap), rt=1.0,
                sfx="whoosh", gain=FX_MOVE)
        self.go(self.w("Choose the exponent") - 0.45, FadeOut(zcap), rt=0.4)

        # Choose the exponent to be one over the natural log of the base.
        r1 = fitw(line(H("exponent =", 42, CHALK), H("1 / ln(base)", 42, GOLD))).move_to([LX, 1.55, 0])
        epath = ZOOM.path(lambda b: 1 / np.log(b), color=GOLD, width=6)
        self.go(self.w("Choose the exponent"), FadeIn(r1[0]), rt=0.4)
        self.go(self.w("one over the natural log"), FadeIn(r1[1]), Create(epath), rt=1.4, sfx="rise", gain=FX_MOVE - 2)
        # Then the base to that power is e to the log of the base over the log of the base. That is e.
        r2a = pw("base", "1 / ln base", 50).move_to([LX, 0.6, 0])
        r2b = line(H("=", 50), pw("e", "ln base / ln base", 50)).move_to([LX, -0.35, 0])
        r2 = VGroup(r2a, r2b)
        self.go(self.w("Then the base to that power"), FadeIn(r2a), rt=0.5)
        self.go(self.w("is e to the log"), FadeIn(r2b), rt=0.6)
        r3 = line(H("=", 64), H("e", 80, GOLD)).move_to([LX, -1.35, 0])
        self.go(self.w("That is e"), FadeIn(r3, scale=0.8), rt=0.4, sfx="bell3", gain=FX_KEY)
        self.go(self.w("every single time"), StrokePulse(epath, GOLD), rt=0.8)

        # As the base shrinks to zero, its log runs off to minus infinity, so the exponent shrinks too.
        t = self.w("As the base shrinks to zero")
        self.go(t - 0.1, FadeOut(r2), FadeOut(r3), rt=0.35)
        tr = ValueTracker(np.log10(0.18))

        def b_now():
            return 10 ** tr.get_value()

        dot = always_redraw(lambda: Dot(ZOOM.p(b_now(), 1 / np.log(b_now())), radius=0.12, color=TEAL))

        def fmt(b):
            if b >= 1e-4:
                return f"{b:.4f}".rstrip("0")
            return "1e" + str(int(round(np.log10(b))))

        def table():
            b = b_now()
            g = VGroup(line(H("base", 38, TEAL), H("=", 38), H(fmt(b), 38, TEAL)),
                       line(H("ln base", 38, DIM), H("=", 38), H(f"{np.log(b):.1f}", 38, DIM)),
                       line(H("exponent", 38, TEAL), H("=", 38), H(f"{1 / np.log(b):.4f}", 38, TEAL)),
                       line(H("answer", 38, GOLD), H("=", 38), H("2.718", 46, GOLD)))
            g.arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([LX, -0.5, 0])
            return g

        tab = always_redraw(table)
        self.add(tr)
        self.go(t, FadeIn(dot), FadeIn(tab), rt=0.4)
        self.go(self.w("its log runs off"), tr.animate.set_value(-12), rt=3.5, rate_func=rate_functions.ease_in_out_sine,
                sfx="rise", gain=FX_MOVE - 2)
        self.go(self.w("the answer never moves"), tr.animate.set_value(-100), rt=1.4, rate_func=smooth)
        tab_s = table()
        self.snap(self.now, tab_s, remove=[tab])
        self.go(self.w("two point seven one eight", after=self.w("the answer never moves")), pulse(tab_s[3], 1.15),
                rt=0.6, sfx="chime", gain=FX_KEY)
        q = fitw(H("the number you'd never guess", 34, GOLD)).move_to([LX, 2.6, 0])
        self.go(self.w("That is the number you would never guess"), FadeOut(legend), FadeIn(q), rt=0.5)
        self.nu_to(self.now, "cheer", rt=0.4)

        # Put the log of five on top instead of one, and the same path gives five.
        t = self.w("Put the log of five")
        self.remove(dot, tr)
        self.go(t - 0.05, FadeOut(tab_s), FadeOut(q), FadeOut(r1), rt=0.35)
        self.nu_to(self.now, "point", rt=0.35)
        r5 = fitw(line(H("exponent =", 42, CHALK), H("ln 5 / ln(base)", 42, COPPER))).move_to([LX, 1.55, 0])
        p5 = ZOOM.path(lambda b: np.log(5) / np.log(b), color=COPPER, width=6)
        self.go(self.now, FadeIn(r5), rt=0.4)
        self.go(self.w("the same path gives five"), Create(p5), rt=1.2)
        # Take a base with ninety-nine zeros after the decimal point and an exponent of minus 0.007.
        b5 = line(H("base =", 40, TEAL), H("0.000…0001", 40, TEAL)).move_to([LX, 0.6, 0])
        b5c = tracked("99 ZEROS AFTER THE POINT", 11, DIM).next_to(b5, DOWN, buff=0.1).align_to(b5[1], LEFT)
        x5 = line(H("exponent =", 40, TEAL), H("−0.007", 40, TEAL)).move_to([LX, -0.4, 0])
        self.go(self.w("Take a base with ninety-nine zeros"), FadeIn(b5), rt=0.4, sfx="n2", gain=FX_NOTE)
        self.go(self.w("after the decimal point"), FadeIn(b5c), rt=0.3)
        self.go(self.w("and an exponent of minus"), FadeIn(x5), rt=0.4, sfx="n3", gain=FX_NOTE)
        az = H("both almost 0", 34, DIM).move_to([LX, -1.05, 0])
        self.go(self.w("Both are almost zero"), FadeIn(az), rt=0.4)
        a5 = line(H("answer =", 46, COPPER), H("5", 80, COPPER)).move_to([LX, -1.85, 0])
        self.go(self.w("The answer is five"), FadeIn(a5, scale=0.8), rt=0.4, sfx="bell1", gain=FX_KEY)

        # Any positive number you name has its own path into that corner.
        t = self.w("Any positive number")
        self.go(t - 0.05, FadeOut(VGroup(r5, b5, b5c, x5, az, a5)), rt=0.4)
        fan = VGroup()
        tags = VGroup()
        for v, col in [(0.3, TEAL), (0.6, TEAL), (2.0, GOLD), (5.0, COPPER)]:
            p = ZOOM.path(lambda b, v=v: np.log(v) / np.log(b), color=col, width=4)
            fan.add(p)
            tag = H(f"{v:g}", 32, col).next_to(p.get_start(), RIGHT if v < 1 else DOWN, buff=0.12)
            tags.add(tag)
        etag = H("e", 34, GOLD).next_to(epath.get_start(), DOWN, buff=0.12)
        self.go(t, *[Create(p) for p in fan], FadeIn(tags), FadeIn(etag), rt=1.3, sfx="sparkle", gain=FX_MOVE)
        self.go(self.w("into that corner"), StrokePulse(VGroup(fan, epath, p5)), rt=0.7)

        # That is what indeterminate means.
        word = H("indeterminate", 54, CHALK).move_to([LX, 1.55, 0])
        self.go(self.w("That is what indeterminate means"), Write(word), rt=0.8)
        no = H("≠ nobody knows", 40, DIM).move_to([LX, 0.7, 0])
        self.go(self.w("It does not mean nobody knows"), FadeIn(no), rt=0.4)
        strike = Line(no.get_left(), no.get_right(), color=PINK, stroke_width=4)
        self.go(self.w("nobody knows", end=True) - 0.1, Create(strike), rt=0.3, sfx="t1", gain=FX_TICK)
        both = fitw(H("base → 0,  exponent → 0", 36, TEAL)).move_to([LX, -0.1, 0])
        self.go(self.w("It means that knowing"), FadeIn(both), rt=0.4)
        nada = fitw(H("says nothing about the limit", 34, DIM)).move_to([LX, -0.8, 0])
        self.go(self.w("tells you nothing"), FadeIn(nada), rt=0.4)
        path_w = H("the path decides", 50, GOLD).move_to([LX, -1.7, 0])
        self.nu_to(self.w("You have to know the path"), "think", rt=0.4)
        self.go(self.now, FadeIn(path_w, scale=0.85), rt=0.4, sfx="chime", gain=FX_KEY)
        self.end_chapter()


# =====================================================================================
POTS = [TEAL, GOLD, PINK]


class S06Count(Film):
    """Read a power as counting: colours^boxes; 3^2 = 9, 0^2 = 0, 3^0 = 1, 0^0 = 1."""

    def construct(self):
        self.dock()
        floor = stage_floor(FLOOR_Y)
        cone = light_cone(top=np.array([0.0, 4.3, 0]), floor_y=FLOOR_Y, spread=5.0, strength=0.08)
        motes = dust(40, seed=9, box=(-7, 7, -2, 3.6))
        t = self.w("But zero to the power zero is also")
        big = zz(150, CHALK).move_to(UP * 0.6)
        self.go(t, FadeIn(big, scale=0.9), rt=0.6)
        still = H("a plain number, nothing moving", 36, DIM).next_to(big, DOWN, buff=0.4)
        self.go(self.w("with nothing moving"), FadeIn(still), rt=0.4)
        rule = line(pw("colours", "boxes", 48, CHALK, CHALK), H("=", 48), H("ways to fill", 48, GOLD))
        rule.move_to([0.6, 3.15, 0])
        self.go(self.w("a completely different way"), FadeOut(big), FadeOut(still), FadeIn(floor), FadeIn(cone),
                FadeIn(motes), rt=0.6)

        # Three colours, two boxes
        pot_at = [np.array([-5.4 + 0.85 * i, -1.6, 0]) for i in range(3)]
        pots = VGroup(*[paint_pot(c, p) for c, p in zip(POTS, pot_at)])
        pcap = H("colours", 32, DIM).next_to(pots, UP, buff=0.25)
        boxes = fill_tray([None, None], cell=0.75, gap=0.25).move_to([-1.3, FLOOR_Y + 0.42, 0])
        bcap = H("boxes", 32, DIM).next_to(boxes, UP, buff=0.25)
        self.place_nu("present", [-6.4, FLOOR_Y, 0], facing=1, scale=0.62)
        self.remove(self.nu)
        self.go(self.w("Three colours"), FadeIn(pots, lag_ratio=0.3), FadeIn(pcap), FadeIn(self.nu), rt=0.6,
                sfx="n1", gain=FX_NOTE)
        self.go(self.w("two boxes"), FadeIn(boxes), FadeIn(bcap), rt=0.4, sfx="n2", gain=FX_NOTE)
        # each box gets one colour: fill the boxes once as a demonstration
        b0 = boxes[0].copy().set_fill(TEAL, 0.95)
        b1 = boxes[1].copy().set_fill(GOLD, 0.95)
        self.go(self.w("each box gets one colour"), FadeIn(b0), rt=0.3, sfx="t2", gain=FX_TICK)
        self.go(self.now + 0.15, FadeIn(b1), rt=0.3, sfx="t3", gain=FX_TICK)
        # nine ways
        grid = VGroup()
        for a in POTS:
            for b in POTS:
                grid.add(fill_tray([a, b], cell=0.3, gap=0.06))
        grid.arrange_in_grid(3, 3, buff=(0.45, 0.35)).move_to([3.6, 0.2, 0])
        self.go(self.w("Three choices for the first box"), FadeOut(b0), FadeOut(b1),
                *[FadeIn(g[0]) for g in grid], rt=0.6)
        self.go(self.w("three for the second"), *[FadeIn(g[1]) for g in grid], rt=0.6, sfx="riffle", gain=FX_TICK)
        nine = H("9 ways", 40, GOLD).next_to(grid, DOWN, buff=0.35)
        self.go(self.w("nine ways"), FadeIn(nine), rt=0.35, sfx="n3", gain=FX_NOTE)
        r9 = eq(pw("3", "2", 52), "9", 52, rcolor=GOLD).move_to(nine)
        self.go(self.w("Three squared"), ReplacementTransform(nine, r9), rt=0.5)
        self.go(self.w("Colours to the power boxes"), FadeIn(rule, shift=DOWN * 0.15), rt=0.6, sfx="chime", gain=FX_KEY - 2)

        # Zero colours, two boxes
        t = self.w("Zero colours, two boxes")
        self.go(t - 0.05, FadeOut(grid), FadeOut(r9), FadeOut(pots), FadeOut(pcap), rt=0.4)
        none = H("no colours", 32, DIM).move_to(pots.get_center())
        self.go(self.now, FadeIn(none), rt=0.3)
        self.nu_to(self.w("You cannot fill a box"), "shrug", rt=0.4)
        x = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(PINK, 6).scale(0.5).move_to(boxes)
        self.go(self.now, Create(x), rt=0.4, sfx="thud", gain=FX_BREAK)
        r0 = eq(pw("0", "2", 52), "0 ways", 52, rcolor=PINK).move_to([3.6, 1.2, 0])
        self.go(self.w("so there are zero ways"), FadeIn(r0), rt=0.4)
        ok0 = H("✓", 52, GREEN).next_to(r0, RIGHT, buff=0.35)
        self.go(self.w("It matches"), FadeIn(ok0), rt=0.3, sfx="t3", gain=FX_TICK)

        # Three colours, zero boxes: one way, leave it empty
        t = self.w("Three colours, zero boxes")
        self.go(t - 0.05, FadeOut(none), FadeOut(x), FadeOut(boxes), FadeOut(bcap), FadeIn(pots), FadeIn(pcap), rt=0.4)
        self.nu_to(self.now, "think", rt=0.4)
        tray = DashedVMobject(RoundedRectangle(width=1.6, height=0.95, corner_radius=0.12,
                                               stroke_color=GREEN, stroke_width=3), num_dashes=28)
        tray.move_to([-1.3, FLOOR_Y + 0.95, 0])
        nob = H("no boxes", 32, DIM).next_to(tray, UP, buff=0.25)
        self.go(self.w("There is nothing to fill"), FadeIn(nob), rt=0.4)
        self.go(self.w("leave it empty"), Create(tray), rt=0.6, sfx="n4", gain=FX_NOTE)
        onew = H("1 way", 36, GREEN).next_to(tray, DOWN, buff=0.1)
        self.go(self.now, FadeIn(onew), rt=0.3)
        r3 = eq(pw("3", "0", 52), "1 way", 52, rcolor=GREEN).move_to([3.6, 0.0, 0])
        self.go(self.w("Three to the zero is one"), FadeIn(r3), rt=0.4)
        ok3 = H("✓", 52, GREEN).next_to(r3, RIGHT, buff=0.35)
        self.go(self.w("It matches", after=self.w("Three to the zero")), FadeIn(ok3), rt=0.3, sfx="t3", gain=FX_TICK)

        # Now zero colours and zero boxes.
        t = self.w("Now zero colours and zero boxes")
        self.go(t, FadeOut(pots), FadeOut(pcap), FadeIn(none), rt=0.5)
        self.nu_to(self.w("Nothing is blocked"), "lean_in", rt=0.4)
        self.go(self.w("exactly one way", after=t), StrokePulse(tray, GREEN), rt=0.7)
        self.go(self.w("the empty filling"), pulse(onew, 1.2), rt=0.5)
        rz = eq(pw("0", "0", 64), "1", 64, rcolor=GREEN).move_to([3.6, -1.35, 0])
        self.go(self.w("Zero to the power zero is one"), FadeIn(rz, scale=0.85), rt=0.5, sfx="bell2", gain=FX_KEY)
        self.nu_to(self.now, "cheer", rt=0.4)
        self.end_chapter()


# =====================================================================================
class S07Series(Film):
    """Where it matters: e^x's series at x = 0, the binomial theorem, Knuth, Python."""

    def construct(self):
        self.dock()
        t = self.w("And mathematics quietly depends")
        title = H("where 0⁰ = 1 is needed", 40, DIM).move_to([1.2, 3.15, 0])
        title = line(H("where", 40, DIM), pw("0", "0", 40, DIM), H("= 1 is needed", 40, DIM)).move_to([1.2, 3.15, 0])
        self.go(t, FadeIn(title), rt=0.5)

        Y1, Y2, Y3 = 1.6, 0.3, -1.0
        s1 = line(pw("e", "x", 54), H("=", 54), line(pw("x", "0", 54), H("/ 0!", 54), buff=0.1), H("+", 54), H("x", 54),
                  H("+", 54), line(pw("x", "2", 54), H("/ 2!", 54), buff=0.1), H("+  …", 54), buff=0.32).move_to([0.6, Y1, 0])
        self.go(self.w("Write e to the x as its series"), FadeIn(s1[0:2]), rt=0.4)
        self.go(self.w("x to the zero over zero factorial"), FadeIn(s1[2]), rt=0.4, sfx="n1", gain=FX_NOTE)
        self.go(self.w("plus x"), FadeIn(s1[3:5]), rt=0.3, sfx="n2", gain=FX_NOTE)
        self.go(self.w("plus x squared"), FadeIn(s1[5:7]), rt=0.3, sfx="n3", gain=FX_NOTE)
        self.go(self.w("and so on"), FadeIn(s1[7]), rt=0.3)
        put = H("x = 0", 44, TEAL).move_to([-5.0, Y2, 0])
        self.go(self.w("Put in x equals zero"), FadeIn(put, shift=RIGHT * 0.2), rt=0.4, sfx="swish", gain=FX_MOVE)
        s2 = line(pw("e", "0", 54), H("=", 54), line(pw("0", "0", 54, GOLD), H("/ 1", 54, GOLD), buff=0.1),
                  H("+", 54, DIM), H("0", 54, DIM), H("+", 54, DIM), H("0", 54, DIM), H("+  …", 54, DIM),
                  buff=0.32).move_to([0.6, Y2, 0])
        self.go(self.now + 0.1, FadeIn(s2[0:2]), rt=0.4)
        self.go(self.w("Every term vanishes"), FadeIn(s2[3:]), rt=0.5, sfx="t1", gain=FX_TICK)
        self.go(self.w("except the first"), FadeIn(s2[2]), rt=0.3)
        self.go(self.w("zero to the zero over one"), pulse(s2[2], 1.2), rt=0.5, sfx="chime", gain=FX_KEY - 2)
        s3 = line(H("1", 64, GREEN), H("=", 64), pw("0", "0", 64, GREEN)).move_to([0.6, Y3, 0])
        self.go(self.w("For e to the zero to equal one"), FadeIn(s3[0:2]), rt=0.4)
        self.go(self.w("must be one"), FadeIn(s3[2], scale=0.85), rt=0.4, sfx="bell1", gain=FX_KEY)

        # The binomial theorem does the same.
        t = self.w("The binomial theorem")
        self.go(t - 0.05, FadeOut(VGroup(s1, s2, s3, put)), rt=0.4)
        bt = H("binomial theorem", 38, DIM).move_to([0.6, 2.25, 0])
        self.go(self.now, FadeIn(bt), rt=0.3)
        b1 = line(pw("(0 + y)", "n", 54), H("=", 54), line(pw("0", "0", 54, GOLD), pw("y", "n", 54, GOLD), buff=0.12),
                  H("+  0  +  0  + …", 54, DIM), buff=0.3).move_to([0.6, 1.2, 0])
        self.go(self.w("Expand zero plus y"), FadeIn(b1[0]), rt=0.5, sfx="n2", gain=FX_NOTE)
        self.go(self.w("One term is"), FadeIn(b1[1:]), rt=0.5, sfx="n4", gain=FX_NOTE)
        self.go(self.w("zero to the zero times y"), pulse(b1[2], 1.15), rt=0.5)
        b2 = line(pw("y", "n", 54), H("=", 54), line(pw("0", "0", 54, GREEN), pw("y", "n", 54), buff=0.12), H("→", 54),
                  pw("0", "0", 54, GREEN), H("= 1", 54, GREEN), buff=0.3).move_to([0.6, -0.15, 0])
        self.go(self.w("the expansion is only right"), FadeIn(b2[0:3]), rt=0.5)
        self.go(self.w("if that zero to the zero is one"), FadeIn(b2[3:]), rt=0.5, sfx="bell2", gain=FX_KEY)

        # Donald Knuth argued exactly this, and it is why Python returns one.
        lt = lower_third("Donald Knuth", "TWO NOTES ON NOTATION · 1992")
        self.go(self.w("Donald Knuth"), FadeIn(lt, shift=UP * 0.15), rt=0.5, sfx="swish", gain=FX_MOVE)
        py = VGroup(H(">>> 0 ** 0", 38, DIM), H("1", 72, GREEN)).arrange(DOWN, buff=0.2).move_to([4.6, -2.05, 0])
        self.go(self.w("why Python returns one"), FadeIn(py[0]), rt=0.3)
        self.go(self.w("returns one") + 0.25, FadeIn(py[1], scale=0.8), rt=0.3, sfx="t3", gain=FX_TICK)
        self.end_chapter()


# =====================================================================================
class S08Close(Film):
    """The number vs the limit, the torn corner, textbooks, and the divide by zero."""

    def construct(self):
        self.dock()
        t = self.w("So the number zero to the power zero is one")
        divider = DashedLine([0.0, 2.6, 0], [0.0, -2.9, 0], color=DIM, stroke_width=2, dash_length=0.12)
        ln = H("the number", 40, DIM).move_to([-3.6, 2.5, 0])
        rn = H("the limit", 40, DIM).move_to([3.6, 2.5, 0])
        num = eq(pw("0", "0", 110), "1", 110, rcolor=GREEN).move_to([-3.6, 0.6, 0])
        self.go(t, FadeIn(ln), Create(divider), rt=0.5)
        self.go(self.w("is one", after=t), FadeIn(num, scale=0.9), rt=0.5, sfx="bell2", gain=FX_KEY)

        # The limit: base and exponent both still moving, can land on zero, one, e, anything.
        mini = MapView(O=(1.2, -0.9), xmax=0.25, ymin=-0.6, ymax=0.6, width=4.4, height=3.6)
        img = mini.image()
        img.set_z_index(-1)
        axes, labels = mini.axes()
        labels[0].scale(0.8).next_to(axes[0].get_end(), DOWN, buff=0.1)
        labels[1].scale(0.8).next_to(axes[1].get_end(), RIGHT, buff=0.1)
        self.go(self.w("The limit, where the base"), FadeIn(img), FadeIn(axes), FadeIn(labels), FadeIn(rn), rt=0.6)
        c = mini.p(0, 0)
        ends = []
        for word, v, col in [("land on zero", 0, PINK), ("on one", 1, GREEN), ("on e", np.e, GOLD),
                             ("on any positive number", 5, COPPER)]:
            if v == 0:
                p = Line(mini.p(0, 0.6), c, color=col, stroke_width=6)
            elif v == 1:
                p = Line(mini.p(0.25, 0), c, color=col, stroke_width=6)
            else:
                p = mini.path(lambda b, v=v: np.log(v) / np.log(b), color=col, width=5)
            lab = H({0: "0", 1: "1", np.e: "e", 5: "any"}[v], 36, col)
            lab.next_to(p.get_start(), {0: LEFT, 1: UP, np.e: DOWN, 5: DOWN}[v], buff=0.12)
            self.go(self.w(word, after=t), Create(p), FadeIn(lab), rt=0.5, sfx="n" + str(len(ends) + 1), gain=FX_NOTE)
            ends.append(VGroup(p, lab))
        rip = tear(c + UR * 0.04, 0.32)
        self.go(self.w("because the surface tears"), Create(rip), rt=0.4, sfx="thud", gain=FX_BREAK)

        # Some textbooks leave the bare expression undefined, just to keep those two ideas apart.
        bk = book([-5.0, -2.3, 0], 0.8)
        und = line(pw("0", "0", 34, DIM), H(": undefined", 30, DIM)).next_to(bk, RIGHT, buff=0.3)
        self.go(self.w("Some textbooks"), FadeIn(bk, shift=UP * 0.15), rt=0.5)
        self.go(self.w("undefined"), FadeIn(und), rt=0.4)
        self.go(self.w("keep those two ideas apart"), StrokePulse(divider, CHALK, factor=2.5), rt=0.8)

        # And the pattern for powers was honest the whole time. To reach zero to the zero, it divided by zero.
        t = self.w("And the pattern for powers")
        self.clear_out(t - 0.1, keep=[self.anchor], rt=0.45)
        floor = stage_floor(FLOOR_Y)
        self.go(self.now, FadeIn(floor), rt=0.4)
        Z = []
        for i, (b, e) in enumerate([("0", "3"), ("0", "2"), ("0", "1")]):
            Z.append(VGroup(Line([XS[i] - PW / 2, FLOOR_Y + 0.02, 0], [XS[i] + PW / 2, FLOOR_Y + 0.02, 0],
                                 color=PINK, stroke_width=7),
                            eq(pw(b, e, 40), "0", size=40, rcolor=PINK).move_to([XS[i], FLOOR_Y - 0.5, 0])))
        self.go(self.w("was honest"), *[FadeIn(z) for z in Z], rt=0.6, sfx="t1", gain=FX_TICK)
        self.place_nu("think", [5.2, FLOOR_Y, 0], facing=-1, scale=0.72)
        self.remove(self.nu)
        self.go(self.now, FadeIn(self.nu), rt=0.3)
        q4 = eq(pw("0", "0", 40), "0 ÷ 0", size=40, rcolor=PINK).move_to([XS[3] + 0.3, FLOOR_Y - 0.5, 0])
        self.go(self.w("To reach zero to the zero"), FadeIn(q4), rt=0.4)
        dz = H("÷ 0", 64, PINK).move_to([XS[3] - 0.4, FLOOR_Y + 1.4, 0])
        self.go(self.w("divide by zero", after=t), FadeIn(dz, scale=1.4), rt=0.4, sfx="thud", gain=FX_BREAK)
        self.nu_to(self.now, "shrug", rt=0.4)
        # End-screen tail: everything else leaves, only the floor and Nu stay (cards go in the space).
        from chapter import LAST_WORD
        self.clear_out(LAST_WORD + 1.4, keep=[floor, self.nu], rt=0.6)
        self.finish()
