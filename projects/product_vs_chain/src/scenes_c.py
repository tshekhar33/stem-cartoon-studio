"""Chapters 8-10: the chain's exact form, ratios becoming slopes, and the product rule built from
two squares (2:26-3:32)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, FillPulse, pulse
from components import (number_line, nudge, nudge_links, map_arrow, NL_Y, NUDGE_AT, NUDGE_LEN, STRETCH,
                        CHAIN_COL, empty_slot, check_mark, GrowRect, box)

CX = 3.15            # centre of the chain equation in the lane


def chain_eq(delta=True, size=46):
    d = r"\Delta " if delta else "d"
    m = tex(rf"\frac{{{d}y}}{{{d}x}}", "=", rf"\frac{{{d}y}}{{{d}u}}", r"\cdot", rf"\frac{{{d}u}}{{{d}x}}", size=size)
    m[2].set_color(AMBER)
    m[4].set_color(TEAL)
    return m


class ChainSet:
    """The S08/S09 chain: three number lines, the two maps, the nudges and the lane equation."""

    def __init__(self):
        self.lines = {k: number_line(k) for k in ("x", "u", "y")}
        self.m1 = map_arrow("x", "u", "u(x)", TEAL)
        self.m2 = map_arrow("u", "y", "y(u)", AMBER)
        self.nd = {k: nudge(k) for k in ("x", "u", "y")}
        self.links = nudge_links()
        self.nl = {k: tex(rf"\Delta {k}", size=34, color=CHAIN_COL[k]).next_to(self.nd[k], UP, 0.12)
                   for k in ("x", "u", "y")}
        self.top = tex(r"y = y\big(u(x)\big)", size=40).move_to([CX, 3.25, 0])
        self.eq = chain_eq().move_to([CX, 1.95, 0])
        self.plus = tex("+", size=46, color=RED).next_to(self.eq, RIGHT, 0.25)
        self.slot = empty_slot(0.95, 1.05).next_to(self.plus, RIGHT, 0.15)

    def held(self):
        return list(self.lines.values()) + [self.m1, self.m2, self.links] + list(self.nd.values()) + \
            list(self.nl.values()) + [self.top, self.eq, self.plus, self.slot]


# ---------------------------------------------------------------- S08: one change, handed down a line
class S08Chain(Film):
    def construct(self):
        w = self.w
        C = ChainSet()
        L = C.lines
        self.guide_at(GUIDE_LANE)
        self.go(w("nest"), FadeIn(C.top, shift=DOWN * 0.1), self.pose_anim(point=C.top.get_bottom()), rt=0.4)
        self.go(w("x goes into"), Create(L["x"]), self.pose_anim(point=L["x"].get_right()), rt=0.5)
        self.go(w("one function,"), Create(C.m1.arrow), FadeIn(C.m1.lab), rt=0.45)
        self.go(w("u comes out."), Create(L["u"]), self.pose_anim(point=L["u"].get_right()), rt=0.45)
        self.go(w("u goes into"), Create(C.m2.arrow), FadeIn(C.m2.lab), rt=0.45)
        self.go(w("y comes out."), Create(L["y"]), self.pose_anim(point=L["y"].get_right()), rt=0.45)
        self.go(w("Nothing sits"), *[StrokePulse(L[k].line, INK) for k in ("x", "u", "y")], rt=0.6)

        self.go(w("one change,"), GrowFromEdge(C.nd["x"], LEFT), FadeIn(C.nl["x"]),
                self.pose_anim(point=C.nd["x"].get_right()), rt=0.4)
        self.go(w("handed down"), Create(C.links[0:2]), GrowFromEdge(C.nd["u"], LEFT), FadeIn(C.nl["u"]), rt=0.4)
        self.go(self.now, Create(C.links[2:4]), GrowFromEdge(C.nd["y"], LEFT), FadeIn(C.nl["y"]),
                self.pose_anim(point=C.nd["y"].get_right()), rt=0.4)

        E = C.eq
        self.go(w("Write its"), self.pose_anim(point=E.get_bottom() + DOWN * 0.2), rt=0.3)
        self.go(w("the change in y over the change in x"), FadeIn(E[0]), rt=0.35)
        self.go(w("equals"), FadeIn(E[1]), rt=0.25)
        self.go(w("the change in y over the change in u"), FadeIn(E[2]), self.pose_anim(point=E[2].get_bottom()), rt=0.35)
        self.go(w("times the change in u"), FadeIn(E[3]), pulse(E[2], 1.1), rt=0.4)
        self.go(w("change in u over"), FadeIn(E[4]), self.pose_anim(point=E[4].get_bottom()), rt=0.35)

        cancel = VGroup(Line(E[2][3:5].get_corner(DL), E[2][3:5].get_corner(UR), color=TEAL, stroke_width=4),
                        Line(E[4][0:2].get_corner(DL), E[4][0:2].get_corner(UR), color=TEAL, stroke_width=4))
        nz = tex(r"\Delta u \neq 0", size=36, color=CONTEXT).move_to([CX - 1.3, 0.7, 0])
        self.go(w("As long as"), FadeIn(nz), self.pose_anim(point=nz.get_bottom()), rt=0.35)
        self.go(w("moves at all,"), Create(cancel), pulse(C.nd["u"], 1.3), rt=0.45)
        ex = VGroup(txt("exact, any step", 28, ACTIVE), check_mark(ORIGIN, size=0.34)).arrange(RIGHT, buff=0.2)
        ex.move_to([CX + 1.45, 0.7, 0])
        self.go(w("exact for any"), FadeIn(ex, shift=UP * 0.1), rt=0.4)
        self.go(w("already a multiplication,"), pulse(E[3], 2.0), self.pose_anim(point=E[3].get_bottom()), rt=0.5)
        self.go(w("nothing left over."), FadeIn(C.plus), Create(C.slot), self.pose_anim(point=C.slot.get_bottom()), rt=0.45)
        self.retire_all(keep=C.held())
        self.finish()


# ---------------------------------------------------------------- S09: ratios become slopes
class S09Stretch(Film):
    def construct(self):
        w = self.w
        C = ChainSet()
        self.guide_at(GUIDE_LANE)
        self.add(*C.held())
        s = ValueTracker(1.0)
        self.add(s)
        nd = {k: always_redraw(lambda k=k: nudge(k, s.get_value())) for k in ("x", "u", "y")}
        links = always_redraw(lambda: nudge_links(s.get_value()))
        self.snap(self.START, *nd.values(), links, remove=list(C.nd.values()) + [C.links])
        for k in ("x", "u", "y"):
            C.nl[k].add_updater(lambda m, k=k: m.next_to(nd[k], UP, 0.12))

        self.go(w("step shrinks,"), s.animate.set_value(0.45), self.pose_anim(point=nd["y"].get_right()), rt=1.0)
        self.go(w("nothing is dropped."), pulse(C.slot, 1.1), self.pose_anim(point=C.slot.get_bottom()), rt=0.45)
        E2 = chain_eq(delta=False, size=50).move_to([CX, 0.45, 0])
        self.go(w("Each ratio"), self.pose_anim(point=C.eq.get_bottom()), rt=0.3)
        self.go(w("becomes a slope:"), TransformFromCopy(C.eq, E2), rt=0.6)
        outer = txt("outer slope", 26, AMBER).move_to([E2[2].get_center()[0] - 0.6, E2.get_bottom()[1] - 0.35, 0])
        where = tex(r"\text{at } u = u(x)", size=30, color=AMBER).next_to(outer, DOWN, 0.1)
        inner = txt("inner slope", 26, TEAL).move_to([E2[4].get_center()[0] + 0.6, outer.get_center()[1], 0])
        self.go(w("outer slope,"), FadeIn(outer, shift=UP * 0.1), self.pose_anim(point=outer.get_bottom()), rt=0.35)
        self.go(w("measured where"), FadeIn(where), rt=0.35)
        self.go(w("inner slope."), FadeIn(inner, shift=UP * 0.1), self.pose_anim(point=inner.get_bottom()), rt=0.35)

        # stretched twice
        t1 = tex(r"\times \frac{du}{dx}", size=34, color=TEAL).move_to([-2.35, NL_Y["u"] + 0.42, 0])
        t2 = tex(r"\times \frac{dy}{du}", size=34, color=AMBER).move_to([-2.35, NL_Y["y"] + 0.42, 0])
        self.go(w("In a chain,"), s.animate.set_value(1.0), self.pose_anim(point=nd["x"].get_right()), rt=0.6)
        self.go(w("stretched"), FadeIn(t1, shift=RIGHT * 0.1), pulse(nd["u"], 1.3), rt=0.4)
        self.go(w("twice,"), FadeIn(t2, shift=RIGHT * 0.1), pulse(nd["y"], 1.3), rt=0.4)
        self.go(w("stretches multiply."), pulse(E2[3], 2.2), self.pose_anim(point=E2[3].get_bottom()), rt=0.5)

        # in a product: two changes at once, and their overlap
        G = GrowRect(origin=(-5.4, -1.85, 0), F=3.0, G=2.1, DF=0.95, DG=0.75)
        G.fg.scale(0.85)
        self.add(*G.trackers())
        chain_left = VGroup(*C.lines.values(), C.m1, C.m2, *C.nl.values(), t1, t2, C.top)
        for k in ("x", "u", "y"):
            C.nl[k].clear_updaters()
        self.go(w("In a product,"), FadeOut(chain_left), FadeOut(VGroup(*nd.values(), links)),
                FadeIn(VGroup(G.base, G.f_edge, G.g_edge, G.f_lab, G.g_lab, G.fg)), rt=0.5)
        self.add(*G.pieces())
        self.go(w("two changes"), G.d.animate.set_value(1.0), G.a_f.animate.set_value(1.0),
                G.a_g.animate.set_value(1.0), G.a_out.animate.set_value(1.0),
                self.pose_anim(point=G.p(G.F + G.DF, G.G)), rt=0.8)
        self.go(w("overlap in a corner,"), G.a_c.animate.set_value(1.0), self.pose_anim(point=G.corner_c()), rt=0.45)
        self.go(w("the overlap is"), FillPulse(G.corner, add=0.15), rt=0.45)
        self.go(w("part that dies."), G.c.animate.set_value(0.0), rt=0.6)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S10: the product from two squares
F_, G_ = 2.9, 1.3
SQ_O = np.array([-6.0, -2.25, 0])


def sq(x0, y0, x1, y1, **kw):
    a, b = SQ_O + np.array([x0, y0, 0]), SQ_O + np.array([x1, y1, 0])
    return box(a[0], a[1], b[0], b[1], **kw)


def sq_p(x, y):
    return SQ_O + np.array([x, y, 0])


def squares_eq():
    m = tex("fg", "=", r"\tfrac14", r"\Big[", r"(f+g)^2", "-", r"(f-g)^2", r"\Big]", size=46)
    m[6].set_color(PURPLE)
    m.move_to([3.6, 1.0, 0])
    return m


class S10Squares(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        S = F_ + G_
        q = VGroup(tex(r"(fg)'", size=44), txt("from chain rules alone?", 30, INK)).arrange(RIGHT, buff=0.25)
        q.move_to([3.6, 3.05, 0])
        q[1][-1].set_color(PURPLE)
        self.go(w("Here's a test"), FadeIn(q, shift=DOWN * 0.1), self.pose_anim(point=q.get_bottom()), rt=0.45)
        self.go(w("build the product"), pulse(q[0], 1.2), self.pose_anim(point=q[0].get_bottom()), rt=0.45)
        self.go(w("chain rules alone."), pulse(q[1][-1], 1.6), rt=0.45)

        big = sq(0, 0, S, S, color=INK, width=4, z=3)
        lb = VGroup(tex("f", size=40, color=TEAL).move_to(sq_p(F_ / 2, -0.3)),
                    tex("g", size=40, color=AMBER).move_to(sq_p(F_ + G_ / 2, -0.3)),
                    tex("g", size=40, color=AMBER).move_to(sq_p(-0.3, G_ / 2)),
                    tex("f", size=40, color=TEAL).move_to(sq_p(-0.3, G_ + F_ / 2)))
        ticks = VGroup(Line(sq_p(F_, -0.12), sq_p(F_, 0.12), color=INK, stroke_width=3),
                       Line(sq_p(-0.12, G_), sq_p(0.12, G_), color=INK, stroke_width=3))
        self.go(w("Take a square"), Create(big), self.pose_anim(point=big.get_right()), rt=0.6)
        self.go(w("f plus g."), FadeIn(lb), FadeIn(ticks), rt=0.4)

        hole = DashedVMobject(sq(G_, G_, F_, F_, color=PURPLE, width=3, z=4), num_dashes=40)
        piece = sq(G_, G_, F_, F_, color=PURPLE, width=3, fill=PURPLE, fill_opacity=0.22, z=5)
        plab = tex(r"f-g", size=34, color=PURPLE).next_to(piece, DOWN, 0.08)
        self.go(w("Cut out"), FadeIn(piece), self.pose_anim(point=piece.get_center()), rt=0.4)
        self.go(w("side f minus"), FadeIn(plab), rt=0.35)
        out_at = np.array([1.05, -1.4, 0])
        sqlab = tex(r"(f-g)^2", size=36, color=PURPLE).move_to(out_at + DOWN * 1.2)
        self.add(hole)
        self.go(w("minus g.", after=203.0), piece.animate.move_to(out_at), FadeOut(plab), FadeIn(sqlab), rt=0.6)

        rects = [sq(0, 0, F_, G_), sq(F_, 0, S, F_), sq(G_, F_, S, S), sq(0, G_, G_, S)]
        for r in rects:
            r.set_stroke(INK, 3).set_fill(INK, 0.09)
            r.set_z_index(2)
        rl = [tex("fg", size=38).move_to(r.get_center()).set_z_index(6) for r in rects]
        self.go(w("What's left"), self.pose_anim(point=sq_p(S / 2, S / 2)), rt=0.3)
        self.go(w("four copies"), *[FadeIn(r) for r in rects], rt=0.35)
        self.go(w("copies"), *[FadeIn(l, scale=1.3) for l in rl], rt=0.5)
        self.go(w("rectangle."), *[FillPulse(r, add=0.2) for r in rects], rt=0.5)

        E = squares_eq()
        self.go(w("So f times g"), FadeIn(E[0]), self.pose_anim(point=E.get_bottom()), rt=0.35)
        self.go(w("quarter"), FadeIn(E[1:3]), rt=0.35)
        self.go(w("difference of two"), FadeIn(E[3:]), rt=0.45)
        self.go(w("squares.", after=211.0), pulse(E, 1.05), rt=0.3)
        self.retire_all(keep=[E])
        self.finish()
