"""Chapters 5-8: the formula and its minus sign, the whole picture, log x solved, the mirror bet
(1:41-3:18)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, FillPulse, pulse, tint_pulse
from components import (axes, curve, region_under, region_left, rect, tick, poly, grey_fill, red_style,
                        check_mark, strike, Choice, countdown_ring, card_panel, gen_red, gen_grey,
                        gen_curve, param_curve)
from scenes_a import log_world, stair_red, stair_grey, sum_eq, corner_pt, GUIDE_LANE, E


def gen_axes():
    return axes(GEN, -0.12, 4.55, -0.12, 3.2)


def small_rect():
    return rect(GEN, 0, 0, V_of(0), U_of(0), fill=PANEL, fill_opacity=1, z=1)


def big_rect():
    return rect(GEN, 0, 0, V_of(1), U_of(1), z=3)


def ibp_line(size=50):
    """The finished formula: the integral of u dv = [uv] - the integral of v du."""
    F = tex(r"\int u\,dv", "=", r"\Big[\,uv\,\Big]^{\text{end}}_{\text{start}}", "-", r"\int v\,du",
            size=size)
    F[0].set_color(RED_TXT)
    F[4].set_color(GREY_TXT)
    return F


def l_shape():
    """Outline of the big rectangle minus the small one (what [uv] measures)."""
    v0, u0, v1, u1 = V_of(0), U_of(0), V_of(1), U_of(1)
    pts = [GEN.p(v0, 0), GEN.p(v1, 0), GEN.p(v1, u1), GEN.p(0, u1), GEN.p(0, u0), GEN.p(v0, u0), GEN.p(v0, 0)]
    return DashedVMobject(VMobject(stroke_color=INK, stroke_width=4).set_points_as_corners(pts),
                          num_dashes=60).set_z_index(5)


# ---------------------------------------------------------------- S05: move one strip across
class S05Formula(Film):
    GUIDE_SCALE = 0.38

    def construct(self):
        w = self.w
        # the S04 end state
        ax, small, big, cv = gen_axes(), small_rect(), big_rect(), gen_curve()
        red, grey, edge = stair_red(smooth=True), stair_grey(smooth=True), gen_grey().edge
        PR = tex(r"d(uv)", "=", r"u\,dv", "+", r"v\,du", size=54).scale(0.7).move_to([LANE_X, 2.7, 0])
        PR[2].set_color(RED_TXT)
        PR[4].set_color(GREY_TXT)
        L1, L2 = sum_eq()
        self.add(ax, small, red, grey, edge, cv, big, PR, L1, L2)
        self.guide_at(corner_pt(1), point=L1.get_left())
        red_c = GEN.p(3.2, 0.8)

        self.go(w("But you never"), FadeOut(PR), rt=0.3)
        self.go(w("both"), FillPulse(red), FillPulse(grey), pulse(VGroup(L1[0], L1[2]), 1.1), rt=0.6)
        self.go(w("You want"), grey.animate.set_fill(opacity=0.18), edge.animate.set_stroke(opacity=0.3),
                L1[2].animate.set_opacity(0.4), rt=0.3)
        self.go(w("one.", after=103.8), FillPulse(red), pulse(L1[0], 1.15), self.pose_anim(point=red_c), rt=0.5)

        # move the other strip's integral across the equals sign
        F = ibp_line(size=44).move_to([LANE_X, -0.9, 0])
        self.go(w("So move"), ReplacementTransform(L1[1], F[3]), ReplacementTransform(L1[2], F[4]),
                self.pose_anim(point=F.get_right()), rt=0.9)
        self.go(w("integral of u d v", after=106.0), ReplacementTransform(L1[0], F[0]), rt=0.5)
        self.go(w("equals", after=107.5), ReplacementTransform(L2[0], F[1]), rt=0.3)
        self.go(w("u v,", after=108.0), ReplacementTransform(VGroup(L2[1], L2[2], L2[3]), F[2]), rt=0.5)
        self.go(w("minus", after=108.9), tint_pulse(F[3], CORNER, 1.4), rt=0.4)
        self.go(w("integral of v d u", after=109.5), pulse(F[4], 1.15), grey.animate.set_fill(opacity=0.6),
                edge.animate.set_stroke(opacity=1), rt=0.5)
        self.snap(self.now, F, remove=[*F])

        # there's the formula, and its minus sign
        self.go(w("There's the formula"), F.animate.move_to([LANE_X, 0.9, 0]), rt=0.3)
        box = SurroundingRectangle(F, color=INK, buff=0.22, stroke_width=3, corner_radius=0.1)
        self.go(w("formula.", after=111.0), Create(box), self.pose_anim(point=F.get_left()), rt=0.5)
        ring = Circle(radius=0.34, color=CORNER, stroke_width=5).move_to(F[3])
        self.go(w("minus sign.", after=112.5), FadeOut(box), Create(ring), tint_pulse(F[3], CORNER, 1.3),
                self.pose_anim(point=ring.get_left()), rt=0.4)
        L = l_shape()
        self.go(w("It means:"), Create(L), pulse(F[2], 1.15), rt=0.4)
        lift = UP * 0.55 + LEFT * 0.35
        self.go(w("take away"), FadeOut(L), FadeOut(ring), grey.animate.shift(lift).set_fill(opacity=0),
                edge.animate.shift(lift).set_stroke(opacity=0), rt=0.7)
        self.go(w("area.", after=115.3), FillPulse(red), pulse(F[0], 1.15), self.pose_anim(point=red_c), rt=0.5)

        # Brook Taylor, 1715
        card = card_panel(width=3.9, height=1.75).move_to([LANE_X, -1.55, 0])
        bt = txt("Brook Taylor", 32).move_to(card.get_center() + UP * 0.48)
        ts = txt("Taylor series", 24, CONTEXT).move_to(card.get_center() + UP * 0.02)
        yr = tex("1715", size=46).move_to(card.get_center() + DOWN * 0.5)
        self.go(w("Brook"), FadeIn(card, shift=UP * 0.1), FadeIn(bt, shift=UP * 0.1),
                self.pose_anim(point=card.get_left()), rt=0.4)
        self.go(w("Taylor series"), FadeIn(ts), rt=0.3)
        self.go(w("seventeen"), FadeIn(yr, shift=UP * 0.1), rt=0.4)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S06: the whole picture
NS = 24


def strips_red(n=NS):
    ts = np.linspace(0, 1, n + 1)
    return VGroup(*[rect(GEN, V_of(ts[k]), 0, V_of(ts[k + 1]), U_of(ts[k]), color=RED, width=1.4, fill=RED,
                         fill_opacity=0.8, z=0) for k in range(n)])


def strips_grey(n=NS):
    ts = np.linspace(0, 1, n + 1)
    return VGroup(*[rect(GEN, 0, U_of(ts[k]), V_of(ts[k + 1]), U_of(ts[k + 1]), color=GREY_TXT, width=1.0,
                         fill=GREY, fill_opacity=0.6, z=0) for k in range(n)])


class S06Picture(Film):
    GUIDE_SCALE = 0.38

    def construct(self):
        w = self.w
        ax, small, big = gen_axes(), small_rect(), big_rect()
        self.guide_in(w("Here's the whole"), corner_pt(0), Create(ax), FadeIn(small), rt=0.5)

        # trace the curve: Delta walks it and the curve draws behind him
        s = ValueTracker(0.0)
        a_v, a_u = ValueTracker(0.0), ValueTracker(0.0)
        trace = always_redraw(lambda: param_curve(GEN, V_of, U_of, 0, max(0.01, s.get_value())))
        def seg_v():
            v = V_of(s.get_value())
            return VGroup(Line(GEN.p(0, 0), GEN.p(v, 0), color=V_COL, stroke_width=8),
                          DashedLine(corner_pt(s.get_value()), GEN.p(v, 0), color=V_COL, stroke_width=2.5,
                                     dash_length=0.08)).set_stroke(opacity=a_v.get_value()).set_z_index(4)
        def seg_u():
            u = U_of(s.get_value())
            return VGroup(Line(GEN.p(0, 0), GEN.p(0, u), color=U_COL, stroke_width=8),
                          DashedLine(corner_pt(s.get_value()), GEN.p(0, u), color=U_COL, stroke_width=2.5,
                                     dash_length=0.08)).set_stroke(opacity=a_u.get_value()).set_z_index(4)
        sv, su = always_redraw(seg_v), always_redraw(seg_u)
        lv = tex("v", size=46, color=V_COL)
        lu = tex("u", size=46, color=U_COL)
        lv.add_updater(lambda m: m.next_to(GEN.p(V_of(s.get_value()) / 2, 0), DOWN, 0.2).set_opacity(a_v.get_value()))
        lu.add_updater(lambda m: m.next_to(GEN.p(0, U_of(s.get_value()) / 2), LEFT, 0.22).set_opacity(a_u.get_value()))
        self.add(a_v, a_u, trace, sv, su, lv, lu)
        t0, t1 = w("Trace"), w("side.", after=125.0, end=True)
        rate = 1 / (t1 - t0)
        tv, tu = w("v along"), w("u up")
        self.begin_walk(t0, corner_pt, s, steps=6)
        self.go(t0, s.animate.set_value((tv - t0) * rate), rt=tv - t0, rate_func=linear)
        self.go(tv, s.animate.set_value((tu - t0) * rate), a_v.animate.set_value(1), rt=tu - tv, rate_func=linear)
        self.go(tu, s.animate.set_value(1.0), a_u.animate.set_value(1), rt=t1 - tu, rate_func=linear)
        self.end_walk(corner_pt)
        lv.clear_updaters()
        lu.clear_updaters()
        cv = gen_curve()
        self.snap(self.now, cv, remove=[trace])
        self.go(self.now, FadeOut(sv), FadeOut(su), rt=0.35)

        # the strips
        reds, greys = strips_red(), strips_grey()
        self.go(w("u d v strips"), LaggedStart(*[FadeIn(r, shift=DOWN * 0.15) for r in reds],
                                                          lag_ratio=0.12), self.pose_anim(point=GEN.p(3.0, 0.8)),
                rt=1.9)
        self.go(w("v d u strips", after=128.5), LaggedStart(*[FadeIn(g, shift=LEFT * 0.15) for g in greys],
                                                           lag_ratio=0.12), self.pose_anim(point=GEN.p(1.4, 2.2)),
                rt=1.7)
        R, G = gen_red(), gen_grey()
        E1 = tex(r"\int u\,dv", "+", r"\int v\,du", "=", r"\Big[\,uv\,\Big]", size=50).move_to([LANE_X, 1.4, 0])
        E1[0].set_color(RED_TXT)
        E1[2].set_color(GREY_TXT)
        self.go(w("Together,"), FadeOut(reds), FadeOut(greys), FadeIn(R), FadeIn(G), FadeIn(E1, shift=UP * 0.1),
                self.pose_anim(point=E1.get_left()), rt=0.6)
        self.go(w("big rectangle", after=132.5), Create(big), rt=0.4)
        self.go(self.now, StrokePulse(big), rt=0.4)
        self.go(w("small one.", after=133.5), StrokePulse(small, CORNER), rt=0.4)
        ck = check_mark(E1.get_right() + RIGHT * 0.5)
        self.go(w("Exactly.", after=134.5), FillPulse(R), FillPulse(G.body), Create(ck), rt=0.5)
        self.wave(self.now + 0.05, 1.0, cycles=1)

        # P8: walking back, the strips count as negative
        back = lambda q: corner_pt(1 - 0.2 * q)
        t_b = w("u or v")
        self.go(t_b - 0.35, self.pose_anim(), rt=0.3)
        self.walk(t_b, back, w("shrinks.", end=True) - t_b, steps=2)
        nr = gen_red(0.8, 1).set_fill(CORNER, 0.8).set_stroke(CORNER, 2)
        ng = gen_grey(0.8, 1)
        ng.body.set_fill(CORNER, 0.6)
        ng.edge.set_stroke(CORNER)
        self.go(w("Those strips"), FadeIn(nr), FadeIn(ng), rt=0.4)
        m1 = tex("-", size=80, color=BG).move_to(GEN.p((V_of(0.8) + V_of(1)) / 2, U_of(0.9) * 0.45))
        m2 = tex("-", size=80, color=BG).move_to(GEN.p(V_of(0.9) * 0.45, (U_of(0.8) + U_of(1)) / 2))
        self.go(w("count as"), FadeIn(m1, scale=1.3), FadeIn(m2, scale=1.3), rt=0.35)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S07: log x, solved
def row_label(s, color, y):
    return txt(s, 26, color).move_to([0, y, 0]).align_to([0.75, 0, 0], LEFT)


EQ_X = 1.9      # where the equations in the S07 lane start


class S07Log(Film):
    def construct(self):
        w = self.w
        W = log_world()
        self.guide_in(w("Now watch"), GUIDE_LANE, rt=0.3)
        self.go(w("crack"), FadeIn(W.ax), FadeIn(W.t1), FadeIn(W.te), FadeIn(W.ty), Create(W.cv), FadeIn(W.red),
                Create(W.big), FadeIn(W.lab), self.pose_anim(point=W.red_c), rt=0.6)
        lab_u = tex(r"u = \ln x", size=40, color=U_COL).move_to(LOG.p(0, 1.38) + UP * 0.4 + RIGHT * 0.95)
        lab_v = tex(r"v = x", size=40, color=V_COL).next_to(LOG.p(3.25, 0), RIGHT, 0.25)
        self.go(w("u be log"), FadeIn(lab_u), StrokePulse(W.ax.v, U_COL), rt=0.4)
        self.go(w("v be x."), FadeIn(lab_v), StrokePulse(W.ax.h, V_COL), rt=0.4)

        # red = the integral of u dv
        y1, y2, y3 = 1.25, 0.2, -0.75
        rl = row_label("red", RED_TXT, y1)
        re_ = tex(r"= \int u\,dv", size=42).move_to([0, y1, 0]).align_to([EQ_X, 0, 0], LEFT)
        self.go(w("red area", after=146.0), FadeIn(rl), FillPulse(W.red), rt=0.4)
        self.go(w("integral of u d v", after=147.0), FadeIn(re_), rt=0.4)

        # grey = the integral of v du = the integral of x * (1/x) dx
        gl = row_label("grey", GREY_TXT, y2)
        ge = tex(r"= \int v\,du", r"= \int", "x", r"\cdot", r"\frac{1}{x}", r"\,dx", size=42)
        ge.move_to([0, y2, 0]).align_to([EQ_X, 0, 0], LEFT)
        self.go(w("grey area", after=148.5), FadeIn(gl), FadeIn(W.grey), self.pose_anim(point=W.grey_c), rt=0.5)
        self.go(w("v d u:"), FadeIn(ge[0]), rt=0.35)
        self.go(w("x times"), FadeIn(ge[1]), FadeIn(ge[2]), rt=0.3)
        self.go(w("one over x,"), FadeIn(ge[3]), FadeIn(ge[4]), rt=0.3)
        self.go(w("d x.", after=152.0), FadeIn(ge[5]), rt=0.3)
        s1, s2 = strike(ge[2], color=CORNER), strike(ge[4], color=CORNER)
        self.go(w("cancel,"), Create(s1), Create(s2), rt=0.35)
        g2 = tex(r"= \int_1^e dx", size=42).next_to(ge[0], RIGHT, 0.18)
        bar = Line(LOG.p(1, 0), LOG.p(E, 0), color=V_COL, stroke_width=10).set_z_index(5)
        barlab = txt("change in x", 22, V_COL).next_to(bar, DOWN, 0.62)
        self.go(w("change in x"), ReplacementTransform(VGroup(*ge[1:], s1, s2), g2), Create(bar), FadeIn(barlab),
                rt=0.5)
        self.go(w("one to e,"), pulse(W.t1.label, 1.35), pulse(W.te.label, 1.35), rt=0.4)
        g3 = tex(r"= e - 1", size=42).next_to(g2, RIGHT, 0.18)
        self.go(w("e minus one.", after=158.0), FadeIn(g3), rt=0.4)

        # red = e - (e - 1) = 1
        rl3 = row_label("red", RED_TXT, y3)
        r3 = tex("=", "e", "-", "(e - 1)", "=", "1", size=42).move_to([0, y3, 0]).align_to([EQ_X, 0, 0], LEFT)
        ck = check_mark(r3.get_right() + RIGHT * 0.45)
        self.go(w("Rectangle,"), FadeIn(rl3), StrokePulse(W.big), self.pose_anim(point=W.big.get_right()), rt=0.5)
        self.go(w("e.", after=160.0), FadeIn(r3[0]), FadeIn(r3[1]), rt=0.3)
        self.go(w("Minus grey,"), FadeIn(r3[2]), FillPulse(W.grey.body), rt=0.3)
        self.go(w("e minus one.", after=161.5), FadeIn(r3[3]), rt=0.3)
        self.go(w("Red,", after=162.5), FillPulse(W.red), self.pose_anim(point=W.red_c), rt=0.4)
        self.go(w("one.", after=163.3), FadeIn(r3[4]), FadeIn(r3[5]), Create(ck), rt=0.4)

        # any range: the same picture gives the integral of log x
        self.go(w("And for any"), FadeOut(VGroup(rl, re_, gl, ge[0], g2, g3, rl3, r3, ck, bar, barlab)),
                FadeOut(W.ty), rt=0.3)
        b = ValueTracker(E)
        d_red = always_redraw(lambda: region_under(LOG, np.log, 1, b.get_value()))
        d_grey = always_redraw(lambda: region_left(LOG, np.exp, 0, np.log(b.get_value())))
        d_big = always_redraw(lambda: rect(LOG, 0, 0, b.get_value(), np.log(b.get_value())))
        d_tick = always_redraw(lambda: tick(LOG, x=b.get_value(), label="x"))
        self.add(b)
        self.snap(self.now, d_red, d_grey, d_big, d_tick, remove=[W.red, W.grey, W.big, W.te])
        self.go(w("range,"), b.animate.set_value(1.8), rt=0.7)
        self.go(self.now + 0.04, b.animate.set_value(2.95), rt=0.8)
        self.go(self.now + 0.04, b.animate.set_value(2.45), rt=0.5)
        FL = tex(r"\int \ln x\,dx", "=", r"x\ln x", "-", "x", "+C", size=46).move_to([LANE_X, 0.9, 0])
        FL[0].set_color(RED_TXT)
        FL[4].set_color(GREY_TXT)
        self.go(w("integral of log x", after=166.5), FadeIn(FL[0]), self.pose_anim(point=FL.get_left()), rt=0.4)
        self.go(w("is x"), FadeIn(FL[1]), rt=0.25)
        self.go(w("x log x", after=168.4), FadeIn(FL[2]), StrokePulse(d_big), rt=0.6)
        self.go(w("minus x."), FadeIn(FL[3]), FadeIn(FL[4]), FillPulse(d_grey), rt=0.4)
        self.go(self.now + 0.02, FadeIn(FL[5]), rt=0.3)
        box = SurroundingRectangle(FL, color=INK, buff=0.2, stroke_width=3, corner_radius=0.1)
        self.go(w("answer everyone"), Create(box), rt=0.5)
        self.go(w("straight off"), StrokePulse(d_big), self.pose_anim(point=LOG.p(2.45, 0.5)), rt=0.6)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- S08: the mirror bet
def mirror_region_red():
    """u dv with u = x, v = e^x: the region left of e^x between heights 1 and e."""
    ys = np.linspace(1, E, 90)
    pts = [MIR.p(0, 1)] + [MIR.p(np.log(y), y) for y in ys] + [MIR.p(0, E)]
    return red_style(poly(pts, RED, 0.8))


def ln_region_outline():
    xs = np.linspace(1, E, 90)
    pts = [MIR.p(1, 0)] + [MIR.p(x, np.log(x)) for x in xs] + [MIR.p(E, 0), MIR.p(1, 0)]
    return DashedVMobject(VMobject(stroke_color=CONTEXT, stroke_width=3).set_points_as_corners(pts),
                          num_dashes=40)


class S08Mirror(Film):
    def construct(self):
        w = self.w
        hdr = txt("second bet", 28, CONTEXT).move_to([LANE_X, 2.95, 0])
        I = tex(r"\int_0^1", "x", r"\,e^{x}", r"\,dx", "=", "?", size=60).move_to([LANE_X, 1.85, 0])
        I[5].set_color(CORNER)
        self.guide_in(w("Second bet."), [-3.3, -2.75, 0], FadeIn(hdr), scale=0.75, point=I.get_left(), rt=0.4)
        self.go(w("integral of x"), FadeIn(I[0]), rt=0.3)
        self.go(w("x times", after=176.5), FadeIn(I[1]), rt=0.3)
        self.go(w("e to the x,", after=177.3), FadeIn(I[2]), rt=0.3)
        self.go(w("x,", after=177.9), FadeIn(I[3]), rt=0.3)
        self.go(w("zero"), pulse(I[0], 1.2), rt=0.35)
        self.go(w("one.", after=179.0), FadeIn(I[4]), FadeIn(I[5]), rt=0.3)

        chip_p = card_panel(width=3.5, height=0.95).move_to([LANE_X, 0.55, 0])
        chip = tex(r"\int_1^e \ln x\,dx = 1", size=38).move_to(chip_p)
        b_same = Choice("same", width=2.0, size=30, is_tex=False).move_to([LANE_X - 1.25, -0.7, 0])
        b_diff = Choice("different", width=2.4, size=30, is_tex=False).move_to([LANE_X + 1.25, -0.7, 0])
        tr = ValueTracker(0)
        ring = countdown_ring([LANE_X, -1.85, 0], tr)
        self.add(tr)
        self.go(w("Same answer"), FadeIn(b_same, shift=UP * 0.15), rt=0.3)
        self.go(w("as log x,"), FadeIn(chip_p), FadeIn(chip), self.pose_anim(point=chip_p.get_left()), rt=0.4)
        self.go(w("different?"), FadeIn(b_diff, shift=UP * 0.15), rt=0.3)
        t_g = w("Guess.", after=182.0)
        t_r = w("Also exactly")
        self.go(t_g, FadeIn(ring), self.pose_anim(point=b_same.get_bottom()), rt=0.2)
        self.go(self.now, tr.animate.set_value(1), rt=t_r - self.now - 0.12, rate_func=linear)
        self.go(t_r, *b_same.lit(), b_diff.animate.set_opacity(0.3), FadeOut(ring), rt=0.35)
        one = tex("1", size=60, color=ACTIVE).move_to(I[5])
        self.snap(w("one.", after=185.0), one, remove=[I[5]])
        self.go(self.now, pulse(one, 1.35), rt=0.4)

        # the mirror picture
        top = VGroup(*I[:5], one)
        self.guide_scale = 0.55
        self.go(self.now + 0.03, FadeOut(VGroup(hdr, chip_p, chip, b_same, b_diff)),
                top.animate.scale(0.75).move_to([LANE_X, 2.55, 0]), self.pose_anim(pos=GUIDE_LANE), rt=0.4)
        axM = axes(MIR, -0.1, 3.05, -0.1, 3.05)
        cE = curve(MIR, np.exp, -0.1, 1.08)
        self.go(self.now, Create(axM), Create(cE), rt=0.4)
        lab_u = tex(r"u = x", size=40, color=U_COL).next_to(MIR.p(3.05, 0), RIGHT, 0.25)
        lab_v = tex(r"v = e^x", size=40, color=V_COL).next_to(MIR.p(0, 3.05), RIGHT, 0.25)
        self.go(self.now + 0.03, FadeIn(lab_u), StrokePulse(axM.h, U_COL), rt=0.35)
        self.go(w("v be e"), FadeIn(lab_v), StrokePulse(axM.v, V_COL), rt=0.35)
        lab_e = tex(r"e^x", size=40).next_to(MIR.p(1.08, np.exp(1.08)), RIGHT, 0.2)
        self.go(w("The curve e"), StrokePulse(cE), FadeIn(lab_e), self.pose_anim(point=MIR.p(0.9, 2.4)), rt=0.5)
        diag = DashedLine(MIR.p(0, 0), MIR.p(3.0, 3.0), color=CONTEXT, stroke_width=3, dash_length=0.12)
        self.go(w("mirrored"), Create(diag), rt=0.4)
        cL = cE.copy()
        self.go(w("across the diagonal"), Rotating(cL, angle=PI, axis=np.array([1.0, 1.0, 0.0]),
                                                   about_point=MIR.p(0, 0), rate_func=smooth), rt=0.8)
        lab_ln = tex(r"\ln x", size=40).next_to(MIR.p(np.exp(1.08), 1.08), RIGHT, 0.2)
        self.go(self.now + 0.03, FadeIn(lab_ln), rt=0.3)

        # the region we want is the log x region, flipped
        redM = mirror_region_red()
        self.go(w("region we want"), FadeIn(redM), self.pose_anim(point=MIR.p(0.4, 2.0)), rt=0.5)
        ghost = ln_region_outline()
        self.go(w("log x region"), Create(ghost), rt=0.4)
        redC = redM.copy()
        self.go(w("flipped."), Rotating(redC, angle=PI, axis=np.array([1.0, 1.0, 0.0]), about_point=MIR.p(0, 0),
                                        rate_func=smooth), self.pose_anim(point=MIR.p(2.0, 0.4)), rt=0.8)
        self.go(w("Same shape."), FillPulse(redM), FillPulse(redC), rt=0.35)
        o1 = tex("1", size=44, color=BG).move_to(MIR.p(0.32, 2.05))
        o2 = tex("1", size=44, color=BG).move_to(MIR.p(2.05, 0.32))
        ck = check_mark(top.get_right() + RIGHT * 0.45)
        self.go(w("Same area."), FadeIn(o1, scale=1.3), FadeIn(o2, scale=1.3), Create(ck), rt=0.35)
        self.retire_all()
        self.finish()
