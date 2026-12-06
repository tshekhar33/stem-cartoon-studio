"""GAME (0:32-1:23, "a measuring game"). Inside the machine: five stacked bars. Row 1 is π; the stick (length 1) is laid
along it three times and the leftover piece glows. Each next row magnifies the last ruler to the full width and lays
the leftover along it: 7 times (22/7), 15 times (333/106), once (355/113, seven digits right), then 292 times, a comb
of 292 thin pieces with the count racing. A magnifying ring finds the tiny leftover of row 4 ("tiny"), the error of
355/113 appears ("almost nothing over"), and the game is written as what mathematicians call it: a continued
fraction, 3 + 1/(7 + 1/(15 + 1/(1 + 1/(292 + …))))."""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, POSES, GOOD, BAD
import world as Wd

W_ = C.word_time
T0 = C.end("h6") + 0.1
T_G1, T_MEAS = C.start("g1"), C("measure")
T_STICK, T_THREE, T_PIECE = C("stick"), W_("g2", "three"), C("piece")
T_G3, T_SEVEN, T_STOP7 = C.start("g3"), C("seven"), C("stop7")
T_G4, T_FIFTEEN, T_CLOSER = C.start("g4"), C("fifteen"), W_("g4", "closer")
T_G5, T_ONCE, T_OURS, T_DIG = C.start("g5"), C("once"), C("ours"), W_("g5", "digits")
T_G6, T_292, T_TIMES = C.start("g6"), C("n292"), W_("g6", "times")
T_G7, T_TINY, T_NOTHING, T_SECRET = C.start("g7"), C("tiny"), C("nothing"), W_("g7", "secret")
T_G8, T_CONT = C.start("g8"), C("continued")
T_END = C.end("g8") + 0.9

# (bar appears, first piece, last piece, the fraction appears, the magnifier from the row above)
ROW_T = [
    (T_G1 - 0.5, T_THREE - 0.3, T_THREE + 0.5, T_THREE + 0.9, None),       # pi's bar as the chapter card leaves
    (T_G3 + 0.6, T_SEVEN - 0.4, T_SEVEN + 0.6, T_STOP7 - 0.1, T_G3 + 0.3),
    (T_G4 + 0.4, T_FIFTEEN - 0.3, T_FIFTEEN + 0.8, T_CLOSER - 0.6, T_G4 + 0.1),
    (T_G5 + 0.3, T_ONCE - 0.1, T_ONCE + 0.1, T_OURS - 0.1, T_G5 + 0.05),
    (T_G6 + 0.3, T_292 - 0.3, T_TIMES, None, T_G6 + 0.05),
]
CF = "π = 3 + 1/(7 + 1/(15 + 1/(1 + 1/(292 + …))))"

pip = A.host(190.0, 120.0, 1050.0, 1.0, seed=3.9)
pip.key(-1.0, POSES["stand"])
pip.key(T_MEAS - 0.2, POSES["present"], hold=1.0)
pip.key(T_STICK - 0.2, POSES["point"], hold=2.4)
pip.key(T_SEVEN - 0.3, POSES["point"], hold=2.0)
pip.key(T_FIFTEEN - 0.3, POSES["point"], hold=2.0)
pip.key(T_OURS - 0.1, POSES["cheer"], hold=0.8)
pip.key(T_292 - 0.1, POSES["gasp"], hold=1.4)
pip.key(T_TINY - 0.3, POSES["point"], hold=2.4)
pip.key(T_SECRET - 0.2, POSES["present"], hold=1.0)
pip.key(T_CONT - 0.2, POSES["point_up"], hold=1.0)
pip.look_w(-1.0, T_G7, lambda t: (900.0, Wd.ROW_Y[min(4, max(0, int(sum(1 for r in ROW_T if t > r[0])) - 1))]))
pip.look_w(T_G7, T_END, (900.0, 760.0))
pip.expr(-1.0, "happy")
pip.expr(T_STICK, "determined")
pip.expr(T_OURS, "grin")
pip.mark(T_OURS + 0.1, "spark", 1.0)
pip.expr(T_292, "surprised")
pip.mark(T_292 + 0.05, "!", 1.2)
pip.expr(T_TINY, "think")
pip.expr(T_SECRET, "grin")
pip.bake(t_end=T_END + 1.0)


def rows(ctx, t, a):
    for k, (tb, f0, f1, tf, tm) in enumerate(ROW_T):
        if tm is not None:
            Wd.magnifier(ctx, k - 1, t, tm, a * (1 - appear(t, T_G7 - 0.3, 0.4) * 0.6))
        hot = 0.0
        if k == 0:
            hot = vis(t, T_PIECE - 0.2, T_G3 + 0.4, 0.2, 0.4)
        elif k == 3:
            hot = vis(t, T_TINY - 0.4, T_SECRET + 0.3, 0.3, 0.4)
        Wd.game_row(ctx, k, t, tb, f0, f1, a, show_frac=tf, hot_left=hot)
    # the comb's count races to 292
    if t > T_292 - 0.3:
        u = clamp((t - (T_292 - 0.3)) / (T_TIMES - T_292 + 0.3))
        if u >= 1:
            sc, al = kit.pop(t, T_TIMES)
            A.text(ctx, "292", 1770, Wd.ROW_Y[4] + 24, 72 * sc, YEL, a * al, "c", "black", glow=0.7)
    if t > T_DIG - 0.3:
        A.pop_chip(ctx, "7 digits right", 1770, Wd.ROW_Y[3] + 80, 30, t, T_DIG - 0.3, WHITE, GOOD, a)


def tiny(ctx, t, a):
    """a magnifying ring on row 4's leftover, and the error it leaves"""
    ta = a * vis(t, T_TINY - 0.5, T_END, 0.3, 0.4)
    if ta <= 0.003:
        return
    n, pw, lw = Wd.ROWS[3]
    x = Wd.GAME_LEFT + n * pw + lw / 2
    y = Wd.ROW_Y[3]
    r = 34 + 4 * math.sin(2 * math.pi * 1.2 * t)
    ctx.c.drawCircle(x, y, r, kit.paint(YEL, ta, 5))
    ctx.g.drawCircle(x, y, r, kit.paint(YEL, 0.5 * ta, 10))
    ctx.c.drawLine(x + r * 0.7, y + r * 0.7, x + r * 1.6, y + r * 1.6, kit.paint(YEL, ta, 9))
    A.text(ctx, "tiny", x - 70, y - 50, 40, YEL, ta, "c", "black")
    ea = a * appear(t, T_NOTHING - 0.3, 0.4) * (1 - appear(t, T_G8 - 0.2, 0.4))
    if ea > 0.003:
        A.card(ctx, 560, 930, 800, 110, ea, GOOD, INK0, 18, 3)
        A.fm(ctx, "355/113 − π = 0.000000267", 960, 1003, 50, WHITE, ea)
    if t > T_SECRET - 0.2:
        A.pop_chip(ctx, "its secret: the 292", 1500, 1000, 40, t, T_SECRET - 0.2, WHITE, YEL, ea)


def cont(ctx, t, a):
    ca = a * appear(t, T_CONT - 0.5, 0.5)
    if ca <= 0.003:
        return
    A.card(ctx, 360, 925, 1200, 120, ca, YEL, INK0, 18, 3)
    A.fm(ctx, CF, 960, 1003, 52, WHITE, ca, cols={0: YEL})
    A.pop_chip(ctx, "a continued fraction", 960, 905, 38, t, T_CONT - 0.1, WHITE, YEL, ca)


def stick(ctx, t, a):
    """pi's length named under its bar, then the stick (length 1) held up under it, rising into the bar's first piece"""
    y0 = Wd.ROW_Y[0]
    na = a * vis(t, T_G1 - 0.2, T_STICK - 0.2, 0.4, 0.3)
    if na > 0.003:
        A.text(ctx, "π = 3.14159…", Wd.GAME_LEFT + Wd.GAME_W / 2, y0 + 90, 52, YEL, na, "c", "mono_sb")
        A.text(ctx, "how many sticks fit?", Wd.GAME_LEFT + Wd.GAME_W / 2, y0 + 160, 40, CREAM,
               na * appear(t, T_MEAS - 0.2, 0.4), "c", "disp_sb")
    sa = a * vis(t, T_STICK - 0.4, T_THREE - 0.25, 0.35, 0.2)
    if sa > 0.003:
        pw = Wd.ROWS[0][1]
        rise = smooth(clamp((t - (T_THREE - 0.6)) / 0.35))
        y = lerp(y0 + 110, y0, rise)
        r = skia.Rect.MakeXYWH(Wd.GAME_LEFT + 1.5, y - Wd.BAR_H / 2 + 3, pw - 3, Wd.BAR_H - 6)
        ctx.c.drawRoundRect(r, 4, 4, kit.paint(Wd.PIECE_COL[0], sa))
        ctx.g.drawRoundRect(r, 4, 4, kit.paint(Wd.PIECE_COL[0], 0.4 * sa))
        A.text(ctx, "the stick: 1", Wd.GAME_LEFT + pw / 2, y + 70, 40, WHITE, sa * (1 - rise), "c", "disp_sb")


def draw_GAME(ctx, t):
    a = vis(t, T0 - 0.5, T_END, 0.5, 0.5)
    A.text(ctx, "inside the machine: the measuring game", 960, 140, 40, Wd.ORANGE, a * appear(t, T_G1 - 0.2, 0.5),
           "c", "disp_sb")
    rows(ctx, t, a)
    stick(ctx, t, a)
    tiny(ctx, t, a)
    cont(ctx, t, a)
    A.draw_pip(ctx, pip, t, a)
