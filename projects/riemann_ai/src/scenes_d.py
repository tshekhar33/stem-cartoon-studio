"""Chapters 14-17: two walls, what 7/8 buys, the honest limits, the gap (3:39-5:09)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, pulse, tint_pulse
from components import (axes2, polyline, quote_card, page_stack, check_mark, cross_mark, hatch)
from scenes_c import BIG, s12_end

GUIDE_MID = np.array([-0.4, -2.85, 0])  # Delta's spot between the strip and the lane (S14-S17)

# The zoom panel magnifies real parts 3/4..1 and heights t = 36..60 of the big strip into the top
# of the lane, so the 7/8 and 11/12 walls (0.11 apart on the strip) read as two different walls.
Z0, ZS = 0.75, 23.0
ZY0, ZY1 = 1.35, 3.25
ZT0, ZT1 = 36.0, 60.0


def zx(s):
    return Z0 + (s - 0.75) * ZS


def zp(s, t):
    return np.array([zx(s), ZY0 + (t - ZT0) / (ZT1 - ZT0) * (ZY1 - ZY0), 0.0])


def z_zone(s0, s1, opacity):
    a, b = zp(s0, ZT0), zp(s1, ZT1)
    body = Rectangle(width=b[0] - a[0], height=b[1] - a[1], stroke_width=0, fill_color=RED,
                     fill_opacity=opacity).move_to((a + b) / 2)
    g = VGroup(body, hatch(a[0], a[1], b[0], b[1], spacing=0.22))
    g.set_z_index(1)
    return g


def z_wall(s, dashed=False):
    a, b = zp(s, ZT0), zp(s, ZT1)
    if dashed:
        m = DashedLine(a, b, color=RED, stroke_width=5.5, dash_length=0.16, dashed_ratio=0.55)
    else:
        m = Line(a, b, color=RED, stroke_width=7)
    return m.set_z_index(5)


def z_label(s, frac):
    return tex(frac, size=34, color=RED_TXT).next_to(zp(s, ZT0), DOWN, 0.08)


def zoom_base():
    """The box on the big strip, its connector lines, and the panel with the old edge at 1.

    The 1896 sliver is left out of the zoom: the hatched zones cover it, and drawn at this
    magnification it read as a third wall."""
    lo, hi = BIG.p(0.75, ZT0), BIG.p(1.0, ZT1)
    box = Rectangle(width=hi[0] - lo[0] + 0.08, height=hi[1] - lo[1] + 0.06, stroke_color=INK,
                    stroke_width=2.5).move_to((lo + hi) / 2 + RIGHT * 0.01).set_z_index(9)
    a, b = zp(0.75, ZT0), zp(1.0, ZT1)
    inside = Rectangle(width=b[0] - a[0], height=b[1] - a[1], stroke_color=CONTEXT, stroke_width=2,
                       fill_color=PANEL, fill_opacity=1).move_to((a + b) / 2).set_z_index(0)
    con = VGroup(Line(box.get_corner(UR), inside.get_corner(UL)),
                 Line(box.get_corner(DR), inside.get_corner(DL))).set_stroke(CONTEXT, 2, opacity=0.8)
    con.set_z_index(8)
    edge = Line(zp(1, ZT0), zp(1, ZT1), color=RED, stroke_width=7).set_z_index(4)
    one = tex("1", size=34, color=CONTEXT).next_to(zp(1, ZT0), DOWN, 0.14)
    return box, con, VGroup(inside, edge, one)


def zoom_headline():
    return VGroup(z_zone(11 / 12, 1, 0.13), z_wall(11 / 12, dashed=True)), z_label(11 / 12, r"\tfrac{11}{12}")


def zoom_checked():
    return z_zone(7 / 8, 11 / 12, 0.2), z_wall(7 / 8), z_label(7 / 8, r"\tfrac{7}{8}")


def tighter():
    y = ZY1 + 0.32
    ta = Arrow([zx(11 / 12), y, 0], [zx(7 / 8), y, 0], buff=0, color=RED, stroke_width=4, tip_length=0.16,
               max_tip_length_to_length_ratio=0.3)
    tl = txt("tighter", 24, RED_TXT).next_to(ta, LEFT, 0.15)
    return VGroup(ta, tl)


def headline_walls():
    """The 1/12 and 11/12 walls from S13 (dashed: not machine-checked)."""
    walls = VGroup(BIG.wall(1 / 12, dashed=True), BIG.wall(11 / 12, dashed=True))
    zones = VGroup(BIG.ruled_out(0, 1 / 12), BIG.ruled_out(11 / 12, 1))
    labs = VGroup(tex(r"\tfrac{1}{12}", size=34, color=RED_TXT).next_to(BIG.p(1 / 12, BIG.T), UP, 0.08),
                  tex(r"\tfrac{11}{12}", size=34, color=RED_TXT).next_to(BIG.p(11 / 12, BIG.T), UP, 0.08))
    return walls, zones, labs


def checked_walls():
    """The 1/8 and 7/8 walls (solid: checked by Lean). Their labels replace the 1/12 ones on the strip."""
    walls = VGroup(BIG.wall(1 / 8), BIG.wall(7 / 8))
    zones = VGroup(BIG.ruled_out(1 / 12, 1 / 8, opacity=0.2), BIG.ruled_out(7 / 8, 11 / 12, opacity=0.2))
    labs = VGroup(tex(r"\tfrac{1}{8}", size=34, color=RED_TXT).next_to(BIG.p(1 / 8, BIG.T), UP, 0.08),
                  tex(r"\tfrac{7}{8}", size=34, color=RED_TXT).next_to(BIG.p(7 / 8, BIG.T), UP, 0.08))
    return walls, zones, labs


def strip_base():
    g, t_ax, dz, oh, re, sl = s12_end()
    return VGroup(g, t_ax, dz, oh, re, sl), g


def row(*parts, buff=0.18):
    return VGroup(*parts).arrange(RIGHT, buff=buff)


def wall_icon(dashed=False):
    if dashed:
        return DashedLine(DOWN * 0.2, UP * 0.2, color=RED, stroke_width=5, dash_length=0.08)
    return Line(DOWN * 0.2, UP * 0.2, color=RED, stroke_width=6)


CA, CB = 0.55, 3.85          # left edges of the two card columns
ROW_Y = (0.45, -0.02, -0.47, -0.9, -1.42)
BASE_Y = -2.85               # the stacks stand on Delta's ground line


def place_rows(rows, x0):
    for m, y in zip(rows, ROW_Y):
        m.move_to([0, y, 0]).align_to([x0, 0, 0], LEFT)


def walls_row(dashed, a, b):
    return row(wall_icon(dashed), txt("walls", 22), tex(a, size=34, color=RED_TXT), txt("and", 22),
               tex(b, size=34, color=RED_TXT), buff=0.14)


def card_a():
    rows = VGroup(txt("30 September", 26, INK, weight=BOLD), walls_row(False, r"\tfrac18", r"\tfrac78"),
                  txt("199 pages", 22), txt("checked by Lean", 22))
    place_rows(rows, CA)
    stack = page_stack(199, per=0.008, width=0.85).move_to([CA + 0.45, BASE_Y, 0], aligned_edge=DOWN)
    ck = check_mark(rows[3].get_right() + RIGHT * 0.3, size=0.26)
    return rows, stack, ck


def card_b():
    x = cross_mark(ORIGIN, size=0.2, color=PURPLE, width=5)
    rows = VGroup(txt("5 October", 26, INK, weight=BOLD), walls_row(True, r"\tfrac1{12}", r"\tfrac{11}{12}"),
                  txt("49 pages", 22), row(x, txt("not machine-checked", 20), buff=0.16),
                  VGroup(txt("the only one of the 722", 18, CONTEXT),
                         txt("a person edited", 18, CONTEXT)).arrange(DOWN, buff=0.06, aligned_edge=LEFT))
    place_rows(rows, CB)
    stack = page_stack(49, per=0.008, width=0.85).move_to([CB + 0.45, BASE_Y, 0], aligned_edge=DOWN)
    return rows, stack, x


def dunn_quote():
    q = quote_card("“a surprising synthesis\nof well-known ideas”",
                   "Alexander Dunn, Georgia Tech, in Quanta", width=5.9, size=32)
    return q.move_to([LANE_X, -0.15, 0])


def dunn_chip():
    chip = VGroup(txt("2021 formula", 28, INK), txt("Radziwiłł and Dunn", 20, CONTEXT)).arrange(DOWN, buff=0.08)
    chip_p = RoundedRectangle(width=chip.width + 0.5, height=chip.height + 0.35, corner_radius=0.14,
                              stroke_color=TEAL, stroke_width=3, fill_color=BG, fill_opacity=1)
    chip_g = VGroup(chip_p, chip).move_to([LANE_X, -2.25, 0])
    chip.move_to(chip_p)
    link = Arrow(chip_g.get_left(), BIG.p(11 / 12, 8) + RIGHT * 0.12, buff=0.1, color=TEAL, stroke_width=3,
                 tip_length=0.16).set_z_index(8)
    return chip_g, link


# ---------------------------------------------------------------- S14: the two walls
class S14TwoWalls(Film):
    def construct(self):
        w = self.w
        base, g = strip_base()
        hw, hz, hl = headline_walls()
        q = dunn_quote()
        chip_g, link = dunn_chip()
        self.add(base, hz, hw, hl, q, chip_g, link)
        self.guide_at(GUIDE_LANE, point=chip_g.get_bottom())

        # Delta walks to the middle so the lane can hold the zoom and both papers
        t0 = w("Now the part")
        path = lambda s: GUIDE_LANE + (GUIDE_MID - GUIDE_LANE) * s
        sw = ValueTracker(0.0)
        self.begin_walk(t0, path, sw, 3)
        self.go(t0, sw.animate.set_value(1.0), FadeOut(VGroup(q, chip_g, link)), rt=1.3, rate_func=linear)
        self.end_walk(path)
        self.go(w("skip."), StrokePulse(hw, factor=1.6), rt=0.4)

        box, con, zb = zoom_base()
        zh, zhl = zoom_headline()
        self.go(w("There are two"), Create(box), Create(con), FadeIn(zb), FadeIn(zh), FadeIn(zhl),
                self.pose_anim(point=zp(0.9, 50)), rt=0.5)
        cw, cz, cl = checked_walls()
        zc, zcw, zcl = zoom_checked()
        wl, wr = ValueTracker(1 / 12), ValueTracker(11 / 12)
        moving = always_redraw(lambda: VGroup(BIG.wall(wl.get_value()), BIG.wall(wr.get_value()),
                                              z_wall(wr.get_value())))
        self.add(wl, wr)
        self.go(w("walls.", after=222.0), FadeIn(moving), rt=0.15)
        self.go(self.now, wl.animate.set_value(1 / 8), wr.animate.set_value(7 / 8), FadeIn(cz), FadeIn(zc), rt=0.7)
        self.snap(self.now, VGroup(cw, zcw), remove=[moving])
        self.go(self.now, FadeOut(hl), FadeIn(cl), FadeIn(zcl), rt=0.3)

        A, sa, ck = card_a()
        B, sb, xb = card_b()
        self.go(w("The first paper,"), FadeIn(A[0]), GrowFromEdge(sa, DOWN), self.pose_anim(point=A[0].get_left()), rt=0.5)
        self.go(w("walls", after=226.0), FadeIn(A[1]), rt=0.35)
        self.go(w("eighths.", after=227.5), StrokePulse(VGroup(cw, zcw), factor=1.7),
                *[pulse(m, 1.3) for m in (*cl, zcl)], rt=0.4)
        self.go(w("hundred and ninety-nine"), FadeIn(A[2]), pulse(sa, 1.05), rt=0.4)
        self.go(w("computer", after=230.0), FadeIn(A[3]), rt=0.35)
        self.go(w("verified"), Create(ck), rt=0.35)

        self.go(w("Five days"), FadeIn(B[0]), self.pose_anim(point=B[0].get_left()), rt=0.4)
        self.go(w("looser"), FadeIn(B[1]), rt=0.35)
        self.go(w("twelfths."), StrokePulse(VGroup(hw, zh[1]), factor=1.7), pulse(zhl, 1.3), rt=0.4)
        self.go(w("Forty-nine"), GrowFromEdge(sb, DOWN), FadeIn(B[2]), rt=0.4)
        self.go(w("not machine-checked,"), FadeIn(B[3][1]), Create(xb), rt=0.4)
        self.go(w("the only one"), FadeIn(B[4]), self.pose_anim(point=B[4].get_left()), rt=0.4)
        self.go(w("person"), pulse(B[4][1], 1.12), rt=0.45)
        ring_b = SurroundingRectangle(VGroup(B, sb), color=PURPLE, buff=0.12, corner_radius=0.12, stroke_width=3)
        self.go(w("That's the one"), Create(ring_b), rt=0.45)
        self.go(w("shorter."), pulse(sb, 1.25), pulse(B[2], 1.1), rt=0.45)
        tg = tighter()
        self.go(w("tighter"), GrowArrow(tg[0]), FadeIn(tg[1]), StrokePulse(VGroup(cw, zcw), factor=1.8),
                FadeOut(ring_b), self.pose_anim(point=zp(7 / 8, 50)), rt=0.45)
        ring_a = SurroundingRectangle(VGroup(A, sa, ck), color=ACTIVE, buff=0.12, corner_radius=0.12, stroke_width=3)
        self.go(w("machine checked."), Create(ring_a), pulse(ck, 1.4), self.pose_anim(point=ck.get_center()), rt=0.45)
        self.finish()


def s14_end():
    base, g = strip_base()
    hw, hz, hl = headline_walls()
    cw, cz, cl = checked_walls()
    box, con, zb = zoom_base()
    zh, zhl = zoom_headline()
    zc, zcw, zcl = zoom_checked()
    A, sa, ck = card_a()
    B, sb, xb = card_b()
    ring_a = SurroundingRectangle(VGroup(A, sa, ck), color=ACTIVE, buff=0.12, corner_radius=0.12, stroke_width=3)
    zoom = VGroup(box, con, zb, zh, zhl, zc, zcw, zcl, tighter())
    return base, g, (hw, hz), (cw, cz, cl), zoom, VGroup(A, sa, ck, B, sb, ring_a), ck


# ---------------------------------------------------------------- S15: what 7/8 buys
PO = np.array([0.75, -2.25, 0])
PW, PH, PY = 5.2, 4.7, 300000.0
XS = np.linspace(1.0, 1.0e6, 500)


def p_pt(x, y):
    return PO + np.array([x / 1.0e6 * PW, y / PY * PH, 0])


def radz_quote():
    q = quote_card("“In a sense, the vast majority\nof consequences of RH already\nfollow from quasi-RH.”",
                   "Maksym Radziwiłł, NYU, in Quanta", width=6.0, size=30)
    q.move_to([LANE_X + 0.25, 0.55, 0])
    gloss = VGroup(txt("RH: the Riemann hypothesis", 20, CONTEXT),
                   txt("quasi-RH: a straight wall, like the one at 7/8", 20, CONTEXT)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    gloss.next_to(q, DOWN, 0.25).align_to(q, LEFT).shift(RIGHT * 0.3)
    return q, gloss


class S15Buys(Film):
    def construct(self):
        w = self.w
        base, g, (hw, hz), (cw, cz, cl), zoom, cards, ck = s14_end()
        self.add(base, hz, hw, cz, cw, cl, zoom, cards)
        self.guide_at(GUIDE_MID, point=ck.get_center())
        self.go(w("What does"), FadeOut(cards), FadeOut(zoom), self.pose_anim(point=BIG.p(7 / 8, 50)), rt=0.4)
        self.go(w("seven eighths", after=251.5), StrokePulse(cw[1], factor=1.8), pulse(cl[1], 1.4), rt=0.45)
        ax = axes2(PO, PW + 0.3, PH + 0.25)
        xl = VGroup(tex(r"10^6", size=30, color=CONTEXT).next_to(p_pt(1e6, 0), DOWN, 0.14),
                    Line(p_pt(1e6, 0) + DOWN * 0.08, p_pt(1e6, 0) + UP * 0.08, color=CONTEXT, stroke_width=2.5))
        yl = txt("how far off", 22, CONTEXT).next_to(ax.v.get_end(), RIGHT, 0.12)
        ceil_v = XS ** 0.875
        ceil = polyline([p_pt(x, y) for x, y in zip(XS, ceil_v)], RED, 5, z=5)
        above = VMobject(fill_color=RED, fill_opacity=0.1, stroke_width=0)
        top_pts = [p_pt(x, y) for x, y in zip(XS, ceil_v)]
        above.set_points_as_corners(top_pts + [p_pt(1e6, PY), p_pt(0, PY), top_pts[0]])
        above.set_z_index(1)
        c_lab = tex(r"x^{7/8}", size=40, color=RED_TXT).next_to(p_pt(7.0e5, 7.0e5 ** 0.875), UL, 0.05)
        ruled = txt("ruled out", 22, RED_TXT).move_to(p_pt(2.6e5, 2.55e5))
        self.go(w("If it holds,"), Create(ax), FadeIn(xl), FadeIn(yl), self.pose_anim(point=p_pt(0, 1e5)), rt=0.4)
        self.go(w("error", after=254.0), Create(ceil), self.pose_anim(point=p_pt(4e5, 1.0e5)), rt=0.8)
        self.go(w("faster"), FadeIn(above), FadeIn(ruled), rt=0.4)
        self.go(w("seven eighths.", after=256.5), FadeIn(c_lab), rt=0.35)
        c_dot = Dot(p_pt(1e6, 10 ** 5.25), radius=0.08, color=RED).set_z_index(7)
        c_val = tex(r"177{,}828", size=32, color=RED_TXT).next_to(c_dot, UP, 0.15).shift(LEFT * 0.55)
        self.go(self.now, FadeIn(c_dot, scale=1.5), FadeIn(c_val), rt=0.3)
        sq_v = np.sqrt(XS)
        sq = polyline([p_pt(x, y) for x, y in zip(XS, sq_v)], TEAL, 5, z=6)
        gap = VMobject(fill_color=PURPLE, fill_opacity=0.18, stroke_width=0)
        gp = [p_pt(x, y) for x, y in zip(XS, ceil_v)] + [p_pt(x, y) for x, y in zip(XS[::-1], sq_v[::-1])]
        gap.set_points_as_corners(gp + [gp[0]])
        gap.set_z_index(2)
        s_lab = tex(r"\sqrt{x}", size=38, color=TEAL).next_to(p_pt(1e6, 1000), UP, 0.12).shift(LEFT * 0.5)
        self.go(w("still far"), FadeIn(gap), rt=0.4)
        self.go(w("square root."), Create(sq), FadeIn(s_lab), self.pose_anim(point=p_pt(8e5, 2e4)), rt=0.5)
        plot = VGroup(ax, xl, yl, ceil, above, c_lab, ruled, c_dot, c_val, sq, gap, s_lab)
        q, gloss = radz_quote()
        self.go(w("But one"), FadeOut(plot), rt=0.35)
        self.go(w("mathematician", after=260.0), FadeIn(q, shift=UP * 0.15), self.pose_anim(point=q.get_corner(DL)), rt=0.45)
        self.go(w("says"), FadeIn(gloss), rt=0.35)
        self.go(w("vast majority"), pulse(q.quote, 1.04), rt=0.45)
        self.go(w("Riemann", after=265.0), pulse(gloss[0], 1.08), rt=0.4)
        self.go(w("follow."), StrokePulse(cw, factor=1.5), rt=0.4)
        self.finish()


# ---------------------------------------------------------------- S16: the honest limits
def s15_end():
    base, g, (hw, hz), (cw, cz, cl), zoom, cards, ck = s14_end()
    q, gloss = radz_quote()
    return base, g, (hw, hz), (cw, cz, cl), VGroup(q, gloss), q


def tick_box():
    return RoundedRectangle(width=0.42, height=0.42, corner_radius=0.06, stroke_color=CONTEXT, stroke_width=3)


RX = 1.0           # left edge of the limits list


def limit_rows():
    r1 = row(tick_box(), txt("peer review: not yet", 28), buff=0.25)
    r1.move_to([0, 2.35, 0]).align_to([RX, 0, 0], LEFT)
    r2 = VGroup(Text("“horribly written”", font=SANS, font_size=30, color=INK, slant=ITALIC),
                txt("Maksym Radziwiłł", 20, CONTEXT)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    r2.move_to([0, 1.2, 0]).align_to([RX, 0, 0], LEFT)
    r3 = VGroup(VGroup(txt("a theorem only after", 26), txt("people check every detail", 26)).arrange(DOWN, buff=0.06, aligned_edge=LEFT),
                txt("Peter Sarnak, Princeton", 20, CONTEXT)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    r3.move_to([0, -0.35, 0]).align_to([RX, 0, 0], LEFT)
    hp = RoundedRectangle(width=6.0, height=1.0, corner_radius=0.1, stroke_color=INK, stroke_width=2.5,
                          fill_color=BG, fill_opacity=1)
    ht = txt("AI solves the Riemann hypothesis!", 26, INK, weight=BOLD)
    if ht.width > 5.4:
        ht.scale_to_fit_width(5.4)
    head = VGroup(hp, ht).move_to([LANE_X, -1.9, 0])
    ht.move_to(hp)
    st = Line(ht.get_left() + LEFT * 0.1, ht.get_right() + RIGHT * 0.1, color=PURPLE, stroke_width=6).set_z_index(9)
    return r1, r2, r3, head, st


class S16Limits(Film):
    def construct(self):
        w = self.w
        base, g, (hw, hz), (cw, cz, cl), qg, q = s15_end()
        self.add(base, hz, hw, cz, cw, cl, qg)
        self.guide_at(GUIDE_MID, point=q.get_corner(DL))
        r1, r2, r3, head, st = limit_rows()
        self.go(w("It isn't peer"), FadeOut(qg), rt=0.3)
        self.go(w("peer"), FadeIn(r1, shift=RIGHT * 0.1), self.pose_anim(point=r1.get_left()), rt=0.4)
        self.go(w("called both"), FadeIn(r2[1]), rt=0.3)
        self.go(w("horribly"), FadeIn(r2[0], shift=UP * 0.08), self.pose_anim(point=r2.get_left()), rt=0.4)
        self.go(w("Peter Sarnak"), FadeIn(r3[1]), rt=0.3)
        self.go(w("theorem"), FadeIn(r3[0], shift=UP * 0.08), self.pose_anim(point=r3.get_left()), rt=0.4)
        self.go(w("every detail."), pulse(r3[0][1], 1.05), rt=0.4)
        self.go(w("When I first"), FadeIn(head, shift=UP * 0.1), self.pose_anim(point=head.get_left()), rt=0.4)
        self.go(w("solved."), pulse(head, 1.04), rt=0.4)
        self.go(w("It isn't.", after=280.5), Create(st), head.animate.set_opacity(0.5), rt=0.35)
        self.finish()


# ---------------------------------------------------------------- S17: the gap
class S17Gap(Film):
    def construct(self):
        w = self.w
        base, g, (hw, hz), (cw, cz, cl), qg, q = s15_end()
        r1, r2, r3, head, st = limit_rows()
        head.set_opacity(0.5)
        r_all = VGroup(r1, r2, r3, head, st)
        self.add(base, hz, hw, cz, cw, cl, r_all)
        self.guide_at(GUIDE_MID, point=head.get_left())

        self.go(w("So did AI"), FadeOut(r_all), rt=0.3)
        qn = VGroup(txt("every zero on the", 30), tex(r"\tfrac12", size=44, color=TEAL), txt("line?", 30)).arrange(RIGHT, buff=0.15)
        qn.move_to([LANE_X, 2.2, 0])
        self.go(w("Riemann", after=283.0), FadeIn(qn), StrokePulse(g.half, factor=1.8), self.pose_anim(point=qn.get_left()), rt=0.4)
        no = VGroup(cross_mark(ORIGIN, size=0.3, color=PURPLE, width=6), txt("not proved", 28, PURPLE)).arrange(RIGHT, buff=0.25)
        no.next_to(qn, DOWN, 0.3)
        self.go(w("No."), FadeIn(no, scale=1.1), rt=0.35)
        wq = VGroup(txt("a new wall at", 28), tex(r"\tfrac78", size=40, color=RED_TXT), txt("from old ideas?", 28)).arrange(RIGHT, buff=0.15)
        wq.move_to([LANE_X, 0.35, 0])
        self.go(w("Did it connect"), FadeIn(wq), rt=0.4)
        self.go(w("wall", after=287.0), StrokePulse(cw, factor=1.8), pulse(cl[1], 1.3), self.pose_anim(point=BIG.p(7 / 8, 45)), rt=0.45)
        yes = txt("it looks that way", 28, INK).next_to(wq, DOWN, 0.25)
        self.go(w("It looks"), FadeIn(yes), rt=0.35)

        gap_r = BIG.gap(0.5, 7 / 8, opacity=0.28)
        gap_l = BIG.gap(1 / 8, 0.5, opacity=0.14)
        self.go(w("between", after=290.5), FadeOut(VGroup(qn, no, wq, yes)), FadeIn(gap_r), FadeIn(gap_l),
                self.pose_anim(point=BIG.p(0.7, 30)), rt=0.3)
        self.go(w("seven eighths", after=291.2), pulse(cl[1], 1.4), rt=0.35)
        self.go(w("one half,", after=292.0), pulse(g.labs.half, 1.5), StrokePulse(g.half, factor=1.6), rt=0.35)
        gl = txt("the gap", 30, PURPLE).move_to([LANE_X - 1.2, 1.0, 0])
        arr = Arrow(gl.get_left(), BIG.p(0.69, 36), buff=0.12, color=PURPLE, stroke_width=4, tip_length=0.18)
        self.go(w("gap"), FadeIn(gl), GrowArrow(arr), rt=0.4)
        self.go(w("crossed."), pulse(gap_r, 1.02), rt=0.4)
        qm = tex("?", size=120, color=PURPLE).move_to(BIG.p(0.69, 26)).set_z_index(9)
        self.go(w("What's hiding"), FadeIn(qm, scale=1.5), FadeOut(gl), FadeOut(arr), rt=0.4)
        self.go(w("it?", after=296.5), pulse(qm, 1.15), rt=0.4)

        # end-screen tail: everything leaves except Delta, who waves at the lower left
        t_tail = w("it?", after=296.5, end=True) + 0.5
        mobs = [m for m in self.mobjects if m is not self.bg and m is not self.guide and not isinstance(m, ValueTracker)]
        self.go(t_tail, *[FadeOut(m) for m in mobs], rt=0.5)
        start = self.guide_pos.copy()
        end = np.array([-5.6, -2.6, 0])
        self.walk(self.now + 0.1, lambda s: start + (end - start) * s, rt=1.6, steps=4)
        self.wave(self.now, self.END - self.now - 0.2)
        self.finish()
