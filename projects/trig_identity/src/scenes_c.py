"""Chapters 12-16: the viewer's turn and its solution, board 2015's square, the half angle the
rectangle hides, and the close (3:53-end)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, FillPulse, pulse
from timeline import w as W
from components import (TH0, csc, cot, triangle, theta_label, side_labels, area_rect, rect_labels, rule_rect,
                        land_box, place_card, frac, row, check_mark, strike, result_box, chip, delta, product_readout)
from scenes_b import at, hi

# the countdown runs from the end of "try it." to the first word of the answer, across the cut
CD_T0 = W("Pause and try it.", 0, end=True)
CD_T1 = W("Divide by sine A.", CD_T0)
CD_POS = np.array([3.9, -1.35, 0])


def countdown(t):
    k = float(np.clip((t - CD_T0) / (CD_T1 - CD_T0), 0, 1))
    ring = Circle(radius=0.62, stroke_color=PANEL, stroke_width=10).move_to(CD_POS)
    arc = Arc(radius=0.62, start_angle=PI / 2, angle=-TAU * (1 - k), arc_center=CD_POS, color=AMBER,
              stroke_width=10) if k < 0.999 else VMobject()
    n = max(1, int(np.ceil(5 * (1 - k)))) if k < 0.999 else 0
    num = tex(str(n), size=60, color=INK).move_to(CD_POS) if n else VMobject()
    return VGroup(ring, arc, num)


def try_card(y=2.5):
    stmt = row(frac(r"\cos A-\sin A+1", r"\cos A+\sin A-1", size=40), "=", r"\cosec A+\cot A", size=40)
    tag = VGroup(chip("NCERT Ex 8.3", INK, 20), chip("CBSE SQP 2017-18", INK, 20)).arrange(DOWN, buff=0.1,
                                                                                         aligned_edge=LEFT)
    g = VGroup(tag, stmt).arrange(RIGHT, buff=0.35)
    box = SurroundingRectangle(g, buff=0.2, corner_radius=0.14, stroke_color=CONTEXT, stroke_width=2,
                               fill_color=PANEL, fill_opacity=1)
    c = place_card(VGroup(box, g), 2.85)
    c.stmt, c.tags = stmt, tag
    return c


def try_rect():
    """The cosec rectangle the viewer is asked to use, out of its dock in the middle of the frame."""
    st = rule_rect("cosec", u=1.25, var="A", size=32)
    return st.shift(np.array([-1.4, -0.75, 0]) - st.rect.get_center())


# ---------------------------------------------------------------- S12: your turn
class S12TryIt(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        card = rule_rect()
        card2 = rule_rect("sec")
        self.add(card2)
        yt = txt("YOUR TURN", 40, AMBER, weight=BOLD).move_to([1.6, 0.6, 0])
        self.go(w("Your turn."), FadeIn(yt, scale=1.2), rt=0.4)
        tc = try_card()
        self.go(self.now + 0.1, yt.animate.move_to([1.6, 1.15, 0]).scale(0.7), rt=0.35)
        t_q = w("Cos A minus")
        self.ask(tc, tc.stmt, w("This one is"), t_q, w("cot A.", after=t_q, end=True), w("Same move"), hero_y=-0.55,
                 beats=[(w("NCERT"), tc.tags[0], 1.12), (w("CBSE sample"), tc.tags[1], 1.12)])
        st = try_rect()
        self.go(w("Same move"), FadeIn(st, shift=UP * 0.15), self.pose_anim(point=st.get_right()), rt=0.5)
        # the dock swaps to the other rectangle
        self.go(w("other rectangle."), ReplacementTransform(card2, card), FillPulse(st.rect, 0.12), rt=0.5)
        tk = ValueTracker(self.now)
        cd = always_redraw(lambda: countdown(tk.get_value()))
        pz = chip("PAUSE", AMBER, 26).next_to(CD_POS + UP * 0.62, UP, buff=0.2)
        self.go(w("Pause"), FadeIn(pz, scale=0.8), self.pose_anim(GUIDE_LANE), rt=0.3)
        self.at(CD_T0)
        tk.set_value(CD_T0)
        self.add(tk, cd)
        self.go(CD_T0, tk.animate.set_value(self.END), rt=self.END - CD_T0, rate_func=linear)
        self.finish()


# ---------------------------------------------------------------- S13: the solution
class S13Solution(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        card = rule_rect()
        tc = try_card()
        yt = txt("YOUR TURN", 40, AMBER, weight=BOLD).move_to([1.6, 1.15, 0]).scale(0.7)
        st = try_rect()
        pz = chip("PAUSE", AMBER, 26).next_to(CD_POS + UP * 0.62, UP, buff=0.2)
        tk = ValueTracker(self.START)
        cd = always_redraw(lambda: countdown(tk.get_value()))
        self.add(card, tc, yt, st, pz, tk, cd)
        self.go(self.START, tk.animate.set_value(CD_T1), rt=CD_T1 - self.START, rate_func=linear)
        cd.clear_updaters()
        self.go(CD_T1, FadeOut(VGroup(cd, pz, yt, st)), rt=0.35)

        x0 = -4.7
        n1 = frac([r"\cot A", "-", "1", "+", r"\cosec A"], [r"\cot A", "+", "1", "-", r"\cosec A"], size=40)
        L1 = at(row("=", n1, size=40), x0, 0.85)
        d1 = chip("÷ sin A", CONTEXT, 24).next_to(L1, LEFT, buff=0.2)
        self.go(self.now + 0.05, FadeIn(d1), FadeIn(L1), rt=0.45)
        n2 = frac([r"(\cosec A+\cot A)", "-", r"(\cosec A+\cot A)", r"(\cosec A-\cot A)"],
                  [r"\cot A", "+", "1", "-", r"\cosec A"], size=38)
        L2 = at(row("=", n2, size=38), x0, -0.6)
        # the rectangle lands on the 1 again, then unfolds into its two sides
        t_u = w("cosec plus cot, times")
        fly = card.rect.copy().set_z_index(-1)
        h1 = land_box(n1.num[2])
        self.go(w("Write the one"), Transform(fly, h1, path_arc=-1.0), pulse(n1.num[2], 1.4),
                FillPulse(card.rect, 0.1), rt=min(0.7, t_u - w("Write the one") - 0.05))
        h2 = land_box(VGroup(n2.num[2], n2.num[3]))
        self.go(t_u, FadeIn(L2.items[0]), FadeIn(n2.num[0]), FadeIn(n2.num[1]), FadeIn(n2.bar), FadeIn(n2.den),
                TransformFromCopy(card.ll, n2.num[2], path_arc=0.5), TransformFromCopy(card.ls, n2.num[3], path_arc=0.5),
                TransformFromCopy(fly, h2), self.pose_anim(point=L2.get_right()), rt=0.7)
        n3 = frac([r"(\cosec A+\cot A)", r"(1-\cosec A+\cot A)"], [r"1-\cosec A+\cot A"], size=38)
        L3 = at(row("=", n3, size=38), x0, -2.05)
        self.go(w("times cosec minus"), pulse(card.ls, 1.15), pulse(n2.num[3], 1.08), rt=0.45)
        self.go(w("Take out"), FadeIn(VGroup(L3.items[0], n3)), FadeOut(fly), L1.animate.set_color(GHOST), d1.animate.set_opacity(0.35),
                rt=0.5)
        s1, s2 = strike(n3.num[1]), strike(n3.den)
        self.go(w("and the bracket"), Create(s1), Create(s2), rt=0.35)
        L4 = at(row("=", r"\cosec A+\cot A", size=38), x0, -2.05)
        self.go(w("cancels"), FadeOut(VGroup(n3.num[1], n3.den, n3.bar, s1, s2, h2)), L2.animate.set_color(GHOST),
                ReplacementTransform(L3.items[0], L4.items[0]), ReplacementTransform(n3.num[0], L4.items[1]), rt=0.4)
        bx = result_box(L4.items[1], buff=0.1)
        ck = check_mark(bx.get_right() + RIGHT * 0.4, size=0.42)
        self.go(w("the bottom."), Create(bx), Create(ck), rt=0.3)
        self.retire_all(rt=0.25, keep=(card,))
        self.finish()


# ---------------------------------------------------------------- S14: board 2015, the square
class S14Board2015(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        card = rule_rect()
        self.add(card)
        stmt = row(r"(\cot\theta-\cosec\theta)^2", "=", frac(r"1-\cos\theta", r"1+\cos\theta", size=40), size=40)
        tag = chip("CBSE 2015", INK, 22)
        g = VGroup(tag, stmt).arrange(RIGHT, buff=0.3)
        box = SurroundingRectangle(g, buff=0.18, corner_radius=0.14, stroke_color=CONTEXT, stroke_width=2,
                                   fill_color=PANEL, fill_opacity=1)
        qcard = place_card(VGroup(box, g), 2.85)
        t_q = w("Prove that")
        self.ask(qcard, stmt, w("Board, twenty fifteen again"), t_q, w("cos theta.", after=t_q, end=True),
                 w("The square is"))

        st = rule_rect(u=1.55, size=32)
        st.shift(np.array([-4.6, 0.35, 0]) - st.rect.get_center())
        r, one, lab = st.rect, st.one, st.lab
        self.go(w("The square is"), TransformFromCopy(card, st, path_arc=-0.4), rt=0.6)
        x0 = 0.1
        e1 = at(row(r"(\cosec\theta-\cot\theta)", r"(\cosec\theta-\cot\theta)", buff=0.05, size=40), x0, 0.6)
        self.go(w("times the short side"), FadeIn(e1), StrokePulse(lab.bs, PURPLE), rt=0.45)
        f = frac("1", r"\cosec\theta+\cot\theta", size=40)
        e1b = at(row(r"(\cosec\theta-\cot\theta)", r"\cdot", f, buff=0.12, size=40), x0, 0.6)
        self.go(w("But the short side"), StrokePulse(lab.bl, TEAL), rt=0.45)
        self.go(w("one over the long"), Transform(e1, e1b), rt=0.6)
        e2 = at(row("=", frac(r"\cosec\theta-\cot\theta", r"\cosec\theta+\cot\theta", size=40), size=40), x0, -0.95)
        self.go(w("So it's"), FadeIn(e2), self.pose_anim(point=e2.get_right()), rt=0.5)
        t_m = w("Multiply top")
        b2 = self.read_along(e2.items[1], self.now, t_m - 0.1, opacity=0.2)
        m = chip("× sin θ", CONTEXT, 24).next_to(e2, RIGHT, buff=0.3)
        self.go(t_m, FadeOut(b2), FadeIn(m, scale=0.8), rt=0.4)
        e3 = at(row("=", frac(r"1-\cos\theta", r"1+\cos\theta", size=40), size=40), x0, -2.35)
        t_ans = w("One minus cos theta, over", after=w("Multiply top"))
        self.go(t_ans, FadeIn(e3), rt=0.5)
        bx = result_box(e3.items[1], buff=0.1)
        ck = check_mark(bx.get_right() + RIGHT * 0.4, size=0.42)
        self.go(w("one plus cos theta.", after=t_ans), Create(bx), Create(ck), rt=0.4)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S15: the half angle
HB = np.array([-0.2, -2.3, 0])
HU = 2.35


def half_parts(th=TH0):
    t = triangle(th, HB, HU)
    A, C = t.A, t.C
    D = A + LEFT * csc(th) * HU
    return t, A, HB, C, D


class S15Half(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        t, A, B, C, D = half_parts()
        lab = side_labels(t, size=38)
        thl = theta_label(t, size=38)
        bonus = chip("TOPPER BONUS", AMBER, 24).move_to([-6.85, 3.72, 0], aligned_edge=UL)
        self.go(self.START + 0.1, FadeIn(VGroup(t, lab, thl)), FadeIn(bonus, shift=DOWN * 0.15), rt=0.45)
        self.go(w("hides one more"), pulse(VGroup(t, lab), 1.03), rt=0.45)

        hyp2 = t.hyp.copy()
        trace = DashedVMobject(Arc(radius=np.linalg.norm(C - A), start_angle=TH0, angle=PI - TH0, arc_center=A,
                                   color=CONTEXT, stroke_width=3), num_dashes=24)
        ext = Line(D, A, color=CONTEXT, stroke_width=3)
        self.go(w("Swing"), Rotate(hyp2, PI - TH0, about_point=A), Create(trace), rt=1.1)
        self.go(w("onto the line"), Create(ext), StrokePulse(t.leg, PURPLE), rt=0.6)
        br = Brace(Line(D, B), DOWN, buff=0.12, color=CONTEXT)
        bl = tex(r"\cosec\theta+\cot\theta", size=38).next_to(br, DOWN, buff=0.1)
        self.go(w("The line now runs"), GrowFromCenter(br), FadeIn(bl), FadeOut(lab.leg), rt=0.5)
        self.go(w("the long side."), StrokePulse(VGroup(hyp2, t.leg), AREA, factor=2.0), rt=0.45)

        DC = Line(D, C, color=INK, stroke_width=4)
        fill = Polygon(D, A, C, stroke_width=0, fill_color=AREA, fill_opacity=0.25)
        def tick(p, q):
            m = (p + q) / 2
            d = (q - p) / np.linalg.norm(q - p)
            n = np.array([-d[1], d[0], 0])
            return VGroup(*[Line(m + n * 0.13 + d * s, m - n * 0.13 + d * s, color=INK, stroke_width=4) for s in (-0.05, 0.05)])
        tk1, tk2 = tick(D, A), tick(A, C)
        self.go(w("two equal sides"), Create(DC), FadeIn(fill), Create(tk1), Create(tk2), rt=0.6)
        half = TH0 / 2
        aD = Arc(radius=0.7, start_angle=0, angle=half, arc_center=D, color=AMBER, stroke_width=6)
        angC = np.arctan2(*(D - C)[[1, 0]])
        angA = np.arctan2(*(A - C)[[1, 0]])
        aC = Arc(radius=0.55, start_angle=angA, angle=angC - angA, arc_center=C, color=AMBER, stroke_width=6)
        self.go(w("base angles are equal"), Create(aD), Create(aC), rt=0.5)
        self.go(w("together they make"), StrokePulse(t.arc, AMBER, factor=2.5), pulse(thl, 1.3), rt=0.5)
        hD = tex(r"\tfrac{\theta}{2}", size=36, color=AMBER).move_to(D + np.array([0.95, 0.24, 0]))
        hC = tex(r"\tfrac{\theta}{2}", size=36, color=AMBER).move_to(C + np.array([-0.42, -0.72, 0]))
        self.go(w("Each one is half"), FadeIn(hD), FadeIn(hC), rt=0.45)

        x0 = 0.55
        e1 = at(row(r"\cosec\theta+\cot\theta", "=", r"\cot\tfrac{\theta}{2}", size=42), x0, 2.9)
        self.go(w("So cosec theta plus"), FadeIn(e1), self.pose_anim(point=e1.get_bottom()), rt=0.5)
        t_b1 = w("cot of half theta.")
        k0 = self.read_along(e1, self.now, t_b1 - 0.1, opacity=0.2)
        b1 = result_box(e1, buff=0.12)
        self.go(t_b1, Create(b1), FadeOut(k0), rt=0.4)
        tbl = chip("table check", CONTEXT, 22).move_to([x0 + 0.9, 2.05, 0])
        self.go(w("Check with the table"), FadeIn(tbl), rt=0.35)
        c1 = at(row(r"\cosec60^\circ+\cot60^\circ", "=", frac("2", r"\sqrt3", size=34), "+", frac("1", r"\sqrt3", size=34),
                    size=34), x0, 1.25)
        self.go(w("Cosec sixty plus"), FadeIn(c1), rt=0.5)
        t_r3 = w("Root three. And cot")
        k1 = self.read_along(c1, self.now, t_r3 - 0.1, opacity=0.2)
        c1b = at(row("=", r"\sqrt3", size=34), c1.get_right()[0] + 0.15, 1.25)
        self.go(t_r3, FadeIn(c1b), FadeOut(k1), rt=0.35)
        c2 = at(row(r"\cot30^\circ", "=", r"\sqrt3", size=34), x0, 0.4)
        ck1 = check_mark(c2.get_right() + RIGHT * 0.4, size=0.36)
        self.go(w("And cot thirty"), FadeIn(c2), rt=0.4)
        self.go(w("is root three.", after=w("And cot thirty")), Create(ck1), rt=0.3)

        e2 = at(row(r"\cosec\theta-\cot\theta", "=", r"\tan\tfrac{\theta}{2}", size=42), x0, -0.4)
        self.go(w("The short side"), FadeIn(e2.items[0]), rt=0.4)
        self.go(w("tan of half"), FadeIn(VGroup(*e2.items[1:])), rt=0.4)
        c3 = at(row(r"\cosec60^\circ-\cot60^\circ", "=", frac("1", r"\sqrt3", size=34), size=34), x0, -1.2)
        self.go(w("Cosec sixty minus"), FadeIn(c3), rt=0.5)
        t_t30 = w("Tan thirty.")
        k3 = self.read_along(c3, self.now, t_t30 - 0.1, opacity=0.2)
        c3b = at(row("=", r"\tan30^\circ", size=34), c3.get_right()[0] + 0.15, -1.2)
        ck2 = check_mark(c3b.get_right() + RIGHT * 0.4, size=0.36)
        self.go(t_t30, FadeIn(c3b), Create(ck2), FadeOut(k3), rt=0.4)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S16: the close and the end screen
class S16Close(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        tag = chip("CBSE 2015", INK, 26)
        e = row(r"(\cot\theta-\cosec\theta)^2", "=", r"\tan^2\tfrac{\theta}{2}", "=",
                frac(r"1-\cos\theta", r"1+\cos\theta", size=54), size=54)
        at(e, -e.width / 2, 0.95)
        tag.next_to(e, UP, buff=0.45)
        self.go(w("So the twenty"), FadeIn(tag), FadeIn(e.items[0]), rt=0.45)
        self.go(w("tan squared"), FadeIn(VGroup(e.items[1], e.items[2])), rt=0.45)
        self.go(w("all along."), FadeIn(VGroup(*e.items[3:])), Create(result_box(e.items[2], buff=0.12)), rt=0.5)

        # recap: one rectangle of area one, and the four board questions it solved, in the order solved
        rr = area_rect(TH0, 1.1)
        r1 = tex("1", size=38).move_to(rr)
        yrs = VGroup(*[VGroup(chip(f"CBSE {y}", INK, 24), check_mark(ORIGIN, size=0.36)).arrange(RIGHT, buff=0.14)
                       for y in (2016, 2015, 2019, 2015)]).arrange(RIGHT, buff=0.28)
        recap = VGroup(VGroup(rr, r1), yrs).arrange(RIGHT, buff=0.5)
        recap.scale_to_fit_width(min(recap.width, 11.6)).move_to([-0.45, -1.05, 0])
        self.go(w("One rectangle"), FadeIn(rr), FadeIn(r1), rt=0.4)
        self.go(w("area one, four"), pulse(r1, 1.35), FillPulse(rr, 0.12), rt=0.35)
        self.go(w("four board questions."), LaggedStart(*[FadeIn(y, scale=0.85) for y in yrs], lag_ratio=0.3), rt=0.9)

        # end-screen tail: the rectangle keeps its area through every angle while Delta waves
        last = W("questions.", self.START - 0.3, end=True)
        self.retire(last + 1.4, *[m for m in self.mobjects if m is not self.bg and m is not self.guide
                                  and not isinstance(m, ValueTracker)], rt=0.6)
        th = ValueTracker(TH0)
        anchor = np.array([-6.4, 1.3, 0])
        rect = always_redraw(lambda: area_rect(th.get_value(), 1.6).move_to(anchor, aligned_edge=DL))
        one = always_redraw(lambda: tex("1", size=40).move_to(rect))
        meas = always_redraw(lambda: product_readout(csc(th.get_value()) + cot(th.get_value()),
                                                     csc(th.get_value()) - cot(th.get_value()), size=40,
                                                     center=(-4.3, 0.55, 0)))
        self.go(self.now + 0.1, FadeIn(rect), FadeIn(one), FadeIn(meas), self.pose_anim(GUIDE_LANE + LEFT * 0.2),
                rt=0.5)
        sweep_end = self.END - 0.6
        self.add(th)
        self.wave(self.now, rt=1.6)
        n = max(1, int((sweep_end - self.now) / 2.4))
        for k in range(n):
            target = (36 if k % 2 == 0 else 64) * DEGREES
            self.go(self.now, th.animate.set_value(target), rt=(sweep_end - self.now) / (n - k), rate_func=smooth)
        self.finish()
