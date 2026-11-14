"""Chapters 13-18: board questions in squares, the viewer's turn, the hexagon traps pi, and
Archimedes doubling to 96 sides (3:40-end)."""
from manim import *
import numpy as np

from theme import *
from film import TT, StrokePulse, FillPulse, pulse
from timeline import w as W
from components import (Rig, TrigTable, static, frac, row, check_mark, strike, result_box, chip,
                        brace_between, hex_token, hexagon_vertices, board_card, delta_tracked, ALL_CELLS)

CARD_UL = np.array([-6.9, 3.82, 0])
WORK_X = -6.7


def layer_card(card):
    card.box.set_z_index(8)
    card.tag.set_z_index(9)
    card.stmt.set_z_index(9)
    return card


def ncert_card():
    stmt = frac([r"5\cos^2 60^\circ", "+", r"4\sec^2 30^\circ", "-", r"\tan^2 45^\circ"],
                [r"\sin^2 30^\circ", "+", r"\cos^2 30^\circ"], size=38)
    c = board_card("NCERT  Ex 8.2  Q1 (v)", stmt, width=7.0)
    c.move_to(CARD_UL, aligned_edge=UL)
    return layer_card(c)


def turn_card():
    stmt = tex(r"2\tan^2 45^\circ", "+", r"\cos^2 30^\circ", "-", r"\sin^2 60^\circ", size=42)
    c = board_card("Your turn", stmt, width=7.0)
    c.tag[0].set_fill(TEAL)
    c.move_to(CARD_UL, aligned_edge=UL)
    return layer_card(c)


def mini_state(rig):
    """The small instrument under the table, theta = 30, with its sides and shadows."""
    return [rig.ap(), rig.pb(), rig.pdot(), rig.drop(), rig.fdot(), rig.shadow_af(), rig.shadow_fb()]


def sq_table(scene):
    return scene.table(ALL_CELLS, mode="sq")


def work(*parts, y, size=42):
    m = tex(*parts, size=size)
    m.move_to([WORK_X, y, 0], aligned_edge=LEFT)
    return m


class S13Marks(TT):
    """Board questions love squares: the table turns into shadows; NCERT 8.2 Q1(v) arrives."""

    def construct(self):
        w = self.w
        rig = Rig(30)
        inst = self.instrument(rig)
        T, vals = self.table(ALL_CELLS)
        tok = hex_token()
        self.add(tok)

        # "Now the part that saves marks."
        self.go(w("Now the part"), rig.z.animate.set_value(1.0), FadeOut(tok), rt=1.0, rate_func=smooth,
                sfx="whoosh", gain=-4)

        # "Board questions love squares, and squares are just shadows."
        sq = {rc: T.value(*rc, mode="sq") for rc in ALL_CELLS}
        labs = [T.row_label(r, "sq") for r in range(3)]
        t = w("love squares")
        self.go(t, *[Transform(T.rlabels[r], labs[r]) for r in range(3)],
                LaggedStart(*[Transform(vals[rc], sq[rc]) for rc in ALL_CELLS], lag_ratio=0.05), rt=1.0)
        for i in range(8):
            self.sfx(t + i * 0.1, "riffle", -9)
        parts = mini_state(rig)
        self.go(w("and squares"), *[FadeIn(m) for m in parts], rt=0.5, sfx="pop", gain=-5)
        self.go(w("just shadows"), StrokePulse(parts[5], COS, factor=1.8), StrokePulse(parts[6], SIN, factor=1.8),
                rt=0.6)

        # "NCERT exercise eight point two, question one, part five. Five cos squared sixty, ..."
        card = ncert_card()
        num, den = card.stmt.num, card.stmt.den
        reads = [(w("Five cos"), num[0]), (w("four sec"), num[2]), (w("tan squared forty-five"), num[4]),
                 (w("all over"), card.stmt.bar), (w("sine squared thirty"), den[0]),
                 (w("cos squared thirty", after=w("sine squared thirty")), den[2])]
        self.ask_terms(card, w("NCERT"), reads, self.END - 0.65, tag_beats=(w("exercise"), w("question"),
                                                                              w("part five")))
        self.sfx(w("NCERT"), "click", -2)
        self.finish()


class S14Solve(TT):
    """Every value is a fraction of the diameter: 5/4 + 16/3 - 1 over 1 is 67/12, no roots."""

    def construct(self):
        w = self.w
        rig = Rig(30, z=1.0)
        inst = self.instrument(rig)
        T, vals = sq_table(self)
        parts = mini_state(rig)
        self.add(*parts)
        card = ncert_card()
        self.add(card)
        num, den = card.stmt.num, card.stmt.den

        # "Don't touch a single root."
        nr = chip("no roots needed", ACTIVE, 24).move_to([WORK_X, 0.85, 0], aligned_edge=LEFT)
        self.go(w("Don't"), FadeIn(nr, shift=UP * 0.1), *[pulse(v, 1.15) for v in vals.values()], rt=0.6, sfx="click",
                gain=-3)

        # "Cos squared sixty is one quarter, so five quarters."
        L1 = work(r"5\cos^2 60^\circ", "=", r"5\times", r"\tfrac14", "=", r"\tfrac54", y=0.85)
        self.go(w("Cos squared sixty"), FadeOut(nr), Indicate(num[0], color=COS, scale_factor=1.12),
                FadeIn(L1[0:3], shift=RIGHT * 0.15), rt=0.5)
        self.flash_cell(self.now, T, 1, 3, rt=0.4)
        self.fly(w("one quarter"), vals[(1, 3)], L1[3], rt=0.7, arc=PI / 3, land="pop")
        self.go(w("five quarters"), FadeIn(L1[4:], shift=LEFT * 0.1), rt=0.4, sfx="tick", gain=-3)

        # "Sec squared thirty is one over three quarters, four thirds. Times four, sixteen thirds."
        L2 = work(r"\sec^2 30^\circ", "=", r"1\div", r"\tfrac34", "=", r"\tfrac43", y=0.0)
        self.go(w("Sec squared"), Indicate(num[2], color=COS, scale_factor=1.12), FadeIn(L2[0:2], shift=RIGHT * 0.15),
                rt=0.5)
        self.go(w("one over three"), FadeIn(L2[2]), rt=0.3)
        self.fly(w("three quarters", after=w("Sec squared")), vals[(1, 1)], L2[3], rt=0.6, arc=PI / 3, land="pop")
        self.go(w("four thirds"), FadeIn(L2[4:], shift=LEFT * 0.1), rt=0.4, sfx="tick", gain=-3)
        L3 = work(r"4\sec^2 30^\circ", "=", r"4\times\tfrac43", "=", r"\tfrac{16}{3}", y=-0.85)
        self.go(w("Times four"), FadeIn(L3[0:3], shift=RIGHT * 0.15), rt=0.45)
        self.go(w("sixteen thirds", after=w("Times four")), FadeIn(L3[3:], shift=LEFT * 0.1), rt=0.4, sfx="tick",
                gain=-2)

        # "Tan squared forty-five is one."
        L4 = work(r"\tan^2 45^\circ", "=", "1", y=-1.7)
        self.go(w("Tan squared"), Indicate(num[4], color=TAN, scale_factor=1.12), FadeIn(L4[0:2], shift=RIGHT * 0.15),
                rt=0.5)
        self.fly(w("is one.", after=w("Tan squared")), vals[(2, 2)], L4[2], rt=0.55, arc=PI / 3, land="pop")

        # "The bottom is the two shadows of one point, one quarter plus three quarters. The whole diameter. One."
        L5 = work(r"\sin^2 30^\circ + \cos^2 30^\circ", "=", r"\tfrac14", "+", r"\tfrac34", "=", "1", y=-2.55)
        q1 = tex(r"\tfrac14", size=32, color=SIN).move_to((rig.F() + rig.B()) / 2 + DOWN * 0.4)
        q3 = tex(r"\tfrac34", size=32, color=COS).move_to((rig.A() + rig.F()) / 2 + DOWN * 0.4)
        self.go(w("The bottom"), Indicate(den, color=TEAL, scale_factor=1.06), FadeIn(L5[0:2], shift=RIGHT * 0.15),
                rt=0.5)
        self.go(w("two shadows"), StrokePulse(parts[6], SIN, factor=2.0), StrokePulse(parts[5], COS, factor=2.0),
                FadeIn(q1, shift=UP * 0.1), FadeIn(q3, shift=UP * 0.1), rt=0.6, sfx="pop", gain=-4)
        self.fly(w("one quarter plus"), q1, L5[2], rt=0.5, arc=-PI / 4, land="tick", gain=-4)
        self.go(w("plus three"), FadeIn(L5[3]), rt=0.25)
        self.fly(w("three quarters.", after=w("plus three")), q3, L5[4], rt=0.5, arc=-PI / 4, land="tick", gain=-2)
        self.go(w("whole diameter"), StrokePulse(inst.dia, TEAL, factor=2.2), rt=0.6)
        self.go(w("One.", after=w("whole diameter")), FadeIn(L5[5:], shift=LEFT * 0.1), rt=0.4, sfx="bell1", gain=-3)

        # "Five quarters, plus sixteen thirds, minus one. Sixty-seven over twelve."
        fin = tex(r"\tfrac54", "+", r"\tfrac{16}{3}", "-", "1", "=", r"\tfrac{67}{12}", size=50).move_to([LANE_X, 0.3, 0])
        fin[6].set_color(ACTIVE)
        self.fly(w("Five quarters, plus"), L1[5], fin[0], rt=0.55, arc=-PI / 4, land="tick", gain=-4)
        self.go(w("plus sixteen"), FadeIn(fin[1]), rt=0.2)
        self.fly(w("sixteen thirds", after=w("plus sixteen")), L3[4], fin[2], rt=0.5, arc=-PI / 4, land="tick",
                 gain=-4)
        self.go(w("minus one"), FadeIn(fin[3]), rt=0.2)
        self.fly(w("one.", after=w("minus one")), L4[2], fin[4], rt=0.45, arc=-PI / 4, land="tick", gain=-4)
        box = result_box(fin[6], buff=0.12)
        self.go(w("Sixty-seven"), FadeIn(fin[5]), FadeIn(fin[6], scale=0.6), rt=0.45)
        self.go(w("twelve."), Create(box), rt=0.35, sfx="chime", gain=-3)

        # "No roots, nowhere to slip."
        ck = check_mark(box.get_right() + RIGHT * 0.35, 0.42)
        self.go(w("No roots"), Create(ck), self.pose_anim(point=box.get_bottom()), rt=0.45, sfx="sparkle", gain=-5)
        self.retire_all(keep=[inst, T, *vals.values(), *parts])
        self.finish()


CD_T0 = W("Pause and try it.", 0, end=True)
CD_T1 = W("It's two.", CD_T0)
CD_POS = np.array([-3.4, -0.6, 0])


def countdown(t):
    k = float(np.clip((t - CD_T0) / (CD_T1 - CD_T0), 0, 1))
    ring = Circle(radius=0.85, stroke_color=PANEL, stroke_width=12).move_to(CD_POS)
    arc = Arc(radius=0.85, start_angle=PI / 2, angle=-TAU * (1 - k), arc_center=CD_POS, color=TEAL,
              stroke_width=12) if k < 0.999 else VMobject()
    n = max(1, int(np.ceil(5 * (1 - k)))) if k < 0.999 else 0
    num = tex(str(n), size=72, color=INK).move_to(CD_POS) if n else VMobject()
    return VGroup(ring, arc, num)


class S15YourTurn(TT):
    """The viewer's turn: 2 tan^2 45 + cos^2 30 - sin^2 60, and five seconds to try it."""

    def construct(self):
        w = self.w
        rig = Rig(30, z=1.0)
        inst = self.instrument(rig)
        T, vals = sq_table(self)
        parts = mini_state(rig)
        self.add(*parts)

        card = turn_card()
        st = card.stmt
        reads = [(w("Two tan"), st[0]), (w("cos squared"), st[2]), (w("sine squared"), st[4])]
        self.ask_terms(card, w("Your turn"), reads, w("Pause") - 0.6, hero_w=9.0)
        self.sfx(w("Your turn"), "click", -1)

        clock = ValueTracker(self.now)
        clock.add_updater(lambda m, dt: m.increment_value(dt))
        self.add(clock)
        cd = always_redraw(lambda: countdown(clock.get_value()))
        hint = txt("pause", 24, CONTEXT, weight=MEDIUM).move_to(CD_POS + DOWN * 1.25)
        self.go(w("Pause"), FadeIn(cd, scale=0.8), FadeIn(hint, shift=UP * 0.1),
                self.pose_anim(point=card.get_bottom()), rt=0.5, sfx="pop", gain=-3)
        for k in range(5):
            self.sfx(CD_T0 + k, "count", -4 if k < 4 else -2)
        self.finish()


class S16Answer(TT):
    """It's two: cos^2 30 and sin^2 60 are the same three-quarter shadow, so they cancel."""

    def construct(self):
        w = self.w
        rig = Rig(30, z=1.0)
        inst = self.instrument(rig)
        T, vals = sq_table(self)
        parts = mini_state(rig)
        self.add(*parts)
        card = turn_card()
        self.add(card)
        st = card.stmt
        clock = ValueTracker(self.START)
        clock.add_updater(lambda m, dt: m.increment_value(dt))
        self.add(clock)
        cd = always_redraw(lambda: countdown(clock.get_value()))
        hint = txt("pause", 24, CONTEXT, weight=MEDIUM).move_to(CD_POS + DOWN * 1.25)
        self.add(cd, hint)
        self.guide_pose(point=card.get_bottom())

        # "It's two."
        ans = tex("= 2", size=80, color=ACTIVE).move_to([-3.4, 1.15, 0])
        self.go(w("It's two."), FadeOut(cd), FadeOut(hint), FadeIn(ans, scale=0.6), self.pose_anim(GUIDE_LANE), rt=0.5,
                sfx="bell3", gain=-2)

        # "Cos squared thirty and sine squared sixty are the same three-quarter shadow, so they cancel."
        b1, b2 = T.cell_box(1, 1), T.cell_box(0, 3)
        y1, y2 = rig.A()[1] - 0.45, rig.A()[1] - 0.85
        r1 = Line([rig.A()[0], y1, 0], [rig.X(0.75)[0], y1, 0], color=COS, stroke_width=7)
        r2 = Line([rig.B()[0], y2, 0], [rig.X(0.25)[0], y2, 0], color=SIN, stroke_width=7)
        self.go(w("Cos squared"), Indicate(st[2], color=COS, scale_factor=1.12), FadeIn(b1), Create(r1), rt=0.5,
                sfx="swish", gain=-4)
        self.go(w("sine squared sixty"), Indicate(st[4], color=SIN, scale_factor=1.12), FadeIn(b2), Create(r2),
                rt=0.5, sfx="swish", gain=-2)
        lab = tex(r"\tfrac34", size=34, color=INK).next_to(VGroup(r1, r2), LEFT, buff=0.2)
        self.go(w("three-quarter"), pulse(VGroup(r1, r2), 1.06), FadeIn(lab, scale=0.6), rt=0.5, sfx="tick", gain=-3)
        s1, s2 = strike(st[1:3], RED), strike(st[3:5], RED)
        self.go(w("cancel."), Create(s1), Create(s2), FadeOut(b1), FadeOut(b2), rt=0.4, sfx="thud", gain=-2)

        # "Only two times one is left."
        L = tex(r"2\times", "1", "=", "2", size=56).move_to([-3.4, -0.5, 0])
        self.go(w("Only two"), Indicate(st[0], color=TAN, scale_factor=1.12), FadeIn(L[0], shift=RIGHT * 0.1), rt=0.45)
        self.fly(w("times one"), vals[(2, 2)], L[1], rt=0.5, arc=PI / 3, land="pop")
        box = result_box(L[3], buff=0.12)
        self.go(self.now, FadeIn(L[2:]), Create(box), rt=0.3, sfx="chime", gain=-4)
        tok = hex_token()
        self.retire_all(keep=[inst], extra=[FadeIn(tok)], rt=0.35)
        self.finish()


# ---- the hexagon traps pi --------------------------------------------------------------------
TRACK_X0 = 0.75
UNIT = 1.65                     # screen units per unit of length on the comparison tracks
TRACK_Y = (1.75, 0.55)          # hexagon track, circle track


def hex_sides(rig):
    v = hexagon_vertices(rig)
    return [Line(v[i], v[(i + 1) % 6], color=TEAL, stroke_width=6).set_z_index(3) for i in range(6)]


class S17PiProof(TT):
    """Six chords of one half go round with perimeter 3; the circle around is pi; so pi > 3."""

    def construct(self):
        w = self.w
        rig = Rig(30, z=1.0)
        inst = self.instrument(rig)
        tok = hex_token()
        self.add(tok)

        # "Now back to that hexagon."
        lower = rig.lower_half(dashed=False)
        self.go(w("Now back"), rig.z.animate.set_value(0.0), rt=0.7, rate_func=smooth, sfx="whoosh", gain=-4)
        sides = hex_sides(rig)
        hexa = VGroup(*sides)
        self.go(w("hexagon."), Create(lower), ReplacementTransform(tok.hexa, hexa), FadeOut(tok.circ), FadeOut(tok.pi),
                rt=0.8, sfx="chime", gain=-5)

        # "Six chords, each one half,"
        v = hexagon_vertices(rig)
        halves = VGroup()
        for i in range(6):
            mid = (v[i] + v[(i + 1) % 6]) / 2
            out = (mid - rig.O()) / np.linalg.norm(mid - rig.O())
            halves.add(tex(r"\tfrac12", size=32, color=SIN).move_to(mid + out * 0.36))
        t = w("Six chords")
        self.go(t, LaggedStart(*[StrokePulse(s, TEAL, factor=1.8) for s in sides], lag_ratio=0.15), rt=0.9)
        self.notes(t, 6, 0.13, base=1, gain=-5, kind="k")
        self.go(w("each one half"), LaggedStart(*[FadeIn(h, scale=0.5) for h in halves], lag_ratio=0.12), rt=0.7)

        # "so it goes round with a perimeter of three."
        y0, y1 = TRACK_Y
        tick = lambda x, y, h=0.12: Line([x, y - h, 0], [x, y + h, 0], color=CONTEXT, stroke_width=2.5)
        base = VGroup(*[tick(TRACK_X0 + UNIT * k, y0) for k in range(4)])
        nums = VGroup(*[tex(str(k), size=28, color=CONTEXT).move_to([TRACK_X0 + UNIT * k, y0 - 0.35, 0]) for k in range(4)])
        laid = [Line([TRACK_X0 + UNIT * 0.5 * i, y0, 0], [TRACK_X0 + UNIT * 0.5 * (i + 1), y0, 0],
                     color=TEAL if i % 2 == 0 else "#3E8C97", stroke_width=9).set_z_index(3) for i in range(6)]
        t = w("so it goes")
        self.go(t, FadeIn(base), FadeIn(nums), rt=0.35)
        self.go(self.now, LaggedStart(*[TransformFromCopy(s, l, path_arc=-PI / 4) for s, l in zip(sides, laid)],
                                      lag_ratio=0.18), rt=1.2)
        for i in range(6):
            self.sfx(t + 0.35 + 0.55 + i * 0.13, f"n{i + 1}", -4)
        three = tex(r"6\times\tfrac12 = 3", size=40, color=TEAL).move_to([TRACK_X0 + UNIT * 1.5, y0 + 0.55, 0])
        self.go(w("three."), FadeIn(three, shift=UP * 0.1), rt=0.4, sfx="tick", gain=-2)

        # "The circle around it has diameter one, so its circumference is pi."
        one = tex("1", size=40, color=INK).move_to(rig.O() + DOWN * 0.42 + RIGHT * 0.5)
        self.go(w("The circle"), StrokePulse(inst.semi, INK, factor=1.6), StrokePulse(lower, INK, factor=1.6), rt=0.6)
        self.go(w("diameter one"), StrokePulse(inst.dia, TEAL, factor=2.0), FadeIn(one, scale=0.6), rt=0.5, sfx="pop",
                gain=-4)
        circ = Circle(radius=R, color=INK, stroke_width=6).move_to(rig.O()).rotate(-PI / 2)
        line_pi = Line([TRACK_X0, y1, 0], [TRACK_X0 + UNIT * PI, y1, 0], color=INK, stroke_width=7)
        base2 = VGroup(*[tick(TRACK_X0 + UNIT * k, y1) for k in range(4)])
        self.go(w("so its"), FadeIn(base2), Transform(circ, line_pi), rt=1.0, rate_func=smooth, sfx="whoosh",
                gain=-4)
        pil = tex(r"\pi", size=44, color=INK).next_to(line_pi, RIGHT, buff=0.18)
        self.go(w("pi.", after=w("circumference")), FadeIn(pil, scale=0.6), rt=0.35, sfx="pop", gain=-2)

        # "The hexagon is inside the circle, so pi is more than three."
        guide = DashedLine([TRACK_X0 + UNIT * 3, y0 + 0.2, 0], [TRACK_X0 + UNIT * 3, y1 - 0.2, 0], color=CONTEXT,
                           stroke_width=2.5, dash_length=0.08)
        extra = Line([TRACK_X0 + UNIT * 3, y1, 0], [TRACK_X0 + UNIT * PI, y1, 0], color=TEAL, stroke_width=11).set_z_index(3)
        self.go(w("The hexagon"), FillPulse(Polygon(*v, stroke_width=0, fill_color=TEAL, fill_opacity=0.12)), rt=0.6)
        self.go(w("inside"), *[StrokePulse(s, TEAL, factor=1.6) for s in sides], Create(guide), rt=0.6)
        gt = tex(r"\pi > 3", size=66, color=TEAL).move_to([LANE_X, -0.85, 0])
        self.go(w("so pi"), FadeIn(extra), rt=0.4, sfx="tick", gain=-3)
        self.go(w("more than"), FadeIn(gt, scale=0.7), rt=0.45)
        gbox = result_box(gt)
        self.go(w("three.", after=w("more than")), Create(gbox), rt=0.35, sfx="chime", gain=-3)

        # "That's a proof, and it starts from sine thirty."
        ap, pb, pd = rig.ap(), rig.pb(), rig.pdot()
        arc, th = rig.theta_arc(), rig.theta_label(r"30^\circ", size=32)
        lab = rig.side_label(r"\sin 30^\circ", "pb", size=38)
        self.go(w("That's a proof"), FadeOut(halves), Create(ap), FadeIn(arc), FadeIn(th), rt=0.6, sfx="swish", gain=-5)
        self.add(pb, pd)
        self.go(w("sine thirty."), StrokePulse(pb, SIN, factor=2.0), FadeIn(lab, shift=UP * 0.1), rt=0.5, sfx="bell3",
                gain=-4)
        self.retire_all(keep=[inst, lower, hexa], rt=0.3)
        self.finish()


# ---- Archimedes ---------------------------------------------------------------------------
def ngon_pts(rig, n):
    return [rig.m(O + R * np.array([np.cos(TAU * i / n), np.sin(TAU * i / n), 0])) for i in range(n)]


def split_pts(rig, n):
    """The n-gon's vertices with each side's midpoint inserted (2n points on the n-gon)."""
    v = ngon_pts(rig, n)
    out = []
    for i in range(n):
        out += [v[i], (v[i] + v[(i + 1) % n]) / 2]
    return out


def perim(n):
    return n * np.sin(PI / n)


def nice_step(span):
    s = 10 ** np.floor(np.log10(span))
    for m in (1, 2, 5, 10):
        if span / (s * m) <= 6:
            return s * m
    return s * 10


def zoom_line(lo, hi, val, y=-1.25, x0=0.75, x1=6.45, show_val=True):
    """A number line whose window [lo, hi] can glide; pi is marked; a dot rides at val."""
    def build():
        a, b = lo.get_value(), hi.get_value()
        X = lambda v: x0 + (v - a) / (b - a) * (x1 - x0)
        g = VGroup(Line([x0 - 0.1, y, 0], [x1 + 0.1, y, 0], color=INK, stroke_width=3))
        step = nice_step(b - a)
        dec = max(0, int(-np.floor(np.log10(step) + 1e-9)))
        k0 = int(np.ceil(a / step - 1e-9))
        v = k0 * step
        while v <= b + 1e-12:
            x = X(v)
            g.add(Line([x, y - 0.1, 0], [x, y + 0.1, 0], color=CONTEXT, stroke_width=2))
            g.add(Text(f"{v:.{dec}f}", font=MONO, font_size=18, color=CONTEXT).move_to([x, y - 0.35, 0]))
            v += step
        xp = X(PI)
        g.add(Triangle(color=TEAL, fill_opacity=1, stroke_width=0).scale(0.09).rotate(PI).move_to([xp, y + 0.2, 0]))
        g.add(tex(r"\pi", size=36, color=TEAL).move_to([xp, y + 0.52, 0]))
        if show_val:
            xv = X(val.get_value())
            if x0 - 0.05 <= xv <= x1 + 0.05:
                g.add(Dot([xv, y, 0], radius=0.09, color=SIN).set_z_index(3))
        return g
    return always_redraw(build)


class S18Archimedes(TT):
    """Halve every arc: 12, 24, 48, 96 sides close on pi; 3 10/71 < pi < 3 1/7; back to the half."""

    def construct(self):
        w = self.w
        rig = Rig(30)
        inst = self.instrument(rig)
        lower = rig.lower_half(dashed=False)
        sides = hex_sides(rig)
        hexa = VGroup(*sides)
        self.add(lower, hexa)
        poly = Polygon(*ngon_pts(rig, 6), color=TEAL, stroke_width=6).set_z_index(3)

        # "Archimedes kept going."
        title = txt("Archimedes", 34, INK, weight=MEDIUM).move_to([LANE_X, 3.25, 0])
        nsides = ValueTracker(6)
        pval = ValueTracker(3.0)
        n_read = always_redraw(lambda: VGroup(
            tex(rf"{int(round(nsides.get_value()))}\ \text{{sides}}", size=40, color=TEAL),
            DecimalNumber(pval.get_value(), num_decimal_places=3, font_size=48, color=SIN)).arrange(
            RIGHT, buff=0.6).move_to([LANE_X, -0.35, 0]))
        lo, hi = ValueTracker(2.95), ValueTracker(3.2)
        nl = zoom_line(lo, hi, pval)
        self.go(w("Archimedes"), FadeIn(title, shift=UP * 0.1), rt=0.5, sfx="click", gain=-3)
        self.remove(hexa)
        self.add(poly)
        self.go(w("going."), FadeIn(n_read), FadeIn(nl), rt=0.5)

        # "Halve every arc, and each new side comes from the old one using square roots."
        def double(t, n, rt):
            a = Polygon(*split_pts(rig, n), color=TEAL, stroke_width=6).set_z_index(3)
            b = Polygon(*ngon_pts(rig, 2 * n), color=TEAL, stroke_width=6 if 2 * n < 48 else 4).set_z_index(3)
            self.remove(self.cur)
            self.add(a)
            self.go(t, Transform(a, b), rt=rt, rate_func=smooth, sfx="rise", gain=-6)
            self.remove(a)
            self.add(b)
            self.cur = b
        self.cur = poly
        mids = VGroup(*[Dot(p, radius=0.06, color=SIN).set_z_index(4) for p in ngon_pts(rig, 12)[1::2]])
        self.go(w("Halve"), LaggedStart(*[FadeIn(d, scale=0.3) for d in mids], lag_ratio=0.1), rt=0.6)
        self.notes(w("Halve"), 6, 0.1, base=2, gain=-6, kind="t")
        double(w("arc,"), 6, 0.8)
        self.go(self.now, FadeOut(mids), nsides.animate.set_value(12), rt=0.3)
        f = tex(r"s_{2n}", "=", r"\sqrt{\frac{1-\sqrt{1-s_n^2}}{2}}", size=46).move_to([LANE_X, 1.9, 0])
        f[0].set_color(TEAL)
        self.go(w("comes from"), FadeIn(f, shift=UP * 0.15), rt=0.6)
        self.go(w("square roots"), Indicate(f[2], color=TEAL, scale_factor=1.06), rt=0.6, sfx="tick", gain=-4)

        # "Twelve sides, three point one zero six. Twenty-four, three point one three three."
        self.go(w("Twelve"), pulse(n_read, 1.08), rt=0.4)
        self.go(w("three point one zero"), pval.animate.set_value(perim(12)), rt=1.0, rate_func=smooth, sfx="n3",
                gain=-3)
        double(w("Twenty-four"), 12, 0.6)
        self.go(self.now, nsides.animate.set_value(24), rt=0.2)
        self.go(w("three point one three"), pval.animate.set_value(perim(24)), rt=1.0, rate_func=smooth, sfx="n4",
                gain=-3)

        # "Keep doubling to ninety-six sides: three point one four one."
        double(w("Keep doubling"), 24, 0.5)
        self.go(self.now, nsides.animate.set_value(48), pval.animate.set_value(perim(48)), rt=0.2)
        double(w("ninety-six"), 48, 0.5)
        self.go(self.now, nsides.animate.set_value(96), lo.animate.set_value(3.13), hi.animate.set_value(3.15), rt=0.7,
                rate_func=smooth)
        self.go(w("three point one four"), pval.animate.set_value(perim(96)), rt=1.0, rate_func=smooth, sfx="n5",
                gain=-3)

        # "He did that by hand, over two thousand years ago,"
        when = txt("by hand, about 250 BC", 24, CONTEXT, weight=MEDIUM).next_to(title, DOWN, buff=0.15)
        self.go(w("by hand"), FadeIn(when, shift=UP * 0.1), rt=0.5, sfx="click", gain=-5)

        # "and trapped pi between three and ten seventy-firsts, and three and one seventh."
        a_lo, a_hi = 3 + 10 / 71, 3 + 1 / 7
        self.go(w("trapped"), lo.animate.set_value(3.1385), hi.animate.set_value(3.1445), rt=0.8, rate_func=smooth,
                sfx="whoosh", gain=-6)
        X = lambda v: 0.75 + (v - 3.1385) / (3.1445 - 3.1385) * (6.45 - 0.75)
        yb = -1.25
        lb = VGroup(Line([X(a_lo), yb - 0.3, 0], [X(a_lo), yb + 0.3, 0], color=ACTIVE, stroke_width=6),
                    tex(r"3\tfrac{10}{71}", size=36, color=ACTIVE).move_to([X(a_lo), yb - 0.85, 0]))
        hb = VGroup(Line([X(a_hi), yb - 0.3, 0], [X(a_hi), yb + 0.3, 0], color=ACTIVE, stroke_width=6),
                    tex(r"3\tfrac{1}{7}", size=36, color=ACTIVE).move_to([X(a_hi), yb - 0.85, 0]))
        band = Rectangle(width=X(a_hi) - X(a_lo), height=0.5, stroke_width=0, fill_color=ACTIVE,
                         fill_opacity=0.14).move_to([(X(a_lo) + X(a_hi)) / 2, yb, 0]).set_z_index(-1)
        self.go(w("ten seventy-firsts"), FadeIn(lb[0], shift=RIGHT * 0.3), FadeIn(lb[1]), rt=0.45, sfx="tick", gain=-3)
        self.go(w("one seventh"), FadeIn(hb[0], shift=LEFT * 0.3), FadeIn(hb[1]), FadeIn(band), rt=0.45, sfx="bell2",
                gain=-3)

        # "Every step started with the chord you can now explain. Exactly one half."
        back = Polygon(*ngon_pts(rig, 6), color=TEAL, stroke_width=6).set_z_index(3)
        dense = Polygon(*[p for p in ngon_pts(rig, 96)], color=TEAL, stroke_width=4).set_z_index(3)
        self.remove(self.cur)
        self.add(dense)
        v6 = ngon_pts(rig, 6)
        hex96 = Polygon(*[v6[i // 16] * (1 - (i % 16) / 16) + v6[(i // 16 + 1) % 6] * ((i % 16) / 16) for i in range(96)],
                        color=TEAL, stroke_width=6).set_z_index(3)
        self.go(w("Every step"), Transform(dense, hex96), FadeOut(VGroup(f, n_read, nl, lb, hb, band, title, when)),
                rt=1.0, rate_func=smooth, sfx="whoosh", gain=-6)
        self.remove(dense)
        self.add(back)
        ap, pb, pd = rig.ap(), rig.pb(width=9), rig.pdot()
        arc, th = rig.theta_arc(), rig.theta_label(r"30^\circ", size=32)
        self.go(w("chord"), Create(ap), FadeIn(arc), FadeIn(th), FadeIn(pb), FadeIn(pd), rt=0.6, sfx="swish", gain=-5)
        self.go(w("explain."), StrokePulse(pb, SIN, factor=1.8), rt=0.5)
        half = rig.side_label(r"\tfrac12", "pb", size=64)
        self.go(w("Exactly"), FadeIn(half, scale=0.5), self.pose_anim(point=rig.P()), rt=0.5, sfx="bell3", gain=-2)

        # end screen: the whole table, the shadows sweeping, Delta waving
        T = TrigTable()
        vals = T.values(ALL_CELLS)
        drop, fd, af, fb, rm = rig.drop(), rig.fdot(), rig.shadow_af(), rig.shadow_fb(), rig.right_mark()
        t = w("half.", after=w("Exactly"), end=True) + 0.2
        self.go(t, FadeIn(T), *[FadeIn(v) for v in vals.values()], FadeOut(back), FadeOut(lower), FadeOut(half),
                FadeIn(drop), FadeIn(fd), FadeIn(af), FadeIn(fb), FadeIn(rm), self.pose_anim(GUIDE_LANE), rt=0.9,
                sfx="shimmer", gain=-6)
        th_g = rig.theta_label()
        self.go(self.now, FadeOut(th), FadeIn(th_g), rt=0.3)
        # Delta waves while the angle sweeps the two shadows to the end of the film
        t0 = self.now
        total = self.END - t0 - 0.1
        ph = ValueTracker(0.0)
        n = max(1, round(total * 0.8))
        pos = self.guide_pos.copy()
        waver = delta_tracked(lambda: pos, scale=self.guide_scale, wave_fn=lambda: ph.get_value() * n * TAU)
        self.add(ph)
        self.snap(t0, waver, remove=[self.guide])
        legs = [(58, 2.6), (14, 3.0), (45, 2.4)]
        legs.append((30, total - sum(r for _, r in legs)))
        sweep = Succession(*[rig.th.animate(run_time=r, rate_func=smooth).set_value(d) for d, r in legs])
        self.go(t0, ph.animate(rate_func=linear).set_value(1.0), sweep, rt=total)
        self.finish()
