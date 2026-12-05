"""NEXT (3:03-3:30, "can you write it down?" and the end screen). The round pi's counter, big: 3.14159, then on "write"
the digits run on and on, with a question mark. On "fraction" next week's object: 355/113, its decimals under pi's,
the first six matching (green) and the seventh not. The comment question, "what would π be in your city?", then the
end screen: two clear slots (YouTube puts the next video and the playlist there) labelled "Next: the fraction that
fakes π" and "The whole series", the 355/113 card shrinking into the first and the series map in the second."""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, POSES, GOOD, BAD
import world as Wd

W_ = C.word_time
T0 = C.end("o5") + 0.1
T_X1, T_CATCH, T_WRITE = C.start("x1"), W_("x1", "catch"), C("write")
T_X2, T_FRAC, T_SIX, T_TELL, T_CITY = C.start("x2"), C("fraction"), W_("x2", "six"), W_("x2", "tell"), C("yourcity")
T_SLOTS = C.end("x2") + 0.1
T_END = C.duration + 1.0
SLOTS = A.end_slots()
DIGITS = "3.14159265358979323846264338327950288…"

pip = A.host(240.0, 230.0, 960.0, 1.0, seed=8.8)
pip.key(-1.0, POSES["stand"])
pip.key(T_X1 + 0.2, POSES["point"], hold=1.6)
pip.key(T_WRITE - 0.2, POSES["think"], hold=2.0)
pip.key(T_FRAC - 0.2, POSES["present"], hold=2.0)
pip.key(T_TELL - 0.2, POSES["point"], hold=2.0)
pip.key(T_SLOTS + 0.5, POSES["wave_a"], hold=0.3)
pip.key(T_SLOTS + 1.0, POSES["wave_b"], hold=0.3)
pip.key(T_SLOTS + 1.5, POSES["wave_a"], hold=0.3)
pip.key(T_SLOTS + 2.0, POSES["point"], hold=9.0)
pip.look_w(-1.0, T_SLOTS, (960.0, 450.0))
pip.look_w(T_SLOTS, T_END, (510.0, 460.0))
pip.expr(-1.0, "happy")
pip.expr(T_WRITE, "think")
pip.mark(T_WRITE + 0.2, "?", 1.4)
pip.expr(T_FRAC, "grin")
pip.expr(T_SLOTS, "happy")
pip.bake(t_end=T_END + 1.0)


def digits(ctx, t, a):
    if a <= 0.003:
        return
    n = 7 + int(clamp((t - (T_WRITE - 0.2)) / 2.4) ** 1.2 * (len(DIGITS) - 7))
    s = DIGITS[:n]
    size = 120 if n <= 7 else max(58.0, 120 - 2.4 * (n - 7))
    w = max(560.0, kit.width(s, size, "mono_sb") + 120)
    A.counter(ctx, 960, 470, w, s, YEL, a, label="π with straight lines", h=170, size=size)
    if t > T_WRITE + 1.4:
        A.question(ctx, 960, 760, 190, t, T_WRITE + 1.4, a)


def fraction(ctx, t, a, x=960.0, y=470.0, s=1.0):
    """355/113 and pi, digit under digit: six decimals agree"""
    if a <= 0.003:
        return
    A.card(ctx, x - 470 * s, y - 230 * s, 940 * s, 460 * s, a, YEL, INK0, 22, 4)
    A.text(ctx, "next week", x, y - 170 * s, 36 * s, DIM, a, "c", "disp_sb")
    A.fm(ctx, "355/113", x, y - 50 * s, 110 * s, WHITE, a)
    rows = [("π", "3.14159265…", YEL), ("355/113", "3.14159292…", WHITE)]
    f = 58 * s
    for k, (lab, val, rgb) in enumerate(rows):
        yy = y + (50 + 74 * k) * s
        A.text(ctx, lab, x - 260 * s, yy, f * 0.8, rgb, a, "r", "pib" if lab == "π" else "disp_sb")
        x0 = x - 220 * s
        for j, ch in enumerate(val):
            same = j < 8
            col = GOOD if (same and j >= 2 and t > T_SIX - 0.2) else (rgb if same or k == 0 else ODD)
            kit.text(ctx, ch, x0 + j * f * 0.62, yy, f, col, a, "l", "mono_sb")


def draw_NEXT(ctx, t):
    a = vis(t, T0 - 0.5, T_END, 0.5, 0.4)
    da = a * (1 - appear(t, T_FRAC - 0.5, 0.4))
    digits(ctx, t, da)
    # next week's fraction, then into the first end-screen slot
    fa = a * appear(t, T_FRAC - 0.3, 0.4)
    if fa > 0.003:
        (l0, t0, r0, b0), _ = SLOTS
        u = smoother(clamp((t - (T_SLOTS - 0.3)) / 0.9))
        x, y = lerp(960.0, (l0 + r0) / 2, u), lerp(470.0, (t0 + b0) / 2, u)
        fraction(ctx, t, fa, x, y, lerp(1.0, 0.72, u))
    # the comment question
    qa = a * appear(t, T_TELL - 0.1, 0.4)
    if qa > 0.003:
        y = lerp(860.0, 165.0, smoother(clamp((t - (T_SLOTS - 0.3)) / 0.9)))
        sc, al = kit.pop(t, T_TELL - 0.1)
        A.text(ctx, "What would π be in your city?", 960, y, 58 * sc, YEL, qa * al, "c", "disp_sb")
        if t < T_SLOTS:
            A.text(ctx, "Tell me in the comments", 960, y + 62, 36, CREAM, qa * al, "c", "disp_sb")
    # the end screen: two slots kept clear and labelled
    sa = a * appear(t, T_SLOTS, 0.6)
    if sa > 0.003:
        (l0, t0, r0, b0), (l1, t1, r1, b1) = SLOTS
        for (l, tp, r, b) in SLOTS:
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, tp, r, b), 18, 18)
            p = kit.paint(CREAM, 0.5 * sa, 3); p.setPathEffect(skia.DashPathEffect.Make([18, 12], -(t * 30) % 30))
            ctx.c.drawRRect(rr, p)
        A.text(ctx, "Next: the fraction that fakes π", (l0 + r0) / 2, b0 + 70, 44, WHITE, sa, "c", "disp_sb")
        A.draw_map(ctx, (l1 + r1) / 2, (t1 + b1) / 2, 170, -60.0, t, sa * 0.85, {0: 1.0}, {})
        A.text(ctx, "The whole series", (l1 + r1) / 2, b1 + 70, 44, WHITE, sa, "c", "disp_sb")
    px = lerp(0.0, 730.0, smoother(clamp((t - T_SLOTS) / 1.0)))
    with kit.cam(ctx, 0, 0, px, 0, 1.0):
        A.draw_pip(ctx, pip, t, a)
