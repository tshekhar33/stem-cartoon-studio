"""Chapters 7-12: the hexagon to remember, the two shadows, the quarter marks, the sine row, the cos
row backwards and the tan row (1:34-3:40)."""
from manim import *
import numpy as np

from theme import *
from film import TT, StrokePulse, FillPulse, pulse
from components import (Rig, TrigTable, static, frac, row, check_mark, strike, result_box, chip,
                        brace_between, hex_token, hexagon_vertices, ALL_CELLS)
from scenes_a import s06_keep, s01_end, chords

LANE_COLS = [1.95 + 1.0 * c for c in range(5)]     # x of the five angle columns in the lane
LANE_LABEL_X = 0.95


def lane_row(label, color, y_head=-0.45, y_row=-1.3, size=34):
    """A one-row table in the lane: the five angles and a row label; entries go in with lane_entry."""
    heads = VGroup(*[tex(f"{d}^\\circ", size=30, color=CONTEXT).move_to([x, y_head, 0])
                     for d, x in zip((0, 30, 45, 60, 90), LANE_COLS)])
    lab = tex(label, size=size, color=color).move_to([LANE_LABEL_X, y_row, 0])
    line = Line([0.35, (y_head + y_row) / 2 + 0.05, 0], [6.65, (y_head + y_row) / 2 + 0.05, 0], stroke_color=CONTEXT,
                stroke_width=1.5, stroke_opacity=0.5)
    g = VGroup(heads, line, lab)
    g.heads, g.line, g.lab, g.y_row = heads, line, lab, y_row
    return g


def lane_entry(s, c, color, y=-1.3, size=40):
    return tex(s, size=size, color=color).move_to([LANE_COLS[c], y, 0]).set_z_index(5)


def rig_parts(rig, labels=False):
    """The full instrument at its current angle: sides, P, angle, drop, foot and both shadows."""
    d = dict(ap=rig.ap(), pb=rig.pb(), pd=rig.pdot(), rm=rig.right_mark(), arc=rig.theta_arc(),
             th=rig.theta_label(), drop=rig.drop(), fd=rig.fdot(), foot=rig.foot_mark(), af=rig.shadow_af(),
             fb=rig.shadow_fb())
    if labels:
        d["cos_l"] = rig.side_label(r"\cos\theta", "ap", size=40)
        d["sin_l"] = rig.side_label(r"\sin\theta", "pb", size=40)
    return d


class S07Hexagon(TT):
    """sin 30 = 1/2 lands in the table; six such chords make the hexagon to remember."""

    def construct(self):
        w = self.w
        rig = Rig(30)
        inst = self.instrument(rig)
        T, vals = self.table()
        k = s06_keep(rig)
        self.add(*k.values())

        # "So sine thirty is a half"
        half = T.value(0, 1)
        self.fly(w("So sine"), k["res"][0][7:10], half, rt=0.8, arc=-PI / 3, land="bell3")
        self.flash_cell(self.now, T, 0, 1, rt=0.5)

        # "because a hexagon's side equals its radius."
        lower = rig.lower_half()
        self.go(w("because"), *[FadeOut(k[x]) for x in ("res", "box", "ap", "arc", "th", "rm", "sin_eq")], rt=0.3)
        self.go(w("hexagon's"), Create(lower), rt=0.6, sfx="whoosh", gain=-4)
        self.go(w("side equals"), StrokePulse(k["pb"], SIN, factor=2.0), rt=0.5, sfx="tick", gain=-4)
        self.go(w("radius."), StrokePulse(k["op"], TEAL, factor=2.0), rt=0.5, sfx="tick", gain=-2)

        # "Six of these chords go exactly round the circle."
        v = hexagon_vertices(rig)
        tri0 = Polygon(rig.O(), v[1], v[0], stroke_width=0, fill_color=TEAL, fill_opacity=0.16).set_z_index(-2)
        ch0 = Line(v[1], v[0], color=SIN, stroke_width=7).set_z_index(2)
        cur = VGroup(tri0, ch0)
        copies = []
        t = w("Six")
        for i in range(5):
            nxt = cur.copy()
            copies.append(nxt)
            self.go(t if i == 0 else self.now, Rotate(nxt, 60 * DEGREES, about_point=rig.O()), rt=0.4,
                    rate_func=smooth)
            self.sfx(self.now - 0.06, f"n{i + 2}", -3)
            cur = nxt
        hexa = Polygon(*v, color=SIN, stroke_width=7).set_z_index(2)
        self.go(w("circle."), *[StrokePulse(c[1], SIN, factor=1.6) for c in copies],
                StrokePulse(k["pb"], SIN, factor=1.6), rt=0.5, sfx="chime", gain=-4)

        # "Remember that hexagon. It comes back to trap pi."
        ring = Circle(radius=R, color=INK, stroke_width=4).move_to(rig.O())
        self.go(w("Remember"), self.pose_anim(point=rig.O() + UP), rt=0.4)
        self.go(w("hexagon."), FillPulse(VGroup(*[c[0] for c in copies], k["tri"]), 0.25), rt=0.6, sfx="tick", gain=-3)
        tok = hex_token()
        flying = VGroup(ring, hexa)
        self.add(flying)
        self.go(w("It comes back"), ReplacementTransform(flying, VGroup(tok.circ, tok.hexa)),
                *[FadeOut(c) for c in copies], FadeOut(k["tri"]), FadeOut(k["op"]), FadeOut(k["ctr"]), FadeOut(lower),
                self.pose_anim(GUIDE_LANE), rt=0.8, sfx="whoosh", gain=-4)
        self.go(w("pi."), FadeIn(tok.pi, scale=1.8), rt=0.4, sfx="pop")
        self.finish()


class S08Shadows(TT):
    """Drop P onto the diameter: the left shadow is cos squared, the right is sin squared, together 1."""

    def construct(self):
        w = self.w
        rig = Rig(30)
        inst = self.instrument(rig)
        T, vals = self.table([(0, 1)])
        tok = hex_token()
        pb, pd = rig.pb(), rig.pdot()
        self.add(tok, pb, pd)
        p = rig_parts(rig, labels=True)

        # "This one move builds the rest of the table."
        self.go(w("This one"), Create(p["ap"]), FadeIn(p["arc"]), FadeIn(p["th"]), FadeIn(p["rm"]),
                FadeIn(p["cos_l"]), FadeIn(p["sin_l"]), rt=0.6, sfx="swish", gain=-4)
        self.remove(pb, pd)
        self.add(p["pb"], p["pd"])
        empties = [T.cell_box(r, c, CONTEXT, 0.18) for r, c in ALL_CELLS if (r, c) != (0, 1)]
        self.go(w("builds"), LaggedStart(*[FadeIn(b, rate_func=there_and_back) for b in empties], lag_ratio=0.06),
                rt=1.1)
        self.remove(*empties)
        for i in range(6):
            self.sfx(w("builds") + i * 0.16, "riffle", -10)

        # "Drop the point straight down onto the diameter."
        self.go(w("Drop"), Create(p["drop"]), self.pose_anim(point=rig.P()), rt=0.8, sfx="swish", gain=-6)
        self.go(w("down"), FadeIn(p["fd"], scale=0.3), Create(p["foot"]), rt=0.35, sfx="pop", gain=-2)

        # "The line splits into two shadows."
        fa = Line(rig.F(), rig.A(), color=COS, stroke_width=12).set_z_index(1)
        fb_ = Line(rig.F(), rig.B(), color=SIN, stroke_width=12).set_z_index(1)
        self.go(w("splits"), Create(fa), Create(fb_), self.pose_anim(GUIDE_LANE), rt=0.6)
        self.sfx(w("splits"), "swish", -3)
        self.sfx(w("splits") + 0.12, "swish", -5)
        self.remove(fa, fb_)
        self.add(p["af"], p["fb"])
        left_t = txt("left shadow", 22, COS, weight=MEDIUM)
        right_t = txt("right shadow", 22, SIN, weight=MEDIUM)
        rig.follow(left_t, lambda: (rig.A() + rig.F()) / 2 + DOWN * 0.45)
        rig.follow(right_t, lambda: (rig.F() + rig.B()) / 2 + DOWN * 0.45)
        self.go(w("shadows."), FadeIn(left_t, shift=UP * 0.1), FadeIn(right_t, shift=UP * 0.1), rt=0.45)

        # "The small triangle on the left has angle theta, and its long side is cos theta."
        tri_l = rig.poly(lambda: [rig.A(), rig.F(), rig.P()], COS_FILL, 0.35, z=-2)
        self.go(w("The small"), FadeIn(tri_l), rt=0.5, sfx="pop", gain=-4)
        self.go(w("angle theta"), StrokePulse(p["arc"], INK, factor=2.0), pulse(p["th"], 1.35), rt=0.5)
        self.go(w("long side"), StrokePulse(p["ap"], COS, factor=2.0), rt=0.5)
        self.go(w("cos theta.", after=w("long side")), pulse(p["cos_l"], 1.3), rt=0.45, sfx="tick", gain=-4)

        # "So the left shadow is cos theta times cos theta. Cos squared."
        e = tex("AF", "=", r"\cos\theta", r"\times", r"\cos\theta", size=46)
        e[0].set_color(COS)
        e.move_to([LANE_X, 0.05, 0])
        e2 = tex("AF", "=", r"\cos^2\theta", size=46)
        e2[0].set_color(COS)
        e2[2].set_color(COS)
        e2.move_to(e, aligned_edge=LEFT)
        self.go(w("left shadow is"), FadeIn(e[0], shift=UP * 0.1), StrokePulse(p["af"], COS, factor=1.5), rt=0.45)
        self.fly(w("cos theta times"), p["cos_l"], e[1:3], rt=0.6, arc=-PI / 4, land="tick", gain=-4)
        self.go(w("times"), FadeIn(e[3]), rt=0.3)
        self.go(w("cos theta.", after=w("times")), FadeIn(e[4], shift=LEFT * 0.1), rt=0.35)
        cos2 = rig.under_label(r"\cos^2\theta", rig.A, rig.F, size=38, color=COS, dy=0.5)
        self.go(w("Cos squared"), TransformMatchingShapes(e, e2), FadeOut(left_t), rt=0.5, sfx="pop", gain=-2)
        self.go(self.now, TransformFromCopy(e2[2], cos2), rt=0.45)

        # "The same way, the right shadow is sine squared."
        tri_r = rig.poly(lambda: [rig.F(), rig.B(), rig.P()], SIN_FILL, 0.35, z=-2)
        f2 = tex("FB", "=", r"\sin^2\theta", size=46)
        f2[0].set_color(SIN)
        f2[2].set_color(SIN)
        f2.next_to(e2, DOWN, buff=0.4, aligned_edge=LEFT)
        sin2 = rig.under_label(r"\sin^2\theta", rig.F, rig.B, size=38, color=SIN, dy=0.5)
        self.go(w("The same"), FadeOut(tri_l), FadeIn(tri_r), rt=0.5)
        self.go(w("right shadow"), StrokePulse(p["fb"], SIN, factor=1.5), rt=0.45)
        self.go(w("sine squared."), FadeIn(f2, shift=UP * 0.1), ReplacementTransform(right_t, sin2), rt=0.45,
                sfx="pop")

        # "Together they're the whole diameter."
        one = brace_between(rig.A() + DOWN * 0.95, rig.B() + DOWN * 0.95, "1", size=40)
        self.go(w("Together"), FadeOut(tri_r), StrokePulse(p["af"], COS), StrokePulse(p["fb"], SIN), rt=0.6)
        self.go(w("whole diameter"), GrowFromCenter(one.brace), FadeIn(one.label, shift=UP * 0.1), rt=0.5,
                sfx="tick", gain=-2)

        # "That's sine squared plus cos squared equals one,"
        big = tex(r"\sin^2\theta", "+", r"\cos^2\theta", "=", "1", size=54)
        big[0].set_color(SIN)
        big[2].set_color(COS)
        big.move_to([LANE_X, -0.45, 0])
        t = w("That's sine")
        self.go(t, FadeOut(e2), FadeOut(f2), TransformFromCopy(sin2, big[0]), rt=0.5)
        self.go(w("plus"), FadeIn(big[1]), rt=0.25)
        self.go(w("cos squared equals"), TransformFromCopy(cos2, big[2]), rt=0.5)
        self.go(w("equals"), FadeIn(big[3]), TransformFromCopy(one.label, big[4]), rt=0.35)
        box = result_box(big)
        self.go(w("one,", after=t), Create(box), rt=0.4, sfx="chime", gain=-4)

        # "lying on a single line."
        self.go(w("lying"), rig.th.animate.set_value(54), rt=0.6, rate_func=smooth, sfx="whoosh", gain=-10)
        self.go(self.now, rig.th.animate.set_value(16), rt=0.6, rate_func=smooth)
        self.go(self.now, rig.th.animate.set_value(30), rt=0.4, rate_func=smooth)
        self.retire_all(keep=[inst, T, *vals.values(), tok, *[p[x] for x in ("ap", "pb", "pd", "rm", "arc", "th",
                                                                             "drop", "fd", "foot", "af", "fb")]],
                        rt=0.25)
        self.finish()


def s09_row():
    lr = lane_row(r"\sin^2\theta", SIN)
    ents = [lane_entry(f"\\frac{{{k}}}{{4}}", k, SIN) for k in range(5)]
    return lr, ents


class S09Quarters(TT):
    """Put the shadow's edge on each quarter mark: sin squared is 0, 1, 2, 3, 4 quarters."""

    def construct(self):
        w = self.w
        rig = Rig(30)
        inst = self.instrument(rig)
        T, vals = self.table([(0, 1)])
        tok = hex_token()
        p = rig_parts(rig)
        self.add(tok, *p.values())

        lr, ents = s09_row()
        self.go(w("Now run"), FadeIn(lr, shift=UP * 0.15), rt=0.5)
        risers, tops = s01_end(rig)
        ghost = VGroup(risers, tops, chords(rig, hot=None)).set_opacity(0.55)
        self.go(w("like the opening"), Succession(Create(ghost, lag_ratio=0.1, run_time=0.7),
                                                  FadeOut(ghost, run_time=0.5)),
                *[pulse(tk, 1.7) for tk in inst.ticks], rt=1.2, sfx="swish", gain=-6)
        self.go(w("edge"), pulse(p["fd"], 2.0), rt=0.4)
        self.go(w("quarter mark"), *[StrokePulse(tk, TEAL, factor=2.0) for tk in inst.ticks], rt=0.5)
        self.notes(w("quarter mark"), 3, 0.08, base=1, gain=-6, kind="k")

        stops = [(w("At zero"), 0, w("zero quarters")), (w("At thirty"), 30, w("one quarter")),
                 (w("At forty-five"), 45, w("two quarters")), (w("At sixty"), 60, w("three.")),
                 (w("At ninety"), 90, w("four quarters"))]
        for c, (t0, deg, t1) in enumerate(stops):
            hb = lr.heads[c]
            self.go(t0, rig.th.animate.set_value(deg), hb.animate.set_color(TEAL), rt=0.65, rate_func=smooth)
            self.sfx(self.now - 0.05, "k3", -4)
            self.go(t1, FadeIn(ents[c], shift=UP * 0.2, scale=0.7), hb.animate.set_color(CONTEXT), rt=0.4,
                    sfx=f"n{c + 1}")
        self.go(w("the whole line"), StrokePulse(p["fb"], SIN, factor=1.6), rt=0.6, sfx="shimmer", gain=-5)

        # "So sine squared goes zero, one, two, three, four, over four."
        words = ("zero,", "one,", "two,", "three,", "four,")
        t = w("So sine")
        self.go(t, pulse(lr.lab, 1.25), rt=0.45)
        for c, wd in enumerate(words):
            self.go(w(wd, after=t), pulse(ents[c][0][0], 1.6), rt=0.4, sfx=f"n{c + 1}", gain=-2)
        self.go(w("over four"), *[Indicate(e[0][2], color=TEAL, scale_factor=1.5) for e in ents],
                rig.th.animate(rate_func=smooth).set_value(30), rt=0.45)
        self.finish()


class S10SinRow(TT):
    """Square roots turn the quarters into the sine row; the finger trick was four equal shadows."""

    def construct(self):
        w = self.w
        rig = Rig(30)
        inst = self.instrument(rig)
        T, vals = self.table([(0, 1)])
        tok = hex_token()
        p = rig_parts(rig)
        lr, ents = s09_row()
        self.add(tok, *p.values(), lr, *ents)

        # "Take the square root."
        roots = [lane_entry(f"\\sqrt{{\\tfrac{{{k}}}{{4}}}}", k, SIN) for k in range(5)]
        self.go(w("square root"), *[ReplacementTransform(a, b) for a, b in zip(ents, roots)], rt=0.6, sfx="rise",
                gain=-6)
        halves = [lane_entry(f"\\frac{{\\sqrt{{{k}}}}}{{2}}", k, SIN) for k in range(5)]
        t = w("Root zero")
        for k, wd in enumerate(("Root zero", "root one", "root two", "root three", "root four")):
            self.go(w(wd, after=t), ReplacementTransform(roots[k], halves[k]), rt=0.45, sfx=f"n{k + 1}", gain=-4)

        # "Zero, one half, one over root two, root three over two, one."
        final = [lane_entry(s, k, SIN) for k, s in enumerate(
            ["0", r"\frac{1}{2}", r"\frac{1}{\sqrt{2}}", r"\frac{\sqrt{3}}{2}", "1"])]
        lab2 = tex(r"\sin\theta", size=34, color=SIN).move_to(lr.lab)
        t = w("Zero, one")
        ts = [w(wd, after=t - 0.05) for wd in ("Zero,", "one half,", "one over root two", "root three over two,")]
        ts.append(w("one.", after=ts[-1]))
        for k, (tk, deg) in enumerate(zip(ts, (0, 30, 45, 60, 90))):
            extra = [ReplacementTransform(lr.lab, lab2)] if k == 0 else []
            self.go(tk, ReplacementTransform(halves[k], final[k]), rig.th.animate(rate_func=smooth).set_value(deg),
                    lr.heads[k].animate(rate_func=there_and_back).set_color(TEAL), *extra, rt=0.45, sfx="tick",
                    gain=-6)

        # "That's the whole sine row."
        t = w("That's the whole")
        cells = [T.value(0, c) for c in range(5)]
        self.go(t, LaggedStart(*[ReplacementTransform(final[c], cells[c], path_arc=-PI / 4) for c in range(5)],
                               lag_ratio=0.12), FadeOut(lr.heads), FadeOut(lr.line), FadeOut(lab2),
                rig.th.animate(rate_func=smooth).set_value(30), rt=1.0)
        self.remove(vals[(0, 1)])
        for c in range(5):
            self.sfx(t + 0.5 + c * 0.12, f"n{c + 2}", -3)
        self.go(self.now, FadeIn(T.row_box(0), rate_func=there_and_back), rt=0.5, sfx="chime", gain=-5)

        # "That's the finger trick: write zero to four, divide by four, take the root."
        title = txt("the finger trick", 28, GHOST, weight=MEDIUM).move_to([LANE_X, 0.2, 0])
        s1 = tex(r"0,\ 1,\ 2,\ 3,\ 4", size=46, color=SIN).move_to([LANE_X, -0.8, 0])
        s2 = tex(r"\frac{0}{4},\ \frac{1}{4},\ \frac{2}{4},\ \frac{3}{4},\ \frac{4}{4}", size=44, color=SIN).move_to(s1)
        s3 = tex(r"\sqrt{\tfrac{0}{4}},\ \sqrt{\tfrac{1}{4}},\ \sqrt{\tfrac{2}{4}},\ \sqrt{\tfrac{3}{4}},\ \sqrt{\tfrac{4}{4}}",
                 size=44, color=SIN).move_to(s1)
        self.go(w("finger trick:"), FadeIn(title, shift=UP * 0.1), rt=0.4, sfx="click", gain=-4)
        self.go(w("write"), FadeIn(s1, shift=UP * 0.15), rt=0.45, sfx="pop", gain=-3)
        self.go(w("divide"), TransformMatchingShapes(s1, s2), rt=0.5, sfx="tick", gain=-3)
        self.go(w("take the root"), TransformMatchingShapes(s2, s3), rt=0.5, sfx="tick", gain=-1)

        # "It was never a trick. It's four equal shadows."
        st = strike(title, RED, 5)
        self.go(w("never"), Create(st), rt=0.35, sfx="thud", gain=-3)
        new_t = txt("four equal shadows", 28, TEAL, weight=MEDIUM).move_to(title)
        pieces = [static(rig.piece(k, TEAL if k % 2 == 0 else COS, 12, z=3)) for k in range(4)]
        t = w("four equal shadows")
        self.go(t, FadeOut(VGroup(title, st), shift=UP * 0.15), FadeIn(new_t, shift=UP * 0.15),
                LaggedStart(*[FadeIn(pc, rate_func=there_and_back_with_pause) for pc in pieces], lag_ratio=0.3),
                rt=0.9)
        self.remove(*pieces)
        self.notes(t, 4, 0.2, base=2)
        self.retire_all(keep=[inst, T, *cells, tok, *p.values()], rt=0.25)
        self.finish()


class S11CosRow(TT):
    """Read the marks from the other end: the cos row is the sine row backwards."""

    def construct(self):
        w = self.w
        rig = Rig(30)
        inst = self.instrument(rig)
        T, vals = self.table([(0, c) for c in range(5)])
        tok = hex_token()
        p = rig_parts(rig)
        self.add(tok, *p.values())

        cos2 = rig.under_label(r"\cos^2\theta", rig.A, rig.F, size=38, color=COS, dy=0.5)
        self.go(w("Cos squared"), StrokePulse(p["af"], COS, factor=1.8), rt=0.5)
        self.go(w("left shadow"), FadeIn(cos2, shift=UP * 0.1), rt=0.4, sfx="pop", gain=-3)

        lr = lane_row(r"\cos^2\theta", COS)
        arrow = Arrow(rig.A() + DOWN * 1.05, rig.A() + DOWN * 1.05 + RIGHT * 1.6, buff=0, color=COS, stroke_width=5,
                      max_tip_length_to_length_ratio=0.18)
        self.go(w("read the same"), FadeIn(lr, shift=UP * 0.15), rt=0.5)
        self.go(w("other end"), GrowArrow(arrow), FadeOut(cos2), rig.th.animate(rate_func=smooth).set_value(0), rt=0.55,
                sfx="swish", gain=-5)
        ents = [lane_entry(f"\\frac{{{4 - c}}}{{4}}", c, COS) for c in range(5)]
        for c, (wd, deg) in enumerate(zip(("Four,", "three,", "two,", "one,", "zero quarters"), (0, 30, 45, 60, 90))):
            t = w(wd, after=w("other end"))
            anims = [FadeIn(ents[c], shift=UP * 0.2, scale=0.7)]
            if c:
                anims.append(rig.th.animate(rate_func=smooth).set_value(deg))
            self.go(t, *anims, rt=0.45, sfx=f"n{5 - c}", gain=-2)

        # "The cos row is the sine row backwards."
        t = w("The cos row")
        cells = [T.value(1, c) for c in range(5)]
        self.go(t, FadeOut(lr), *[FadeOut(e) for e in ents], FadeOut(arrow), rig.th.animate(rate_func=smooth).set_value(30),
                rt=0.45)
        self.go(w("sine row backwards"), LaggedStart(*[TransformFromCopy(vals[(0, 4 - c)], cells[c], path_arc=PI * 0.6)
                                                       for c in range(5)], lag_ratio=0.1), rt=1.0)
        for c in range(5):
            self.sfx(w("sine row backwards") + 0.55 + c * 0.1, f"n{5 - c}", -4)

        # "That's why cos thirty equals sine sixty."
        b1, b2 = T.cell_box(1, 1), T.cell_box(0, 3)
        eq = tex(r"\cos 30^\circ", "=", r"\sin 60^\circ", size=50)
        eq[0].set_color(COS)
        eq[2].set_color(SIN)
        eq.move_to([LANE_X, 0.05, 0])
        self.go(w("cos thirty"), FadeIn(b1), FadeIn(eq[0], shift=UP * 0.1), rt=0.4, sfx="pop", gain=-3)
        self.go(w("equals"), FadeIn(eq[1]), rt=0.25)
        self.go(w("sine sixty"), FadeIn(b2), FadeIn(eq[2], shift=UP * 0.1), rt=0.4, sfx="pop", gain=-1)

        # "It's the same mark, measured from opposite ends."
        y1, y2 = rig.A()[1] - 0.62, rig.A()[1] - 1.3
        r1 = Line([rig.A()[0], y1, 0], [rig.X(0.75)[0], y1, 0], color=COS, stroke_width=9)
        r2 = Line([rig.B()[0], y2, 0], [rig.X(0.25)[0], y2, 0], color=SIN, stroke_width=9)
        l1 = tex(r"\cos^2 30^\circ = \tfrac34", size=34, color=COS).next_to(r1, DOWN, buff=0.12)
        l2 = tex(r"\sin^2 60^\circ = \tfrac34", size=34, color=SIN).next_to(r2, DOWN, buff=0.12)
        caps = VGroup(*[Line(e + UP * 0.12, e + DOWN * 0.12, color=c, stroke_width=4) for e, c in
                        ((r1.get_start(), COS), (r1.get_end(), COS), (r2.get_start(), SIN), (r2.get_end(), SIN))])
        self.go(w("same mark"), Create(r1), FadeIn(caps[:2]), FadeIn(l1, shift=UP * 0.1), rt=0.6, sfx="swish",
                gain=-3)
        self.go(w("opposite ends"), Create(r2), FadeIn(caps[2:]), FadeIn(l2, shift=UP * 0.1), rt=0.6, sfx="swish",
                gain=-1)
        self.retire_all(keep=[inst, T, *vals.values(), *cells, tok, *p.values()], rt=0.25)
        self.finish()


class S12TanRow(TT):
    """tan squared is the right shadow over the left; at ninety the left shadow is gone."""

    def construct(self):
        w = self.w
        rig = Rig(30)
        inst = self.instrument(rig)
        T, vals = self.table([(r, c) for r in range(2) for c in range(5)])
        tok = hex_token()
        p = rig_parts(rig)
        self.add(tok, *p.values())

        e1 = row(tex(r"\tan\theta =", size=44, color=TAN), frac(r"\sin\theta", r"\cos\theta", size=44), size=44)
        e1.items[1].num.set_color(SIN)
        e1.items[1].den.set_color(COS)
        e1.move_to([LANE_X, 0.22, 0])
        self.go(w("Tan is"), FadeIn(e1, shift=UP * 0.15), rt=0.5, sfx="click", gain=-3)

        rt_ = txt("right shadow", 24, SIN, weight=MEDIUM)
        lt_ = txt("left shadow", 24, COS, weight=MEDIUM)
        bar_w = max(rt_.width, lt_.width) + 0.2
        bar = Line(LEFT * bar_w / 2, RIGHT * bar_w / 2, stroke_width=3, color=INK)
        rt_.next_to(bar, UP, buff=0.1)
        lt_.next_to(bar, DOWN, buff=0.1)
        lhs = tex(r"\tan^2\theta =", size=44, color=TAN)
        e2 = VGroup(lhs, VGroup(rt_, bar, lt_)).arrange(RIGHT, buff=0.22).move_to([LANE_X, 0.22, 0])
        self.go(w("so tan squared"), FadeOut(e1, shift=UP * 0.2), FadeIn(lhs, shift=UP * 0.2), rt=0.45)
        self.go(w("right shadow"), FadeIn(rt_), Create(bar), StrokePulse(p["fb"], SIN, factor=1.8), rt=0.45,
                sfx="tick", gain=-4)
        self.go(w("left shadow."), FadeIn(lt_), StrokePulse(p["af"], COS, factor=1.8), rt=0.45, sfx="tick", gain=-2)

        Y = -1.5
        lr = lane_row(r"\tan^2\theta", TAN, y_head=-0.72, y_row=Y)
        self.go(w("At zero") - 0.5, FadeIn(lr, shift=UP * 0.1), rt=0.45)
        cells = {}

        def stop(t_at, deg, c, s_entry, t_entry, color=TAN):
            self.go(t_at, rig.th.animate.set_value(deg), lr.heads[c].animate.set_color(TEAL), rt=0.55,
                    rate_func=smooth)
            self.sfx(self.now - 0.05, "k3", -5)
            e = lane_entry(s_entry, c, color, y=Y)
            self.go(t_entry, FadeIn(e, shift=UP * 0.2, scale=0.7), lr.heads[c].animate.set_color(CONTEXT), rt=0.3,
                    sfx=f"n{c + 1}", gain=-2)
            return e

        def to_table(t, src, c, land="pop"):
            cells[c] = T.value(2, c)
            self.fly(t, src, cells[c], rt=0.5, arc=-PI / 3, land=land, gain=-2)

        e0 = stop(w("At zero"), 0, 0, "0", w("it's zero"))
        to_table(self.now, e0, 0)
        e30 = stop(w("At thirty"), 30, 1, r"\frac{1}{3}", w("one over three"))
        r30 = lane_entry(r"\frac{1}{\sqrt{3}}", 1, TAN, y=Y)
        self.go(w("so tan thirty"), ReplacementTransform(e30, r30), rt=0.5, sfx="tick", gain=-4)
        to_table(w("one over root three"), r30, 1)
        e45 = stop(w("At forty-five"), 45, 2, r"\frac{2}{2}", w("two over two"))
        one45 = lane_entry("1", 2, TAN, y=Y)
        cells[2] = T.value(2, 2)
        self.go(w("One.", after=w("two over two")), ReplacementTransform(e45, one45),
                TransformFromCopy(one45, cells[2], path_arc=-PI / 3), rt=0.55, sfx="tick", gain=-4)
        self.sfx(self.now - 0.03, "pop", -2)
        e60 = stop(w("At sixty"), 60, 3, r"\frac{3}{1}", w("three over one"))
        r60 = lane_entry(r"\sqrt{3}", 3, TAN, y=Y)
        self.go(w("so tan sixty"), ReplacementTransform(e60, r60), rt=0.5, sfx="tick", gain=-4)
        to_table(w("root three.", after=w("so tan sixty")), r60, 3)

        # "At ninety the left shadow is gone. You'd divide by zero, and that's why tan ninety is not defined."
        self.go(w("At ninety"), rig.th.animate.set_value(90), lr.heads[4].animate.set_color(TEAL), rt=0.8,
                rate_func=smooth)
        self.go(w("gone."), Flash(rig.A(), color=COS, line_length=0.22, num_lines=10, flash_radius=0.3), rt=0.5,
                sfx="pop", gain=-4)
        e90 = lane_entry(r"\frac{4}{0}", 4, TAN, y=Y)
        e90[0][2].set_color(RED)
        self.go(w("divide by zero"), FadeIn(e90, shift=UP * 0.2), rt=0.4, sfx="n5", gain=-2)
        st = strike(e90, RED, 5)
        self.go(w("zero,", after=w("divide")), Create(st), rt=0.3, sfx="thud", gain=-2)
        cells[4] = T.value(2, 4)
        self.go(w("not defined"), FadeIn(cells[4], scale=0.6), lr.heads[4].animate.set_color(CONTEXT), rt=0.4,
                sfx="pop")
        self.flash_cell(self.now, T, 2, 4, RED, rt=0.5)

        # "Three rows. One line cut into quarters."
        t = w("Three rows")
        rows = [T.row_box(r) for r in range(3)]
        self.go(t, LaggedStart(*[FadeIn(b, rate_func=there_and_back_with_pause) for b in rows], lag_ratio=0.3), rt=0.9,
                sfx="sparkle", gain=-4)
        self.remove(*rows)
        self.go(w("One line"), FadeOut(VGroup(lhs, rt_, bar, lt_, lr, e0, r30, one45, r60, e90, st)),
                rig.th.animate(rate_func=smooth).set_value(30), StrokePulse(inst.dia, TEAL, factor=1.8), rt=0.6)
        self.go(w("cut into"), *[pulse(tk, 1.8) for tk in inst.ticks], rt=0.45)
        self.notes(w("cut into"), 3, 0.12, base=3, gain=-5, kind="k")
        self.retire_all(keep=[inst, T, *vals.values(), *cells.values(), tok], rt=0.3)
        self.finish()
