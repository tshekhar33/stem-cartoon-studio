"""Chapters 9-12: the redundant third arrow, the basis, the reversed command, and the close with
the end-screen tail (2:10-3:26)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, FillPulse, pulse
from components import (O, U, V, V2, W3, P, WIN, clip, recipe, v_turn, ANG_V, LEN_V, pattern, pattern_points,
                        fabric, base_line, span_fill, arrow, vec, vec_label, head, target, hop, cmd_icon, cmd_row,
                        status, PANEL_Y, check_mark, cross_mark, strike, card_panel, result_box, term_card)
from stage import Standing, v_arrow, v_label, w_arrow, w_label, panel
from scenes_a import T1, GrowArrow_, predict_tag
from scenes_b import standing_tilted, option_cards

NEG_V = "-\\mathbf{v}"


def w_equation():
    eq = tex(r"\mathbf{w}", r"=", r"\mathbf{u}", r"+", r"\mathbf{v}", size=52)
    eq[0].set_color(RED)
    eq[2].set_color(TEAL)
    eq[4].set_color(AMBER)
    return eq.move_to([LANE_X, 0.9, 0])


def lane_pair(left, right, y, rcolor=INK):
    """A small caption with its value underneath, centred in the lane."""
    a = txt(left, 22, CONTEXT).move_to([LANE_X, y + 0.2, 0])
    b = txt(right, 28, rcolor).move_to([LANE_X, y - 0.18, 0])
    return VGroup(a, b)


# ---------------------------------------------------------------- S09: the third arrow was redundant
class S09Redundant(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        fill = span_fill()
        st = Standing(v=V, rows=("u", "v", "w"), w=True)
        eq = w_equation()
        self.add(fill, *st.mobs(), eq)
        wrow = st.panel.rows["w"]
        cut = strike(wrow, color=RED, width=5)
        self.go(w("Remove"), st.w.animate.set_opacity(0.22), st.wl.animate.set_opacity(0.3),
                self.pose_anim(point=O + W3), rt=0.45)
        self.go(w("third command."), Create(cut), wrow.animate.set_opacity(0.4), self.pose_anim(point=wrow.get_right()),
                rt=0.4)

        spots = [P(-2.5, 2.5), P(1.0, -1.5), P(-3.0, -1.0), P(2.5, 1.0), P(0.5, 3.0)]
        tgs = VGroup(*[target(p) for p in spots])
        oks = VGroup(*[check_mark(p + np.array([0.42, 0.3, 0]), size=0.36) for p in spots])
        self.go(w("destination"), LaggedStart(*[FadeIn(t, scale=1.4) for t in tgs], lag_ratio=0.18),
                self.pose_anim(point=spots[3]), rt=0.8)
        self.go(w("reachable."), LaggedStart(*[Create(o) for o in oks], lag_ratio=0.15), FillPulse(fill, 0.12), rt=0.7)
        r1 = lane_pair("recipes per point", "many → one", 0.1)
        r2 = lane_pair("span", "plane → plane", -0.85, ACTIVE)
        self.go(w("number of recipes,"), FadeIn(r1, shift=UP * 0.1), self.pose_anim(point=r1.get_bottom()), rt=0.4)
        self.go(w("span stayed"), FadeIn(r2, shift=UP * 0.1), rt=0.4)
        self.go(w("plane.", after=136.5), pulse(r2[1], 1.12), rt=0.4)

        # different directions, still redundant: the rebuild test decides
        red = txt("redundant", 28, RED_TXT, weight=MEDIUM).move_to(O + W3 + np.array([0.95, 0.15, 0]))
        self.go(w("So arrows"), FadeOut(VGroup(tgs, oks, r1, r2)), st.w.animate.set_opacity(0.6),
                st.wl.animate.set_opacity(0.8), rt=0.4)
        self.go(w("point different"), StrokePulse(st.u, TEAL, factor=1.7), StrokePulse(st.v, AMBER, factor=1.7),
                StrokePulse(st.w, RED, factor=1.7), self.pose_anim(point=O + W3), rt=0.6)
        self.go(w("redundant."), FadeIn(red, shift=LEFT * 0.1), rt=0.4)
        cap = txt("rebuild test", 26, PURPLE).next_to(eq, DOWN, 0.3)
        box = result_box(eq, color=PURPLE)
        self.go(w("The test"), FadeIn(cap, shift=UP * 0.1), self.pose_anim(point=eq.get_bottom()), rt=0.4)
        self.go(w("rebuilt"), Create(box), pulse(eq, 1.06), rt=0.5)
        self.go(w("others."), StrokePulse(box, PURPLE, factor=1.8), rt=0.4)
        keep = [fill, st.line, st.u, st.ul, st.v, st.vl, st.h, st.panel[0], st.panel.rows["u"], st.panel.rows["v"]]
        self.retire_all(keep=keep)
        self.finish()


# ---------------------------------------------------------------- S10: a basis, and the ideal printer
class S10Basis(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        fill = span_fill()
        st = standing_tilted()
        self.add(fill, *st.mobs())
        br = Brace(VGroup(st.panel.rows["u"], st.panel.rows["v"]), direction=RIGHT, color=INK, buff=0.15)
        self.go(w("smallest"), StrokePulse(st.u, TEAL, factor=1.8), StrokePulse(st.v, AMBER, factor=1.8),
                self.pose_anim(point=O + V), rt=0.55)
        self.go(w("complete set"), FadeIn(br), self.pose_anim(point=br.get_right()), rt=0.4)
        card = term_card("basis", ACTIVE, size=44, sub=txt("independent + spans the plane", 18, CONTEXT))
        card.move_to([LANE_X, 0.85, 0])
        self.go(w("basis."), FadeIn(card, scale=1.1), self.pose_anim(point=card.get_bottom()), rt=0.45)

        # the next film: coordinates, an address for every point
        fab = fabric(V, opacity=0.24)
        self.go(w("Next,"), pulse(card, 1.06), rt=0.5)
        self.go(w("coordinate"), FadeIn(fab), self.pose_anim(point=O + 2 * U + V), rt=0.5)
        self.go(w("system:"), StrokePulse(fab, INK, factor=1.8), rt=0.6)
        homes = [(1.5, 2), (-2, 1), (-1, -2)]
        dots = VGroup(*[Dot(P(*ab), radius=0.08, color=PURPLE).set_z_index(8) for ab in homes])
        addrs = VGroup(*[txt(f"({a:g}, {b:g})".replace("-", "−"), 24, PURPLE, font=MONO)
                         .next_to(d, UR, 0.06).set_z_index(8) for d, (a, b) in zip(dots, homes)])
        self.go(w("address"), FadeIn(dots[0], scale=1.6), FadeIn(addrs[0], shift=UP * 0.1),
                self.pose_anim(point=dots[0].get_center()), rt=0.4)
        self.go(w("every point."), FadeIn(dots[1:], scale=1.6), FadeIn(addrs[1:], shift=UP * 0.1), rt=0.45)
        nxt = txt("next: coordinates", 24, CONTEXT).move_to([LANE_X, -0.35, 0])
        self.go(w("Subscribe"), FadeIn(nxt, shift=UP * 0.1), rt=0.35)
        self.wave(self.now, 1.3, cycles=2)

        # an ideal printer: any real amount, negatives too
        k = ValueTracker(1.0)
        x0, x1 = 3.25, 6.55
        sx = lambda v: x0 + (v + 3) / 6 * (x1 - x0)
        y = -0.95
        rail = Line([x0, y, 0], [x1, y, 0], color=CONTEXT, stroke_width=3)
        ticks = VGroup(*[Line([sx(i), y - 0.08, 0], [sx(i), y + 0.08, 0], color=CONTEXT, stroke_width=2)
                         for i in range(-3, 4)])
        nums = VGroup(*[txt(s, 20, CONTEXT, font=MONO).move_to([sx(i), y - 0.3, 0])
                        for i, s in ((-3, "−3"), (0, "0"), (3, "3"))])
        knob = always_redraw(lambda: Triangle(color=PURPLE, fill_color=PURPLE, fill_opacity=1, stroke_width=0)
                             .scale(0.12).rotate(PI).move_to([sx(k.get_value()), y + 0.17, 0]).set_z_index(8))
        amt = always_redraw(lambda: VGroup(txt("amount", 24, CONTEXT),
                                           txt(f"{k.get_value():.2f}".replace("-", "−"), 26, PURPLE, font=MONO))
                            .arrange(RIGHT, buff=0.2).move_to([LANE_X, y + 0.6, 0]))
        sv = always_redraw(lambda: vec(k.get_value() * V, AMBER, width=6, z=7))
        hd = always_redraw(lambda: head(O + k.get_value() * V))
        slider = VGroup(rail, ticks, nums)
        self.go(w("Our printer"), FadeOut(VGroup(fab, dots, addrs, nxt, br)), rt=0.3)
        self.snap(self.now, sv, hd, remove=[st.h])
        self.go(self.now, Indicate(hd, color=INK, scale_factor=1.3), rt=0.5)
        self.go(w("moves"), FadeIn(slider), FadeIn(knob), FadeIn(amt), self.pose_anim(point=amt.get_bottom()), rt=0.4)
        self.go(w("any real"), k.animate.set_value(2.6), rt=0.55)
        self.go(w("amount,"), k.animate.set_value(0.35), rt=0.5)
        self.go(w("negative"), k.animate.set_value(-1.8), self.pose_anim(point=O - 1.8 * V), rt=0.7)
        self.go(w("The picture"), k.animate.set_value(1.0), rt=0.5)
        st.h = head(O)
        self.snap(self.now, st.h, remove=[sv, hd])

        # the picture is only a window onto the plane
        x0w, y0w, x1w, y1w = WIN
        cy, cx = (y0w + y1w) / 2, (x0w + x1w) / 2
        outs = VGroup(*[arrow(p - d * 0.3, p + d * 0.12, CONTEXT, width=5, tip=0.2, z=4)
                        for p, d in (([x0w + 0.35, cy, 0], LEFT), ([x1w - 0.35, cy, 0], RIGHT),
                                     ([cx, y1w - 0.35, 0], UP))])
        lab = txt("window", 24, CONTEXT).move_to([x0w + 0.75, y1w - 0.3, 0])
        self.go(w("only a"), FadeOut(VGroup(slider, knob, amt)), rt=0.35)
        self.go(w("window."), StrokePulse(self.paper, INK, factor=2.5), FadeIn(outs), FadeIn(lab),
                self.pose_anim(point=[x1w, cy, 0]), rt=0.45)
        self.retire_all(keep=st.keep() + [fill])
        self.finish()


# ---------------------------------------------------------------- S11: reverse the tilted arrow
def plane_line_cards(y=-0.15):
    ca = card_panel(1.85, 1.6).move_to([3.92, y, 0])
    cb = card_panel(1.85, 1.6).move_to([5.88, y, 0])
    sq = Square(0.8, stroke_color=ACTIVE, stroke_width=3, fill_color=ACTIVE, fill_opacity=0.3)
    sq.move_to(ca.get_center() + UP * 0.2)
    ln = Line(LEFT * 0.6, RIGHT * 0.6, color=ACTIVE, stroke_width=6).move_to(cb.get_center() + UP * 0.2)
    la = txt("still a plane", 19, INK).move_to(ca.get_center() + DOWN * 0.52)
    lb = txt("back to a line", 19, INK).move_to(cb.get_center() + DOWN * 0.52)
    return VGroup(ca, sq, la), VGroup(cb, ln, lb)


class S11Reverse(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        fill = span_fill()
        st = standing_tilted()
        self.add(fill, *st.mobs())
        tag = predict_tag(1.2)
        self.go(w("Final"), FadeIn(tag, scale=1.1), self.pose_anim(point=tag.get_bottom()), rt=0.4)

        # the tilted command turns half a revolution
        lam = ValueTracker(0.0)
        vt = lambda: v_turn(lam.get_value(), a0=ANG_V, a1=ANG_V + PI, l0=LEN_V, l1=LEN_V)
        va = always_redraw(lambda: v_arrow(vt()))
        vl = always_redraw(lambda: vec_label("v", O, vt(), AMBER, side=1, frac=0.55))
        icon = always_redraw(lambda: cmd_icon(vt(), AMBER, PANEL_Y["v"]))
        row = st.panel.rows["v"]
        self.at(w("Reverse"))
        row.remove(row.icon)
        self.snap(self.now, va, vl, icon, remove=[st.v, st.vl])
        self.go(w("Reverse"), lam.animate.set_value(1.0), self.pose_anim(point=O - V), rt=0.9, rate_func=smooth)
        row.icon = cmd_icon(-V, AMBER, PANEL_Y["v"])
        new_lab = tex(NEG_V, size=44, color=AMBER).move_to(row.lab)
        row.remove(row.lab)
        row.lab = new_lab
        row.add(row.icon, row.lab)
        st.v_name = NEG_V
        new, old = st.refresh(-V)
        self.snap(self.now, *new, remove=[va, vl, icon] + old)

        A, B = plane_line_cards()
        q = txt("?", 40, PURPLE, weight=BOLD).move_to([LANE_X + 1.1, 1.2, 0])
        self.go(w("surface"), FadeIn(A, shift=UP * 0.1), FadeIn(B, shift=UP * 0.1),
                self.pose_anim(point=A.get_bottom()), rt=0.4)
        self.go(w("disappear"), fill.animate.set_fill(opacity=0.04), rt=0.5)
        self.go(w("again?"), FadeIn(q, scale=1.3), rt=0.35)
        self.go(w("printer moves."), Indicate(st.h, color=INK, scale_factor=1.35), rt=0.5)
        self.go(self.now + 0.4, pulse(A, 1.06), rt=0.55)
        self.go(self.now + 0.05, pulse(B, 1.06), rt=0.55)

        # reversing the amount gives back the original move
        k = ValueTracker(1.0)
        sv = always_redraw(lambda: vec(k.get_value() * (-V), AMBER, width=6, z=7))
        hd = always_redraw(lambda: head(O - k.get_value() * V))
        self.go(w("The arrow points"), FadeOut(VGroup(A, B, q, tag)), rt=0.35)
        self.go(w("backward."), StrokePulse(st.v, AMBER, factor=2.0), self.pose_anim(point=O - V), rt=0.5)
        self.snap(w("reverse its"), sv, hd, remove=[st.h])
        self.go(w("reverse its"), k.animate.set_value(-1.0), self.pose_anim(point=O + V), rt=0.9, rate_func=smooth)
        rv = tex(r"(-1)", r"(" + NEG_V + ")", r"=", r"\mathbf{v}", size=46)
        rv[1].set_color(AMBER)
        rv[3].set_color(AMBER)
        rv.move_to([LANE_X, 1.15, 0])
        self.go(w("recovering"), FadeIn(rv, shift=UP * 0.1), self.pose_anim(point=rv.get_bottom()), rt=0.4)
        ghost = DashedVMobject(Circle(radius=0.28, color=AMBER, stroke_width=4), num_dashes=12).move_to(O + V)
        okv = check_mark(O + V + np.array([-0.55, 0.25, 0]), size=0.36)
        self.go(w("original move."), Create(ghost), rt=0.3)
        self.go(w("move.", after=176.2), Create(okv), rt=0.3)

        # every recipe survives the sign change: rebuild the old target
        a1, b1 = recipe(T1)
        tg = target(T1)
        ka = ValueTracker(0.0)
        su = always_redraw(lambda: vec(ka.get_value() * U, TEAL, start=O - k.get_value() * V, width=6, z=7))
        hd2 = always_redraw(lambda: head(O - k.get_value() * V + ka.get_value() * U))
        l1 = tex(r"1.5\,", r"\mathbf{u}", r"+\,2\,", r"\mathbf{v}", size=44)
        l1[1].set_color(TEAL)
        l1[3].set_color(AMBER)
        l2 = tex(r"=\,1.5\,", r"\mathbf{u}", r"-\,2\,", r"(" + NEG_V + ")", size=44)
        l2[1].set_color(TEAL)
        l2[3].set_color(AMBER)
        l1.move_to([LANE_X, 0.25, 0])
        l2.next_to(l1, DOWN, 0.25)
        self.go(w("Every previous"), FadeOut(VGroup(ghost, okv)), FadeIn(tg, scale=1.3), rt=0.35)
        self.go(w("recipe"), FadeIn(l1, shift=UP * 0.1), self.pose_anim(point=l1.get_bottom()), rt=0.4)
        self.snap(w("still works"), su, hd2, remove=[hd])
        self.go(w("still works"), k.animate.set_value(-b1), rt=0.6)
        self.go(w("after"), ka.animate.set_value(a1), rt=0.42)
        ok = check_mark(T1 + np.array([0.45, 0.3, 0]), size=0.4)
        self.go(w("sign change."), FadeIn(l2, shift=UP * 0.1), Create(ok), self.pose_anim(point=l2.get_bottom()), rt=0.4)

        # the surface comes back unchanged; the pair is still independent
        st.h = head(O)
        self.go(w("The reachable"), FadeOut(VGroup(sv, su, hd2, tg, ok, rv)), FadeIn(st.h),
                fill.animate.set_fill(opacity=0.13), rt=0.6)
        same = txt("span = the plane", 28, ACTIVE).move_to([LANE_X, 1.15, 0])
        self.go(w("unchanged."), FadeIn(same, shift=UP * 0.1), FillPulse(fill, 0.1), self.pose_anim(point=same.get_bottom()),
                rt=0.5)
        ind = term_card("still independent", ACTIVE, size=30).move_to([LANE_X, -1.0, 0])
        self.go(w("Direction"), FadeOut(VGroup(l1, l2)), rt=0.35)
        self.go(w("independent move."), FadeIn(ind, scale=1.08), StrokePulse(st.u, TEAL, factor=1.7),
                StrokePulse(st.v, AMBER, factor=1.7), self.pose_anim(point=ind.get_bottom()), rt=0.5)
        self.retire_all(keep=st.keep() + [fill])
        self.finish()


# ---------------------------------------------------------------- S12: one direction stays on the line
class S12Close(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        fill = span_fill()
        st = Standing(v=-V, v_name=NEG_V)
        self.add(fill, *st.mobs())

        # the opening pattern again, printed with u and -v (every amount of v flips sign)
        prog = ValueTracker(0.0)
        pat = always_redraw(lambda: pattern(V, max(prog.get_value(), 0.002)))
        hd = always_redraw(lambda: head(pattern_points(V, max(prog.get_value(), 0.002))[-1]))
        self.go(w("Two"), st.h.animate.move_to(pattern_points(V, 0.002)[-1]), rt=0.25)
        self.snap(self.now, pat, hd, remove=[st.h])
        self.go(self.now, prog.animate.set_value(1.0), self.pose_anim(point=[-2.2, 1.6, 0]), rt=1.3, rate_func=linear)
        flower = pattern(V, 1.0)
        hd_s = head(pattern_points(V, 1.0)[-1])
        self.snap(self.now, flower, hd_s, remove=[pat, hd])
        self.go(w("plane."), FillPulse(fill, 0.1), StrokePulse(flower, INK, factor=1.5), rt=0.5)

        # one direction only: however long or fast, the head stays on the line
        x = ValueTracker(hd_s.get_center()[0])
        hd2 = always_redraw(lambda: head([x.get_value(), O[1], 0]))
        trail = base_line(color=ACTIVE, width=10, opacity=0.8)
        trail.set_z_index(-3)
        self.snap(w("Repeat"), hd2, remove=[hd_s])
        self.go(w("Repeat"), flower.animate.set_stroke(opacity=0.25), st.v.animate.set_opacity(0.2),
                st.vl.animate.set_opacity(0.25), x.animate.set_value(2.3), self.pose_anim(point=[1.6, O[1], 0]),
                rt=0.6)
        self.go(w("direction", after=190.0), Create(trail), x.animate.set_value(-6.6), rt=0.85)
        self.go(w("long"), x.animate.set_value(2.3), rt=0.4)
        self.go(w("fast,"), x.animate.set_value(-6.6), rt=0.35)
        self.go(w("and a"), x.animate.set_value(O[0]), rt=0.35)
        self.go(w("stays"), fill.animate.set_fill(opacity=0.0), flower.animate.set_stroke(opacity=0.0), rt=0.6)
        self.go(w("line.", after=193.5), StrokePulse(trail, ACTIVE, factor=1.6), self.pose_anim(point=[0.5, O[1], 0]),
                rt=0.6)

        # end-screen tail: everything leaves except Delta, who waves at the lower left
        t_tail = w("line.", after=193.5, end=True) + 0.5
        mobs = [m for m in self.mobjects if m not in (self.bg, self.paper, self.guide)
                and not isinstance(m, ValueTracker)]
        self.go(t_tail, *[FadeOut(m) for m in mobs], rt=0.6)
        start = self.guide_pos.copy()
        end = np.array([-5.6, -2.6, 0])
        self.walk(self.now + 0.1, lambda s: start + (end - start) * s, rt=2.4, steps=5)
        self.wave(self.now, self.END - self.now - 0.2)
        self.finish()
