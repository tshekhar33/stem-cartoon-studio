"""Chapters 5-8: the line is the span, the repair with a tilted command, the plane, and a third
arrow that adds nothing (0:57-2:10)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, FillPulse, pulse
from components import (O, U, V, V2, W3, P, WIN, clip, recipe, v_turn, pattern, fabric, base_line, span_fill,
                        arrow, vec, vec_label, head, target, hop, cmd_icon, cmd_row, status, PANEL_Y, ICON_X,
                        check_mark, cross_mark, strike, card_panel, result_box, term_card)
from stage import Standing, u_arrow, u_label, v_arrow, v_label, v_label_turn, w_arrow, w_label, panel
from scenes_a import T1, LIFT, GrowArrow_, standing_flat, teaser_card


def eq2_status():
    eq2 = tex(r"=\,2\,", r"\mathbf{u}", size=40)
    eq2[1].set_color(TEAL)
    return status(eq2, "v")


def num(x, size=30, color=INK):
    return txt(f"{x:.1f}".replace("-", "−"), size, color, font=MONO)


def recipe_readout(a, b, y, size=46):
    """'a u + b v' with live numbers (signs folded into the operator)."""
    na = num(a, 30, INK)
    op = txt("−" if b < 0 else "+", 30, INK)
    nb = num(abs(b), 30, INK)
    g = VGroup(na, tex(r"\mathbf{u}", size=size, color=TEAL), op, nb, tex(r"\mathbf{v}", size=size, color=AMBER))
    g.arrange(RIGHT, buff=0.12)
    g[1].shift(DOWN * 0.03)
    g[4].shift(DOWN * 0.03)
    return g.move_to([LANE_X, y, 0])


def standing_tilted(**kw):
    return Standing(v=V, **kw)


# ---------------------------------------------------------------- S05: every recipe stays on the line
class S05Line(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        st = standing_flat()
        eq2 = eq2_status()
        self.add(*st.mobs(), eq2)

        # longer, shorter, forward, backward: each command only slides along the line
        ku, kv, hx = ValueTracker(1.0), ValueTracker(1.0), ValueTracker(O[0])
        ua = always_redraw(lambda: vec(ku.get_value() * U, TEAL, z=6))
        ul = always_redraw(lambda: vec_label("u", O, ku.get_value() * U, TEAL, side=-1 if ku.get_value() >= 0 else 1))
        va = always_redraw(lambda: vec(kv.get_value() * V2, AMBER, z=5))
        vl = always_redraw(lambda: vec_label("v", O, kv.get_value() * V2, AMBER, side=1, frac=0.75))
        hd = always_redraw(lambda: head([hx.get_value(), O[1], 0]))
        self.snap(w("Longer,"), ua, ul, va, vl, hd, remove=[st.u, st.ul, st.v, st.vl, st.h])
        tip = lambda k, d: O[0] + k * d[0]
        self.go(w("Longer,"), kv.animate.set_value(1.8), hx.animate.set_value(tip(1.8, V2)),
                self.pose_anim(point=O + 1.8 * V2), rt=0.45)
        self.go(w("shorter,"), kv.animate.set_value(0.5), hx.animate.set_value(tip(0.5, V2)), rt=0.45)
        self.go(w("forward,"), ku.animate.set_value(3.0), hx.animate.set_value(tip(3.0, U)), rt=0.45)
        self.go(w("backward,"), ku.animate.set_value(-3.0), hx.animate.set_value(tip(-3.0, U)),
                self.pose_anim(point=O - 3 * U), rt=0.65)
        self.go(w("both commands"), ku.animate.set_value(1.0), kv.animate.set_value(1.0),
                hx.animate.set_value(O[0]), rt=0.6)
        new, _ = st.refresh(V2)
        self.snap(self.now, *new, remove=[ua, ul, va, vl, hd])
        self.go(w("one line."), StrokePulse(st.line, INK, factor=2.4), self.pose_anim(point=O + 2.5 * U), rt=0.6)

        # joining them never leaves the line
        j1 = hop(O, O + U, TEAL, lift=LIFT, width=6)
        j2 = hop(O + U, O + U + V2, AMBER, lift=LIFT, width=6)
        end = O + U + V2
        side = DashedLine(end + UP * 0.25, end + UP * 1.75, color=PURPLE, stroke_width=4, dash_length=0.1)
        side_tip = arrow(end + UP * 1.5, end + UP * 1.85, PURPLE, width=4, tip=0.22, z=7)
        no = cross_mark(end + UP * 1.05, size=0.42, color=RED, width=6).set_z_index(9)
        self.go(w("Joining"), GrowArrow_(j1), st.h.animate.move_to(O + U), rt=0.3)
        self.go(w("them"), GrowArrow_(j2), st.h.animate.move_to(end), rt=0.3)
        self.go(w("sideways"), Create(side), FadeIn(side_tip), self.pose_anim(point=end + UP * 1.0), rt=0.4)
        self.go(w("movement."), Create(no), rt=0.35)

        # ...which is why the picture collapsed (replayed faintly)
        lam = ValueTracker(0.0)
        ghost = always_redraw(lambda: pattern(v_turn(lam.get_value()), 1.0, opacity=0.4))
        self.go(w("That is"), FadeOut(VGroup(j1, j2, side, side_tip, no)), st.h.animate.move_to(O), FadeIn(ghost),
                self.pose_anim(point=O + UP * 1.5), rt=0.45)
        self.go(w("picture"), lam.animate.set_value(1.0), rt=0.9, rate_func=smooth)
        two = txt("two commands", 30, INK).move_to([LANE_X, 1.05, 0])
        one = txt("one independent direction", 24, PURPLE).move_to([LANE_X, 0.5, 0])
        self.go(w("We had"), FadeOut(ghost), rt=0.4)
        self.go(w("two commands,"), FadeIn(two, shift=UP * 0.1), self.pose_anim(point=two.get_bottom()), rt=0.4)
        self.go(w("only one"), FadeIn(one, shift=UP * 0.1), rt=0.4)
        self.go(w("independent direction."), pulse(eq2, 1.25), self.pose_anim(point=eq2.get_bottom()), rt=0.5)
        dep = term_card("linearly dependent", RED_TXT, size=26).move_to([LANE_X, -0.3, 0])
        self.go(w("linearly"), FadeIn(dep, scale=1.08), self.pose_anim(point=dep.get_bottom()), rt=0.45)
        self.go(w("dependent."), StrokePulse(dep.box, RED, factor=1.8), rt=0.5)

        # the span: everything reachable, here one whole line
        a, b = clip(O, U)
        left = Line(O, a, color=ACTIVE, stroke_width=10, stroke_opacity=0.8).set_z_index(-3)
        right = Line(O, b, color=ACTIVE, stroke_width=10, stroke_opacity=0.8).set_z_index(-3)
        sp = txt("span", 32, ACTIVE, weight=MEDIUM).move_to([1.75, O[1] + 0.38, 0])
        self.go(w("reach"), Create(left), Create(right), self.pose_anim(point=b + LEFT * 0.6), rt=0.7)
        self.go(w("span."), FadeIn(sp, shift=UP * 0.1), rt=0.4)
        sp_lane = txt("span = this line", 30, ACTIVE).move_to([LANE_X, -1.25, 0])
        self.go(w("span is"), FadeIn(sp_lane, shift=UP * 0.1), rt=0.4)
        self.go(w("entire line,"), StrokePulse(VGroup(left, right), ACTIVE, factor=1.5), rt=0.6)
        chev = VGroup(*[arrow(p + d * 0.05, p + d * 0.42, ACTIVE, width=6, tip=0.24, z=4)
                        for p, d in ((a + RIGHT * 0.5, LEFT), (b + LEFT * 0.5, RIGHT))])
        self.go(w("extending"), FadeIn(chev, shift=RIGHT * 0.0), rt=0.4)
        self.go(w("screen."), *[x.animate.shift(d * 0.15) for x, d in zip(chev, (LEFT, RIGHT))], rt=0.3)
        self.retire_all(keep=st.keep())
        self.finish()


# ---------------------------------------------------------------- S06: the repair: a tilted command
def option_cards(y=0.75):
    ca = card_panel(1.85, 1.7).move_to([3.92, y, 0])
    cb = card_panel(1.85, 1.7).move_to([5.88, y, 0])
    sq = Square(0.85, stroke_color=ACTIVE, stroke_width=3, fill_color=ACTIVE, fill_opacity=0.3)
    sq.move_to(ca.get_center() + UP * 0.22)
    band = VGroup(Rectangle(width=1.05, height=0.36, stroke_width=0, fill_color=ACTIVE, fill_opacity=0.3),
                  Line(LEFT * 0.62, RIGHT * 0.62, color=ACTIVE, stroke_width=3).shift(UP * 0.18),
                  Line(LEFT * 0.62, RIGHT * 0.62, color=ACTIVE, stroke_width=3).shift(DOWN * 0.18))
    band.move_to(cb.get_center() + UP * 0.22)
    la = txt("whole surface", 19, INK).move_to(ca.get_center() + DOWN * 0.55)
    lb = txt("wider strip", 19, INK).move_to(cb.get_center() + DOWN * 0.55)
    A, B = VGroup(ca, sq, la), VGroup(cb, band, lb)
    q = txt("?", 40, PURPLE, weight=BOLD).move_to([4.9, y + 1.15, 0])
    return A, B, q


class S06Repair(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        st = standing_flat()
        self.add(*st.mobs())

        # the second command turns back up: a new direction
        lam = ValueTracker(1.0)
        va = always_redraw(lambda: v_arrow(v_turn(lam.get_value())))
        vl = always_redraw(lambda: v_label_turn(lam.get_value()))
        icon = always_redraw(lambda: cmd_icon(v_turn(lam.get_value()), AMBER, PANEL_Y["v"]))
        row = st.panel.rows["v"]
        self.at(w("Now"))
        row.remove(row.icon)
        self.snap(self.now, va, vl, icon, remove=[st.v, st.vl])
        self.go(w("Now"), lam.animate.set_value(0.0), self.pose_anim(point=O + V), rt=1.1, rate_func=smooth)
        row.icon = cmd_icon(V, AMBER, PANEL_Y["v"])
        row.add(row.icon)
        new, old = st.refresh(V)
        self.snap(self.now, *new, remove=[va, vl, icon] + old)
        self.go(w("tilted"), StrokePulse(st.v, AMBER, factor=2.0), rt=0.5)

        A, B, q = option_cards()
        self.go(w("whole surface,"), FadeIn(A, shift=UP * 0.1), self.pose_anim(point=A.get_bottom()), rt=0.4)
        self.go(w("wider strip?"), FadeIn(B, shift=UP * 0.1), self.pose_anim(point=B.get_bottom()), rt=0.4)
        self.go(w("strip?"), FadeIn(q, scale=1.3), rt=0.35)
        self.go(self.now + 0.3, pulse(A, 1.06), rt=0.6)
        self.go(self.now + 0.1, pulse(B, 1.06), rt=0.6)

        # the construction: scale v to the target's height, then slide along u
        tp = Dot(T1, radius=0.01).set_opacity(0)
        tg = always_redraw(lambda: target(tp.get_center()))
        self.go(w("Take"), FadeOut(VGroup(A, B, q)), rt=0.25)
        self.go(w("any target."), FadeIn(tg, scale=1.4), self.pose_anim(point=T1), rt=0.4)
        self.add(tp)
        a1, b1 = recipe(T1)
        kb, ka = ValueTracker(1.0), ValueTracker(0.0)
        self.add(kb, ka)
        height = always_redraw(lambda: DashedLine([WIN[0] + 0.1, tp.get_center()[1], 0], [WIN[2] - 0.1, tp.get_center()[1], 0],
                                                  color=PURPLE, stroke_width=2.5, dash_length=0.1,
                                                  stroke_opacity=0.6).set_z_index(-1))
        sv = always_redraw(lambda: vec(kb.get_value() * V, AMBER, width=6, z=7))
        su = always_redraw(lambda: vec(ka.get_value() * U, TEAL, start=O + kb.get_value() * V, width=6, z=7))
        hd = always_redraw(lambda: head(O + kb.get_value() * V + ka.get_value() * U))
        self.snap(w("Scale"), sv, su, hd, remove=[st.h])
        self.go(w("Scale"), Create(height), rt=0.4)
        self.go(w("tilted move"), kb.animate.set_value(b1), self.pose_anim(point=P(0, b1)), rt=1.3, rate_func=smooth)
        self.go(w("height."), StrokePulse(height, PURPLE, factor=2.2), rt=0.5)
        self.go(w("slide"), ka.animate.set_value(a1), self.pose_anim(point=T1), rt=1.0, rate_func=smooth)
        ok = check_mark(T1 + np.array([0.45, 0.3, 0]), size=0.4)
        rr = recipe_readout(a1, b1, 0.85)
        self.go(w("lands."), Create(ok), FadeIn(rr, shift=UP * 0.1), self.pose_anim(point=rr.get_bottom()), rt=0.35)

        # move the target anywhere: the same two steps, live
        live = always_redraw(lambda: recipe_readout(*recipe(tp.get_center()), 0.85))
        kb.add_updater(lambda m: m.set_value(recipe(tp.get_center())[1]))
        ka.add_updater(lambda m: m.set_value(recipe(tp.get_center())[0]))
        self.snap(w("Move the target"), live, remove=[rr])
        self.go(w("Move the target"), FadeOut(ok), rt=0.25)
        for word, rc in (("above,", (-1.0, 3.0)), ("below,", (-1.5, -2.0)), ("farther", (-5.0, 3.0))):
            self.go(w(word), tp.animate.move_to(P(*rc)), self.pose_anim(point=P(*rc)), rt=0.5, rate_func=smooth)
        last = P(-5.0, 3.0)
        ok2 = check_mark(last + np.array([0.45, 0.3, 0]), size=0.4)
        self.go(w("construction"), Create(ok2), StrokePulse(sv, AMBER, factor=1.8), StrokePulse(su, TEAL, factor=1.8),
                rt=0.5)
        kb.clear_updaters()
        ka.clear_updaters()
        st.h = head(O)
        self.retire_all(keep=[x for x in st.keep() if x is not st.h], extra=[FadeIn(st.h)])
        self.finish()


# ---------------------------------------------------------------- S07: the plane, and independence
class S07Plane(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        st = standing_tilted()
        self.add(*st.mobs())
        r = ValueTracker(0.0)
        grow = always_redraw(lambda: span_fill(r=r.get_value()))
        self.add(grow)
        self.go(w("directions"), r.animate.set_value(7.0), self.pose_anim(point=O + V), rt=1.0, rate_func=smooth)
        fill = span_fill()
        self.snap(self.now, fill, remove=[grow])
        sp = txt("span = the plane", 30, ACTIVE).move_to([LANE_X, 1.0, 0])
        fab = fabric(V, opacity=0.2)
        self.go(w("plane."), FadeIn(sp, shift=UP * 0.1), FadeIn(fab), self.pose_anim(point=sp.get_bottom()), rt=0.5)
        ind = term_card("linearly independent", ACTIVE, size=26).move_to([LANE_X, 0.1, 0])
        self.go(w("linearly"), FadeIn(ind, scale=1.08), self.pose_anim(point=ind.get_bottom()), rt=0.45)
        self.go(w("independent."), StrokePulse(ind.box, ACTIVE, factor=1.8), rt=0.5)

        # neither command is a stretch of the other
        gu = VGroup(*[vec(k * U, TEAL, z=4, opacity=0.4, width=5) for k in (-3, 2, 3)])
        gv = VGroup(*[vec(k * V, AMBER, z=4, opacity=0.4, width=5) for k in (-1.5, 2)])
        x1 = cross_mark(O + V + np.array([0.25, 0.2, 0]), size=0.32, color=RED, width=5).set_z_index(9)
        x2 = cross_mark(O + U + np.array([0.2, -0.45, 0]), size=0.32, color=RED, width=5).set_z_index(9)
        n1 = tex(r"\mathbf{v}", r"\ne", r"k\,", r"\mathbf{u}", size=42)
        n1[0].set_color(AMBER)
        n1[3].set_color(TEAL)
        n2 = tex(r"\mathbf{u}", r"\ne", r"k\,", r"\mathbf{v}", size=42)
        n2[0].set_color(TEAL)
        n2[3].set_color(AMBER)
        VGroup(n1, n2).arrange(RIGHT, buff=0.6).move_to([LANE_X, -0.85, 0])
        self.go(w("Neither"), FadeIn(gu), FadeOut(fab), self.pose_anim(point=O + 2 * U), rt=0.4)
        self.go(w("rebuilt"), Create(x1), FadeIn(n1), rt=0.35)
        self.go(w("other."), FadeIn(gv), Create(x2), FadeIn(n2), self.pose_anim(point=O + 2 * V), rt=0.4)
        ang = Arc(radius=0.62, start_angle=0, angle=np.arctan2(V[1], V[0]), arc_center=O, color=AMBER,
                  stroke_width=5).set_z_index(4)
        self.go(w("The useful"), FadeOut(VGroup(gu, gv, x1, x2)), rt=0.35)
        self.go(w("new direction."), Create(ang), StrokePulse(st.v, AMBER, factor=2.0), self.pose_anim(point=O + V),
                rt=0.6)
        self.retire_all(keep=st.keep() + [fill])
        self.finish()


# ---------------------------------------------------------------- S08: a third arrow
PSTAR = P(2, 2)


class S08Third(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        st = standing_tilted()
        fill = span_fill()
        self.add(fill, *st.mobs())
        tc = teaser_card(0.55)
        self.go(w("harder"), FadeIn(tc), self.pose_anim(point=tc.get_bottom()), rt=0.35)
        self.go(w("test remains."), StrokePulse(tc.a3, RED, factor=2.0), rt=0.5)
        wa, wl = w_arrow(), w_label()
        wrow = cmd_row("w", W3, RED)
        self.go(w("third arrow,"), GrowArrow_(wa), FadeOut(tc), self.pose_anim(point=O + W3), rt=0.4)
        self.go(w("arrow,", after=110.5), FadeIn(wl), FadeIn(wrow, shift=LEFT * 0.1), rt=0.35)
        lu = DashedLine(*clip(O, U), color=TEAL, stroke_width=3, dash_length=0.12, stroke_opacity=0.7).set_z_index(-1)
        lv = DashedLine(*clip(O, V), color=AMBER, stroke_width=3, dash_length=0.12, stroke_opacity=0.7).set_z_index(-1)
        self.go(w("neither"), Create(lu), Create(lv), rt=0.5)
        self.go(w("two."), StrokePulse(wa, RED, factor=2.0), rt=0.5)
        three = txt("three commands", 30, INK).move_to([LANE_X, 0.95, 0])
        more = txt("more freedom?", 30, PURPLE).move_to([LANE_X, 0.35, 0])
        self.go(w("Surely"), FadeOut(VGroup(lu, lv)), FadeIn(three, shift=UP * 0.1),
                self.pose_anim(point=three.get_bottom()), rt=0.4)
        self.go(w("adds"), FadeIn(more, shift=UP * 0.1), rt=0.4)

        # several recipes, one point
        tg = target(PSTAR)
        j1 = VGroup(hop(O, O + 2 * U, TEAL, width=6), hop(O + 2 * U, PSTAR, AMBER, width=6))
        j2 = VGroup(hop(O, O + W3, RED, width=6, lift=0.0), hop(O + W3, PSTAR, RED, width=6))
        r1 = tex(r"2\,", r"\mathbf{u}", r"+\,2\,", r"\mathbf{v}", size=44)
        r1[1].set_color(TEAL)
        r1[3].set_color(AMBER)
        r2 = tex(r"2\,", r"\mathbf{w}", size=44)
        r2[1].set_color(RED)
        r1.move_to([LANE_X, 0.95, 0])
        r2.move_to([LANE_X, 0.3, 0])
        self.go(w("Before"), FadeOut(VGroup(three, more)), FadeIn(tg, scale=1.3), self.pose_anim(point=PSTAR), rt=0.4)
        self.go(w("several"), GrowArrow_(j1[0]), FadeIn(r1), rt=0.35)
        self.go(w("recipes"), GrowArrow_(j1[1]), rt=0.35)
        self.go(w("reach one"), GrowArrow_(j2[0]), FadeIn(r2), rt=0.35)
        self.go(w("point,", after=117.5), GrowArrow_(j2[1]), pulse(tg, 1.25), rt=0.4)
        br = Brace(VGroup(st.panel.rows["u"], st.panel.rows["v"]), direction=RIGHT, color=INK, buff=0.15)
        addr = txt("one address per point?", 28, PURPLE).move_to([LANE_X, -0.4, 0])
        self.go(w("smaller set"), FadeIn(br), self.pose_anim(point=br.get_right()), rt=0.4)
        self.go(w("address?"), FadeIn(addr, shift=UP * 0.1), self.pose_anim(point=addr.get_bottom()), rt=0.4)
        self.go(self.now + 0.5, pulse(addr, 1.08), rt=0.7)

        # w is one u plus one v
        eq = tex(r"\mathbf{w}", r"=", r"\mathbf{u}", r"+", r"\mathbf{v}", size=52)
        eq[0].set_color(RED)
        eq[2].set_color(TEAL)
        eq[4].set_color(AMBER)
        eq.move_to([LANE_X, 0.9, 0])
        k1 = hop(O, O + U, TEAL, width=6, lift=0.0)
        k2 = hop(O + U, O + U + V, AMBER, width=6, lift=0.0)
        k1.set_z_index(7)
        k2.set_z_index(7)
        self.go(w("This third"), FadeOut(VGroup(j1, j2, r1, r2, tg, br, addr)), self.pose_anim(point=O + W3), rt=0.4)
        self.go(w("equals"), FadeIn(eq[:2]), rt=0.35)
        self.go(w("one first"), GrowArrow_(k1), FadeIn(eq[2]), rt=0.4)
        self.go(w("tilted move."), GrowArrow_(k2), FadeIn(eq[3:]), self.pose_anim(point=eq.get_bottom()), rt=0.45)
        self.go(w("Compare"), StrokePulse(wa, RED, factor=1.9), rt=0.5)
        self.go(w("journeys."), StrokePulse(VGroup(k1, k2), INK, factor=1.6), rt=0.5)
        ring = Circle(radius=0.3, color=INK, stroke_width=4).move_to(O + W3).set_z_index(9)
        okm = check_mark(O + W3 + np.array([0.55, 0.3, 0]), size=0.4)
        self.go(w("meet"), Create(ring), self.pose_anim(point=O + W3), rt=0.22)
        self.go(w("exactly."), Create(okm), pulse(ring, 1.2), rt=0.4)
        self.retire_all(keep=st.keep() + [fill, wa, wl, wrow, eq])
        self.finish()
