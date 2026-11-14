"""Chapters 9-12: the trade, the D-I table, the integral that comes back, the next picture
(3:18-5:31)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, FillPulse, pulse, tint_pulse
from components import (check_mark, cross_mark, strike, card_panel, card_loop, mini_parts, delta_rim)
from scenes_a import GUIDE_LANE

GUIDE_LEFT = np.array([-6.1, -2.85, 0])


def panel(width, height, center):
    return card_panel(width=width, height=height).move_to(center)


# ---------------------------------------------------------------- S09: every use is a trade
class S09Trade(Film):
    GUIDE_SCALE = 0.5

    def construct(self):
        w = self.w
        TI = tex(r"\int x\,e^x\,dx", size=48).move_to([-4.3, 2.65, 0])
        tag = tex(r"u = x", size=40, color=U_COL).next_to(TI, RIGHT, 0.45)
        self.guide_in(w("But that only"), GUIDE_LEFT, FadeIn(TI, shift=DOWN * 0.1), point=TI.get_bottom(), rt=0.4)
        self.go(w("picked u"), FadeIn(tag), self.pose_anim(point=tag.get_bottom()), rt=0.35)
        mini = mini_parts([-4.3, 0.15, 0], scale=0.75)
        self.go(w("Every use"), FadeIn(mini), rt=0.5)
        rc, gc = mini.red.get_center() + RIGHT * 0.25 + DOWN * 0.25, mini.grey.get_center() + LEFT * 0.25 + UP * 0.2
        arrows = VGroup(CurvedArrow(rc + UP * 0.1, gc + RIGHT * 0.1, angle=TAU / 7, color=INK, stroke_width=4),
                        CurvedArrow(gc + DOWN * 0.1, rc + LEFT * 0.1, angle=TAU / 7, color=INK, stroke_width=4))
        arrows.set_z_index(6)
        self.go(w("trade."), Create(arrows), self.pose_anim(point=mini.get_bottom()), rt=0.45)
        self.go(w("give up"), mini.red.animate.set_fill(opacity=0.2), rt=0.4)
        self.go(w("for the other"), mini.grey.body.animate.set_fill(opacity=0.85), FillPulse(mini.grey.body), rt=0.4)

        # a good trade and a bad trade
        PG = panel(6.3, 1.75, [LANE_X, 1.3, 0])
        hg = txt("good trade", 22, ACTIVE).move_to(PG.get_corner(UL) + np.array([0.95, -0.25, 0]))
        g1 = tex(r"u = x", r",\quad", r"dv = e^x\,dx", size=40).move_to(PG.get_center() + UP * 0.12)
        g2 = tex(r"\Rightarrow\ \int v\,du", "=", r"\int e^x\,dx", size=40).next_to(g1, DOWN, 0.18)
        g1[0].set_color(U_COL)
        g1[2].set_color(V_COL)
        ckg = check_mark(PG.get_right() + LEFT * 0.55 + DOWN * 0.3)
        self.go(w("good trade"), FadeIn(PG), FadeIn(hg), FadeIn(g1), self.pose_anim(point=PG.get_left()), rt=0.4)
        self.go(w("new area easier."), FadeIn(g2, shift=UP * 0.08), rt=0.4)
        self.go(w("easier."), Create(ckg), rt=0.35)
        PB = panel(6.3, 1.75, [LANE_X, -1.05, 0])
        hb = txt("bad trade", 22, CORNER).move_to(PB.get_corner(UL) + np.array([0.85, -0.25, 0]))
        b1 = tex(r"u = e^x", r",\quad", r"dv = x\,dx", size=40).move_to(PB.get_center() + UP * 0.12)
        b2 = tex(r"\Rightarrow\ \int v\,du", "=", r"\int \tfrac{x^2}{2}\,e^x\,dx", size=40).next_to(b1, DOWN, 0.18)
        b1[0].set_color(U_COL)
        b1[2].set_color(V_COL)
        self.go(w("bad trade"), FadeIn(PB), FadeIn(hb), self.pose_anim(point=PB.get_left()), rt=0.4)
        self.go(w("u equals e"), FadeIn(b1), rt=0.4)
        self.go(w("trade hands"), StrokePulse(arrows, CORNER), self.pose_anim(point=mini.get_bottom()), rt=0.5)
        self.go(w("x squared over"), FadeIn(b2, shift=UP * 0.08), self.pose_anim(point=PB.get_left()), rt=0.5)
        xb = cross_mark(PB.get_right() + LEFT * 0.55 + DOWN * 0.3, color=CORNER)
        hard = txt("harder", 22, CORNER).next_to(xb, UP, 0.12)
        self.go(w("Harder"), Create(xb), FadeIn(hard), tint_pulse(b2[2], CORNER, 1.12), rt=0.4)

        # P13: what makes a good u and a good dv
        self.go(w("So pick"), FadeOut(VGroup(PG, hg, g1, g2, ckg, PB, hb, b1, b2, xb, hard, arrows)),
                mini.red.animate.set_fill(opacity=0.8), mini.grey.body.animate.set_fill(opacity=0.6), rt=0.35)
        RU = tex(r"u:", r"\;x", r"\xrightarrow{\ d/dx\ }", "1", size=50).move_to([LANE_X, 1.45, 0])
        RV = tex(r"dv:", r"\;e^x", r"\xrightarrow{\ \int\ }", r"e^x", size=50)
        RV.move_to([LANE_X, 0.05, 0]).align_to(RU, LEFT)
        RU[0].set_color(U_COL)
        RV[0].set_color(V_COL)
        cku = check_mark(RU.get_right() + RIGHT * 0.45)
        ckv = check_mark(RV.get_right() + RIGHT * 0.45)
        self.go(w("u that gets"), FadeIn(RU[0]), self.pose_anim(point=RU.get_left()), rt=0.3)
        self.go(w("differentiate"), FadeIn(RU[2], shift=RIGHT * 0.15), rt=0.35)
        self.go(w("like x,"), FadeIn(RU[1]), rt=0.3)
        self.go(w("becomes one."), FadeIn(RU[3]), Create(cku), rt=0.35)
        self.go(w("d v you"), FadeIn(RV[0]), self.pose_anim(point=RV.get_left()), rt=0.3)
        self.go(w("integrate,"), FadeIn(RV[2], shift=RIGHT * 0.15), rt=0.35)
        self.go(w("like e"), FadeIn(RV[1]), rt=0.3)
        self.go(w("stays"), FadeIn(RV[3]), Create(ckv), rt=0.35)

        # LIATE: a rule of thumb
        words = ["log", "inverse trig", "algebraic", "trig", "exponential"]
        lets = VGroup()
        for k, (ch, wd) in enumerate(zip("LIATE", words)):
            x = LANE_X + (k - 2) * 1.25
            L = tex(ch, size=54).move_to([x, -1.45, 0])
            W_ = txt(wd, 17, CONTEXT).move_to([x, -2.0, 0])
            lets.add(VGroup(L, W_))
        thumb = txt("rule of thumb", 22, CONTEXT).move_to([LANE_X, -0.85, 0])
        self.go(w("rule of thumb"), FadeIn(thumb), rt=0.3)
        self.go(w("LIATE"), LaggedStart(*[FadeIn(l, shift=UP * 0.1) for l in lets], lag_ratio=0.15),
                self.pose_anim(point=lets.get_left()), rt=0.5)
        self.go(w("shortcut"), lets[2][0].animate.set_color(U_COL), lets[4][0].animate.set_color(V_COL),
                lets[2][1].animate.set_color(U_COL), lets[4][1].animate.set_color(V_COL), rt=0.4)
        self.go(w("fails,"), lets.animate.set_opacity(0.35), rt=0.3)
        fails = txt("sometimes fails", 22, CORNER).move_to(thumb)
        self.go(w("sometimes it"), ReplacementTransform(thumb, fails), rt=0.3)
        Q = panel(6.4, 1.0, [LANE_X, -1.6, 0])
        q = txt("Which trade makes the new area easier?", 23).move_to(Q)
        self.go(w("ask the trade"), FadeOut(lets), FadeOut(fails), FadeIn(Q), FadeIn(q),
                self.pose_anim(point=Q.get_left()), rt=0.45)
        self.go(w("question instead."), pulse(VGroup(Q, q), 1.05), FillPulse(mini.grey.body), rt=0.4)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S10: the D-I table
XD, XI = -3.6, -1.2
ROWS = [1.3, 0.3, -0.7, -1.7]


class S10Table(Film):
    GUIDE_SCALE = 0.5

    def construct(self):
        w = self.w
        self.guide_in(w("Sometimes one"), GUIDE_LEFT, rt=0.3)
        TI = tex(r"\int x^2 e^x\,dx", size=54).move_to([LANE_X, 2.5, 0])
        self.go(w("Take x squared"), Write(TI), self.pose_anim(point=TI.get_left()), rt=0.7)
        D = [tex(s, size=50, color=U_COL).move_to([XD, y, 0]) for s, y in zip(["x^2", "2x", "2", "0"], ROWS)]
        I = [tex("e^x", size=50, color=V_COL).move_to([XI, y, 0]) for y in ROWS]
        down = [Arrow(D[k].get_bottom() + DOWN * 0.05, D[k + 1].get_top() + UP * 0.05, buff=0, color=CONTEXT,
                      stroke_width=3, max_tip_length_to_length_ratio=0.25, tip_length=0.13) for k in range(3)]
        self.go(w("Trade once,"), FadeIn(D[0]), FadeIn(I[0]), self.pose_anim(point=D[0].get_left()), rt=0.4)
        self.go(w("two x.", after=243.5), GrowArrow(down[0]), FadeIn(D[1]), FadeIn(I[1]), rt=0.4)
        self.go(w("Trade again,"), pulse(D[1], 1.3), rt=0.4)
        self.go(w("just two,"), GrowArrow(down[1]), FadeIn(D[2]), FadeIn(I[2]), rt=0.4)
        self.go(w("easy."), GrowArrow(down[2]), FadeIn(D[3]), FadeIn(I[3]), rt=0.4)
        self.go(w("drops the power"), LaggedStart(*[pulse(D[k], 1.25) for k in range(3)], lag_ratio=0.35),
                self.pose_anim(point=D[1].get_left()), rt=0.9)

        # the diagonals carry alternating signs
        diag = [Line(D[k].get_right() + RIGHT * 0.12, I[k + 1].get_left() + LEFT * 0.12, color=INK, stroke_width=3.5)
                for k in range(3)]
        sg = []
        for k, (s, c) in enumerate(zip(["+", "-", "+"], [ACTIVE, CORNER, ACTIVE])):
            m = diag[k].point_from_proportion(0.28)
            sg.append(tex(s, size=46, color=c).move_to(m + UP * 0.3))
        self.go(w("minus sign,", after=252.0), self.pose_anim(point=I[1].get_left()), rt=0.3)
        self.go(w("plus,"), Create(diag[0]), FadeIn(sg[0], scale=1.3), rt=0.35)
        self.go(w("minus,", after=255.0), Create(diag[1]), FadeIn(sg[1], scale=1.3), rt=0.35)
        self.go(w("plus.", after=255.7), Create(diag[2]), FadeIn(sg[2], scale=1.3), rt=0.35)

        # the answer, one diagonal at a time
        A = tex("=", "(x^2", "-2x", "+2)", "e^x", "+C", size=50).move_to([LANE_X, 1.2, 0])
        self.go(w("x squared,", after=257.5), FadeIn(A[0]), FadeIn(A[1]), StrokePulse(diag[0], ACTIVE),
                self.pose_anim(point=A.get_left()), rt=0.35)
        self.go(w("minus two x,"), FadeIn(A[2]), StrokePulse(diag[1], CORNER), rt=0.35)
        self.go(w("plus two,"), FadeIn(A[3]), StrokePulse(diag[2], ACTIVE), rt=0.35)
        self.go(w("all times"), FadeIn(A[4]), FadeIn(A[5]), rt=0.4)

        # name the columns: the D-I table
        hD = tex("D", size=50, color=U_COL).move_to([XD, 2.3, 0])
        hI = tex("I", size=50, color=V_COL).move_to([XI, 2.3, 0])
        self.go(w("derivatives"), FadeIn(hD, shift=DOWN * 0.1), self.pose_anim(point=hD.get_left()), rt=0.4)
        self.go(w("integrals"), FadeIn(hI, shift=DOWN * 0.1), rt=0.4)
        sep = Line([(XD + XI) / 2, 2.65, 0], [(XD + XI) / 2, -2.1, 0], color=CONTEXT, stroke_width=2.5)
        top = Line([XD - 0.9, 1.9, 0], [XI + 0.9, 1.9, 0], color=CONTEXT, stroke_width=2.5)
        self.go(w("D-I table"), Create(sep), Create(top), rt=0.5)
        self.go(w("same trade,"), StrokePulse(diag[0], ACTIVE), rt=0.3)
        self.go(w("again and", after=268.5), StrokePulse(diag[1], CORNER), rt=0.3)
        self.go(w("and again."), StrokePulse(diag[2], ACTIVE), rt=0.3)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S11: the integral that comes back
C0 = np.array([-4.4, -0.5, 0])
RL = 1.45
EQ_L = -1.9            # left edge of the S11 equations


def at_angle(deg, r=RL):
    a = np.radians(deg)
    return C0 + r * np.array([np.cos(a), np.sin(a), 0])


def loop_ring():
    c = Circle(radius=RL, color=CONTEXT, stroke_width=4).move_to(C0)
    tips = VGroup()
    for deg in (30, -90, 150):
        a = np.radians(deg)
        t = Triangle(fill_color=CONTEXT, fill_opacity=1, stroke_width=0).scale(0.11)
        t.rotate(a - PI)            # points along the clockwise tangent
        tips.add(t.move_to(at_angle(deg)))
    g = VGroup(c, tips)
    g.circle = c
    return g


def left_line(parts, y, size=44):
    m = tex(*parts, size=size)
    m.move_to([0, y, 0]).align_to([EQ_L, 0, 0], LEFT)
    return m


class S11Loop(Film):
    def construct(self):
        w = self.w
        card = card_loop(blur=True).move_to([LANE_X, 0.2, 0])
        self.go(w("Now the one"), FadeIn(card, shift=UP * 0.1), rt=0.4)
        self.go(w("comes back."), FadeOut(card.frost), FadeOut(card.q),
                Rotating(card.arrow, angle=-TAU, about_point=card.arrow[0].get_arc_center(), rate_func=smooth),
                rt=0.6)
        T = left_line([r"\int e^x \sin x\,dx"], 2.45)
        ring = loop_ring()
        self.go(w("Take e"), ReplacementTransform(card.integral, T), ReplacementTransform(card.arrow, ring),
                FadeOut(card.panel), rt=0.6)
        # Delta on the rim; the angle tracker drives where he stands and his step
        th = ValueTracker(PI / 2)
        walker = always_redraw(lambda: delta_rim(C0, RL, th.get_value(), phase=-th.get_value() * RL / 0.16,
                                                 scale=0.34))
        self.add(th)
        self.go(self.now + 0.05, FadeIn(walker), rt=0.3)
        st = [tex(s, size=34).move_to(at_angle(d, RL - 0.5)) for s, d in
              ((r"\sin x", 90), (r"\cos x", -30), (r"-\sin x", 210))]
        self.go(w("sine x."), FadeIn(st[0]), rt=0.3)

        # trade once: sine becomes cosine
        L1 = left_line(["=", r"e^x\sin x", "-", r"\int e^x\cos x\,dx"], 1.45)
        t0, t1 = w("once,", after=274.0), w("cosine.", after=275.5)
        self.go(t0, th.animate.set_value(np.radians(-30)), Write(L1), rt=t1 - t0, rate_func=linear)
        self.go(t1, FadeIn(st[1]), rt=0.35)
        # trade again: cosine becomes minus sine
        L2 = left_line(["=", r"e^x\sin x", "-", r"e^x\cos x", "-", r"\int e^x\sin x\,dx"], 0.45)
        t0, t1 = w("and cosine"), w("sine.", after=279.0)
        self.go(t0, th.animate.set_value(np.radians(-150)), Write(L2), rt=t1 - t0, rate_func=linear)
        self.go(t1, FadeIn(st[2]), rt=0.35)
        # and the integral is back
        t0, t1 = w("integral you started"), w("back,", after=281.0)
        self.go(t0, th.animate.set_value(np.radians(-270)), rt=t1 - t0, rate_func=linear)
        link = CurvedArrow(L2[5].get_right() + RIGHT * 0.1, T.get_right() + RIGHT * 0.1, angle=TAU / 6,
                           color=CORNER, stroke_width=4)
        self.go(t1, Create(link), tint_pulse(L2[5], CORNER, 1.1), tint_pulse(T, CORNER, 1.1), rt=0.5)
        mring = Circle(radius=0.27, color=CORNER, stroke_width=4).move_to(L2[4])
        self.go(w("minus sign in"), Create(mring), rt=0.4)
        self.go(w("going in"), th.animate.set_value(np.radians(-630)), rt=1.3, rate_func=smooth)
        self.go(w("actually"), StrokePulse(ring.circle, ACTIVE, factor=2.2), rt=0.5)

        # call it I and move it across
        self.go(w("Call the"), FadeOut(L1), FadeOut(mring), FadeOut(link), L2.animate.shift(UP * 1.0), rt=0.5)
        TI = tex("I", size=48, color=CORNER).move_to(T).align_to(T, LEFT)
        LI = tex("I", size=48, color=CORNER).move_to(L2[5]).align_to(L2[5], LEFT)
        self.go(w("I.", after=288.0), ReplacementTransform(T, TI), ReplacementTransform(L2[5], LI), rt=0.4)
        line = VGroup(*L2[:5], LI)
        self.go(w("I equals"), TI.animate.next_to(L2[0], LEFT, 0.2).shift(RIGHT * 0.45),
                line.animate.shift(RIGHT * 0.45), rt=0.4)
        self.go(w("e to the x sine", after=290.3), pulse(L2[1], 1.12), rt=0.35)
        self.go(w("e to the x cosine", after=292.3), pulse(L2[3], 1.12), rt=0.35)
        self.go(w("minus I."), tint_pulse(L2[4], CORNER, 1.3), rt=0.3)
        self.go(w("I.", after=294.5), pulse(LI, 1.3), rt=0.3)
        L4 = left_line(["2I", "=", "e^x", r"(\sin x - \cos x)"], 0.2, size=46)
        L4[0].set_color(CORNER)
        self.go(w("I across."), TransformFromCopy(VGroup(TI, LI), L4[0]), rt=0.6)
        self.go(w("Two I"), pulse(L4[0], 1.2), rt=0.3)
        self.go(w("equals", after=297.4), FadeIn(L4[1]), rt=0.25)
        self.go(w("e to the x,", after=298.0), FadeIn(L4[2]), rt=0.3)
        self.go(w("times sine", after=298.5), FadeIn(L4[3]), rt=0.5)
        L5 = left_line(["I", "=", r"\tfrac{1}{2}", r"e^x(\sin x - \cos x)", "+C"], -0.95, size=46)
        L5[0].set_color(CORNER)
        self.go(w("by two."), TransformFromCopy(L4, L5), rt=0.5)
        box = SurroundingRectangle(L5, color=ACTIVE, buff=0.18, stroke_width=3, corner_radius=0.1)
        ck = check_mark(box.get_right() + RIGHT * 0.45)
        self.go(w("Solved."), Create(box), Create(ck), rt=0.4)

        # P16: not cheating, just an unknown
        book = VGroup(
            Polygon([-0.5, -0.3, 0], [0, -0.38, 0], [0, 0.38, 0], [-0.5, 0.46, 0], color=INK, stroke_width=3,
                    fill_color=PANEL, fill_opacity=1),
            Polygon([0.5, -0.3, 0], [0, -0.38, 0], [0, 0.38, 0], [0.5, 0.46, 0], color=INK, stroke_width=3,
                    fill_color=PANEL, fill_opacity=1))
        bq = tex("?", size=48, color=CORNER).move_to([0, 0.04, 0])
        book_g = VGroup(book, bq).scale(1.35).move_to(C0)
        self.go(w("textbook"), FadeIn(book, scale=0.8), *[FadeOut(m) for m in st], rt=0.35)
        self.go(w("cheated."), FadeIn(bq, scale=1.4), rt=0.3)
        self.go(w("hadn't."), FadeOut(book_g), rt=0.3)
        self.go(w("integral as"), pulse(VGroup(TI, LI), 1.25), pulse(L5[0], 1.25), rt=0.4)
        unk = txt("unknown", 22, CORNER).next_to(TI, UP, 0.25)
        self.go(w("unknown."), FadeIn(unk, shift=DOWN * 0.08), rt=0.3)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S12: run the chain rule backwards
class S12Next(Film):
    def construct(self):
        w = self.w
        y1, y2 = 1.55, -0.55
        XL, XR = -3.3, 3.6
        PRr = tex(r"d(uv) = u\,dv + v\,du", size=40).move_to([XL, y1, 0])
        cap1 = txt("product rule", 22, CONTEXT).next_to(PRr, UP, 0.3)
        IBP = tex(r"\int u\,dv = uv - \int v\,du", size=40).move_to([XR, y1, 0])
        cap2 = txt("integration by parts", 22, CONTEXT).next_to(IBP, UP, 0.3)
        a1 = Arrow([-0.85, y1, 0], [0.85, y1, 0], buff=0, color=INK, stroke_width=5)
        b1 = txt("backwards", 20, CONTEXT).next_to(a1, UP, 0.12)
        self.guide_in(w("product rule,", after=310.5), GUIDE_LEFT, FadeIn(PRr), FadeIn(cap1), point=PRr.get_left(),
                      rt=0.4)
        self.go(w("backwards,"), GrowArrow(a1), FadeIn(b1), rt=0.4)
        self.go(w("integration by parts.", after=312.5), FadeIn(IBP), FadeIn(cap2), rt=0.4)

        CH = tex(r"\tfrac{d}{dx}\,f(g(x)) = f'(g(x))\,g'(x)", size=38).move_to([XL, y2, 0])
        cap3 = txt("chain rule", 22, CONTEXT).next_to(CH, UP, 0.3)
        SUB = tex(r"\int f'(g(x))\,g'(x)\,dx = f(g(x))", size=38).move_to([XR, y2, 0])
        cap4 = txt("substitution", 22, CONTEXT).next_to(SUB, UP, 0.3)
        a2 = Arrow([-0.85, y2, 0], [0.85, y2, 0], buff=0, color=INK, stroke_width=5)
        b2 = txt("backwards", 20, CONTEXT).next_to(a2, UP, 0.12)
        self.go(w("chain rule"), FadeIn(CH), FadeIn(cap3), self.pose_anim(point=CH.get_left()), rt=0.4)
        self.go(w("backwards,", after=315.0), GrowArrow(a2), FadeIn(b2), rt=0.4)
        self.go(w("substitution."), FadeIn(SUB), FadeIn(cap4), rt=0.4)
        frame = DashedVMobject(RoundedRectangle(width=SUB.width + 0.7, height=2.0, corner_radius=0.15,
                                                stroke_color=CORNER, stroke_width=3).move_to(
            VGroup(SUB, cap4).get_center()), num_dashes=50)
        nxt = txt("next picture", 22, CORNER).next_to(frame, DOWN, 0.2)
        self.go(w("next picture."), Create(frame), FadeIn(nxt), self.pose_anim(point=frame.get_left()), rt=0.5)

        # end-screen tail: the rows clear, Delta waves goodbye from the corner
        t_tail = w("picture.", after=318.0, end=True) + 0.6
        self.go(t_tail, FadeOut(VGroup(PRr, cap1, IBP, cap2, a1, b1, CH, cap3, SUB, cap4, a2, b2, frame, nxt)),
                self.pose_anim(), rt=0.6)
        self.wave(self.now + 0.2, self.END - self.now - 0.6, cycles=7)
        self.go(self.now + 0.05, self.pose_anim(), rt=0.3)
        self.finish()
