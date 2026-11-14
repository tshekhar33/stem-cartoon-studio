"""Chapters 1-6: the product that is always one, the board years, the triangle whose height is 1,
Pythagoras as areas, the cut that makes the rectangle, and the rule it gives (0:00-1:47)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, FillPulse, pulse
from components import (TH0, csc, cot, triangle, theta_label, side_labels, squares, L_pieces, area_rect,
                        rect_labels, rule_rect, board_card, check_mark, strike, result_box, chip, product_readout)

# ---------------------------------------------------------------- shared states (a chapter that
# continues the previous picture rebuilds that picture exactly, so the cut is invisible)
HOOK_C = np.array([-1.9, -0.55, 0])
HOOK_U = 1.5
EQ_Y = 2.6
TRI_B = np.array([-0.5, -2.45, 0])     # S03-S04: the big triangle
TRI_U = 3.3
SQ_O = np.array([-6.4, -2.85, 0])      # S04-S06: the shared corner of the two squares
SQ_U = 2.75
LANE_TRI_B = np.array([5.35, 1.3, 0])   # S04-S06: the small reference triangle in the lane
LANE_TRI_U = 1.15
EQX, EQ_LY = 4.7, 0.55                  # S04-S05: the Pythagoras line in the lane
S06_UP = 1.6                            # S06: the rectangle rises so the rule fits under it


def hook_rect(th):
    return area_rect(th, HOOK_U, HOOK_C)


def hook_one(r):
    return tex("1", size=float(np.clip(r.height * 75, 28, 60))).move_to(r)


def general_labels(r, size=34):
    return rect_labels(r, r"\cosec\theta+\cot\theta", r"\cosec\theta-\cot\theta", size=size)


def general_eq(size=46):
    return tex(r"(\cosec\theta+\cot\theta)", r"(\cosec\theta-\cot\theta)", "=", "1", size=size).move_to(
        [-1.6, EQ_Y, 0])


def theta_readout(th, pos=(4.9, 1.0, 0), size=44):
    return tex(r"\theta=" + f"{round(np.degrees(th)):d}" + r"^\circ", size=size, color=INK).move_to(pos)


def hook_readout(th):
    """Live measurement under the hook rectangle: long side × short side = 1.000."""
    return product_readout(csc(th) + cot(th), csc(th) - cot(th), size=44, center=(HOOK_C[0], -1.95, 0))


def big_triangle(th=TH0, neutral=False):
    t = triangle(th, TRI_B, TRI_U)
    if neutral:
        for s in (t.hyp, t.leg, t.unit):
            s.set_color(INK).set_stroke(width=6)
    return t


def lane_triangle(th=TH0):
    t = triangle(th, LANE_TRI_B, LANE_TRI_U, unit_w=7, side_w=4)
    lab = side_labels(t, size=28)
    return VGroup(t, lab, theta_label(t, size=28))


def square_set(th=TH0):
    return squares(th, SQ_O, SQ_U)


def corner_labels(sq, size=34):
    """cosec² at the top-left of the big square, cot² in the middle of the small one."""
    a = tex(r"\cosec^2\theta", size=size, color=TEAL).move_to(sq.o + UP * (sq.Cs - 0.32) + RIGHT * 0.95)
    b = tex(r"\cot^2\theta", size=size, color=PURPLE).move_to(sq.o + np.array([sq.cs / 2, sq.cs / 2, 0]))
    return VGroup(a, b)


def L_one(sq, size=56):
    """The '1' in the corner square of the L, where the two arms meet."""
    d = sq.Cs - sq.cs
    return tex("1", size=float(np.clip(d * 70, 30, size)), color=INK).move_to(
        sq.o + np.array([sq.cs + d / 2, sq.cs + d / 2, 0]))


def cut_rect(th=TH0):
    """The rectangle where the cut leaves it: the top strip's left end at the squares' left edge."""
    C, c = csc(th) * SQ_U, cot(th) * SQ_U
    r = area_rect(th, SQ_U)
    return r.move_to(SQ_O + np.array([(C + c) / 2, c + (C - c) / 2, 0]))


# ---------------------------------------------------------------- S01: the product that is always one
class S01Hook(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        th = ValueTracker(30 * DEGREES)
        r30 = hook_rect(30 * DEGREES)
        one = hook_one(r30)
        lab = rect_labels(r30, r"2+\sqrt3", r"2-\sqrt3", size=40)
        eq = tex(r"(2+\sqrt3)", r"(2-\sqrt3)", size=50).move_to([-1.6, EQ_Y, 0])
        self.add(th, r30, lab, eq)

        self.go(w("times"), pulse(lab.ls, 1.15), rt=0.4)
        eq2 = tex(r"(2+\sqrt3)", r"(2-\sqrt3)", "=4-3", size=50).move_to([-1.6, EQ_Y, 0])
        self.go(w("Four"), TransformMatchingTex(eq, eq2), rt=0.5)
        eq3 = tex(r"(2+\sqrt3)", r"(2-\sqrt3)", "=4-3", "=1", size=50).move_to([-1.6, EQ_Y, 0])
        self.go(w("Exactly"), TransformMatchingTex(eq2, eq3), FadeIn(one), FillPulse(r30, 0.1), rt=0.5)

        vals = VGroup(tex(r"\cosec 30^\circ=2", size=38), tex(r"\cot 30^\circ=\sqrt3", size=38))
        vals.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([4.75, 0.9, 0])
        vals[0][0][:5].set_color(TEAL)
        vals[1][0][:3].set_color(PURPLE)
        self.go(w("Those"), FadeIn(vals, shift=LEFT * 0.2), self.pose_anim(point=vals.get_bottom()), rt=0.45)
        ll2 = tex(r"\cosec 30^\circ+\cot 30^\circ", size=36).move_to(lab.ll)
        self.go(w("cosec"), FadeTransform(lab.ll, ll2), pulse(vals[0], 1.12), rt=0.5)
        self.go(w("plus cot thirty"), pulse(vals[1], 1.12), pulse(ll2, 1.06), rt=0.45)
        ls2 = tex(r"\cosec 30^\circ-\cot 30^\circ", size=36).next_to(lab.bs, RIGHT, buff=0.12)
        self.go(w("and cosec"), FadeTransform(lab.ls, ls2), rt=0.5)
        self.go(w("minus cot thirty"), pulse(ls2, 1.12), pulse(vals[1], 1.12), rt=0.45)
        self.go(w("degrees.", after=w("minus cot thirty")), FillPulse(r30, 0.1), pulse(one, 1.3), rt=0.45)

        # Forty-five degrees: the rectangle changes shape, the product does not
        rect = always_redraw(lambda: hook_rect(th.get_value()))
        one_t = always_redraw(lambda: hook_one(rect))
        self.snap(w("Try"), rect, one_t, remove=[r30, one])
        self.go(w("Try"), th.animate.set_value(45 * DEGREES), FadeOut(VGroup(lab.bl, ll2, lab.bs, ls2)),
                FadeOut(eq3), FadeOut(vals), rt=0.8)
        r45 = hook_rect(45 * DEGREES)
        lab45 = rect_labels(r45, r"\sqrt2+1", r"\sqrt2-1", size=40)
        vals45 = VGroup(tex(r"\cosec 45^\circ=\sqrt2", size=38), tex(r"\cot 45^\circ=1", size=38))
        vals45.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([4.75, 0.9, 0])
        vals45[0][0][:5].set_color(TEAL)
        vals45[1][0][:3].set_color(PURPLE)
        eq45 = tex(r"(\sqrt2+1)", r"(\sqrt2-1)", size=50).move_to([-1.6, EQ_Y, 0])
        self.go(w("Root two plus"), FadeIn(lab45), FadeIn(eq45), FadeIn(vals45), rt=0.5)
        eq45b = tex(r"(\sqrt2+1)", r"(\sqrt2-1)", "=2-1", "=1", size=50).move_to([-1.6, EQ_Y, 0])
        self.go(w("times root two"), pulse(lab45.ls, 1.15), pulse(vals45[1], 1.1), rt=0.45)
        self.go(w("One again."), TransformMatchingTex(eq45, eq45b), FillPulse(rect, 0.1), rt=0.5)

        # Any angle: general labels ride on the moving rectangle
        glab = always_redraw(lambda: general_labels(rect))
        geq = general_eq()
        ro = always_redraw(lambda: theta_readout(th.get_value()))
        t0 = w("Any angle")
        meas = always_redraw(lambda: hook_readout(th.get_value()))
        self.go(t0, FadeOut(lab45), FadeOut(vals45), FadeTransform(eq45b, geq), FadeIn(glab), FadeIn(ro),
                FadeIn(meas), self.pose_anim(point=[0.6, -1.95, 0]), rt=0.5)
        span = min(2.0, w("exactly one.", after=t0) - self.now - 0.05)
        for deg, share in ((70, 0.35), (35, 0.4), (50, 0.25)):
            self.go(self.now, th.animate.set_value(deg * DEGREES), rt=span * share, rate_func=smooth)
        box = result_box(geq[3], buff=0.12)
        meas.clear_updaters()
        self.go(w("exactly one.", after=t0), Create(box), FillPulse(rect, 0.1), pulse(meas.res, 1.25), rt=0.45)
        self.retire(self.END - 0.75, meas, rt=0.3)
        self.settle()
        self.finish()


# ---------------------------------------------------------------- S02: the board years
class S02Stakes(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        r = hook_rect(TH0)
        one = hook_one(r)
        glab = general_labels(r)
        geq = general_eq()
        box = result_box(geq[3], buff=0.12)
        ro = theta_readout(TH0)
        self.add(r, one, glab, geq, box, ro)

        card = rule_rect()
        self.go(w("That"), ReplacementTransform(r, card.rect), ReplacementTransform(one, card.one),
                ReplacementTransform(glab, card.lab), FadeOut(VGroup(geq, box)), FadeOut(ro), rt=0.8)
        self.remove(card.rect, card.one, card.lab)
        self.add(card)

        qs = [("CBSE 2015", r"\text{If }\sec\theta+\tan\theta=p,\ \ \sec\theta-\tan\theta=\tfrac1p"),
              ("CBSE 2016", r"\text{If }\cosec\theta+\cot\theta=p,\ \ \cos\theta=\frac{p^2-1}{p^2+1}"),
              ("CBSE 2019", r"\frac{\sin A-\cos A+1}{\sin A+\cos A-1}=\frac{1}{\sec A-\tan A}")]
        self.go(w("CBSE board"), pulse(card, 1.08), self.pose_anim(point=card.get_right()), rt=0.45)
        cards = VGroup(*[board_card(tag, q, size=38, prefix=None, width=9.6) for tag, q in qs])
        for c, y in zip(cards, (1.45, -0.05, -1.75)):
            c.move_to([-0.7, y, 0])
        for c, cue in zip(cards, ("fifteen", "sixteen", "nineteen")):
            self.go(w(cue), FadeIn(c, shift=UP * 0.15), rt=0.35)
        self.go(w("where the one"), pulse(card.one, 1.6), FillPulse(card.rect, 0.1), rt=0.45)
        lines = VGroup(*[chip("2 lines", ACTIVE, 24).next_to(c, RIGHT, buff=0.25) for c in cards])
        self.go(w("two lines"), LaggedStart(*[FadeIn(l, scale=0.8) for l in lines], lag_ratio=0.25),
                self.pose_anim(point=lines[2].get_right()), rt=0.6)
        self.go(w("picture"), FadeOut(cards), FadeOut(lines), card.animate.scale(1.12),
                self.pose_anim(point=card.get_bottom()), rt=0.45)
        self.retire_all(rt=0.25)
        self.finish()


# ---------------------------------------------------------------- S03: the triangle whose height is 1
class S03Triangle(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        t = big_triangle(neutral=True)
        tc = big_triangle()
        lab = side_labels(tc, size=44)
        thl = theta_label(tc, size=44)

        self.go(w("Draw"), FadeIn(t.fill), Create(VGroup(t.leg, t.unit, t.hyp)), Create(t.rm), rt=0.9)
        self.go(w("angle theta"), Create(t.arc), FadeIn(thl), rt=0.4)
        self.go(w("make the side"), Transform(t.unit, tc.unit), rt=0.5)
        self.go(w("exactly one."), FadeIn(lab.unit, scale=1.3), rt=0.35)

        x0 = 1.4
        l1 = tex(r"\sin\theta", "=", r"{\text{opp}", r"\over", r"\text{hyp}}", size=48).move_to([x0, 1.6, 0], aligned_edge=LEFT)
        self.go(w("Sine theta is"), FadeIn(l1), self.pose_anim(point=l1.get_right()), rt=0.45)
        l1b = tex(r"=", r"{1", r"\over", r"\text{hyp}}", size=48).next_to(l1, RIGHT, buff=0.2)
        l1b[1].set_color(AMBER)
        self.go(w("so the hypotenuse"), FadeIn(l1b), rt=0.4)
        l2 = tex(r"\text{hyp}", "=", r"{1", r"\over", r"\sin\theta}", size=48).move_to([x0, 0.25, 0], aligned_edge=LEFT)
        self.go(w("one over sine"), FadeIn(l2), rt=0.4)
        l2b = tex("=", r"\cosec\theta", size=48).next_to(l2, RIGHT, buff=0.2)
        l2b[1].set_color(TEAL)
        self.go(w("cosec theta."), FadeIn(l2b), Transform(t.hyp, tc.hyp), FadeIn(lab.hyp), rt=0.5)
        l3 = tex(r"\cot\theta", "=", r"{\text{adj}", r"\over", r"\text{opp}}", size=48).move_to([x0, -1.15, 0], aligned_edge=LEFT)
        self.go(w("Cot theta is"), FadeIn(l3), rt=0.4)
        l3b = tex("=", r"\text{adj}", size=48).next_to(l3, RIGHT, buff=0.2)
        self.go(w("so the side next"), FadeIn(l3b), self.pose_anim(point=tc.leg.get_center()), rt=0.4)
        self.go(w("is cot theta."), Transform(t.leg, tc.leg), FadeIn(lab.leg), rt=0.5)
        self.go(w("In this triangle"), StrokePulse(VGroup(t.hyp, t.leg, t.unit)), self.pose_anim(point=t.get_right()),
                rt=0.5)
        self.go(w("lengths"), LaggedStart(*[pulse(m, 1.18) for m in (lab.hyp, lab.leg, lab.unit)], lag_ratio=0.2),
                rt=0.8)
        self.retire(self.END - 0.85, l1, l1b, l2, l2b, l3, l3b, rt=0.35)
        self.settle()
        self.finish()


# ---------------------------------------------------------------- S04: Pythagoras as areas
class S04Pythagoras(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        th = ValueTracker(TH0)
        t = big_triangle()
        lab = side_labels(t, size=44)
        thl = theta_label(t, size=44)
        big = VGroup(t, lab, thl)
        self.add(th, big)

        small = lane_triangle()
        self.go(w("Pythagoras"), Transform(big, small), rt=0.7)
        self.remove(big)
        self.add(small)

        sq = square_set()
        unit = Square(side_length=SQ_U, stroke_color=AMBER, stroke_width=5, fill_color=AREA, fill_opacity=0.9)
        cot_sq = sq.small.copy()
        # laid out side by side first: cosec square, cot square, unit square
        cot_home = SQ_O + RIGHT * (sq.Cs + 0.3)
        cot_sq.move_to(cot_home + np.array([sq.cs / 2, sq.cs / 2, 0]))
        unit.move_to(SQ_O + RIGHT * (sq.Cs + 0.3 + sq.cs + 0.3 + SQ_U / 2) + UP * SQ_U / 2)
        cl = corner_labels(sq)
        cl_b = cl[1].copy().move_to(cot_sq)
        one_u = tex("1", size=60).move_to(unit)

        eq = tex(r"\cosec^2\theta", "=", r"\cot^2\theta", "+", "1^2", size=44).move_to([EQX, EQ_LY, 0])
        eq[0].set_color(TEAL)
        eq[2].set_color(PURPLE)
        eq[4].set_color(AMBER)
        self.go(w("The square on the hypotenuse"), GrowFromPoint(sq.big, SQ_O), rt=0.6)
        self.go(w("cosec squared"), FadeIn(cl[0]), FadeIn(eq[0]), rt=0.4)
        self.go(w("equals the square"), FadeIn(eq[1]), GrowFromPoint(cot_sq, cot_home), rt=0.5)
        self.go(w("cot side"), FadeIn(cl_b), FadeIn(eq[2]), rt=0.4)
        self.go(w("plus the square"), FadeIn(eq[3]), GrowFromCenter(unit), rt=0.5)
        self.go(w("length one."), FadeIn(one_u), FadeIn(eq[4]), self.pose_anim(point=unit.get_right()), rt=0.4)

        self.go(w("Put the cot"), cot_sq.animate.move_to(sq.small), cl_b.animate.move_to(cl[1]), rt=1.0)
        self.go(w("cosec square,"), StrokePulse(sq.big, TEAL), rt=0.5)
        self.go(w("one corner."), StrokePulse(cot_sq, PURPLE), pulse(cl_b, 1.15), rt=0.5)
        self.snap(self.now, sq.small, cl[1], remove=[cot_sq, cl_b])
        L_outline = sq.L.copy().set_fill(opacity=0).set_stroke(AMBER, width=6)
        self.go(w("What's left"), Create(L_outline), self.pose_anim(point=sq.big.get_right()), rt=0.6)
        Lone = L_one(sq)
        t_L = w("strip")
        self.go(t_L, Transform(unit, sq.L), FadeOut(L_outline), Transform(one_u, Lone),
                rt=min(1.0, w("exactly one.", after=t_L) - t_L - 0.1))
        self.snap(self.now, sq.L, Lone, remove=[unit, one_u])
        self.remove(sq.small, cl[1])
        self.add(sq.small, cl[1])
        eq2 = tex(r"\cosec^2\theta", "-", r"\cot^2\theta", "=", "1", size=44).move_to(eq)
        eq2[0].set_color(TEAL)
        eq2[2].set_color(PURPLE)
        eq2[4].set_color(AMBER)
        self.go(w("exactly one.", after=w("its area")), TransformMatchingTex(eq, eq2), rt=0.5)

        # Turn theta: both squares change, the L keeps area one
        live = always_redraw(lambda: square_set(th.get_value()))
        live_cl = always_redraw(lambda: corner_labels(square_set(th.get_value())))
        live_one = always_redraw(lambda: L_one(square_set(th.get_value())))
        live_tri = always_redraw(lambda: lane_triangle(th.get_value()))
        meas = always_redraw(lambda: product_readout(csc(th.get_value()) ** 2, cot(th.get_value()) ** 2, op="-",
                                                     size=38, colors=(TEAL, PURPLE, AMBER),
                                                     center=(4.55, EQ_LY - 0.95, 0)))
        self.snap(w("Turn"), live, live_cl, live_one, live_tri, remove=[sq.big, sq.L, sq.small, cl[0], cl[1], Lone, small])
        self.go(w("Turn"), th.animate.set_value(36 * DEGREES), FadeIn(meas), rt=0.9, rate_func=smooth)
        self.go(self.now, th.animate.set_value(64 * DEGREES), rt=1.0, rate_func=smooth)
        self.go(self.now, th.animate.set_value(TH0), rt=0.6, rate_func=smooth)
        meas.clear_updaters()
        self.go(w("keeps area one."), pulse(live_one, 1.3), pulse(eq2[4], 1.3), pulse(meas.res, 1.25), rt=0.5)
        self.retire(self.END - 0.75, meas, rt=0.3)
        self.settle()
        self.finish()


# ---------------------------------------------------------------- S05: the cut
class S05Cut(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        sq = square_set()
        cl = corner_labels(sq)
        Lone = L_one(sq)
        small = lane_triangle()
        eq2 = tex(r"\cosec^2\theta", "-", r"\cot^2\theta", "=", "1", size=44).move_to([EQX, EQ_LY, 0])
        eq2[0].set_color(TEAL)
        eq2[2].set_color(PURPLE)
        eq2[4].set_color(AMBER)
        self.add(sq.big, sq.L, sq.small, cl, Lone, small, eq2)

        top, side = L_pieces(TH0, SQ_O, SQ_U)
        C, c = sq.Cs, sq.cs
        cutline = DashedLine(SQ_O + np.array([c, c, 0]), SQ_O + np.array([C, c, 0]), color=RED, stroke_width=6,
                             dash_length=0.14)
        self.go(w("Cut"), Create(cutline), self.pose_anim(point=cutline.get_right()), rt=0.5)
        self.snap(self.now, top, side, remove=[sq.L])
        self.add(cutline, Lone)
        dest = SQ_O + np.array([C + c / 2, c + (C - c) / 2, 0])
        self.go(w("move this strip"), Rotate(side, -PI / 2), side.animate.move_to(dest),
                FadeOut(cutline), Lone.animate.move_to(top.get_center()),
                sq.big.animate.set_fill(opacity=0).set_stroke(opacity=0.25),
                sq.small.animate.set_fill(opacity=0).set_stroke(opacity=0.25), FadeOut(cl), rt=1.1)
        rect = cut_rect()
        self.snap(self.now, rect, Lone, remove=[top, side])

        chipm = VGroup(txt("same cut", 26, CONTEXT, weight=MEDIUM), tex(r"a^2-b^2=(a+b)(a-b)", size=40))
        chipm.arrange(DOWN, buff=0.15).move_to([EQX, -1.2, 0])
        self.go(w("Now it's"), FadeOut(sq.big), FadeOut(sq.small), FillPulse(rect, 0.1), rt=0.5)
        self.go(w("same cut"), FadeIn(chipm, shift=UP * 0.15), self.pose_anim(point=chipm.get_left()), rt=0.45)
        self.go(w("a squared minus b squared"), pulse(chipm[1], 1.1), rt=0.45)
        lab = rect_labels(rect, r"\cosec\theta+\cot\theta", r"\cosec\theta-\cot\theta", size=40)
        self.go(w("One side"), GrowFromCenter(lab.bl), FadeIn(lab.ll), self.pose_anim(point=lab.ll.get_right()), rt=0.45)
        self.go(w("The other"), GrowFromCenter(lab.bs), FadeIn(lab.ls), rt=0.45)
        self.go(w("Area, still"), FillPulse(rect, 0.12), Transform(Lone, tex("1", size=60).move_to(rect)), rt=0.6)
        self.retire(self.END - 0.85, chipm, eq2, rt=0.35)
        self.settle()
        self.finish()


# ---------------------------------------------------------------- S06: the rule
class S06Rule(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        th = ValueTracker(TH0)
        rect = cut_rect()
        Lone = tex("1", size=60).move_to(rect)
        lab = rect_labels(rect, r"\cosec\theta+\cot\theta", r"\cosec\theta-\cot\theta", size=40)
        small = lane_triangle()
        self.add(th, rect, Lone, lab, small)

        # the rectangle moves up so the rule can be written under it
        up = UP * S06_UP
        self.go(w("So cosec"), VGroup(rect, Lone, lab).animate.shift(up), rt=0.5)
        x0 = -6.3
        e1 = tex(r"(\cosec\theta+\cot\theta)", r"(\cosec\theta-\cot\theta)", "=1", size=42)
        e1.move_to([x0, -0.35, 0], aligned_edge=LEFT)
        self.go(self.now, FadeIn(e1), self.pose_anim(point=e1.get_right()), rt=0.4)
        e2 = tex(r"\cosec\theta-\cot\theta", "=", r"{1\over\cosec\theta+\cot\theta}", size=42)
        e2.move_to([x0, -1.35, 0], aligned_edge=LEFT)
        self.go(w("times cosec minus"), pulse(e1[1], 1.08), pulse(lab.ls, 1.1), rt=0.45)
        self.go(w("is always one."), pulse(e1[2], 1.25), FillPulse(rect, 0.1), rt=0.45)
        self.go(w("Each side"), FadeIn(e2), rt=0.5)
        e3 = tex(r"{1\over\cosec\theta-\cot\theta}", "=", r"\cosec\theta+\cot\theta", size=46)
        e3.move_to([x0 + 0.1, -2.45, 0], aligned_edge=LEFT)
        b3 = result_box(e3, buff=0.12)
        self.go(w("One over"), FadeIn(e3), rt=0.5)
        self.go(w("just cosec"), Create(b3), rt=0.4)
        ghost = tex(r"\times\,{\cosec\theta+\cot\theta\over\cosec\theta+\cot\theta}", size=34, color=GHOST)
        ghost.next_to(b3, RIGHT, buff=0.45)
        st = strike(ghost)
        self.go(w("No rationalising"), FadeIn(ghost), rt=0.3)
        self.go(self.now + 0.15, Create(st), rt=0.3)

        # At 90 degrees: cot 0, cosec 1, the unit square
        anchor = rect.get_corner(DL)     # (after the shift up)
        live = always_redraw(lambda: area_rect(th.get_value(), SQ_U).move_to(anchor, aligned_edge=DL))
        live_one = always_redraw(lambda: tex("1", size=60).move_to(live))
        live_tri = always_redraw(lambda: lane_triangle(min(th.get_value(), 89.0 * DEGREES)))
        meas = always_redraw(lambda: product_readout(csc(th.get_value()) + cot(th.get_value()),
                                                     csc(th.get_value()) - cot(th.get_value()), size=44,
                                                     center=(anchor[0] + 2.75, -0.65, 0)))
        self.snap(w("At ninety"), live, live_one, live_tri, remove=[rect, Lone, small])
        self.go(w("At ninety"), th.animate.set_value(90 * DEGREES), FadeOut(lab), FadeOut(ghost), FadeOut(st),
                FadeOut(VGroup(e1, e2)), FadeIn(meas), rt=1.0)
        meas.clear_updaters()
        v1 = tex(r"\cot 90^\circ=0", size=38, color=PURPLE).move_to([LANE_TRI_B[0] - 0.9, 2.1, 0])
        v2 = tex(r"\cosec 90^\circ=1", size=38, color=TEAL).next_to(v1, DOWN, buff=0.25, aligned_edge=LEFT)
        self.go(w("cot is zero"), FadeOut(live_tri), FadeIn(v1), rt=0.4)
        self.go(w("cosec is one"), FadeIn(v2), rt=0.4)
        side1 = VGroup(Brace(Square(SQ_U).move_to(anchor, aligned_edge=DL), DOWN, buff=0.1, color=CONTEXT),
                       tex("1", size=40, color=AMBER))
        side1[1].next_to(side1[0], DOWN, buff=0.1)
        self.go(w("unit square"), FillPulse(live, 0.1), FadeIn(side1), rt=0.5)
        self.retire_all()
        self.finish()
