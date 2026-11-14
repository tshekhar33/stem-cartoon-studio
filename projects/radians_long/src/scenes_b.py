"""Chapters 4-7: the radian as a walked distance, the zoom, the velocity
triangle, the checks and the 180-degree test (0:50-2:54)."""
from manim import *
import numpy as np

from theme import *
from chapter import Chapter
from components import (circle_mob, axis_mob, center_dot, radius_line, arc_mob, sine_seg, cos_seg,
                        walker_dot, angle_marker, ticks, walker_group, dot_follow, velocity_arrow,
                        right_angle_mark, bent_radius, ZoomInset)
from scenes_a import small_angle_end_state, pulse

TICK_DIM = 0.2


# ------------------------------------------------------------------ shared state
def sa_top():
    e = tex(r"\sin x", r"\approx", "x", size=64)
    q = tex("?", size=64, color=QUESTION).next_to(e, RIGHT, 0.3)
    VGroup(e, q).scale(0.62).move_to([LANE_X, 3.3, 0])
    return e, q


def world(tick_opacity=TICK_DIM):
    t = ticks(360, opacity=tick_opacity, major_every=10)
    return dict(circle=circle_mob(), axis=axis_mob(), cdot=center_dot(), ticks=t)


def radius_label():
    return tex("1", size=40).move_to(C + RIGHT * R * 0.74 + UP * 0.3)


def lens_parts(inset):
    p0 = P(0)
    ring = Circle(radius=0.3, stroke_color=INK, stroke_width=3).move_to(p0)
    l1 = Line(p0 + np.array([0.21, 0.21, 0]), inset.frame.get_corner(UL), color=CONTEXT,
              stroke_width=2)
    l2 = Line(p0 + np.array([0.21, -0.21, 0]), inset.frame.get_corner(DL), color=CONTEXT,
              stroke_width=2)
    return ring, l1, l2


LEFT_COL = 2.33
RIGHT_COL = 4.78


def inset_labels():
    h = txt("height", 26, SECONDARY).move_to([LEFT_COL, 0.05, 0])
    s = tex(r"\sin(0.01)", size=36, color=SECONDARY).move_to([LEFT_COL, -0.5, 0])
    hv = tex(r"=0.0099998", size=32, color=SECONDARY).move_to([LEFT_COL, -1.15, 0]).align_to(s, RIGHT)
    d = txt("distance", 26, PRIMARY).move_to([RIGHT_COL, 0.05, 0])
    dv = tex(r"0.01", size=36, color=PRIMARY).move_to([RIGHT_COL, -1.15, 0])
    return h, s, hv, d, dv


def up_guide(inset):
    """'The rim is almost a straight line going up': a straight arrow beside the zoomed rim."""
    x = inset.q0 + LEFT * 0.3   # midway between the right-aligned height labels and the rim
    return Arrow(x + UP * 0.15, x + UP * 3.6, buff=0, color=CONTEXT, stroke_width=4,
                 max_tip_length_to_length_ratio=0.08).set_z_index(9)


def zoom_tag(inset):
    # magnification relative to the circle on screen (radius R), not to the unit radius
    return txt(f"×{inset.k / R:.0f}", 22, CONTEXT).move_to(
        inset.frame.get_corner(UL) + np.array([0.45, -0.28, 0])).set_z_index(9)


def zoom_end_state():
    st = world()
    e, q = sa_top()
    e.set_opacity(0.55)
    q.set_opacity(0.55)
    inset = ZoomInset()
    ring, l1, l2 = lens_parts(inset)
    guide = up_guide(inset)
    tag = zoom_tag(inset)
    h, s, hv, d, dv = inset_labels()
    for m in (h, s, hv, d, dv):
        m.set_z_index(12)
    st.update(dict(e=e, q=q, radius=radius_line(), rlab=radius_label(), wdot=walker_dot(0),
                   ring=ring, l1=l1, l2=l2, inset=inset, rim=inset.rim(), iaxis=inset.axis(),
                   guide=guide, tag=tag, iarc=inset.arc(0.01), isine=inset.sine(0.01),
                   idot=inset.dot(0.01), h=h, s=s, hv=hv, d=d, dv=dv))
    return st


# ------------------------------------------------------------------ S04
class S04Circle(Chapter):
    def construct(self):
        w = self.w
        s = small_angle_end_state()
        self.add(*s.values())
        e_old, q_old = s["e"], s["q"]
        e, q = sa_top()
        e.set_opacity(0.55)
        q.set_opacity(0.55)
        retire = [s[k] for k in ("eq_r", "tag_r", "note", "ex", "r0", "r1", "mk", "lab", "units")]
        self.go(w("Draw a circle"), *[FadeOut(m) for m in retire],
                Transform(e_old, e), Transform(q_old, q), rt=0.3)
        st = world(tick_opacity=0.85)
        circle, axis, cdot, tk = st["circle"], st["axis"], st["cdot"], st["ticks"]
        self.go(w("circle with"), FadeOut(s["ghost"]), Create(circle), rt=0.45)
        self.go(w("with radius"), FadeIn(axis), FadeIn(cdot), rt=0.15)
        rad = radius_line()
        rlab = radius_label()
        self.go(w("radius one."), Create(rad), rt=0.4)
        self.go(w("one.", after=51.5), FadeIn(rlab), rt=0.3)

        # 360 slices
        self.go(w("cut one"), LaggedStart(*[FadeIn(t) for t in tk], lag_ratio=0.012), rt=1.4)
        n360 = VGroup(tex("360", size=80, color=QUESTION),
                      txt("equal slices", 28, QUESTION)).arrange(DOWN, buff=0.15)
        n360.move_to([LANE_X, 1.2, 0])
        self.go(w("three hundred sixty"), FadeIn(n360[0], scale=1.15), rt=0.4)
        self.go(w("equal slices."), FadeIn(n360[1]), rt=0.35)
        # "any number would have worked": atomic swaps of the slice count
        cur_t, cur_n = tk, n360[0]
        swaps = [(w("any number"), 100), (w("would have worked."), 400),
                 (w("worked.") + 0.3, 360)]
        for t, n in swaps:
            nt = tk if n == 360 else ticks(n, opacity=0.85)
            nn = tex(str(n), size=80, color=QUESTION).move_to(n360[0])
            self.go(t, FadeOut(cur_t), FadeOut(cur_n), rt=0.12)
            self.go(t + 0.12, FadeIn(nt), FadeIn(nn), rt=0.14)
            cur_t, cur_n = nt, nn
        self.go(w("A radian is not"), tk.animate.set_stroke(opacity=TICK_DIM),
                FadeOut(cur_n), FadeOut(n360[1]), rt=0.5)

        # Delta walks: the distance walked is the angle
        th = ValueTracker(0.0)
        alpha = ValueTracker(0.0)
        delta = walker_group(th, alpha)
        wdot = dot_follow(th)
        self.at(w("Walk along"))
        self.add(th, alpha, delta, wdot)
        self.go(w("Walk along"), alpha.animate.set_value(1), rt=0.3)
        trail = always_redraw(lambda: arc_mob(0, th.get_value()))
        self.add(trail)
        self.go(w("along the edge"), th.animate.set_value(0.85), rt=1.4, rate_func=smooth)
        slab = tex("s", size=44, color=PRIMARY).move_to(P(0.425, R + 0.38))
        self.go(w("distance you walk"), FadeIn(slab, scale=1.2), rt=0.35)
        amk = angle_marker(0.85)
        alab = tex(r"\theta", size=40, color=PRIMARY).move_to(C + 0.92 * np.array([np.cos(0.42), np.sin(0.42), 0]))
        eq_ts = tex(r"\theta", "=", "s", size=66).move_to([LANE_X, 1.45, 0])
        cap = txt("on a circle of radius 1", 26, CONTEXT).next_to(eq_ts, DOWN, 0.3)
        self.go(w("is the angle."), Create(amk), FadeIn(alab), rt=0.35)
        self.go(w("angle.", after=66.0), FadeIn(eq_ts), FadeIn(cap), rt=0.4)

        # one radian: bend the radius onto the rim
        self.go(w("Walk a distance"), FadeOut(slab), FadeOut(amk), FadeOut(alab),
                th.animate.set_value(0.0), rt=0.3)
        rc = radius_line(color=PRIMARY, width=10)
        self.go(w("distance equal"), Transform(rc, Line(P(0), P(0) + UP * R, color=PRIMARY,
                                                       stroke_width=10)), rt=0.55)
        kap = ValueTracker(0.0)
        bent = always_redraw(lambda: bent_radius(kap.get_value()))
        self.remove(rc)
        self.add(kap, bent)
        self.go(w("the radius,", after=67.5), kap.animate.set_value(1.0), rt=0.65)
        blab = tex("1", size=40, color=PRIMARY).move_to(P(0.5, R + 0.36))
        self.go(w("and that is one"), th.animate.set_value(1.0), FadeIn(blab), rt=0.7)
        rad1 = radius_line(1.0)
        wedge = angle_marker(1.0, r=0.6)
        self.go(w("one radian,"), Create(rad1), Create(wedge), rt=0.28)
        eq_rad = tex(r"1\ \text{rad}", r"\approx", r"57.3^\circ", size=54).move_to([LANE_X, -0.2, 0])
        eq_rad[2].set_color(QUESTION)
        self.go(w("radian, about"), FadeIn(eq_rad[0]), rt=0.3)
        inner = VGroup(*tk[0:58])
        self.go(w("fifty-seven point three"), FadeIn(eq_rad[1]), FadeIn(eq_rad[2]),
                inner.animate.set_stroke(opacity=0.95), rt=0.45)

        # a full turn: two pi radius-lengths
        bent.clear_updaters()
        t_walk = w("A full turn")
        speed = (TAU - 1.0) / 2.9
        self.at(t_walk)
        th.add_updater(lambda m, dt: m.set_value(min(TAU, m.get_value() + dt * speed)))
        self.go(t_walk, FadeOut(rad1), FadeOut(wedge), FadeOut(blab), FadeOut(bent),
                inner.animate.set_stroke(opacity=TICK_DIM), rt=0.3)
        marks = VGroup()
        for k in range(1, 7):
            mk = Line(P(k, R - 0.16), P(k, R + 0.16), color=PRIMARY, stroke_width=5)
            ml = tex(str(k), size=30, color=PRIMARY).move_to(P(k, R - 0.42))   # inside: the walker stands outside
            marks.add(VGroup(mk, ml))
        for m in marks:
            m.set_opacity(0)
        marks.add_updater(lambda g: [m.set_opacity(1 if th.get_value() >= k + 1 - 1e-3 else 0)
                                     for k, m in enumerate(g)])
        self.add(marks)
        eq_turn = tex(r"\text{full turn}", "=", r"2\pi", r"\approx 6.28", size=50)
        eq_turn.move_to([LANE_X, -1.45, 0])
        self.go(self.now, FadeIn(eq_turn[0]), FadeIn(eq_turn[1]), rt=0.35)
        self.go(w("two pi,"), FadeIn(eq_turn[2]), rt=0.3)
        self.go(w("six point two eight."), FadeIn(eq_turn[3]), rt=0.4)
        self.at(t_walk + 2.95)
        th.clear_updaters()
        th.set_value(TAU)

        # zoom on a 0.01 step
        trail.clear_updaters()
        marks.clear_updaters()
        self.go(w("Now walk just"), FadeOut(trail), FadeOut(marks), FadeOut(eq_ts), FadeOut(cap),
                FadeOut(eq_rad), FadeOut(eq_turn), rt=0.3)
        th.set_value(0.0)
        self.go(w("walk just"), alpha.animate.set_value(0.0), rt=0.3)
        delta.clear_updaters()
        self.remove(delta)
        wdot.clear_updaters()
        inset = ZoomInset()
        ring, l1, l2 = lens_parts(inset)
        self.go(w("just zero"), Create(ring), rt=0.3)
        self.go(w("zero point zero one."), Create(l1), Create(l2), FadeIn(inset.frame), rt=0.4)
        rim, iaxis = inset.rim(), inset.axis()
        tag = zoom_tag(inset)
        self.go(self.now, FadeIn(rim), FadeIn(iaxis), FadeIn(tag), rt=0.3)
        u = ValueTracker(0.0)
        self.add(u)
        iarc = always_redraw(lambda: inset.arc(u.get_value()))
        idot = always_redraw(lambda: inset.dot(u.get_value()))
        self.add(iarc, idot)
        self.go(w("point zero one.") + 0.36, u.animate.set_value(0.01), rt=0.85)
        iarc.clear_updaters()
        idot.clear_updaters()
        isine = inset.sine(0.01)
        h, sl, hv, d, dv = inset_labels()
        for m in (h, sl, hv, d, dv):
            m.set_z_index(12)
        self.go(w("height above"), Create(isine), FadeIn(h), rt=0.6)
        self.go(w("sine.", after=81.0), FadeIn(sl), rt=0.35)
        self.go(w("For a step"), pulse(iarc, PRIMARY, 1.08), rt=0.5)
        self.go(w("rim is"), pulse(rim, PRIMARY, 1.0), rt=0.5)
        guide = up_guide(inset)
        self.go(w("straight line"), GrowArrow(guide), rt=0.7)
        self.go(w("Height gained:"), pulse(isine, SECONDARY, 1.0), pulse(h, SECONDARY, 1.1), rt=0.5)
        self.go(w("zero point zero one.", after=86.5), FadeIn(hv, shift=UP * 0.1), rt=0.4)
        self.go(w("Distance walked:"), FadeIn(d), rt=0.35)
        self.go(w("zero point zero one.", after=89.5), FadeIn(dv, shift=UP * 0.1), rt=0.4)
        self.finish()


# ------------------------------------------------------------------ S05
RULE_POS = np.array([LANE_X, 2.9, 0])


def make_lane_rule():
    return tex(r"\frac{d}{dx}\sin x", "=", r"\cos x", size=50).move_to(RULE_POS)


TH_S05_END = 0.65 + 2 * TAU - (122.28 - 112.74)   # walker lands on 0.65 at speed 1


def sine_label_updater(th):
    lab = tex(r"\sin\theta", size=34, color=SECONDARY)

    def upd(m):
        t = th.get_value()
        x = C[0] + R * np.cos(t)
        y = C[1] + R * np.sin(t) / 2
        side = LEFT if np.cos(t) > 0 else RIGHT
        m.move_to([x, y, 0] + side * 0.55)
        m.set_opacity(float(np.clip(abs(np.sin(t)) * 3 - 0.3, 0, 1)))
    lab.add_updater(upd)
    upd(lab)
    return lab


class S05Coincide(Chapter):
    def construct(self):
        w = self.w
        s = zoom_end_state()
        self.add(*s.values())
        e, q = s["e"], s["q"]
        self.go(w("That is why"), FadeOut(q), e.animate.set_opacity(1), rt=0.4)
        self.go(w("sine of a small"), pulse(s["s"], SECONDARY, 1.1), pulse(s["hv"], SECONDARY, 1.1),
                rt=0.6)
        self.go(w("the angle.", after=94.9), pulse(s["dv"], PRIMARY, 1.15), rt=0.6)
        self.go(w("are lengths,"), pulse(s["iarc"], PRIMARY, 1.0), pulse(s["isine"], SECONDARY, 1.0),
                rt=0.6)
        self.go(w("nearly coincide."), pulse(e[1], ACTIVE, 1.3), rt=0.6)

        # in degrees 0.01 is a count of slices, not a length
        tagd = tex(r"0.01^\circ", size=42, color=QUESTION).move_to([RIGHT_COL, 1.6, 0]).set_z_index(13)
        self.go(w("zero point zero one is"), FadeIn(tagd, shift=DOWN * 0.1), rt=0.35)
        self.go(w("a length on"), tagd.animate.move_to(s["inset"].q(1.0, 0.0108) + RIGHT * 0.9), rt=0.45)
        cross = Cross(tagd, stroke_color=INVALID, stroke_width=5).set_z_index(14)
        self.go(w("this picture"), Create(cross), rt=0.35)
        inset_keys = ("inset", "rim", "iaxis", "guide", "tag", "iarc", "isine", "idot", "h", "s",
                      "hv", "d", "dv", "ring", "l1", "l2")
        self.go(w("It is a count"), *[FadeOut(s[k]) for k in inset_keys], FadeOut(tagd),
                FadeOut(cross), rt=0.25)   # "count of" follows 0.26 s later
        tk = s["ticks"]
        self.go(w("count of"), tk.animate.set_stroke(opacity=0.85), rt=0.4)
        slice1 = arc_mob(0, TAU / 360, color=QUESTION, width=14, r=R + 0.09)
        lab = tex(r"0.01^\circ", "=", r"\tfrac{1}{100}", r"\ \text{of a slice}", size=46, color=QUESTION)
        lab.move_to([LANE_X, 0.6, 0])
        self.go(w("slices."), FadeIn(lab), FadeIn(slice1), rt=0.4)

        # every angle
        rule = make_lane_rule()
        self.go(w("But the calculus"), FadeOut(lab), FadeOut(slice1), FadeOut(s["radius"]),
                FadeOut(s["rlab"]), FadeOut(e), tk.animate.set_stroke(opacity=TICK_DIM), rt=0.3)
        self.go(self.now, FadeIn(rule), rt=0.45)
        th = ValueTracker(0.0)
        alpha = ValueTracker(0.0)
        self.add(th, alpha)
        self.remove(s["wdot"])
        delta = walker_group(th, alpha)
        wdot = dot_follow(th)
        sseg = always_redraw(lambda: sine_seg(th.get_value()))
        slab = sine_label_updater(th)
        self.add(sseg, slab, delta, wdot)
        self.go(w("every angle,"), alpha.animate.set_value(1), rt=0.25)
        self.go(w("every angle,") + 0.25, th.animate.set_value(TH_S05_END), rt=4.7, rate_func=smooth)
        q2 = tex("?", size=56, color=QUESTION).next_to(rule, RIGHT, 0.25)
        self.go(w("everywhere?"), FadeIn(q2, scale=1.3), pulse(rule[0], SECONDARY, 1.08),
                pulse(rule[2], MEASURE, 1.08), rt=0.5)
        self.finish()


# ------------------------------------------------------------------ S06
TH_STAR = 0.65


def up_component(theta):
    p = P(theta)
    h = R * np.cos(theta)
    if abs(h) < 0.05:
        # same z as the dashes: always_redraw keeps the first mobject's z_index, and S07 starts here
        return Line(p, p + UP * 0.001, stroke_width=0, stroke_opacity=0).set_z_index(4)
    return DashedLine(p, p + UP * h, color=MEASURE, stroke_width=6, dash_length=0.12).set_z_index(4)


def velocity_state_base(theta):
    st = world()
    th = ValueTracker(theta)
    return st, th


def rotated_triangle(alpha, theta=TH_STAR):
    """Radius triangle (C, F, P) turned by alpha*90deg about C, then carried by alpha*(P - C)."""
    f = C + RIGHT * R * np.cos(theta)
    p = P(theta)
    ang = alpha * PI / 2
    shift = alpha * (p - C)

    def tr(x):
        v = x - C
        rv = np.array([v[0] * np.cos(ang) - v[1] * np.sin(ang), v[0] * np.sin(ang) + v[1] * np.cos(ang), 0])
        return C + rv + shift
    hyp = Line(tr(C), tr(p), color=INK, stroke_width=5)
    cosl = DashedLine(tr(C), tr(f), color=MEASURE, stroke_width=6, dash_length=0.12)
    sinl = Line(tr(f), tr(p), color=SECONDARY, stroke_width=6)
    return VGroup(hyp, cosl, sinl).set_z_index(3)


def counter_row(label, tracker_fn, unit, y):
    l = tex(label, size=46)
    n = DecimalNumber(0, num_decimal_places=1, font_size=46, color=INK)
    u = tex(unit, size=40, color=CONTEXT) if unit else VMobject()
    g = VGroup(l, n, u)

    def upd(m):
        m[1].set_value(tracker_fn())
        m[1].next_to(m[0], RIGHT, 0.2)
        m[2].next_to(m[1], RIGHT, 0.18)
    g.add_updater(upd)
    l.move_to([LANE_X - 1.0, y, 0])
    upd(g)
    return g


class S06Velocity(Chapter):
    def construct(self):
        w = self.w
        st = world()
        self.add(*st.values())
        rule = make_lane_rule()
        q2 = tex("?", size=56, color=QUESTION).next_to(rule, RIGHT, 0.25)
        th = ValueTracker(TH_S05_END)
        self.add(th)
        delta = walker_group(th)
        wdot = dot_follow(th)
        sseg = always_redraw(lambda: sine_seg(th.get_value()))
        slab = sine_label_updater(th)
        self.add(rule, q2, sseg, slab, delta, wdot)

        # keep walking at exactly one radius per second
        t0 = w("Keep walking,")
        th0 = TH_S05_END
        self.at(t0)
        th.add_updater(lambda m, dt: m.increment_value(dt))
        trail = always_redraw(lambda: arc_mob(th.get_value() - 1.0, th.get_value(), width=10))
        tl = tex("1", size=36, color=PRIMARY)
        tl.add_updater(lambda m: m.move_to(P(th.get_value() - 0.5, R + 0.36)))
        rows = [counter_row("t =", lambda: th.get_value() - th0, r"\text{s}", 1.85),
                counter_row("s =", lambda: th.get_value() - th0, "", 1.05)]
        self.go(t0, FadeOut(q2), FadeIn(rows[0]), rt=0.3)
        self.go(w("one unit"), FadeIn(trail), FadeIn(tl), FadeIn(rows[1]), rt=0.3)
        row_th = counter_row(r"\theta =", lambda: th.get_value() - th0, r"\text{rad}", 0.25)
        self.go(w("A radian is a distance,"), FadeIn(row_th), rt=0.3)
        rate = tex(r"\frac{d\theta}{dt} = 1", size=46).move_to([LANE_X, -0.75, 0])
        rate.align_to(rows[0][0], LEFT)
        self.go(w("one radian per"), FadeIn(rate), rt=0.35)
        spd = tex(r"\text{speed} = 1", size=46).move_to([LANE_X, -1.75, 0])
        spd.align_to(rows[0][0], LEFT)
        self.go(w("speed one."), FadeIn(spd), rt=0.35)

        # stop at theta* and look at the velocity
        self.at(w("Your velocity"))
        th.clear_updaters()
        th.set_value(TH_STAR)
        trail.clear_updaters()
        tl.clear_updaters()
        for r_ in rows + [row_th]:
            r_.clear_updaters()
        v = velocity_arrow(TH_STAR)
        vlab = tex("v", size=40).move_to(v.get_end() + np.array([-0.28, 0.26, 0]))
        self.go(self.now, FadeOut(trail), FadeOut(tl), *[FadeOut(r_) for r_ in rows + [row_th]],
                FadeOut(rate), FadeOut(spd), GrowArrow(v), FadeIn(vlab), rt=0.5)
        ram = right_angle_mark(TH_STAR)
        self.go(w("right angles"), Create(ram), rt=0.3)
        rad = radius_line(TH_STAR, width=5)
        slab_fixed = tex(r"\sin\theta", size=34, color=SECONDARY).move_to(
            [C[0] + R * np.cos(TH_STAR) - 0.55, C[1] + 0.37, 0])
        slab.clear_updaters()
        self.go(w("the radius.", after=124.9), Create(rad), FadeOut(slab), FadeIn(slab_fixed), rt=0.4)
        self.go(w("Sine is your height,"), pulse(sseg, SECONDARY, 1.0), rt=0.6)

        eq = tex(r"\frac{d}{d\theta}\sin\theta", "=", r"v_{\uparrow}", size=52).move_to([LANE_X, 1.25, 0])
        self.go(w("slope of sine is how"), FadeIn(eq[0]), rt=0.4)
        p = P(TH_STAR)
        up = DashedLine(p, p + UP * R * np.cos(TH_STAR), color=INK, stroke_width=5, dash_length=0.12).set_z_index(4)
        uplab = tex(r"v_{\uparrow}", size=38).next_to(up, RIGHT, 0.15)
        self.go(w("upward part of your velocity."), Create(up), FadeIn(uplab), rt=0.3)
        self.go(w("part of your velocity."), FadeIn(eq[1]), FadeIn(eq[2]), rt=0.4)

        # the quarter turn
        cl = cos_seg(TH_STAR, width=6).set_z_index(3)
        self.go(w("radius triangle"), Create(cl), pulse(rad, INK, 1.0), rt=0.45)
        alpha = ValueTracker(0.0)
        tri = always_redraw(lambda: rotated_triangle(alpha.get_value()))
        self.add(alpha, tri)
        self.go(w("quarter turn,"), alpha.animate.set_value(1.0), rt=1.5, rate_func=smooth)
        tri.clear_updaters()
        self.go(w("velocity triangle."), FadeOut(up), FadeOut(uplab), rt=0.3)
        self.go(w("sideways part,"), pulse(cl, MEASURE, 1.0), rt=0.5)
        cl_lab = tex(r"\cos\theta", size=36, color=MEASURE).next_to(cl, DOWN, 0.18)
        self.go(w("part, cosine,") + 0.5, FadeIn(cl_lab), rt=0.35)
        vert = tri[1]
        vl_lab = tex(r"\cos\theta", size=36, color=MEASURE).next_to(vert, RIGHT, 0.2)
        self.go(w("upward part.", after=140.9), pulse(vert, MEASURE, 1.0), FadeIn(vl_lab), rt=0.45)
        cos_part = tex(r"\cos\theta", size=52, color=MEASURE).move_to(eq[2]).align_to(eq[2], LEFT)
        chk = tex(r"\checkmark", size=48, color=ACTIVE).next_to(rule, RIGHT, 0.25)
        self.go(w("at cosine."), FadeOut(eq[2]), FadeIn(cos_part), FadeIn(chk), rt=0.4)

        # check it: start and top
        vdyn = always_redraw(lambda: velocity_arrow(th.get_value()))
        updyn = always_redraw(lambda: up_component(th.get_value()))
        slab = sine_label_updater(th)
        self.go(w("Check it."), FadeOut(tri), FadeOut(cl), FadeOut(cl_lab), FadeOut(vl_lab), FadeOut(ram),
                FadeOut(rad), FadeOut(vlab), FadeOut(slab_fixed), FadeIn(slab), rt=0.3)
        self.remove(v)
        self.add(vdyn, updyn)
        self.go(w("At the start,"), th.animate.set_value(0.0), rt=0.75)
        r1 = tex(r"\text{rate } 1", size=36, color=MEASURE).move_to(P(0) + np.array([-0.95, 1.25, 0]))
        self.go(w("rate one,"), FadeIn(r1), rt=0.3)
        c0 = tex(r"\cos 0 = 1", size=46).move_to([LANE_X - 0.3, -0.15, 0])
        c0k = tex(r"\checkmark", size=44, color=ACTIVE).next_to(c0, RIGHT, 0.3)
        self.go(w("cosine of zero"), FadeIn(c0), rt=0.35)
        self.go(w("one.", after=149.2), FadeIn(c0k), rt=0.3)
        self.go(w("At the top,"), FadeOut(r1), th.animate.set_value(PI / 2), rt=0.75)
        zdot = Dot(P(PI / 2), radius=0.08, color=MEASURE).set_z_index(5)
        r0 = tex(r"\text{rate } 0", size=36, color=MEASURE).move_to(P(PI / 2) + np.array([0.95, 0.35, 0]))
        self.go(w("rate zero,"), FadeIn(r0), FadeIn(zdot), rt=0.3)
        c90 = tex(r"\cos 90^\circ = 0", size=46).move_to([LANE_X - 0.3, -1.1, 0])
        c90k = tex(r"\checkmark", size=44, color=ACTIVE).next_to(c90, RIGHT, 0.3)
        self.go(w("cosine of ninety"), FadeIn(c90), rt=0.35)
        self.go(w("zero.", after=154.7), FadeIn(c90k), rt=0.3)
        self.finish()


# ------------------------------------------------------------------ S07
class S07Test(Chapter):
    def construct(self):
        w = self.w
        st = world()
        self.add(*st.values())
        rule = make_lane_rule()
        chk = tex(r"\checkmark", size=48, color=ACTIVE).next_to(rule, RIGHT, 0.25)
        eq = tex(r"\frac{d}{d\theta}\sin\theta", "=", r"v_{\uparrow}", size=52).move_to([LANE_X, 1.25, 0])
        cos_part = tex(r"\cos\theta", size=52, color=MEASURE).move_to(eq[2]).align_to(eq[2], LEFT)
        c0 = tex(r"\cos 0 = 1", size=46).move_to([LANE_X - 0.3, -0.15, 0])
        c0k = tex(r"\checkmark", size=44, color=ACTIVE).next_to(c0, RIGHT, 0.3)
        c90 = tex(r"\cos 90^\circ = 0", size=46).move_to([LANE_X - 0.3, -1.1, 0])
        c90k = tex(r"\checkmark", size=44, color=ACTIVE).next_to(c90, RIGHT, 0.3)
        th = ValueTracker(PI / 2)
        self.add(th)
        delta = walker_group(th)
        wdot = dot_follow(th)
        sseg = always_redraw(lambda: sine_seg(th.get_value()))
        slab = sine_label_updater(th)
        vdyn = always_redraw(lambda: velocity_arrow(th.get_value()))
        updyn = always_redraw(lambda: up_component(th.get_value()))
        zdot = Dot(P(PI / 2), radius=0.08, color=MEASURE).set_z_index(5)
        r0 = tex(r"\text{rate } 0", size=36, color=MEASURE).move_to(P(PI / 2) + np.array([0.95, 0.35, 0]))
        eqg = VGroup(eq[0], eq[1], cos_part)
        self.add(rule, chk, eqg, c0, c0k, c90, c90k, sseg, slab, vdyn, updyn, zdot, r0, delta, wdot)

        # memory anchor: angle = distance, speed = 1
        self.go(w("The slope of sine"), FadeOut(c0), FadeOut(c0k), FadeOut(c90), FadeOut(c90k),
                FadeOut(r0), FadeOut(zdot), *[pulse(m, None, 1.06) for m in eqg], rt=0.6)
        bec = txt("because", 26, CONTEXT).move_to([LANE_X, 0.1, 0])
        r_ts = tex(r"\theta = s", size=50, color=PRIMARY).move_to([LANE_X, -0.65, 0])
        r_v = tex(r"|v| = 1", size=50).move_to([LANE_X, -1.65, 0])
        self.go(w("because"), FadeIn(bec), rt=0.3)
        walked = arc_mob(0, PI / 2, width=10)
        self.go(w("the angle is the distance"), FadeIn(r_ts), Create(walked), rt=0.5)
        self.go(w("speed one.", after=160.0), FadeIn(r_v), pulse(vdyn, INK, 1.0), rt=0.5)

        # quick test at 180 degrees
        self.go(w("Quick test."), FadeOut(bec), FadeOut(r_ts), FadeOut(r_v), FadeOut(walked), rt=0.3)
        ring = Circle(radius=0.24, stroke_color=QUESTION, stroke_width=4).move_to(P(PI))
        l180 = tex(r"180^\circ", size=40, color=QUESTION).move_to(P(PI) + np.array([-0.75, 0.78, 0]))
        self.go(w("one hundred eighty degrees,"), Create(ring), FadeIn(l180), rt=0.4)
        t_eq = tex(r"\left.\frac{d}{d\theta}\sin\theta\right|_{180^\circ}", "=", "{?}", size=50)
        t_eq.move_to([LANE_X - 0.2, -0.45, 0])
        t_eq[2].set_color(QUESTION)
        self.go(w("slope of sine?", after=164.0), FadeIn(t_eq[0]), FadeIn(t_eq[1]), rt=0.35)
        self.go(w("sine?", after=165.2), FadeIn(t_eq[2], scale=1.3), rt=0.3)
        self.go(w("walker."), pulse(t_eq[2], QUESTION, 1.35), rt=0.6)
        self.go(w("Moving straight down,"), th.animate.set_value(PI), rt=0.8)
        self.go(w("speed one:", after=168.0), pulse(vdyn, INK, 1.0), rt=0.5)
        m1 = tex("-1", size=50, color=INK).move_to(t_eq[2]).align_to(t_eq[2], LEFT)
        self.go(w("minus one.", after=170.0), FadeOut(t_eq[2]), FadeIn(m1), rt=0.35)
        c180 = tex(r"\cos 180^\circ = -1", size=46).move_to([LANE_X - 0.3, -1.55, 0])
        c180k = tex(r"\checkmark", size=44, color=ACTIVE).next_to(c180, RIGHT, 0.3)
        self.go(w("cosine of one eighty"), FadeIn(c180), rt=0.35)
        self.go(w("minus one.", after=173.0), FadeIn(c180k), rt=0.3)
        self.finish()
