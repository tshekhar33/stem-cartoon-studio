"""Chapters 7-11: the question students search for, board 2016, the sec / tan twin and board 2015,
board 2019 and the trick it renames (1:47-3:53)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, FillPulse, pulse
from components import (TH0, csc, cot, sec, tan, triangle, theta_label, side_labels, area_rect, rect_labels,
                        rule_rect, land_box, board_card, place_card, frac, row, check_mark, strike, result_box,
                        chip)


def at(g, x, y):
    """Place a row (built on the axis y = 0) with its left edge at x and its axis at y."""
    return g.shift(np.array([x - g.get_left()[0], y, 0]))


def hi(m, color=AMBER, buff=0.07):
    """Soft highlight behind part of a formula."""
    r = SurroundingRectangle(m, buff=buff, corner_radius=0.06, stroke_width=0, fill_color=color, fill_opacity=0.28)
    r.set_z_index(-1)
    return r


def search_bar(text, y=1.6, width=8.6):
    box = RoundedRectangle(width=width, height=0.78, corner_radius=0.39, stroke_color=CONTEXT, stroke_width=2.5,
                           fill_color=PAPER, fill_opacity=1).move_to([0, y, 0])
    lens = VGroup(Circle(radius=0.13, stroke_color=CONTEXT, stroke_width=3),
                  Line(ORIGIN, DR * 0.12, stroke_color=CONTEXT, stroke_width=3).shift(DR * 0.12))
    lens.move_to(box.get_left() + RIGHT * 0.45)
    t = txt(text, 28, INK, font=MONO).next_to(lens, RIGHT, buff=0.3)
    g = VGroup(box, lens, t)
    g.box, g.text = box, t
    return g


# ---------------------------------------------------------------- S07: the question students search for
class S07Searched(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        card = rule_rect()
        self.go(self.START + 0.1, FadeIn(card), rt=0.4)

        sb = search_bar("1/cosec theta-cot theta-1/sin theta")
        self.go(w("search"), FadeIn(sb.box), FadeIn(sb[1]), rt=0.3)
        self.go(self.now, AddTextLetterByLetter(sb.text), rt=1.0)
        q = row(frac("1", r"\cosec\theta-\cot\theta"), "-", frac("1", r"\sin\theta"), "=",
                frac("1", r"\sin\theta"), "-", frac("1", r"\cosec\theta+\cot\theta"), size=46)
        at(q, -q.width / 2, 1.55)
        tag = txt("Prove", 28, CONTEXT, weight=MEDIUM).next_to(q, LEFT, buff=0.3)
        self.go(w("Prove that"), FadeOut(sb, shift=UP * 0.3), FadeIn(q), FadeIn(tag), rt=0.6)
        band = self.read_along(q, self.now, w("plus cot.", after=w("Prove that"), end=True))

        # Flip with the rectangle
        L1 = row("\\text{LHS}", "=", r"(\cosec\theta+\cot\theta)", "-", frac("1", r"\sin\theta", size=46), size=46)
        at(L1, -5.6, 0.0)
        # one over the short side is the long side: the long side's label comes straight off the rectangle
        hq = land_box(q.items[0])
        fq = card.rect.copy().set_z_index(-1)     # flies under the formula, so the text stays on top
        self.go(w("Flip"), FadeOut(band), Transform(fq, hq, path_arc=-0.8), pulse(card.ls, 1.2), rt=0.55)
        self.go(self.now, FadeIn(L1.items[0]), FadeIn(L1.items[1]), TransformFromCopy(card.ll, L1.items[2], path_arc=0.6),
                self.pose_anim(point=L1.items[2].get_top()), rt=0.5)
        self.go(w("and one over sine"), FadeIn(L1.items[3]), TransformFromCopy(q.items[2], L1.items[4]), rt=0.5)
        c1 = tex(r"\cosec\theta", size=46).move_to(L1.items[4])
        self.go(w("is cosec."), Transform(L1.items[4], c1), rt=0.4)
        r1 = row("=", r"\cot\theta", size=46)
        at(r1, L1.get_right()[0] + 0.2, 0.0)
        self.go(w("The left side"), pulse(L1.items[2], 1.06), rt=0.4)
        self.go(w("Cot.", after=w("The left side")), FadeIn(r1), rt=0.4)

        R1 = row("\\text{RHS}", "=", r"\cosec\theta", "-", r"(\cosec\theta-\cot\theta)", "=", r"\cot\theta", size=46)
        at(R1, -5.6, -1.5)
        hq2 = land_box(q.items[6])
        fq2 = card.rect.copy().set_z_index(-1)
        self.go(w("The right side"), FadeIn(VGroup(*R1.items[:3])), FadeOut(fq), Transform(fq2, hq2, path_arc=0.8),
                rt=0.45)
        self.go(w("take away cosec minus"), FadeIn(R1.items[3]), TransformFromCopy(card.ls, R1.items[4], path_arc=0.6),
                rt=0.6)
        self.go(w("Also cot."), FadeIn(VGroup(*R1.items[5:])), rt=0.4)
        b1, b2 = result_box(r1.items[1], buff=0.1), result_box(R1.items[6], buff=0.1)
        ck = check_mark(R1.get_right() + RIGHT * 0.55, size=0.45)
        self.go(w("Done."), Create(b1), Create(b2), Create(ck), self.pose_anim(point=ck.get_center()), rt=0.4)
        self.retire_all(rt=0.25, keep=(card,))
        self.finish()


# ---------------------------------------------------------------- S08: board 2016
class S08Board2016(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        card = rule_rect()
        self.add(card)
        q = board_card("CBSE 2016", r"\text{If }\cosec\theta+\cot\theta=p,\ \text{ prove }\cos\theta=\frac{p^2-1}{p^2+1}",
                       size=40, prefix=None, width=9.4, y=2.35)
        place_card(q, 3.05)
        t_q = w("If cosec theta")
        self.ask(q, q.q, w("Board"), t_q, w("plus one.", after=t_q, end=True), w("The long side"))

        rc = np.array([-4.55, 0.9, 0])
        r = area_rect(TH0, 1.55, rc)
        one = tex("1", size=40).move_to(r)
        lp = rect_labels(r, "p", r"\tfrac1p", size=44, long_color=INK)
        # the rule's rectangle comes down off its dock and its long side is renamed p
        self.go(w("The long side"), TransformFromCopy(card.rect, r), TransformFromCopy(card.one, one),
                TransformFromCopy(card.lab.bl, lp.bl), TransformFromCopy(card.ll, lp.ll), rt=0.7)
        self.go(w("The area is one"), FillPulse(r, 0.12), pulse(one, 1.3), rt=0.4)
        self.go(w("short side is"), TransformFromCopy(card.lab.bs, lp.bs), TransformFromCopy(card.ls, lp.ls), rt=0.5)

        x0 = -1.75
        e1 = at(row(r"\cosec\theta+\cot\theta", "=", "p", size=42), x0, 1.15)
        e2 = at(row(r"\cosec\theta-\cot\theta", "=", frac("1", "p", size=42), size=42), x0, 0.25)
        self.go(self.now + 0.05, FadeIn(e1), FadeIn(e2), self.pose_anim(point=e2.get_right()), rt=0.45)
        e3 = at(row(r"\cosec\theta", "=", r"\tfrac12\left(p+\tfrac1p\right)", size=42), x0, -0.75)
        e3.items[0].set_color(TEAL)
        self.go(w("Add the sides"), FadeIn(e3.items[0]), rt=0.4)
        self.go(w("Cosec is half"), FadeIn(VGroup(*e3.items[1:])), rt=0.45)
        self.go(w("p plus one over p."), pulse(lp.ll, 1.2), pulse(lp.ls, 1.2), rt=0.45)
        e4 = at(row(r"\cot\theta", "=", r"\tfrac12\left(p-\tfrac1p\right)", size=42), x0, -1.6)
        e4.items[0].set_color(PURPLE)
        self.go(w("Subtract them"), FadeIn(e4.items[0]), rt=0.4)
        self.go(w("cot is half"), FadeIn(VGroup(*e4.items[1:])), rt=0.45)
        self.go(w("p minus one over p."), pulse(lp.ll, 1.2), pulse(lp.ls, 1.2), rt=0.45)

        # In our triangle: cos θ = cot θ / cosec θ
        t = triangle(TH0, np.array([-3.35, -2.55, 0]), 1.45, unit_w=7, side_w=5)
        tl = side_labels(t, size=32)
        tt = theta_label(t, size=30)
        self.go(w("In our triangle"), FadeIn(VGroup(t, tl, tt)), VGroup(e1, e2).animate.set_color(GHOST),
                self.pose_anim(point=t.get_right()), rt=0.5)
        e5 = at(row(r"\cos\theta", "=", frac(r"\cot\theta", r"\cosec\theta", size=42), size=42), x0, -2.55)
        e5.items[2].num.set_color(PURPLE)
        e5.items[2].den.set_color(TEAL)
        self.go(w("cos theta is adjacent"), FadeIn(VGroup(*e5.items[:2])), StrokePulse(t.leg, PURPLE),
                StrokePulse(t.hyp, TEAL), rt=0.5)
        self.go(w("cot over cosec"), FadeIn(e5.items[2]), rt=0.45)
        f1 = frac(r"p-\tfrac1p", r"p+\tfrac1p", size=42)
        e6 = row("=", f1, size=42)
        at(e6, e5.get_right()[0] + 0.2, -2.55)
        self.go(w("halves cancel"), FadeIn(e6), rt=0.5)
        f2 = frac(r"p^2-1", r"p^2+1", size=42)
        e7 = row("=", f2, size=42)
        at(e7, e6.get_right()[0] + 0.2, -2.55)
        self.go(w("Multiply top"), FadeIn(e7), rt=0.5)
        bx = result_box(e7, buff=0.1)
        ck = check_mark(bx.get_right() + RIGHT * 0.4, size=0.42)
        self.go(w("you get"), Create(bx), Create(ck), self.pose_anim(point=bx.get_top()), rt=0.35)
        self.go(w("p squared minus one,", after=w("you get")), pulse(f2, 1.12), pulse(q, 1.04), rt=0.5)
        self.retire_all(keep=(card,))
        self.finish()


# ---------------------------------------------------------------- S09: the twin, and board 2015
class S09Twin(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        card = rule_rect()
        self.add(card)
        B = np.array([-2.6, -1.9, 0])
        u = 2.35
        t0 = triangle(TH0, B, u)
        l0 = side_labels(t0, size=40)
        th0 = theta_label(t0, size=40)
        self.go(w("twin"), FadeIn(VGroup(t0, l0, th0)), rt=0.5)
        t1 = triangle(TH0, B, u, base_one=True)
        l1 = side_labels(t1, hyp=r"\sec\theta", leg=r"\tan\theta", size=40)
        th1 = theta_label(t1, size=40)
        self.go(w("Make the side next"), Transform(t0, t1), FadeOut(l0), Transform(th0, th1), rt=0.8)
        self.go(w("one instead."), FadeIn(l1.unit, scale=1.3), rt=0.35)
        self.go(w("hypotenuse is sec"), FadeIn(l1.hyp), StrokePulse(t0.hyp, TEAL), rt=0.45)
        self.go(w("is tan theta."), FadeIn(l1.leg), StrokePulse(t0.leg, PURPLE), rt=0.45)

        rc = np.array([2.05, 0.55, 0])
        r = area_rect(TH0, 1.45, rc, base_one=True)
        one = tex("1", size=40).move_to(r)
        lab = rect_labels(r, r"\sec\theta+\tan\theta", r"\sec\theta-\tan\theta", size=36)
        self.go(w("Same cut"), FadeIn(r), FadeIn(one), FadeIn(lab), self.pose_anim(point=r.get_bottom()), rt=0.6)
        eq = tex(r"(\sec\theta+\tan\theta)", r"(\sec\theta-\tan\theta)", "=1", size=44).move_to([2.6, -0.85, 0])
        self.go(w("sec plus tan,"), pulse(lab.ll, 1.12), rt=0.4)
        self.go(w("times sec minus"), pulse(lab.ls, 1.12), rt=0.4)
        self.go(w("is one."), FadeIn(eq), FillPulse(r, 0.1), rt=0.45)
        card2 = rule_rect("sec")

        q = board_card("CBSE 2015", r"\text{If }\sec\theta+\tan\theta=p,\ \text{ show }\sec\theta-\tan\theta=\frac1p",
                       size=40, prefix=None, width=8.4, y=2.45)
        place_card(q, 2.95)
        self.go(w("Board, twenty fifteen"), FadeIn(q, shift=DOWN * 0.15), FillPulse(r, 0.1), rt=0.45)
        t_q = w("if sec theta")
        self.go(w("fifteen:"), pulse(q.chip, 1.18), rt=0.4)
        band = self.read_along(q.q, t_q, w("one over p.", after=t_q, end=True))
        lp = tex("p", size=46).move_to(lab.ll)
        lq = tex(r"\frac1p", size=46).next_to(lab.bs, RIGHT, buff=0.12)
        self.go(w("That's the whole"), FadeOut(band), FadeTransform(lab.ll, lp), rt=0.45)
        ck = check_mark(lq.get_right() + RIGHT * 0.45, size=0.45)
        self.go(w("The other side"), FadeTransform(lab.ls, lq), Create(ck), StrokePulse(lab.bs, ACTIVE), rt=0.55)
        # the twin docks: it takes the cosec rectangle's place as the rule for the next questions
        self.go(self.END - 1.3, FadeOut(card),
                ReplacementTransform(VGroup(r, one, VGroup(lab.bl, lp, lab.bs, lq)), card2), rt=0.6)
        self.retire_all(keep=(card2,))
        self.finish()


# ---------------------------------------------------------------- S10: board 2019
class S10Board2019(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        card2 = rule_rect("sec")
        self.add(card2)
        stmt = row(frac(r"\sin A-\cos A+1", r"\sin A+\cos A-1", size=38), "=", frac("1", r"\sec A-\tan A", size=38),
                   size=38)
        q = board_card("CBSE 2019", r"\phantom{x}", size=38, prefix=None, width=9.0, y=2.6)
        tagw = q.chip
        stmt_g = VGroup(tagw.copy(), stmt).arrange(RIGHT, buff=0.3)
        box = SurroundingRectangle(stmt_g, buff=0.18, corner_radius=0.14, stroke_color=CONTEXT, stroke_width=2,
                                   fill_color=PANEL, fill_opacity=1)
        qcard = place_card(VGroup(box, stmt_g), 2.85)
        t_q = w("Prove that")
        self.ask(qcard, stmt, w("Board, twenty nineteen"), t_q, w("tan A.", after=t_q, end=True), w("Divide"))

        x0 = -5.9
        d1 = chip(r"÷ cos A", CONTEXT, 24).move_to([x0 + 0.7, 1.15, 0])
        self.go(w("Divide"), FadeIn(d1, scale=0.8), self.pose_anim(point=d1.get_right()), rt=0.4)
        n1 = frac([r"\tan A", "-", "1", "+", r"\sec A"], [r"\tan A", "+", "1", "-", r"\sec A"], size=42)
        L1 = at(row("=", n1, size=42), x0 + 1.6, 1.15)
        self.go(w("The top is"), FadeIn(L1.items[0]), FadeIn(n1.num), FadeIn(n1.bar), rt=0.45)
        t_b = w("The bottom is")
        bt = self.read_along(n1.num, self.now, t_b - 0.1, opacity=0.2)
        self.go(t_b, FadeIn(n1.den), FadeOut(bt), rt=0.45)
        bb = self.read_along(n1.den, self.now, w("Here's the move") - 0.1, opacity=0.2)
        self.go(w("Here's the move"), FadeOut(bb), self.pose_anim(point=n1.num[2].get_top()), rt=0.45)
        # the rectangle leaves its dock and lands on the 1, then unfolds into its two sides
        t_w = w("Write it as")
        fly = card2.rect.copy().set_z_index(-1)
        h1 = land_box(n1.num[2])
        self.go(w("That one on top"), Transform(fly, h1, path_arc=-1.0), pulse(n1.num[2], 1.4),
                FillPulse(card2.rect, 0.1), self.pose_anim(point=n1.num[2].get_top()),
                rt=min(0.8, t_w - w("That one on top") - 0.05))

        n2 = frac([r"(\sec A+\tan A)", "-", r"(\sec A+\tan A)", r"(\sec A-\tan A)"],
                  [r"\tan A", "+", "1", "-", r"\sec A"], size=40)
        L2 = at(row("=", n2, size=40), x0 + 1.6, -0.35)
        h2 = land_box(VGroup(n2.num[2], n2.num[3]))
        self.go(t_w, FadeIn(L2.items[0]), FadeIn(n2.num[0]), FadeIn(n2.num[1]),
                TransformFromCopy(card2.ll, n2.num[2], path_arc=0.5), TransformFromCopy(card2.ls, n2.num[3], path_arc=0.5),
                TransformFromCopy(fly, h2), FadeIn(n2.bar), FadeIn(n2.den), rt=0.8)

        self.go(w("times sec minus tan."), pulse(card2.ls, 1.15), pulse(n2.num[3], 1.08), rt=0.45)
        n3 = frac([r"(\sec A+\tan A)", r"(1-\sec A+\tan A)"], [r"1-\sec A+\tan A"], size=40)
        L3 = at(row("=", n3, size=40), x0 + 1.6, -1.85)
        self.go(w("Now take"), FadeIn(L3.items[0]), FadeIn(n3.num[0]), FadeIn(n3.bar), FadeOut(fly),
                L1.animate.set_color(GHOST), d1.animate.set_opacity(0.35), rt=0.5)
        self.go(w("out of the whole"), pulse(n2.num[0], 1.12), pulse(n2.num[2], 1.12), rt=0.5)
        h3 = hi(n3.num[1], RED)
        self.go(w("What's left"), FadeIn(n3.num[1]), FadeIn(h3), rt=0.5)
        self.go(w("minus sec, plus tan."), pulse(n3.num[1], 1.08), self.pose_anim(point=n3.bar.get_bottom()), rt=0.45)
        h4 = hi(n3.den, RED)
        self.go(w("exactly the bottom"), FadeIn(n3.den), FadeIn(h4), rt=0.5)
        s1, s2 = strike(n3.num[1]), strike(n3.den)
        self.go(w("They cancel"), Create(s1), Create(s2), rt=0.4)
        L4 = at(row("=", r"\sec A+\tan A", "=", frac("1", r"\sec A-\tan A", size=40), size=40), x0 + 1.6, -1.85)
        self.go(w("Sec plus tan is left"), FadeOut(VGroup(n3.num[1], n3.den, n3.bar, s1, s2, h3, h4, h2)),
                L2.animate.set_color(GHOST),
                ReplacementTransform(L3.items[0], L4.items[0]), ReplacementTransform(n3.num[0], L4.items[1]), rt=0.5)
        self.go(w("one over sec minus"), FadeIn(VGroup(*L4.items[2:])), rt=0.45)
        bx = result_box(VGroup(*L4.items[1:]), buff=0.1)
        ck = check_mark(bx.get_right() + RIGHT * 0.4 + DOWN * 0.0, size=0.42)
        self.go(self.now + 0.1, Create(bx), Create(ck), rt=0.4)
        self.retire_all(keep=(card2,))
        self.finish()


# ---------------------------------------------------------------- S11: the trick, renamed
class S11Rename(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        card2 = rule_rect("sec")
        self.add(card2)
        note = VGroup(txt("the trick everyone memorises", 26, CONTEXT, weight=MEDIUM),
                      tex(r"\text{replace }1\text{ with }\sec^2A-\tan^2A", size=44, color=CONTEXT))
        note.arrange(DOWN, buff=0.2).move_to([2.2, 1.85, 0])
        self.go(w("trick"), FadeIn(note, shift=UP * 0.15), rt=0.45)
        t_r = w("replace one")
        bn = self.read_along(note[1], t_r, w("tan squared,", after=t_r, end=True), opacity=0.22)

        # what the trick really does: the 1 is the rectangle, so it splits into the rectangle's two sides
        st = rule_rect("sec", u=1.5, var="A", size=40)
        st.shift(np.array([-1.3, 0.05, 0]) - st.rect.get_center())
        eq = tex("1", "=", r"(\sec A+\tan A)", r"(\sec A-\tan A)", size=54).move_to([0.0, -1.75, 0])
        eq[0].set_color(AMBER)
        self.go(w("is just this"), FadeOut(bn), TransformFromCopy(card2, st, path_arc=-0.5), rt=0.6)
        self.go(w("write the one"), TransformFromCopy(st.one, eq[0]), FadeIn(eq[1]),
                TransformFromCopy(st.ll, eq[2]), TransformFromCopy(st.ls, eq[3]),
                self.pose_anim(point=eq.get_right()), rt=0.7)
        self.go(w("rectangle."), FillPulse(st.rect, 0.12), pulse(st.one, 1.35), pulse(eq[0], 1.3), rt=0.45)
        self.retire_all(keep=(card2,))
        self.finish()
