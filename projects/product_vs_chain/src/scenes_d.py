"""Chapters 11-13: two chain rules make the product rule, the log view (growth rates add), and
the quotient rule's minus sign with the end-screen tail (3:32-5:02)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, FillPulse, pulse
from components import result_box, check_mark, strike, box
from scenes_c import squares_eq


# ---------------------------------------------------------------- S11: differentiate both squares
class S11Expand(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        E = squares_eq()
        self.add(E)
        self.go(w("Differentiate"), E.animate.move_to([0, 3.15, 0]), self.pose_anim(point=[0, 2.6, 0]), rt=0.5)

        L2 = tex(r"(fg)'", "=", r"\tfrac14\Big[", r"2(f+g)", r"(f'+g')", "-", r"2(f-g)", r"(f'-g')", r"\Big]",
                 size=46).move_to([0, 1.95, 0])
        self.go(w("each square"), FadeIn(L2[0:3]), rt=0.4)
        self.go(w("Two times f plus g,"), FadeIn(L2[3], shift=DOWN * 0.1), self.pose_anim(point=L2[3].get_bottom()), rt=0.4)
        self.go(w("times f prime plus"), FadeIn(L2[4], shift=DOWN * 0.1), rt=0.4)
        b1 = Brace(L2[3:5], DOWN, buff=0.08, color=CONTEXT)
        b1l = txt("chain rule", 24, CONTEXT).next_to(b1, DOWN, 0.06)
        self.go(w("g prime.", after=217.0), GrowFromCenter(b1), FadeIn(b1l), rt=0.4)
        self.go(w("Minus two"), FadeIn(L2[5]), FadeIn(L2[6], shift=DOWN * 0.1), self.pose_anim(point=L2[6].get_bottom()), rt=0.4)
        self.go(w("times f prime minus"), FadeIn(L2[7], shift=DOWN * 0.1), FadeIn(L2[8]), rt=0.4)
        b2 = Brace(L2[6:8], DOWN, buff=0.08, color=CONTEXT)
        b2l = txt("chain rule", 24, CONTEXT).next_to(b2, DOWN, 0.06)
        self.go(w("g prime.", after=221.5), GrowFromCenter(b2), FadeIn(b2l), rt=0.4)

        L3 = tex("=", r"\tfrac12\big[", "ff'", "+", "fg'", "+", "gf'", "+", "gg'", r"\big]", "-",
                 r"\tfrac12\big[", "ff'", "-", "fg'", "-", "gf'", "+", "gg'", r"\big]", size=40)
        L3.move_to([0.2, 0.35, 0])
        for i in (4, 14):
            L3[i].set_color(AMBER)
        for i in (6, 16):
            L3[i].set_color(TEAL)
        self.go(w("Divide by four,"), FadeOut(VGroup(b1, b1l, b2, b2l)), FadeIn(L3, shift=DOWN * 0.15),
                self.pose_anim(point=L3.get_bottom()), rt=0.5)
        cancels = [L3[i] for i in (2, 8, 12, 18)]
        st = VGroup(*[strike(m, color=GHOST, width=4) for m in cancels])
        self.go(w("cancels."), Create(st), *[m.animate.set_color(GHOST) for m in cancels], rt=0.5)

        L4 = tex(r"(fg)'", "=", "fg'", "+", "gf'", size=56)
        L4[2].set_color(AMBER)
        L4[4].set_color(TEAL)
        L4.move_to([-2.6, -1.05, 0])
        self.go(w("What's left"), FadeIn(L4[0:2]), self.pose_anim(point=L4.get_bottom()), rt=0.4)
        self.go(w("f g prime,"), TransformFromCopy(VGroup(L3[4], L3[14]), L4[2]), rt=0.5)
        self.go(w("plus g f prime."), FadeIn(L4[3]), TransformFromCopy(VGroup(L3[6], L3[16]), L4[4]), rt=0.5)
        rb = result_box(L4)
        built = txt("built from two chain rules", 28, ACTIVE).next_to(rb, DOWN, 0.2)
        self.go(w("The product rule, built"), Create(rb), rt=0.45)
        self.go(w("built from"), FadeIn(built, shift=UP * 0.1), rt=0.4)

        # where did the adding come from?
        self.go(w("Each chain rule"), pulse(L2[3:5], 1.08), pulse(L2[6:8], 1.08),
                self.pose_anim(point=L2.get_bottom()), rt=0.6)
        ring = Circle(radius=0.3, color=PURPLE, stroke_width=4).move_to(L4[3])
        qm = tex("?", size=48, color=PURPLE).next_to(ring, UR, 0.0)
        self.go(w("where did the adding"), Create(ring), FadeIn(qm), self.pose_anim(point=ring.get_bottom()), rt=0.45)
        plusses = VGroup(L2[3][3], L2[4][3])
        self.go(w("From the sums"), plusses.animate.set_color(PURPLE), FadeOut(st), FadeOut(L3), rt=0.4)
        self.go(w("inside the squares."), pulse(L2[3][3], 1.8), pulse(L2[4][3], 1.8), rt=0.5)

        # the four pieces of (f + g)(f' + g')
        cw, ch = 1.45, 0.8
        gx, gy = 3.35, -0.95
        cells, labs = {}, {}
        for r, rn in enumerate(("f", "g")):
            for c, cn in enumerate(("f'", "g'")):
                x0 = gx + (c - 1) * cw
                y0 = gy - r * ch
                cells[rn + cn] = box(x0, y0, x0 + cw, y0 + ch, color=INK, width=3, fill=PANEL, fill_opacity=1, z=2)
                labs[rn + cn] = tex(rn + cn, size=36).move_to(cells[rn + cn]).set_z_index(4)
        rl = VGroup(tex("f", size=38).next_to(cells["ff'"], LEFT, 0.15), tex("g", size=38).next_to(cells["gf'"], LEFT, 0.15))
        cl = VGroup(tex("f'", size=38).next_to(cells["ff'"], UP, 0.12), tex("g'", size=38).next_to(cells["fg'"], UP, 0.12))
        grid = VGroup(*cells.values(), *labs.values(), rl, cl)
        self.go(w("f plus g, times", after=238.0), FadeIn(rl), FadeIn(cl), self.pose_anim(point=cells["gg'"].get_right()), rt=0.4)
        self.go(w("f prime plus g prime,", after=239.5), pulse(L2[3], 1.1), pulse(L2[4], 1.1), rt=0.5)
        self.go(w("splits into four"), *[FadeIn(cells[k]) for k in cells], *[FadeIn(labs[k], scale=1.2) for k in labs], rt=0.6)
        gone = VGroup(cells["ff'"], cells["gg'"])
        xs = VGroup(strike(labs["ff'"], color=GHOST, width=4), strike(labs["gg'"], color=GHOST, width=4))
        self.go(w("Two of them cancel."), gone.animate.set_fill(BG, 1), labs["ff'"].animate.set_color(GHOST),
                labs["gg'"].animate.set_color(GHOST), Create(xs), rt=0.5)
        self.go(w("The two that survive"), cells["fg'"].animate.set_fill(AMBER, 0.6), cells["gf'"].animate.set_fill(TEAL, 0.6),
                rt=0.5)
        strips = txt("the two strips", 28, INK).next_to(VGroup(cells["gf'"], cells["gg'"]), DOWN, 0.2)
        self.go(w("are the strips."), FadeIn(strips, shift=UP * 0.1), pulse(L4[2], 1.15), pulse(L4[4], 1.15),
                FadeOut(VGroup(ring, qm)), rt=0.5)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S12: take logs
class S12Logs(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        E1 = tex(r"\ln(fg)", "=", r"\ln f", "+", r"\ln g", size=56).move_to([-0.6, 2.55, 0])
        self.go(w("Take logs."), FadeIn(E1[0]), self.pose_anim(point=E1.get_bottom()), rt=0.4)
        self.go(w("The log of f times"), pulse(E1[0], 1.12), rt=0.5)
        self.go(w("is the log"), FadeIn(E1[1]), rt=0.2)
        self.go(w("log of f,", after=252.0), FadeIn(E1[2], shift=LEFT * 0.1), rt=0.35)
        self.go(w("plus the log", after=252.5), FadeIn(E1[3]), rt=0.3)
        self.go(w("log of g."), FadeIn(E1[4], shift=LEFT * 0.1), rt=0.35)
        tag = tex(r"\times \;\to\; +", size=44, color=ACTIVE).next_to(E1, RIGHT, 0.7)
        self.go(w("turned into"), FadeIn(tag, shift=LEFT * 0.1), pulse(E1[3], 1.6), rt=0.45)

        E2 = tex(r"\frac{(fg)'}{fg}", "=", r"\frac{f'}{f}", "+", r"\frac{g'}{g}", size=58).move_to([-0.6, 0.85, 0])
        E2[2].set_color(TEAL)
        E2[4].set_color(AMBER)
        ch = txt("chain rule on each log", 26, CONTEXT).next_to(E2, RIGHT, 0.6)
        self.go(w("Differentiate both"), FadeIn(E2[0:2], shift=DOWN * 0.1), self.pose_anim(point=E2.get_bottom()), rt=0.4)
        self.go(w("chain rule on each"), FadeIn(ch), rt=0.35)
        self.go(w("f prime over f,"), FadeIn(E2[2], shift=DOWN * 0.1), rt=0.35)
        self.go(w("plus g prime"), FadeIn(E2[3:], shift=DOWN * 0.1), rt=0.35)
        gr = txt("growth rates add", 32, ACTIVE).next_to(E2, DOWN, 0.3)
        self.go(w("Growth rates add."), FadeIn(gr, shift=UP * 0.1), pulse(E2[3], 1.6), FadeOut(ch), rt=0.45)

        # price and sales
        U = 0.72
        X0 = -4.3
        rows = {"price": -1.0, "sales": -1.7, "revenue": -2.45}
        names = {k: txt(k, 28, INK).move_to([X0 - 0.95, y, 0]) for k, y in rows.items()}
        H = 0.42
        bp = box(X0, rows["price"] - H / 2, X0 + 2 * U, rows["price"] + H / 2, color=TEAL, width=0, fill=TEAL,
                 fill_opacity=0.8, z=2)
        bs = box(X0, rows["sales"] - H / 2, X0 + 3 * U, rows["sales"] + H / 2, color=AMBER, width=0, fill=AMBER,
                 fill_opacity=0.8, z=2)
        lp = tex(r"+2\%", size=36, color=TEAL).next_to(bp, RIGHT, 0.2)
        ls = tex(r"+3\%", size=36, color=AMBER).next_to(bs, RIGHT, 0.2)
        rp = box(X0, rows["revenue"] - H / 2, X0 + 2 * U, rows["revenue"] + H / 2, color=TEAL, width=0, fill=TEAL,
                 fill_opacity=0.8, z=2)
        rs = box(X0 + 2 * U, rows["revenue"] - H / 2, X0 + 5 * U, rows["revenue"] + H / 2, color=AMBER, width=0,
                 fill=AMBER, fill_opacity=0.8, z=2)
        rc = box(X0 + 5 * U, rows["revenue"] - H / 2, X0 + 5.06 * U, rows["revenue"] + H / 2, color=RED, width=0,
                 fill=RED, fill_opacity=1, z=2)
        lr = tex(r"\approx +5\%", size=36, color=INK).next_to(VGroup(rp, rs, rc), RIGHT, 0.2)
        exact = tex(r"1.02 \times 1.03 = 1.05", "06", size=30, color=CONTEXT).next_to(lr, RIGHT, 0.45)
        exact[1].set_color(RED_TXT)
        corner = txt("0.06%: the corner, 2% × 3%", 22, RED_TXT).next_to(exact, DOWN, 0.1).align_to(exact, LEFT)
        self.go(w("If a price"), FadeIn(names["price"]), self.pose_anim(point=names["price"].get_right()), rt=0.35)
        self.go(w("two percent"), GrowFromEdge(bp, LEFT), FadeIn(lp), rt=0.45)
        self.go(w("sales"), FadeIn(names["sales"]), rt=0.3)
        self.go(w("three percent"), GrowFromEdge(bs, LEFT), FadeIn(ls), rt=0.45)
        self.go(w("revenue"), FadeIn(names["revenue"]), TransformFromCopy(bp, rp), TransformFromCopy(bs, rs),
                self.pose_anim(point=rs.get_right()), rt=0.6)
        self.go(w("about five."), FadeIn(lr), FadeIn(rc), rt=0.4)
        self.go(self.now + 0.15, FadeIn(exact), FadeIn(corner), rt=0.4)
        rb = result_box(E2)
        self.go(w("That's the product rule,", after=271.0), Create(rb), pulse(E2, 1.04), rt=0.5)
        self.go(w("version I actually"), self.pose_anim(point=rb.get_right()), StrokePulse(rb, ACTIVE), rt=0.5)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S13: the quotient rule's minus sign
class S13Quotient(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        lg = tex(r"\ln(fg) = \ln f + \ln g", size=48).move_to([-2.6, 1.9, 0])
        need = tex(r"\text{needs } f,\ g > 0", size=40, color=PURPLE).next_to(lg, DOWN, 0.35)
        self.go(w("One honest"), FadeIn(lg), self.pose_anim(point=lg.get_bottom()), rt=0.4)
        self.go(w("needs f"), FadeIn(need, shift=UP * 0.1), rt=0.4)
        self.go(w("positive."), pulse(need, 1.12), rt=0.45)

        o = np.array([1.9, 0.6, 0])
        Fw, Gh, d1, d2 = 2.2, 1.4, 0.55, 0.42
        base = box(o[0], o[1], o[0] + Fw, o[1] + Gh, color=INK, width=3, fill=PANEL, fill_opacity=1, z=1)
        s1 = box(o[0] + Fw, o[1], o[0] + Fw + d1, o[1] + Gh, color=TEAL, width=2, fill=TEAL, fill_opacity=0.55, z=2)
        s2 = box(o[0], o[1] + Gh, o[0] + Fw, o[1] + Gh + d2, color=AMBER, width=2, fill=AMBER, fill_opacity=0.55, z=2)
        cn = box(o[0] + Fw, o[1] + Gh, o[0] + Fw + d1, o[1] + Gh + d2, color=RED, width=2, fill=RED, fill_opacity=0.85, z=3)
        rect = VGroup(base, s1, s2, cn)
        ck = check_mark(rect.get_right() + RIGHT * 0.55, size=0.5)
        self.go(w("The rectangle"), FadeIn(rect, shift=UP * 0.1), self.pose_anim(point=rect.get_bottom()), rt=0.45)
        self.go(w("care."), Create(ck), rt=0.4)

        Q1 = tex(r"\ln\frac{f}{g}", "=", r"\ln f", "-", r"\ln g", size=54).move_to([0, 2.35, 0])
        self.go(w("Divide instead"), FadeOut(VGroup(lg, need, rect, ck)), self.pose_anim(point=[0, 1.8, 0]), rt=0.4)
        self.go(w("of multiplying,"), FadeIn(Q1), rt=0.4)
        self.go(w("logs subtract."), Q1[3].animate.set_color(RED), pulse(Q1[3], 1.8), rt=0.45)
        Q2 = tex(r"\frac{(f/g)'}{f/g}", "=", r"\frac{f'}{f}", "-", r"\frac{g'}{g}", size=54).move_to([0, 0.75, 0])
        Q2[2].set_color(TEAL)
        Q2[4].set_color(AMBER)
        self.go(w("The growth rates"), FadeIn(Q2, shift=DOWN * 0.1), self.pose_anim(point=Q2.get_bottom()), rt=0.45)
        self.go(w("subtract.", after=287.0), Q2[3].animate.set_color(RED), pulse(Q2[3], 1.8), rt=0.45)
        Q3 = tex(r"\Big(\frac{f}{g}\Big)'", "=", r"\frac{f'g \;-\; fg'}{g^2}", size=60).move_to([0, -1.1, 0])
        ring = Circle(radius=0.25, color=RED, stroke_width=4).move_to(Q3[2][3])
        self.go(w("quotient rule"), FadeIn(Q3, shift=DOWN * 0.1), self.pose_anim(point=Q3.get_right()), rt=0.45)
        self.go(w("minus sign."), Q3[2][3].animate.set_color(RED), Create(ring), self.pose_anim(point=ring.get_right()), rt=0.45)

        # end-screen tail: everything leaves except Delta, who waves at the lower left
        t_tail = w("sign.", end=True) + 0.6
        mobs = [m for m in self.mobjects if m is not self.bg and m is not self.guide and not isinstance(m, ValueTracker)]
        self.go(t_tail, *[FadeOut(m) for m in mobs], rt=0.6)
        start = self.guide_pos.copy()
        end = np.array([-5.6, -2.6, 0])
        self.walk(self.now + 0.1, lambda s: start + (end - start) * s, rt=1.8, steps=4)
        self.wave(self.now, self.END - self.now - 0.2)
        self.finish()
