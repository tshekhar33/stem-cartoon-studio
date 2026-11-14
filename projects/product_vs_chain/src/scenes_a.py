"""Chapters 1-4: the third term, the check at x = 1, the shrinking step, and the thesis
(0:00-1:14)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, FillPulse, pulse
from components import (identity, id_columns, table_row, step_head, rule_line, ROW_Y, check_mark,
                        result_box, empty_slot, strike)

LAB_Y = 1.25


def s01_labels(m):
    """What each term of the exact change is, under the identity (S01 end = S02 start)."""
    l1 = txt("slope of f", 26, TEAL).move_to([m.t1[1:].get_center()[0], LAB_Y, 0])
    l2 = txt("slope of g", 26, AMBER).move_to([m.t2[1:].get_center()[0], LAB_Y, 0])
    l3 = VGroup(txt("slope × slope ×", 26, RED_TXT), txt("step", 26, PURPLE)).arrange(RIGHT, buff=0.1)
    l3.move_to([VGroup(m.t3, m.dx).get_center()[0], LAB_Y, 0])
    tag = txt("exact, no limit yet", 26, CONTEXT).move_to([m.lhs.get_center()[0], LAB_Y, 0])
    return l1, l2, l3, tag


def third_box(m):
    g = VGroup(m.t3, m.dx)
    return RoundedRectangle(width=g.width + 0.16, height=g.height + 0.26, corner_radius=0.1,
                            stroke_color=RED, stroke_width=4).move_to(g)


def third_tag(m, box):
    return txt("multiplying the derivatives", 28, RED_TXT).next_to(box, UP, 0.14)


def chip():
    c = tex(r"f = x^2", r",\quad g = x^3", r",\quad \text{at } x = 1", r"\quad (f = g = 1)", size=36,
            color=INK)
    c[3].set_color(CONTEXT)
    c.move_to([ID_X_CHIP, 1.12, 0])
    return c


ID_X_CHIP = 0.6


# ---------------------------------------------------------------- S01: the third term
class S01Third(Film):
    def construct(self):
        w = self.w
        fam = tex(r"(fg)'", "=", r"f'g", "+", r"fg'", size=100)
        fam[2].set_color(TEAL)
        fam[4].set_color(AMBER)
        third = tex(r"+\,f'g'", size=100, color=RED)
        VGroup(fam, third).arrange(RIGHT, buff=0.3).move_to([-0.3, 0.55, 0])
        fam_at = fam.get_center()
        fam.move_to([0, 0.55, 0])
        slot = empty_slot(third.width + 0.35, third.height + 0.45).move_to(third)
        self.guide_at(GUIDE_LANE)
        self.add(fam)                                   # the real maths from frame 0
        self.go(w("product"), fam.animate.move_to(fam_at), Create(slot), self.pose_anim(point=slot.get_bottom()),
                rt=0.6)
        self.go(w("third"), FadeIn(third, shift=LEFT * 0.3, scale=1.15), FadeOut(slot, scale=1.1), rt=0.4)
        self.go(w("term,") + 0.1, pulse(third, 1.1), rt=0.4)
        self.go(w("throws"), third.animate.rotate(-14 * DEGREES).shift(RIGHT * 2.4 + UP * 1.9).scale(0.75)
                .set_opacity(0), self.pose_anim(point=third.get_corner(UR) + RIGHT), rt=0.7)
        self.remove(third)

        # the exact change, before any limit
        m = identity()
        l1, l2, l3, tag = s01_labels(m)
        self.go(w("Here's"), FadeOut(fam, shift=UP * 0.6), self.pose_anim(), rt=0.4)
        self.go(w("exact"), FadeIn(m.lhs, shift=RIGHT * 0.15), FadeIn(m.eq), rt=0.4)
        self.go(w("f times g,", after=7.0), pulse(m.lhs, 1.1), self.pose_anim(point=m.lhs.get_bottom()), rt=0.4)
        self.go(w("before any"), FadeIn(tag, shift=UP * 0.1), rt=0.35)
        self.go(w("g times the slope"), Write(m.t1), self.pose_anim(point=m.t1.get_bottom()), rt=0.6)
        self.go(w("slope of f."), FadeIn(l1, shift=UP * 0.1), rt=0.35)
        self.go(w("Plus f times"), FadeIn(m.p1), rt=0.25)
        self.go(w("f times the slope", after=12.0), Write(m.t2), self.pose_anim(point=m.t2.get_bottom()), rt=0.6)
        self.go(w("slope of g."), FadeIn(l2, shift=UP * 0.1), rt=0.35)
        self.go(w("Plus the two"), FadeIn(m.p2), rt=0.25)
        self.go(w("two slopes"), Write(m.t3), self.pose_anim(point=m.t3.get_bottom()), rt=0.6)
        self.go(w("multiplied together,"), FadeIn(l3[0], shift=UP * 0.1), rt=0.35)
        self.go(w("times the step."), FadeIn(m.dx, shift=LEFT * 0.15), FadeIn(l3[1], shift=UP * 0.1),
                self.pose_anim(point=m.dx.get_bottom()), rt=0.4)
        self.go(w("step.", after=16.0), StrokePulse(m.dx, PURPLE, factor=2.5), rt=0.5)
        self.settle()
        self.finish()


# ---------------------------------------------------------------- S02: the check at x = 1
class S02Check(Film):
    def construct(self):
        w = self.w
        m = identity()
        l1, l2, l3, tag = s01_labels(m)
        self.guide_at(GUIDE_LANE)
        self.add(m, l1, l2, l3, tag)
        bx = third_box(m)
        ttag = third_tag(m, bx)
        self.go(w("That third"), Create(bx), self.pose_anim(point=bx.get_bottom()), rt=0.4)
        self.go(w("never"), StrokePulse(bx, RED, factor=2.0), self.pose_anim(point=ttag.get_bottom()), rt=0.6)
        self.go(w("multiplying"), FadeIn(ttag, shift=DOWN * 0.1), rt=0.4)
        self.go(w("It's really"), pulse(VGroup(m.t3, m.dx), 1.1), StrokePulse(bx, RED), rt=0.5)

        c = chip()
        self.go(w("Take x"), FadeOut(VGroup(l1, l2, l3, tag)), FadeIn(c[0]), self.pose_anim(), rt=0.35)
        self.go(w("x cubed,"), FadeIn(c[1]), rt=0.3)
        self.go(w("at x equals"), FadeIn(c[2]), rt=0.3)
        self.go(w("one,", after=27.5), FadeIn(c[3]), rt=0.3)
        sh, rl = step_head(m), rule_line(m)
        r0 = table_row(m, 0)
        self.go(w("step of"), FadeIn(sh), Create(rl), self.pose_anim(point=sh.get_bottom()), rt=0.4)
        self.go(w("tenth."), FadeIn(r0.step, scale=1.2), rt=0.35)
        self.go(w("two point one"), FadeIn(r0.c1, shift=DOWN * 0.15), self.pose_anim(point=r0.c1.get_bottom()), rt=0.35)
        self.go(w("three point three"), FadeIn(r0.c2, shift=DOWN * 0.15), self.pose_anim(point=r0.c2.get_bottom()), rt=0.35)
        self.go(w("about point seven"), FadeIn(r0.c3, shift=DOWN * 0.15), self.pose_anim(point=r0.c3.get_bottom()), rt=0.35)
        self.go(w("Together,"), TransformFromCopy(VGroup(r0.c1, r0.c2, r0.c3), r0.total),
                self.pose_anim(point=r0.total.get_bottom()), rt=0.6)
        self.go(w("six point one"), pulse(r0.total, 1.15), rt=0.4)

        true = tex(r"\text{true slope: }", r"\frac{1.1^5 - 1^5}{0.1}", "=", "6.1051", size=40)
        true[0].set_color(CONTEXT)
        true.move_to([-1.3, -0.75, 0])
        ck = check_mark(true.get_right() + RIGHT * 0.45, size=0.42)
        self.go(w("Exactly"), FadeIn(true[0]), rt=0.3)
        self.go(w("true slope"), FadeIn(true[1:], shift=UP * 0.1), self.pose_anim(point=true.get_bottom()), rt=0.45)
        self.go(w("across that"), Create(ck), true[3].animate.set_color(ACTIVE),
                r0.total.animate.set_color(ACTIVE), rt=0.4)
        self.go(self.now + 0.2, r0.total.animate.set_color(INK), rt=0.3)
        self.retire_all(keep=[m, c, sh, rl, r0, bx, ttag])
        self.finish()


# ---------------------------------------------------------------- S03: shrink the step
class S03Shrink(Film):
    def construct(self):
        w = self.w
        m = identity()
        c = chip()
        sh, rl = step_head(m), rule_line(m)
        r0 = table_row(m, 0)
        bx = third_box(m)
        ttag = third_tag(m, bx)
        self.guide_at(GUIDE_LANE)
        self.add(m, c, sh, rl, r0, bx, ttag)
        r1, r2, r3 = (table_row(m, i) for i in (1, 2, 3))

        self.go(w("Now shrink"), self.pose_anim(point=sh.get_bottom()), rt=0.3)
        self.go(w("hundredth."), FadeIn(r1.step, scale=1.2), rt=0.35)
        self.go(w("first two"), FadeIn(r1.c1, shift=DOWN * 0.15), self.pose_anim(point=r1.c1.get_bottom()), rt=0.35)
        self.go(w("settle"), FadeIn(r1.c2, shift=DOWN * 0.15), rt=0.35)
        self.go(w("third falls"), FadeIn(r1.c3, shift=DOWN * 0.3), self.pose_anim(point=r1.c3.get_bottom()), rt=0.45)
        self.go(w("point oh six"), pulse(r1.c3, 1.15), rt=0.35)
        self.go(self.now + 0.1, FadeIn(r1.total), rt=0.35)

        self.go(w("Shrink again,"), FadeIn(r2.step, scale=1.2), FadeIn(r2.c1, shift=DOWN * 0.15),
                FadeIn(r2.c2, shift=DOWN * 0.15), self.pose_anim(point=r2.c2.get_bottom()), rt=0.4)
        self.go(w("falls", after=49.0), FadeIn(r2.c3, shift=DOWN * 0.3), self.pose_anim(point=r2.c3.get_bottom()), rt=0.3)
        cols = id_columns(m)
        ten = tex(r"\div 10", size=30, color=RED_TXT).move_to([cols["t3"] + 1.35, (ROW_Y[1] + ROW_Y[2]) / 2, 0])
        arr = Arrow([cols["t3"] + 0.75, ROW_Y[1] - 0.05, 0], [cols["t3"] + 0.75, ROW_Y[2] + 0.05, 0], buff=0,
                    color=RED_TXT, stroke_width=3, tip_length=0.14)
        self.go(w("ten times"), GrowArrow(arr), FadeIn(ten), rt=0.35)
        self.go(w("more."), FadeIn(r2.total), rt=0.35)

        self.go(w("Two plus three"), FadeIn(r3.step, scale=1.2), FadeIn(r3.c1, shift=DOWN * 0.15),
                self.pose_anim(point=r3.c1.get_bottom()), rt=0.3)
        self.go(w("three is"), FadeIn(r3.c2, shift=DOWN * 0.15), FadeIn(r3.c3, shift=DOWN * 0.15), rt=0.3)
        self.go(w("five,", after=52.0), FadeIn(r3.total, scale=1.3), self.pose_anim(point=r3.total.get_bottom()), rt=0.35)
        g5 = result_box(r3.total, buff=0.15)
        pr = txt("the product rule", 26, ACTIVE).next_to(g5, DOWN, 0.12)
        self.go(w("product rule's"), Create(g5), FadeIn(pr, shift=UP * 0.1), r3.total.animate.set_color(ACTIVE), rt=0.4)

        # what is multiplied inside the third term
        up = (ROW_Y[0] - ROW_Y[3]) * UP
        self.go(w("And look"), FadeOut(VGroup(r0, r1, r2, ten, arr, c)),
                VGroup(r3, g5, pr).animate.shift(up), rt=0.5)
        self.go(w("multiplied", after=55.0), pulse(m.t3, 1.12), self.pose_anim(point=m.t3.get_bottom()), rt=0.5)
        ca = tex(r"f'g'", "=", "2", r"\times", "3", "=", "6", r"\times", r"\Delta x", r"\to 0", size=64)
        for i, col in ((0, RED), (2, TEAL), (4, AMBER), (6, RED), (8, PURPLE), (9, PURPLE)):
            ca[i].set_color(col)
        ca.move_to([0.9, -1.25, 0])
        self.go(w("two times"), TransformFromCopy(m.t3[:5], ca[2]), rt=0.3)
        self.go(w("times three."), FadeIn(ca[3]), TransformFromCopy(m.t3[5:10], ca[4]), rt=0.45)
        self.go(w("Six.", after=59.0), FadeIn(ca[5]), FadeIn(ca[6], scale=1.4), self.pose_anim(point=ca[6].get_bottom()), rt=0.4)
        lab = txt("the wrong answer", 30, RED_TXT).next_to(ca[0:7], DOWN, 0.3)
        self.go(w("The wrong answer."), FadeIn(ca[:2], shift=RIGHT * 0.2), FadeIn(lab, shift=UP * 0.1), rt=0.4)
        lab2 = txt("never wrong", 30, INK).move_to(lab)
        self.go(w("never wrong."), FadeTransform(lab, lab2), rt=0.4)
        self.go(w("multiplied by a step"), FadeIn(ca[7]), FadeIn(ca[8], shift=LEFT * 0.2),
                self.pose_anim(point=ca[8].get_bottom()), rt=0.4)
        self.go(w("vanishes."), FadeIn(ca[9], shift=LEFT * 0.2), StrokePulse(ca[8], PURPLE, factor=2.4),
                pulse(m.dx, 1.25), rt=0.5)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S04: the thesis
class S04Thesis(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        P = tex(r"\frac{\Delta(fg)}{\Delta x}", "=", r"g\,\frac{\Delta f}{\Delta x}", "+",
                r"f\,\frac{\Delta g}{\Delta x}", "+", r"\frac{\Delta f}{\Delta x}\frac{\Delta g}{\Delta x}\Delta x",
                size=50)
        for i, col in ((2, TEAL), (4, AMBER), (5, RED), (6, RED)):
            P[i].set_color(col)
        P.move_to([0.9, 1.45, 0])
        C = tex(r"\frac{\Delta y}{\Delta x}", "=", r"\frac{\Delta y}{\Delta u}", r"\cdot", r"\frac{\Delta u}{\Delta x}",
                size=50)
        C[2].set_color(AMBER)
        C[4].set_color(TEAL)
        C.move_to([0, -0.85, 0])
        C.align_to(P, LEFT)
        pl = txt("product", 30, CONTEXT).next_to(P, LEFT, 0.6)
        cl = txt("chain", 30, CONTEXT).next_to(C, LEFT, 0.6).align_to(pl, LEFT)
        slot = empty_slot(P[6].width + 0.3, 1.15).move_to([P[6].get_center()[0], C.get_center()[1], 0])
        plus = tex("+", size=50, color=RED).move_to([P[5].get_center()[0], C.get_center()[1], 0])
        none = txt("nothing", 26, RED_TXT).move_to(slot)

        self.go(self.START + 0.1, FadeIn(pl), FadeIn(P), rt=0.4)
        self.go(w("chain rule"), FadeIn(cl), FadeIn(C, shift=UP * 0.1), self.pose_anim(point=C.get_bottom()), rt=0.45)
        self.go(w("no third"), Create(slot), FadeIn(plus), self.pose_anim(point=slot.get_bottom()), rt=0.5)
        self.go(w("Nothing to"), FadeIn(none), rt=0.35)
        self.go(w("throw away."), pulse(VGroup(slot, none), 1.08), rt=0.4)
        bx = SurroundingRectangle(P[5:7], color=RED, buff=0.1, corner_radius=0.1, stroke_width=4)
        self.go(w("real difference"), Create(bx), self.pose_anim(point=bx.get_bottom()), rt=0.45)
        self.go(w("two rules,"), pulse(P[6], 1.1), StrokePulse(bx, RED), rt=0.45)
        self.go(w("one picture"), pulse(P[6], 1.08), rt=0.4)
        self.retire_all()
        self.finish()
