"""Chapters 1-4: the pattern that collapses, the unreachable target, the recipe recap and the
second command that is twice the first (0:00-0:57)."""
from manim import *
import numpy as np

from theme import *
from film import Film, StrokePulse, FillPulse, pulse
from components import (O, U, V, V2, P, WIN, clip, v_turn, pattern, pattern_points, fabric, base_line,
                        arrow, vec, vec_label, head, target, hop, cmd_icon, status, PANEL_Y, check_mark,
                        cross_mark, strike, card_panel, result_box, term_card)
from stage import Standing, u_arrow, u_label, v_arrow, v_label, v_label_turn, panel

T1 = P(1.5, 2)          # the target the line cannot reach (reached in S06)
LIFT = 0.62             # how far stacked journeys sit above or below the line


def predict_tag(y=1.2):
    t = txt("PREDICT", 24, PURPLE, weight=MEDIUM)
    box = SurroundingRectangle(t, color=PURPLE, buff=0.14, corner_radius=0.1, stroke_width=3)
    return VGroup(box, t).move_to([LANE_X, y, 0])


def teaser_card(y=0.55):
    """Three arrows from one point, all different ways; the red one may add nothing."""
    card = card_panel(3.7, 1.75)
    card.move_to([LANE_X, y, 0])
    c0 = card.get_center() + LEFT * 1.15 + DOWN * 0.45
    a1 = arrow(c0, c0 + RIGHT * 0.95, TEAL, width=5, tip=0.18, z=12)
    a2 = arrow(c0, c0 + np.array([0.5, 0.85, 0]), AMBER, width=5, tip=0.18, z=12)
    a3 = arrow(c0, c0 + np.array([0.95, 0.55, 0]) * 1.2, RED, width=5, tip=0.18, z=12)
    q = txt("?", 40, PURPLE, weight=BOLD).move_to(card.get_center() + np.array([0.8, 0.42, 0]))
    note = txt("adds nothing?", 21, PURPLE).move_to(card.get_center() + np.array([0.8, -0.15, 0]))
    card.set_z_index(11)
    for m in (q, note):
        m.set_z_index(12)
    g = VGroup(card, a1, a2, a3, q, note)
    g.card, g.a1, g.a2, g.a3, g.q, g.note = card, a1, a2, a3, q, note
    return g


# ---------------------------------------------------------------- S01: two arrows, one pattern, a collapse
class S01Hook(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        lam = ValueTracker(0.0)           # 0: tilted v, 1: v turned onto 2u
        prog = ValueTracker(0.62)         # how much of the pattern is printed
        prog.add_updater(lambda m, dt: m.set_value(min(1.0, m.get_value() + dt / 6.2)))
        vt = lambda: v_turn(lam.get_value())
        pat = always_redraw(lambda: pattern(vt(), prog.get_value()))
        fab = always_redraw(lambda: fabric(vt(), opacity=0.2))
        va = always_redraw(lambda: v_arrow(vt()))
        vl = always_redraw(lambda: v_label_turn(lam.get_value()))
        hd = always_redraw(lambda: head(pattern_points(vt(), prog.get_value())[-1]))
        ua, ul = u_arrow(), u_label()
        pan = panel(V, rows=("u",))
        vrow_icon = always_redraw(lambda: cmd_icon(vt(), AMBER, PANEL_Y["v"]))
        vrow_lab = tex(r"\mathbf{v}", size=44, color=AMBER).move_to([4.2, PANEL_Y["v"], 0])
        rec = tex(r"a\,", r"\mathbf{u}", r"+", r"b\,", r"\mathbf{v}", size=50)
        rec[1].set_color(TEAL)
        rec[4].set_color(AMBER)
        rec.move_to([LANE_X, 1.25, 0])
        rec_note = txt("every printed point", 24, CONTEXT).next_to(rec, DOWN, 0.2)
        self.add(lam, prog, fab, pat, va, ua, vl, ul, hd, pan, vrow_icon, vrow_lab, rec, rec_note)

        self.go(w("arrows"), StrokePulse(ua, TEAL, factor=1.8), self.pose_anim(point=rec.get_bottom()), rt=0.5)
        self.go(w("draw"), pulse(rec, 1.08), rt=0.45)
        self.go(w("pattern."), self.pose_anim(point=[-0.6, 0.6, 0]), rt=0.35)

        # Turn one: everything printed with v is reprinted as v turns onto the first command
        self.go(w("Turn"), lam.animate.set_value(1.0), self.pose_anim(point=O + V2), rt=1.9,
                rate_func=smooth)
        flat = pattern(V2, 1.0)
        line = base_line()
        va_s, vl_s = v_arrow(V2), v_label(V2)
        hd_s = head(pattern_points(V2, 1.0)[-1])
        icon_s = cmd_icon(V2, AMBER, PANEL_Y["v"])
        prog.clear_updaters()
        self.snap(self.now, flat, line, va_s, vl_s, hd_s, icon_s, remove=[pat, fab, va, vl, hd, vrow_icon])
        self.go(w("line."), StrokePulse(flat, RED, factor=2.2), StrokePulse(line, INK, factor=1.8),
                hd_s.animate.move_to(O), FadeOut(rec_note), rt=0.6)

        # Both commands still work: one move with each, along the line
        h1 = hop(O, O + U, TEAL, lift=LIFT, width=6, tip=0.22)
        h2 = hop(O + U, O + U + V2, AMBER, lift=LIFT, width=6, tip=0.22)
        self.go(w("Both"), GrowArrow_(h1), hd_s.animate.move_to(O + U), rt=0.25)
        self.go(w("commands"), GrowArrow_(h2), hd_s.animate.move_to(O + U + V2), rt=0.35)
        c1 = check_mark(status(Dot(), "u").get_center() + RIGHT * 0.2)
        c2 = check_mark(status(Dot(), "v").get_center() + RIGHT * 0.2)
        self.go(w("still"), Create(c1), Create(c2), self.pose_anim(point=c2.get_bottom()), rt=0.25)
        self.go(w("work."), pulse(VGroup(c1, c2), 1.2), rt=0.4)

        # ...so why did we lose a whole dimension?
        dims = tex(r"\text{2D}", r"\;\longrightarrow\;", r"\text{1D}", size=56)
        dims[2].set_color(RED_TXT)
        dims.move_to([LANE_X, 0.95, 0])
        q = txt("?", 56, PURPLE, weight=BOLD).next_to(dims, RIGHT, 0.2)
        self.go(w("So why"), FadeOut(VGroup(h1, h2, rec)), FadeIn(dims[0]), rt=0.35)
        self.go(w("lose"), FadeIn(dims[1], shift=RIGHT * 0.2), FadeIn(dims[2], shift=RIGHT * 0.2),
                hd_s.animate.move_to(O), rt=0.45)
        self.go(w("dimension?"), FadeIn(q, scale=1.3), StrokePulse(flat, RED, factor=2.2),
                self.pose_anim(point=dims.get_bottom()), rt=0.6)
        self.retire_all(keep=[line, ua, ul, va_s, vl_s, hd_s, pan, icon_s, vrow_lab])
        self.finish()


def GrowArrow_(a):
    """Grow one of our two-part arrows from its tail."""
    return GrowFromPoint(a, a[0].get_start())


def standing_flat(head_at=O):
    """The standing set while v lies along u (S02-S05)."""
    return Standing(v=V2, head_at=head_at)


# ---------------------------------------------------------------- S02: a target the line cannot reach
class S02Target(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        st = standing_flat()
        self.add(*st.mobs())
        tg = target(T1)
        tg_lab = txt("target", 24, PURPLE).next_to(tg, UP, 0.12)
        self.go(w("Choose"), FadeIn(tg, scale=1.4), self.pose_anim(point=T1), rt=0.4)
        self.go(w("target."), FadeIn(tg_lab, shift=DOWN * 0.1), pulse(tg, 1.2), rt=0.4)

        # longer moves only slide along the line
        k = ValueTracker(1.0)
        mv = always_redraw(lambda: vec(k.get_value() * V2, AMBER, z=7, width=6))
        hd = always_redraw(lambda: head(O + k.get_value() * V2))
        self.snap(w("longer"), mv, hd, remove=[st.h])
        self.go(w("longer"), k.animate.set_value(2.05), rt=0.8)
        foot = np.array([T1[0], O[1], 0])
        miss = DashedLine(foot, T1 + DOWN * 0.26, color=PURPLE, stroke_width=4, dash_length=0.1)
        miss_tip = arrow(T1 + DOWN * 0.6, T1 + DOWN * 0.27, PURPLE, width=4, tip=0.2, z=7)
        q = txt("?", 40, PURPLE, weight=BOLD).next_to(miss, RIGHT, 0.15)
        self.go(w("or is"), Create(miss), FadeIn(miss_tip), self.pose_anim(point=foot), rt=0.5)
        self.go(w("direction"), FadeIn(q, scale=1.3), rt=0.35)
        self.go(w("missing?"), k.animate.set_value(0.0), rt=0.6)
        st.h = head(O)
        self.snap(self.now, st.h, remove=[mv, hd])

        # the harder test, asked now and answered in chapter 8
        tc = teaser_card()
        self.go(w("harder"), FadeIn(tc.card), FadeOut(VGroup(miss, miss_tip, q)), self.pose_anim(point=tc.get_bottom()),
                rt=0.4)
        self.go(w("three"), GrowArrow_(tc.a1), rt=0.3)
        self.go(w("arrows"), GrowArrow_(tc.a2), rt=0.3)
        self.go(w("different"), GrowArrow_(tc.a3), rt=0.35)
        self.go(w("one still"), StrokePulse(tc.a3, RED, factor=2.0), rt=0.45)
        self.go(w("no freedom?"), FadeIn(tc.q, scale=1.3), FadeIn(tc.note, shift=UP * 0.1), rt=0.4)

        # the head passes the target both ways; the gap at the foot never closes
        x = ValueTracker(O[0])
        travel = ValueTracker(0.0)
        last = [O[0]]

        def tick(m, dt):
            travel.set_value(travel.get_value() + abs(x.get_value() - last[0]) / np.linalg.norm(U))
            last[0] = x.get_value()
        hd = always_redraw(lambda: head([x.get_value(), O[1], 0]))
        link = always_redraw(lambda: DashedLine([x.get_value(), O[1], 0], T1, color=PURPLE, stroke_width=3,
                                                dash_length=0.09, stroke_opacity=0.7).set_z_index(3))
        meter = Mobject()
        meter.add_updater(tick)
        self.add(travel, meter)
        self.snap(w("The point"), hd, link, remove=[st.h])
        self.go(w("The point"), FadeOut(tc), rt=0.3)
        self.go(w("passes"), x.animate.set_value(2.3), self.pose_anim(point=T1), rt=1.0)
        self.go(w("both"), x.animate.set_value(-6.6), rt=1.3)
        brace = BraceBetweenPoints(foot, T1 + DOWN * 0.25, direction=RIGHT, color=PURPLE)
        gap = txt("gap", 26, PURPLE).next_to(brace, RIGHT, 0.1)
        self.go(w("gap"), FadeIn(brace), FadeIn(gap), self.pose_anim(point=gap.get_right()), rt=0.25)
        self.go(w("stays."), pulse(VGroup(brace, gap), 1.12), rt=0.45)

        # the odometer climbs, the closest gap does not move
        lab_t = txt("distance moved", 26, INK).move_to([3.05, 0.95, 0], aligned_edge=LEFT)
        lab_g = txt("closest gap", 26, PURPLE).move_to([3.05, 0.35, 0], aligned_edge=LEFT)
        num_t = always_redraw(lambda: txt(f"{travel.get_value():.1f}", 28, INK, font=MONO).move_to(
            [6.85, 0.95, 0], aligned_edge=RIGHT))
        num_g = txt(f"{(T1[1] - O[1]) / np.linalg.norm(U):.1f}", 28, PURPLE, font=MONO).move_to(
            [6.85, 0.35, 0], aligned_edge=RIGHT)
        unit = txt("in lengths of u", 20, CONTEXT).move_to([6.85, -0.15, 0], aligned_edge=RIGHT)
        self.go(w("More"), FadeIn(VGroup(lab_t, num_t, lab_g, num_g, unit)), x.animate.set_value(2.3),
                self.pose_anim(point=lab_t.get_right()), rt=1.1)
        self.go(w("any closer."), x.animate.set_value(O[0]), pulse(num_g, 1.25), rt=0.55)
        meter.clear_updaters()
        self.remove(meter)
        num_t_s = txt(f"{travel.get_value():.1f}", 28, INK, font=MONO).move_to([6.85, 0.95, 0],
                                                                                aligned_edge=RIGHT)
        st.h = head(O)
        self.snap(self.now, st.h, num_t_s, remove=[hd, num_t])
        self.retire_all(keep=st.keep())
        self.finish()


# ---------------------------------------------------------------- S03: recap of a recipe
class S03Recipe(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        st = standing_flat()
        self.add(*st.mobs())
        card = card_panel(5.9, 2.75).move_to([-3.75, 2.15, 0]).set_z_index(10)
        title = txt("RECIPE", 22, CONTEXT, weight=MEDIUM).move_to(card.get_corner(UL) + np.array([0.75, -0.3, 0]))
        c0 = np.array([-5.75, 2.35, 0])
        a = np.array([0.95, 0.0, 0])
        b = np.array([0.5, 0.75, 0])
        ka, kb = ValueTracker(1.0), ValueTracker(1.0)
        slide = ValueTracker(0.0)      # 0: both from c0, 1: second arrow tail on first arrow's tip
        A = always_redraw(lambda: arrow(c0, c0 + ka.get_value() * a, TEAL, width=6, tip=0.22, z=12))
        B = always_redraw(lambda: arrow(c0 + slide.get_value() * ka.get_value() * a,
                                        c0 + slide.get_value() * ka.get_value() * a + kb.get_value() * b,
                                        AMBER, width=6, tip=0.22, z=12))
        for m in (title,):
            m.set_z_index(12)
        self.go(w("Quick"), FadeIn(card), FadeIn(title), FadeIn(A), FadeIn(B), self.pose_anim(point=card.get_right()),
                rt=0.4)
        l1 = txt("stretch ×2", 24, TEAL).move_to(c0 + np.array([0.95, 0.4, 0])).set_z_index(12)
        self.go(w("Stretch"), ka.animate.set_value(2.0), FadeIn(l1), rt=0.5)
        l2 = txt("reverse ×(−1)", 24, AMBER).move_to(c0 + np.array([0.6, -0.95, 0])).set_z_index(12)
        self.go(w("reverse"), kb.animate.set_value(-1.0), FadeIn(l2), rt=0.5)
        l3 = txt("tip to tail", 24, INK).move_to(c0 + np.array([3.55, 0.25, 0])).set_z_index(12)
        self.go(w("join"), slide.animate.set_value(1.0), FadeOut(l2), FadeIn(l3), rt=0.7)
        end = c0 + 2 * a - b
        res = DashedLine(c0, end, color=INK, stroke_width=4, dash_length=0.1).set_z_index(11)
        dot = Dot(end, radius=0.09, color=INK).set_z_index(13)
        l4 = txt("result", 24, INK).next_to(dot, DOWN, 0.12).set_z_index(12)
        self.go(w("endpoint"), FadeIn(dot, scale=1.6), Create(res), self.pose_anim(point=end), rt=0.45)
        self.go(w("result."), FadeIn(l4, shift=UP * 0.1), pulse(dot, 1.6), rt=0.25)
        self.retire_all(keep=st.keep(), rt=0.25)
        self.finish()


# ---------------------------------------------------------------- S04: twice the first: nothing new
class S04Twice(Film):
    def construct(self):
        w = self.w
        self.guide_at(GUIDE_LANE)
        st = standing_flat()
        self.add(*st.mobs())
        tag = predict_tag(1.2)
        self.go(w("Make"), FadeIn(tag, scale=1.1), self.pose_anim(point=tag.get_bottom()), rt=0.4)
        eq2 = tex(r"=\,2\,", r"\mathbf{u}", size=40)
        eq2[1].set_color(TEAL)
        status(eq2, "v")
        self.go(w("second arrow"), StrokePulse(st.v, AMBER, factor=1.8), rt=0.5)
        self.go(w("twice"), FadeIn(eq2, shift=LEFT * 0.15), self.pose_anim(point=eq2.get_bottom()), rt=0.4)
        ask = txt("anywhere new?", 30, PURPLE).move_to([LANE_X, 0.5, 0])
        tg = target(T1).set_opacity(0.5)
        self.go(w("anywhere"), FadeIn(ask, shift=UP * 0.1), FadeIn(tg), rt=0.45)
        self.go(w("new?"), pulse(ask, 1.1), rt=0.5)
        self.go(self.now + 0.4, StrokePulse(tag[0], PURPLE, factor=1.8), rt=0.8)

        # one second command vs two first commands
        a1 = hop(O, O + V2, AMBER, lift=LIFT, width=6)
        b1 = hop(O, O + U, TEAL, lift=-LIFT, width=6)
        b2 = hop(O + U, O + 2 * U, TEAL, lift=-LIFT, width=6)
        self.go(w("One second"), FadeOut(tg), GrowArrow_(a1), self.pose_anim(point=a1.get_top()), rt=0.5)
        self.go(w("Two first"), GrowArrow_(b1), rt=0.25)
        self.go(w("first commands."), GrowArrow_(b2), self.pose_anim(point=b2.get_bottom()), rt=0.35)
        meet = O + V2
        drops = VGroup(DashedLine(meet + UP * LIFT, meet, color=CONTEXT, stroke_width=3, dash_length=0.06),
                       DashedLine(meet + DOWN * LIFT, meet, color=CONTEXT, stroke_width=3, dash_length=0.06))
        ring = Circle(radius=0.3, color=INK, stroke_width=4).move_to(meet).set_z_index(9)
        self.go(w("They land"), Create(drops), st.h.animate.move_to(meet), rt=0.45)
        self.go(w("exactly"), Create(ring), self.pose_anim(point=meet), rt=0.45)
        self.go(w("same point."), pulse(ring, 1.25), rt=0.4)

        # replace v everywhere in a recipe: the destination stays
        r1 = tex(r"-\,", r"\mathbf{u}", r"+\,2\,", r"\mathbf{v}", size=46)
        r1[1].set_color(TEAL)
        r1[3].set_color(AMBER)
        r1.move_to([LANE_X, 1.3, 0])
        r2 = tex(r"-\,", r"\mathbf{u}", r"+\,2\,", r"(2\mathbf{u})", size=46)
        r2[1].set_color(TEAL)
        r2[3].set_color(TEAL)
        r2.move_to([LANE_X, 0.7, 0])
        r3 = tex(r"=\,3\,", r"\mathbf{u}", size=46)
        r3[1].set_color(TEAL)
        r3.move_to([LANE_X, 0.1, 0])
        c1 = hop(O, O - U, TEAL, lift=LIFT, width=6)
        c2 = hop(O - U, O - U + V2, AMBER, lift=LIFT + 0.12, width=6)
        c3 = hop(O - U + V2, O - U + 2 * V2, AMBER, lift=LIFT, width=6)
        d = VGroup(*[hop(O + i * U, O + (i + 1) * U, TEAL, lift=-LIFT, width=6) for i in range(3)])
        dest = O + 3 * U
        self.go(w("Now replace"), FadeOut(VGroup(tag, ask, a1, b1, b2, drops, ring)), FadeIn(r1),
                st.h.animate.move_to(O), self.pose_anim(point=r1.get_bottom()), rt=0.45)
        self.go(w("whole"), GrowArrow_(c1), rt=0.3)
        self.go(w("recipe."), GrowArrow_(c2), rt=0.3)
        self.go(self.now + 0.02, GrowArrow_(c3), rt=0.3)
        self.go(w("The destination"), TransformFromCopy(r1, r2), *[GrowArrow_(x) for x in d], rt=0.6)
        ring2 = Circle(radius=0.3, color=INK, stroke_width=4).move_to(dest).set_z_index(9)
        drops2 = VGroup(DashedLine(dest + UP * LIFT, dest, color=CONTEXT, stroke_width=3, dash_length=0.06),
                        DashedLine(dest + DOWN * LIFT, dest, color=CONTEXT, stroke_width=3, dash_length=0.06))
        self.go(w("does not"), FadeIn(r3, shift=DOWN * 0.1), Create(ring2), Create(drops2),
                st.h.animate.move_to(dest), self.pose_anim(point=dest), rt=0.45)
        self.go(w("move."), pulse(ring2, 1.25), rt=0.4)
        gen = tex(r"a\,", r"\mathbf{u}", r"+\,b\,", r"\mathbf{v}", r"=", r"(a+2b)\,", r"\mathbf{u}", size=44)
        for i in (1, 6):
            gen[i].set_color(TEAL)
        gen[3].set_color(AMBER)
        gen[:4].move_to([LANE_X, -0.6, 0])
        gen[4:].next_to(gen[:4], DOWN, 0.22).align_to(gen[:4], LEFT).shift(LEFT * 0.35)
        self.go(w("Every use"), FadeIn(gen[:4]), self.pose_anim(point=gen.get_bottom()), rt=0.4)
        self.go(w("rewritten"), FadeIn(gen[4:], shift=RIGHT * 0.15), rt=0.45)
        self.go(w("using the first."), pulse(gen[5:], 1.12), st.h.animate.move_to(O), rt=0.5)
        self.retire_all(keep=st.keep() + [eq2])
        self.finish()
