"""Chapters 5-7: the rectangle, why the corner dies in the first derivative, and why it comes
back doubled in the second (1:14-2:26)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, FillPulse, pulse
from components import GrowRect, card_panel, check_mark, result_box, strike, box

EQ_X = 3.75          # centre of the lane derivation


class RectSet:
    """The S05-S07 rectangle with its labels, built identically by every chapter that holds it."""

    def __init__(self, grown=True, corner=1.0):
        G = self.G = GrowRect(d0=1.0 if grown else 0.0)
        if grown:
            for t in (G.a_f, G.a_g, G.a_c, G.a_out):
                t.set_value(1.0)
        G.c.set_value(corner)
        self.lab_f = tex(r"g\,\Delta f", size=36).move_to(G.strip_f_c())
        self.lab_g = tex(r"f\,\Delta g", size=36).move_to(G.strip_g_c())
        cpt = G.p(G.F + G.DF, G.G + G.DG)
        self.lab_c = tex(r"\Delta f\,\Delta g", size=36, color=RED_TXT).next_to(cpt, UR, 0.06)
        self.lab_c2 = tex(r"f'g'\,\Delta x^2", size=36, color=RED_TXT).next_to(cpt, UR, 0.06)
        self.bf, self.bf_l = G.brace_f()
        self.bg, self.bg_l = G.brace_g()
        self.bf_l2 = tex(r"f'\Delta x", size=38, color=TEAL).move_to(self.bf_l)
        self.bg_l2 = tex(r"g'\Delta x", size=38, color=AMBER).next_to(self.bg, LEFT, 0.08)

    def static(self):
        G = self.G
        return [G.base, G.f_edge, G.g_edge, G.f_lab, G.g_lab, G.fg]

    def held(self, slopes=False):
        """Everything on screen at the S05/S06 and S06/S07 handoffs."""
        G = self.G
        return self.static() + G.pieces() + [self.lab_f, self.lab_g, self.bf, self.bg] + \
            ([self.bf_l2, self.bg_l2] if slopes else [self.bf_l, self.bg_l])


def lane_eq():
    m = tex(r"\Delta(fg)", "=", r"g\,\Delta f", "+", r"f\,\Delta g", "+", r"\Delta f\,\Delta g", size=46)
    for i, col in ((2, TEAL), (4, AMBER), (6, RED)):
        m[i].set_color(col)
    m.move_to([EQ_X, 2.45, 0])
    return m


# ---------------------------------------------------------------- S05: a product is a rectangle
class S05Rect(Film):
    def construct(self):
        w = self.w
        R = RectSet(grown=False)
        G = R.G
        self.add(*G.trackers())
        self.guide_at(GUIDE_LANE)
        o = G.p(0, 0)
        self.go(w("A product"), GrowFromPoint(G.base, o), self.pose_anim(point=G.base.get_center()), rt=0.6)
        self.go(w("rectangle."), FadeIn(G.fg, scale=1.2), rt=0.35)
        self.go(w("Width f,"), Create(G.f_edge), FadeIn(G.f_lab), self.pose_anim(point=G.f_edge.get_center()), rt=0.4)
        self.go(w("height g."), Create(G.g_edge), FadeIn(G.g_lab), self.pose_anim(point=G.g_edge.get_center()), rt=0.4)
        step = tex(r"x \;\to\; x + \Delta x", size=40, color=PURPLE).move_to([EQ_X, 3.35, 0])
        self.go(w("Step x"), FadeIn(step, shift=RIGHT * 0.2), rt=0.4)
        self.add(*G.pieces())
        self.go(w("both sides"), G.d.animate.set_value(1.0), G.a_out.animate.set_value(1.0),
                self.pose_anim(point=G.p(G.F + G.DF, G.G + G.DG)), rt=0.9)

        eq = lane_eq()
        self.go(w("strip up"), G.a_f.animate.set_value(1.0), self.pose_anim(point=G.strip_f_c()), rt=0.45)
        self.go(w("g times the change"), FadeIn(R.lab_f), FadeIn(eq[0:2]), rt=0.35)
        self.go(w("change in f."), GrowFromCenter(R.bf), FadeIn(R.bf_l), TransformFromCopy(R.lab_f, eq[2]), rt=0.5)
        self.go(w("strip along"), G.a_g.animate.set_value(1.0), self.pose_anim(point=G.strip_g_c()), rt=0.45)
        self.go(w("f times the change"), FadeIn(R.lab_g), FadeIn(eq[3]), rt=0.35)
        self.go(w("change in g."), GrowFromCenter(R.bg), FadeIn(R.bg_l), TransformFromCopy(R.lab_g, eq[4]), rt=0.5)
        self.go(w("corner:"), G.a_c.animate.set_value(1.0), self.pose_anim(point=G.corner_c()), rt=0.4)
        self.go(w("the change in f,", after=88.0), FadeIn(R.lab_c), FadeIn(eq[5]), rt=0.35)
        self.go(w("times the change", after=89.0), TransformFromCopy(R.lab_c, eq[6]), rt=0.5)

        # callback: the integration by parts film
        card = card_panel(3.9, 2.05).move_to([EQ_X, 0.15, 0])
        ctitle = txt("Integration by Parts", 26, INK).move_to(card.get_top() + DOWN * 0.38)
        mo = card.get_center() + np.array([-0.75, -0.62, 0])
        mini = box(mo[0], mo[1], mo[0] + 1.3, mo[1] + 0.8, color=INK, width=2, fill=BG, fill_opacity=1, z=3)
        mini_s = VGroup(box(mo[0] + 1.3, mo[1], mo[0] + 1.62, mo[1] + 0.8, color=RED, width=0, fill=RED, fill_opacity=0.7, z=3),
                        box(mo[0], mo[1] + 0.8, mo[0] + 1.3, mo[1] + 1.04, color=CONTEXT, width=0, fill=CONTEXT, fill_opacity=0.5, z=3))
        mini_c = box(mo[0] + 1.3, mo[1] + 0.8, mo[0] + 1.62, mo[1] + 1.04, color=PURPLE, width=0, fill=PURPLE,
                     fill_opacity=0.85, z=3)
        cardg = VGroup(card, ctitle, mini, mini_s, mini_c)
        self.go(w("If you watched"), FadeIn(cardg, shift=UP * 0.15), self.pose_anim(point=card.get_bottom()), rt=0.45)
        self.go(w("this corner"), mini_c.animate.scale(0.02, about_point=mini_c.get_corner(DL)),
                FillPulse(G.corner, add=0.15), rt=0.6)
        link = tex(r"\frac{\Delta f\,\Delta g}{\Delta x}", "=", r"\frac{\Delta f}{\Delta x}\,\frac{\Delta g}{\Delta x}\,\Delta x",
                   size=42, color=RED_TXT).move_to([EQ_X, 0.35, 0])
        third = txt("the third term", 28, RED_TXT).next_to(link, DOWN, 0.25)
        self.go(w("Here's what"), FadeOut(cardg), FadeIn(link[0]), self.pose_anim(point=G.corner_c()), rt=0.45)
        self.go(w("actually is."), FadeIn(link[1:]), rt=0.4)
        self.go(w("It's the third"), FadeIn(third, shift=UP * 0.1), pulse(link, 1.06),
                FillPulse(G.corner, add=0.15), self.pose_anim(point=link.get_bottom()), rt=0.5)
        self.retire_all(keep=R.held() + [R.lab_c, eq])
        self.finish()


# ---------------------------------------------------------------- S06: the corner dies
class S06Dies(Film):
    def construct(self):
        w = self.w
        R = RectSet()
        G = R.G
        eq = lane_eq()
        self.add(*G.trackers())
        self.guide_at(GUIDE_LANE)
        self.add(*R.held(), R.lab_c, eq)

        l2 = tex(r"\Delta f \approx f'\,\Delta x", r",\qquad", r"\Delta g \approx g'\,\Delta x", size=40)
        l2[0].set_color(TEAL)
        l2[2].set_color(AMBER)
        l2.move_to([EQ_X, 1.4, 0])
        self.go(w("Each side"), FadeIn(l2[0]), FadeIn(l2[2]), self.pose_anim(point=l2.get_bottom()), rt=0.45)
        self.go(w("slope times the step."), FadeTransform(R.bf_l, R.bf_l2), FadeTransform(R.bg_l, R.bg_l2),
                pulse(l2, 1.06), rt=0.5)

        l3 = tex(r"\Delta(fg)", r"\approx", r"g f'\,\Delta x", "+", r"f g'\,\Delta x", "+", r"f'g'", r"\,\Delta x^2",
                 size=36)
        for i, col in ((2, TEAL), (4, AMBER), (6, RED), (7, PURPLE)):
            l3[i].set_color(col)
        l3.move_to([EQ_X - 0.2, 0.35, 0])
        self.go(w("So the corner"), FadeIn(l3[0:6]), self.pose_anim(point=G.corner_c()), rt=0.4)
        self.go(w("slope times slope,"), FadeTransform(R.lab_c, R.lab_c2), FadeIn(l3[6]), rt=0.45)
        self.go(w("step squared."), FadeIn(l3[7], shift=LEFT * 0.15), StrokePulse(l3[7], PURPLE, factor=2.4),
                self.pose_anim(point=l3[7].get_bottom()), rt=0.5)

        l4 = tex(r"\frac{\Delta(fg)}{\Delta x}", r"\approx", r"g f'", "+", r"f g'", "+", r"f'g'", r"\,\Delta x", size=42)
        for i, col in ((2, TEAL), (4, AMBER), (6, RED), (7, PURPLE)):
            l4[i].set_color(col)
        l4[0][-2:].set_color(PURPLE)                     # the step it divides by
        l4.move_to([EQ_X - 0.2, -0.9, 0])
        self.go(w("A derivative"), FadeIn(l4[0], shift=DOWN * 0.1), self.pose_anim(point=l4[0].get_bottom()), rt=0.4)
        self.go(w("once."), FadeIn(l4[1:], shift=DOWN * 0.15), StrokePulse(l4[0][-2:], PURPLE, factor=2.4),
                self.pose_anim(point=l4.get_bottom()), rt=0.5)
        self.go(w("The strips"), FillPulse(G.strip_f, add=0.3), FillPulse(G.strip_g, add=0.3),
                pulse(l4[2], 1.15), pulse(l4[4], 1.15), rt=0.6)
        ck1 = check_mark(l4[2].get_bottom() + DOWN * 0.3, size=0.3)
        ck2 = check_mark(l4[4].get_bottom() + DOWN * 0.3, size=0.3)
        self.go(w("survive.", after=109.5), Create(ck1), Create(ck2), rt=0.4)
        self.go(w("The corner keeps"), pulse(l4[6:8], 1.12), self.pose_anim(point=l4[7].get_bottom()), rt=0.45)
        self.go(w("one step,"), StrokePulse(l4[7], PURPLE, factor=2.5), rt=0.5)
        st = strike(l4[6:8], color=RED, width=5)
        zero = tex(r"\to 0", size=36, color=RED_TXT).next_to(l4[6:8], DOWN, 0.18)
        self.go(w("dies."), G.c.animate.set_value(0.0), FadeOut(R.lab_c2), Create(st), FadeIn(zero),
                self.pose_anim(point=G.p(G.F, G.G)), rt=0.8)
        self.go(w("Two strips"), FillPulse(G.strip_f, add=0.3), FillPulse(G.strip_g, add=0.3),
                self.pose_anim(point=G.p(G.F, G.G)), rt=0.6)
        self.go(w("side by side."), pulse(VGroup(R.lab_f, R.lab_g), 1.12), rt=0.45)
        res = tex(r"(fg)'", "=", r"f'g", "+", r"fg'", size=46)
        res[2].set_color(TEAL)
        res[4].set_color(AMBER)
        res.move_to([EQ_X - 0.6, -2.3, 0])
        rb = result_box(res)
        self.go(w("So the product"), FadeIn(res, shift=UP * 0.15), Create(rb), self.pose_anim(point=rb.get_right()), rt=0.5)
        self.go(w("adds."), pulse(res[3], 1.6), rt=0.45)
        self.retire_all(keep=R.held(slopes=True))
        self.finish()


# ---------------------------------------------------------------- S07: the corner in the second derivative
class S07Second(Film):
    def construct(self):
        w = self.w
        R = RectSet(corner=0.0)
        G = R.G
        self.add(*G.trackers())
        self.guide_at(GUIDE_LANE)
        self.add(*R.held(slopes=True))

        self.go(w("But the corner"), G.c.animate.set_value(1.0), self.pose_anim(point=G.corner_c()), rt=0.7)
        self.go(self.now, FadeIn(R.lab_c2), rt=0.3)
        l1 = tex(r"\text{corner}", r"\approx", r"f'g'", r"\,\Delta x^2", size=44)
        l1[0].set_color(RED_TXT)
        l1[2].set_color(RED)
        l1[3].set_color(PURPLE)
        l1.move_to([EQ_X, 2.4, 0])
        self.go(w("It's slope times"), FadeIn(l1[0:3]), rt=0.4)
        self.go(w("step squared.", after=122.0), FadeIn(l1[3]), StrokePulse(l1[3], PURPLE, factor=2.4), rt=0.5)
        l2 = tex(r"\frac{\text{corner}}{\Delta x^2}", r"\approx", r"f'g'", size=44)
        l2[0].set_color(RED_TXT)
        l2[2].set_color(RED)
        l2.move_to([EQ_X, 1.15, 0])
        self.go(w("second derivative divides"), FadeIn(l2[0]), self.pose_anim(point=l2.get_bottom()), rt=0.4)
        self.go(w("twice."), FadeIn(l2[1:], shift=LEFT * 0.15), rt=0.4)
        l3 = tex(r"(fg)''", "=", r"f''g", "+", r"2f'g'", "+", r"fg''", size=48)
        for i, col in ((2, TEAL), (4, RED), (6, AMBER)):
            l3[i].set_color(col)
        l3.move_to([EQ_X, -0.25, 0])
        self.go(w("So in the second"), FadeIn(l3), rt=0.45)
        rb = SurroundingRectangle(l3[4], color=RED, buff=0.06, corner_radius=0.08, stroke_width=4)
        self.go(w("survives."), Create(rb), pulse(l3[4], 1.15), self.pose_anim(point=rb.get_bottom()), rt=0.45)

        # the check on x^5 = x^2 * x^3 at x = 1
        rect_all = VGroup(*R.held(slopes=True), R.lab_c2)
        top = VGroup(l3, rb)
        self.go(w("Check it"), FadeOut(rect_all), FadeOut(VGroup(l1, l2)),
                top.animate.move_to([0, 2.45, 0]), rt=0.6)
        self.remove(*G.trackers())
        x5 = tex(r"(x^2\cdot x^3)''", "=", r"20x^3", "=", "20", r"\quad\text{at } x = 1", size=44)
        x5[4].set_color(INK)
        x5[5].set_color(CONTEXT)
        x5.move_to([0, 1.15, 0])
        U = 0.5
        X0, Y0, H = -5.0, -0.45, 0.8
        outline = box(X0, Y0, X0 + 20 * U, Y0 + H, color=INK, width=3, z=2)
        seg2 = box(X0, Y0, X0 + 2 * U, Y0 + H, color=TEAL, width=0, fill=TEAL, fill_opacity=0.75, z=1)
        seg6 = box(X0 + 14 * U, Y0, X0 + 20 * U, Y0 + H, color=AMBER, width=0, fill=AMBER, fill_opacity=0.75, z=1)
        seg12 = box(X0 + 2 * U, Y0, X0 + 14 * U, Y0 + H, color=RED, width=0, fill=RED, fill_opacity=0.75, z=1)
        n20 = tex("20", size=40).next_to(outline, RIGHT, 0.25)
        self.go(w("Its second"), FadeIn(x5[0:3]), rt=0.4)
        self.go(w("twenty."), FadeIn(x5[3:]), Create(outline), FadeIn(n20), self.pose_anim(point=outline.get_right()), rt=0.5)
        lb2 = tex(r"f''g = 2", size=36, color=TEAL).next_to(seg2, DOWN, 0.25).align_to(seg2, LEFT)
        lb6 = tex(r"fg'' = 6", size=36, color=AMBER).next_to(seg6, DOWN, 0.25).align_to(seg6, RIGHT)
        lb12 = tex(r"2f'g' = 12", size=40, color=RED_TXT).next_to(seg12, DOWN, 0.25)
        self.go(w("curving of x squared"), self.pose_anim(point=seg2.get_bottom()), rt=0.3)
        self.go(w("gives two."), GrowFromEdge(seg2, LEFT), FadeIn(lb2), rt=0.45)
        self.go(w("curving of x cubed"), self.pose_anim(point=seg6.get_bottom()), rt=0.3)
        self.go(w("gives six."), GrowFromEdge(seg6, RIGHT), FadeIn(lb6), rt=0.45)
        self.go(w("other twelve"), GrowFromEdge(seg12, LEFT), self.pose_anim(point=seg12.get_bottom()), rt=0.6)
        self.go(w("corner:", after=139.0), FadeIn(lb12), pulse(l3[4], 1.15), rt=0.4)
        tw = tex("=", "2", r"\times", r"(2 \times 3)", size=40, color=RED_TXT).next_to(lb12, DOWN, 0.25)
        self.go(w("two times three,"), FadeIn(tw[2:]), FadeIn(tw[0]), rt=0.4)
        self.go(w("counted twice."), FadeIn(tw[1], scale=1.5), rt=0.4)
        wr = txt("the wrong answer, doubled", 28, RED_TXT).next_to(tw, DOWN, 0.2)
        self.go(w("The wrong answer,", after=142.0), FadeIn(wr, shift=UP * 0.1), pulse(tw[3], 1.15),
                self.pose_anim(point=tw.get_right()), rt=0.4)
        self.go(w("doubled.", after=144.0), pulse(tw[1], 1.5), FillPulse(seg12, add=0.25), rt=0.5)
        self.retire_all()
        self.finish()
