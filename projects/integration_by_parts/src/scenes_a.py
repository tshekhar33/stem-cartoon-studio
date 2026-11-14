"""Chapters 1-4: the log x bet, the promise, the growing rectangle, adding the strips (0:00-1:41)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, FillPulse, pulse, tint_pulse
from components import (axes, curve, region_under, region_left, rect, tick, poly, grey_fill,
                        red_style, check_mark, strike, Choice, countdown_ring, card_minus, card_u,
                        card_di, card_loop, gen_red, gen_grey, gen_curve, delta)

E = np.e
GUIDE_LANE = np.array([6.05, -2.8, 0])     # Delta's spot at the foot of the equation lane


# ---------------------------------------------------------------- the log x picture
def log_world():
    W = VGroup()
    W.ax = axes(LOG, -0.15, 3.25, -0.42, 1.38)
    W.cv = curve(LOG, np.log, 0.82, 3.05)
    W.red = region_under(LOG, np.log, 1, E)
    W.grey = region_left(LOG, np.exp, 0, 1)
    W.big = rect(LOG, 0, 0, E, 1)
    W.t1 = tick(LOG, x=1, label="1")
    W.te = tick(LOG, x=E, label="e")
    W.ty = tick(LOG, y=1, label="1")
    W.lab = tex(r"\ln x", size=40).move_to(LOG.p(3.05, np.log(3.05)) + RIGHT * 0.5)
    W.red_c = LOG.p((E * E + 1) / 4, (E - 2) / 2)       # centroid of the red area
    W.grey_c = LOG.p((E + 1) / 4, 1 / (E - 1))          # centroid of the grey area
    return W


def lane_row(label, color, eq, y, eq_x=3.7):
    lab = txt(label, 26, color).move_to([0, y, 0]).align_to([0.75, 0, 0], LEFT)
    e = tex(eq, size=42).move_to([0, y, 0]).align_to([eq_x, 0, 0], LEFT)
    g = VGroup(lab, e)
    g.label, g.eq = lab, e
    return g


def s01_rows():
    r1 = lane_row("whole rectangle", INK, r"= e \approx 2.718", 1.3)
    r2 = lane_row("grey part", GREY_TXT, r"= e - 1 \approx 1.718", 0.3)
    r3 = lane_row("red area", RED_TXT, r"= 1", -0.7)
    ck = check_mark(r3.eq.get_right() + RIGHT * 0.5)
    return r1, r2, r3, ck


def formula(size=54):
    F = tex(r"\int u\,dv", "=", "uv", "-", r"\int v\,du", size=size)
    F[0].set_color(RED_TXT)
    F[4].set_color(GREY_TXT)
    return F


# ---------------------------------------------------------------- S01
class S01Hook(Film):
    def construct(self):
        w = self.w
        W = log_world()
        self.add(W.ax, W.t1, W.te, W.ty)
        self.guide_at(GUIDE_LANE)
        self.go(0.0, Create(W.cv), rt=0.3)
        self.go(w("red"), FadeIn(W.red), self.pose_anim(point=W.red_c), rt=0.5)
        self.go(w("under"), pulse(VGroup(W.t1.label, W.te.label), 1.25), rt=0.5)
        self.go(w("log x."), Write(W.lab), StrokePulse(W.cv), rt=0.5)
        q = tex("?", size=64, color=BG).move_to(W.red_c)
        self.go(w("exactly,"), FadeIn(q, scale=1.3), rt=0.4)
        integ = tex(r"\int_1^e \ln x\,dx", size=56).move_to([LANE_X, 1.6, 0])
        self.go(w("integrating"), Write(integ), self.pose_anim(point=integ.get_bottom()), rt=0.45)
        st = strike(integ)
        self.go(w("log x.", after=5.8), Create(st), rt=0.35)
        self.go(w("one rectangle."), Create(W.big), self.pose_anim(point=W.big.get_right()), rt=0.55)
        self.go(w("rectangle.") + 0.3, StrokePulse(W.big, factor=1.8), rt=0.6)

        # P1: the bet
        self.go(w("Quick test."), FadeOut(integ), FadeOut(st), rt=0.15)
        qrow = tex(r"\text{red area}", r"\approx", "?", size=46).move_to([LANE_X, 1.75, 0])
        qrow[0].set_color(RED_TXT)
        qrow[2].set_color(CORNER)
        self.go(w("test."), FadeIn(qrow, shift=DOWN * 0.1), rt=0.4)
        self.go(w("From one"), pulse(W.t1.label, 1.35), rt=0.4)
        self.go(w("e,", after=10.4), pulse(W.te.label, 1.35), rt=0.4)
        self.go(w("red area", after=11.0), FillPulse(W.red), self.pose_anim(point=W.red_c), rt=0.5)
        ch = [Choice(r"\tfrac{1}{2}"), Choice("1"), Choice("2")]
        for c, dx in zip(ch, (-1.75, 0.0, 1.75)):
            c.move_to([LANE_X + dx, 0.35, 0])
        self.go(w("half,"), FadeIn(ch[0], shift=UP * 0.15), rt=0.3)
        self.go(w("one,", after=13.0), FadeIn(ch[1], shift=UP * 0.15), rt=0.3)
        self.go(w("two?"), FadeIn(ch[2], shift=UP * 0.15), rt=0.3)
        tr = ValueTracker(0)
        ring = countdown_ring([LANE_X, -1.0, 0], tr)
        self.add(tr)
        self.go(w("Lock in"), FadeIn(ring), self.pose_anim(point=ch[1].get_bottom()), rt=0.3)
        t_g = w("guess.") + 0.3
        self.go(t_g, tr.animate.set_value(1), rt=w("Exactly", after=16) - t_g - 0.1, rate_func=linear)

        # P2: the reveal, read off the rectangle
        self.go(w("Exactly", after=16), *ch[1].lit(), ch[0].animate.set_opacity(0.3),
                ch[2].animate.set_opacity(0.3), FadeOut(ring), rt=0.35)
        one = tex("1", size=64, color=BG).move_to(W.red_c)
        self.snap(w("one.", after=18.0), one, remove=[q])
        self.go(self.now, pulse(one, 1.35), rt=0.4)
        r1, r2, r3, ck = s01_rows()
        self.go(w("The whole"), FadeOut(VGroup(*ch)), FadeOut(qrow), rt=0.3)
        self.go(w("rectangle", after=19.3), StrokePulse(W.big), FadeIn(r1.label),
                self.pose_anim(point=W.big.get_right()), rt=0.5)
        self.go(w("e.", after=20.0), Write(r1.eq), rt=0.4)
        self.go(w("grey part"), FadeIn(r2.label), rt=0.4)
        self.go(w("beside the curve"), FadeIn(W.grey), self.pose_anim(point=W.grey_c), rt=0.6)
        self.go(w("e minus one."), Write(r2.eq), rt=0.5)
        self.go(w("Take it away,"), W.grey.body.animate.set_fill(opacity=0.1), FadeIn(r3.label), rt=0.5)
        self.go(w("one is left."), Write(r3.eq), FillPulse(W.red), self.pose_anim(point=W.red_c), rt=0.3)
        self.go(w("left."), Create(ck), rt=0.35)
        self.finish()


def s01_end():
    W = log_world()
    W.grey.body.set_fill(opacity=0.1)
    one = tex("1", size=64, color=BG).move_to(W.red_c)
    rows = s01_rows()
    return W, one, rows


# ---------------------------------------------------------------- S02
class S02Promise(Film):
    def construct(self):
        w = self.w
        W, one, (r1, r2, r3, ck) = s01_end()
        self.add(W.ax, W.t1, W.te, W.ty, W.cv, W.red, W.grey, W.big, W.lab, one, r1, r2, r3, ck)
        self.guide_at(GUIDE_LANE, point=W.red_c)
        self.go(w("That rectangle"), FadeOut(VGroup(r1, r2, r3, ck)), FadeOut(one),
                W.grey.body.animate.set_fill(opacity=0.6), rt=0.4)
        title = txt("integration by parts", 30, CONTEXT).move_to([LANE_X + 0.4, 2.55, 0])
        self.go(w("integration by parts."), FadeIn(title), rt=0.4)
        F = formula().move_to([LANE_X + 0.4, 1.45, 0])
        self.go(w("The formula"), Write(F), self.pose_anim(point=F.get_bottom()), rt=1.2)
        self.go(w("minus sign"), tint_pulse(F[3], CORNER, 1.6), rt=0.6)
        L_red = tex(r"\int u\,dv", size=44, color=BG).move_to(W.red_c)
        L_grey = tex(r"\int v\,du", size=40, color=INK).move_to(W.grey_c)
        L_uv = tex("uv", size=44).next_to(W.big, UP, 0.12)
        self.go(w("describes"), TransformFromCopy(F[0], L_red), TransformFromCopy(F[4], L_grey),
                TransformFromCopy(F[2], L_uv), self.pose_anim(point=W.red_c), rt=0.9)

        # the promises
        self.go(w("By the end,"), FadeOut(title), F.animate.scale(0.8).move_to([LANE_X + 0.4, 2.45, 0]), rt=0.5)
        c1 = card_minus().move_to([LANE_X - 1.85, 0.55, 0])
        c2 = card_u().move_to([LANE_X, 0.55, 0])
        c3 = card_di().move_to([LANE_X + 1.85, 0.55, 0])
        self.go(w("minus sign", after=35.5), FadeIn(c1, shift=UP * 0.15), tint_pulse(F[3], CORNER, 1.5),
                self.pose_anim(point=c1.get_bottom()), rt=0.45)
        self.go(w("pick u"), FadeIn(c2, shift=UP * 0.15), rt=0.45)
        self.go(w("D-I table"), FadeIn(c3, shift=UP * 0.15), self.pose_anim(point=c3.get_bottom()), rt=0.45)
        c4 = card_loop(blur=True).move_to([LANE_X, -1.2, 0])
        self.go(w("one integral"), FadeIn(c4, shift=UP * 0.15), self.pose_anim(point=c4.get_right()), rt=0.45)
        self.go(w("coming back"), Rotating(c4.arrow, angle=-TAU, about_point=c4.arrow[0].get_arc_center(),
                                          rate_func=smooth), rt=1.0)
        self.go(w("picture solves"), FillPulse(W.red), FillPulse(W.grey.body),
                self.pose_anim(point=W.red_c), rt=0.6)
        self.retire_all()
        self.finish()


# ---------------------------------------------------------------- the growing rectangle
V0R, U0R, D0 = 2.6, 1.8, 0.5        # the rectangle of chapter 3 and its first growth step
GUIDE_GROUND = np.array([-0.55, -2.6, 0])


class GrowParts:
    """The chapter-3 rectangle and the three pieces of new area, all driven by one tracker d."""

    def __init__(self, d0=0.0):
        self.d = ValueTracker(d0)
        self.a_band, self.a_div = ValueTracker(0), ValueTracker(0)
        self.a_red, self.a_grey, self.a_corner = ValueTracker(0), ValueTracker(0), ValueTracker(0)
        self.ax = axes(GEN, -0.12, 4.55, -0.12, 3.2)
        self.base = rect(GEN, 0, 0, V0R, U0R, fill=PANEL, fill_opacity=1, z=1)
        self.u_line = Line(GEN.p(0, 0), GEN.p(0, U0R), color=U_COL, stroke_width=8).set_z_index(4)
        self.v_line = Line(GEN.p(0, 0), GEN.p(V0R, 0), color=V_COL, stroke_width=8).set_z_index(4)
        self.u_lab = tex("u", size=46, color=U_COL).next_to(self.u_line, LEFT, 0.22)
        self.v_lab = tex("v", size=46, color=V_COL).next_to(self.v_line, DOWN, 0.2)
        self.uv = tex("uv", size=48).move_to(GEN.p(V0R / 2, U0R / 2))
        d = self.d
        self.outline = always_redraw(lambda: rect(GEN, 0, 0, V0R + d.get_value(), U0R + d.get_value(), z=3))
        self.band = always_redraw(lambda: poly(
            [GEN.p(V0R, 0), GEN.p(V0R + d.get_value(), 0), GEN.p(V0R + d.get_value(), U0R + d.get_value()),
             GEN.p(0, U0R + d.get_value()), GEN.p(0, U0R), GEN.p(V0R, U0R)], INK, 0.13 * self.a_band.get_value()))
        self.red = always_redraw(lambda: rect(GEN, V0R, 0, V0R + d.get_value(), U0R, color=RED, width=2,
                                              fill=RED, fill_opacity=0.8 * self.a_red.get_value(), z=2)
                                 .set_stroke(opacity=self.a_red.get_value()))
        self.grey = always_redraw(lambda: rect(GEN, 0, U0R, V0R, U0R + d.get_value(), color=GREY_TXT, width=2,
                                               fill=GREY, fill_opacity=0.65 * self.a_grey.get_value(), z=2)
                                  .set_stroke(opacity=self.a_grey.get_value()))
        self.corner = always_redraw(lambda: rect(GEN, V0R, U0R, V0R + d.get_value(), U0R + d.get_value(),
                                                 color=CORNER, width=2, fill=CORNER,
                                                 fill_opacity=0.85 * self.a_corner.get_value(), z=2)
                                    .set_stroke(opacity=self.a_corner.get_value()))
        self.div = always_redraw(lambda: VGroup(
            DashedLine(GEN.p(V0R, U0R), GEN.p(V0R, U0R + d.get_value()), color=INK, stroke_width=2,
                       dash_length=0.06),
            DashedLine(GEN.p(V0R, U0R), GEN.p(V0R + d.get_value(), U0R), color=INK, stroke_width=2,
                       dash_length=0.06)).set_stroke(opacity=self.a_div.get_value()).set_z_index(4))
        self.l_udv = tex(r"u\,dv", size=42, color=RED_TXT)
        self.l_udv.add_updater(lambda m: m.next_to(GEN.p(V0R + d.get_value(), U0R * 0.5), RIGHT, 0.18))
        self.l_vdu = tex(r"v\,du", size=42, color=GREY_TXT)
        self.l_vdu.add_updater(lambda m: m.next_to(GEN.p(V0R * 0.5, U0R + d.get_value()), UP, 0.14))
        self.l_corner = tex(r"du\,dv", size=34, color=CORNER)
        self.l_corner.add_updater(lambda m: m.next_to(GEN.p(V0R + d.get_value(), U0R + d.get_value()), UR, 0.08))

    def trackers(self):
        return [self.d, self.a_band, self.a_div, self.a_red, self.a_grey, self.a_corner]


class S03Grow(Film):
    GUIDE_SCALE = 0.5

    def construct(self):
        w = self.w
        G = GrowParts()
        self.add(*G.trackers())
        self.guide_in(w("So where"), GUIDE_GROUND, Create(G.ax), rt=0.5)
        self.go(w("Start with"), GrowFromPoint(G.base, GEN.p(0, 0)), rt=0.6)
        self.go(w("One side"), self.pose_anim(point=G.u_line.get_center()), rt=0.3)
        self.go(w("u,", after=50.5), Create(G.u_line), FadeIn(G.u_lab), rt=0.3)
        self.go(w("the other"), self.pose_anim(point=G.v_line.get_center()), rt=0.3)
        self.go(w("v,", after=51.7), Create(G.v_line), FadeIn(G.v_lab), rt=0.4)
        self.go(w("area is"), FillPulse(G.base, add=0.5), self.pose_anim(point=G.base.get_center()), rt=0.5)
        self.go(w("u times v."), FadeIn(G.uv, scale=1.2), rt=0.4)
        self.go(w("Now let both"), pulse(G.uv, 1.2), self.pose_anim(point=GEN.p(V0R, U0R)), rt=0.4)
        self.add(G.outline, G.band, G.red, G.grey, G.corner, G.div)
        self.go(w("grow,"), G.d.animate.set_value(D0), rt=0.9)
        self.go(w("Don't watch"), G.u_line.animate.set_stroke(opacity=0.25),
                G.v_line.animate.set_stroke(opacity=0.25), rt=0.4)
        self.go(w("Watch the new"), G.a_band.animate.set_value(1), self.pose_anim(point=GEN.p(V0R + 0.2, U0R + 0.2)),
                rt=0.5)
        self.go(w("three pieces."), G.a_div.animate.set_value(1), rt=0.4)

        # strip up the side: u dv
        self.go(w("strip up"), G.a_red.animate.set_value(1), G.a_band.animate.set_value(0),
                self.pose_anim(point=GEN.p(V0R + 0.2, U0R * 0.5)), rt=0.45)
        self.go(w("u times a tiny"), G.u_line.animate.set_stroke(opacity=1), rt=0.3)
        self.go(self.now, StrokePulse(G.u_line, U_COL), rt=0.5)
        br_v = Brace(Line(GEN.p(V0R, 0), GEN.p(V0R + D0, 0)), DOWN, buff=0.06, color=V_COL)
        br_v_l = tex("dv", size=36, color=V_COL).next_to(br_v, DOWN, 0.06)
        self.go(w("bit of v."), FadeIn(br_v), FadeIn(br_v_l), rt=0.4)
        self.go(w("u d v.", after=65.5), FadeIn(G.l_udv, shift=LEFT * 0.1), rt=0.4)

        # strip along the top: v du
        self.go(w("strip along"), G.a_grey.animate.set_value(1),
                self.pose_anim(point=GEN.p(V0R * 0.5, U0R + 0.2)), rt=0.45)
        self.go(w("v times"), G.v_line.animate.set_stroke(opacity=1), rt=0.3)
        self.go(self.now, StrokePulse(G.v_line, V_COL), rt=0.5)
        br_u = Brace(Line(GEN.p(0, U0R), GEN.p(0, U0R + D0)), LEFT, buff=0.06, color=U_COL)
        br_u_l = tex("du", size=36, color=U_COL).next_to(br_u, LEFT, 0.06)
        self.go(w("bit of u,"), FadeIn(br_u), FadeIn(br_u_l), rt=0.4)
        self.go(w("v d u."), FadeIn(G.l_vdu, shift=DOWN * 0.1), rt=0.4)

        # the corner
        self.go(w("little corner."), G.a_corner.animate.set_value(1),
                self.pose_anim(point=GEN.p(V0R + 0.2, U0R + 0.2)), rt=0.3)
        self.go(w("corner.", after=72.4), FadeIn(G.l_corner), rt=0.35)

        # shrink the step: the corner goes much faster than the strips
        self.go(w("Grow each"), FadeOut(VGroup(br_v, br_v_l, br_u, br_u_l)), G.a_div.animate.set_value(0), rt=0.3)
        CA, CB = 2.0, 5.0      # column centres: step, corner
        hdr = VGroup(txt("grow each side by", 24, CONTEXT).move_to([CA, 2.0, 0]),
                     txt("corner", 24, CORNER).move_to([CB, 2.0, 0]))
        rowA = VGroup(tex("0.1", size=46).move_to([CA, 1.15, 0]), tex("0.01", size=46, color=CORNER).move_to([CB, 1.15, 0]))
        rowB = VGroup(tex("0.01", size=46).move_to([CA, 0.2, 0]), tex("0.0001", size=46, color=CORNER).move_to([CB, 0.2, 0]))
        self.go(w("tenth,"), FadeIn(hdr), FadeIn(rowA[0]), G.d.animate.set_value(0.24), rt=0.6)
        self.go(w("hundredth.", after=75.0), FadeIn(rowA[1]), rt=0.4)
        self.go(w("Grow by a hundredth,"), FadeIn(rowB[0]), G.d.animate.set_value(0.08), rt=0.6)
        ring = Circle(radius=0.34, color=CORNER, stroke_width=4).move_to(GEN.p(V0R + 0.04, U0R + 0.04))
        self.go(w("ten-thousandth."), FadeIn(rowB[1]), Create(ring), rt=0.45)
        to0 = tex(r"\to 0", size=46, color=CORNER).move_to([CB, -0.75, 0])
        self.go(w("vanishes."), G.a_corner.animate.set_value(0), FadeOut(ring), FadeOut(G.l_corner),
                FadeIn(to0), rt=0.5)
        self.go(w("strips survive."), FillPulse(G.red), FillPulse(G.grey), rt=0.6)

        # the product rule
        self.go(w("That's the product"), FadeOut(VGroup(hdr, rowA, rowB, to0)), rt=0.3)
        cap = txt("product rule", 26, CONTEXT).move_to([LANE_X, 1.95, 0])
        PR = tex(r"d(uv)", "=", r"u\,dv", "+", r"v\,du", size=54).move_to([LANE_X, 1.05, 0])
        PR[2].set_color(RED_TXT)
        PR[4].set_color(GREY_TXT)
        self.go(w("product"), FadeIn(cap), FadeIn(PR[0]), self.pose_anim(point=PR.get_left()), rt=0.4)
        self.go(w("rule,", after=82.8), FadeIn(PR[1]), TransformFromCopy(G.l_udv, PR[2]), rt=0.35)
        self.go(w("in one"), FadeIn(PR[3]), TransformFromCopy(G.l_vdu, PR[4]), rt=0.45)
        self.finish()


def s03_end():
    G = GrowParts(d0=0.08)
    G.a_red.set_value(1)
    G.a_grey.set_value(1)
    for m in (G.l_udv, G.l_vdu):
        m.update()
    cap = txt("product rule", 26, CONTEXT).move_to([LANE_X, 1.95, 0])
    PR = tex(r"d(uv)", "=", r"u\,dv", "+", r"v\,du", size=54).move_to([LANE_X, 1.05, 0])
    PR[2].set_color(RED_TXT)
    PR[4].set_color(GREY_TXT)
    return G, cap, PR


# ---------------------------------------------------------------- S04: add the strips
NSTEP = 6


def corner_pt(t):
    return GEN.p(V_of(t), U_of(t))


M_SUB = 16   # points per step, so the staircase and the smooth region morph point for point


def _t_of_v(v):
    return (v - 0.9) / 3.3


def _t_of_u(u):
    return max(0.0, (u - 0.6) / 2.3) ** (1 / 1.7)


def stair_red(n=NSTEP, smooth=False):
    ts = np.linspace(0, 1, n + 1)
    pts = [GEN.p(V_of(0), 0)]
    for k in range(1, n + 1):
        for v in np.linspace(V_of(ts[k - 1]), V_of(ts[k]), M_SUB):
            pts.append(GEN.p(v, U_of(_t_of_v(v)) if smooth else U_of(ts[k - 1])))
    pts.append(GEN.p(V_of(1), 0))
    return red_style(poly(pts, RED, 0.8))


def stair_grey(n=NSTEP, smooth=False):
    ts = np.linspace(0, 1, n + 1)
    pts = [GEN.p(0, U_of(0))]
    for k in range(1, n + 1):
        for u in np.linspace(U_of(ts[k - 1]), U_of(ts[k]), M_SUB):
            pts.append(GEN.p(V_of(_t_of_u(u)) if smooth else V_of(ts[k]), u))
    pts.append(GEN.p(0, U_of(1)))
    return poly(pts, GREY, 0.6)


def sum_eq():
    """Two lines: the strips on the left, the rectangle's growth on the right."""
    L1 = tex(r"\int u\,dv", "+", r"\int v\,du", size=46)
    L1[0].set_color(RED_TXT)
    L1[2].set_color(GREY_TXT)
    L2 = tex("=", r"(uv)_{\text{end}}", "-", r"(uv)_{\text{start}}", size=46)
    L1.move_to([LANE_X + 0.3, 1.0, 0])
    L2.next_to(L1, DOWN, 0.4).align_to(L1, LEFT).shift(LEFT * 0.3)
    return L1, L2


class S04Sum(Film):
    GUIDE_SCALE = 0.5

    def construct(self):
        w = self.w
        G, cap, PR = s03_end()
        self.add(*G.trackers(), G.ax, G.base, G.outline, G.red, G.grey, G.u_line, G.v_line, G.u_lab,
                 G.v_lab, G.uv, G.l_udv, G.l_vdu, cap, PR)
        G.u_line.set_stroke(opacity=1)
        G.v_line.set_stroke(opacity=1)
        self.guide_at(GUIDE_GROUND, point=PR.get_left())

        start = rect(GEN, 0, 0, V_of(0), U_of(0), fill=PANEL, fill_opacity=1, z=1)
        self.go(w("Now keep"), FadeOut(VGroup(G.red, G.grey, G.outline, G.u_line, G.v_line, G.u_lab, G.v_lab,
                                              G.uv, G.l_udv, G.l_vdu, cap)),
                PR.animate.scale(0.7).move_to([LANE_X, 2.7, 0]), Transform(G.base, start), rt=0.6)
        self.guide_scale = 0.38
        self.go(w("growing it,"), self.pose_anim(pos=corner_pt(0)), rt=0.5)
        ghost = DashedVMobject(rect(GEN, 0, 0, V_of(1), U_of(1), color=CONTEXT, width=3), num_dashes=60)
        self.go(w("big rectangle."), Create(ghost), rt=0.6)

        # six steps: each adds one strip of each kind and moves the corner along the curve
        ts = np.linspace(0, 1, NSTEP + 1)
        outline = rect(GEN, 0, 0, V_of(0), U_of(0), z=3)
        self.add(outline)
        reds, greys = VGroup(), VGroup()
        t0 = w("Every step")
        for k in range(1, NSTEP + 1):
            r = rect(GEN, V_of(ts[k - 1]), 0, V_of(ts[k]), U_of(ts[k - 1]), color=RED, width=2, fill=RED,
                     fill_opacity=0.8, z=0)
            g = rect(GEN, 0, U_of(ts[k - 1]), V_of(ts[k]), U_of(ts[k]), color=GREY_TXT, width=1.5, fill=GREY,
                     fill_opacity=0.6, z=0)
            reds.add(r)
            greys.add(g)
            self.go(t0 + 0.3 * (k - 1), FadeIn(r), FadeIn(g),
                    Transform(outline, rect(GEN, 0, 0, V_of(ts[k]), U_of(ts[k]), z=3)),
                    self.pose_anim(pos=corner_pt(ts[k])), rt=0.28)

        # add them all up: the staircase becomes the two smooth regions
        sr, sg = stair_red(), stair_grey()
        self.snap(w("Add them"), sr, sg, remove=[*reds, *greys])
        grey = gen_grey()
        cv = gen_curve()
        self.go(w("Add them"), Transform(sr, stair_red(smooth=True)), Transform(sg, stair_grey(smooth=True)), rt=0.5)
        self.go(w("up,", after=91.0), Create(cv), FadeIn(grey.edge), rt=0.6)
        big = rect(GEN, 0, 0, V_of(1), U_of(1), z=3)
        self.go(w("big rectangle", after=91.5), FadeOut(ghost), FadeOut(outline), FadeIn(big), rt=0.3)
        self.go(self.now, StrokePulse(big), rt=0.5)
        self.go(w("small one."), StrokePulse(G.base, CORNER), rt=0.6)

        L1, L2 = sum_eq()
        self.go(w("integral of u d v,"), FadeIn(L1[0], shift=UP * 0.1), FillPulse(sr),
                self.pose_anim(point=L1.get_left()), rt=0.45)
        self.go(w("plus"), FadeIn(L1[1]), rt=0.3)
        self.go(w("integral of v d u,"), FadeIn(L1[2], shift=UP * 0.1), FillPulse(sg), rt=0.45)
        self.go(w("equals"), FadeIn(L2[0]), rt=0.3)
        self.go(w("u v at the end,"), FadeIn(L2[1], shift=UP * 0.1), StrokePulse(big), rt=0.5)
        self.go(w("minus u v"), FadeIn(L2[2]), rt=0.3)
        self.go(w("u v at the start."), FadeIn(L2[3], shift=UP * 0.1), StrokePulse(G.base, CORNER), rt=0.5)
        self.finish()
