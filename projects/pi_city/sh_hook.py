"""HOOK (0:00-0:31). The first frame is thumbnail A's city: the fountain, the sixteen flags four blocks out, the white
diamond, and Pip setting off. Pip walks the 32-block street route round the diamond (fast-forward), the "around"
counter climbing with every block; the red "across" line runs eight blocks through the fountain while the voice says
"not three point one four" (a 3.14 is struck out), and the counter lands on 4.00000 on "four" (thumbnail C). Three
ticked chips (same definition, no trick, no mistake), "why 4?", the rule card with a question mark, then the promise
as thumbnail B: three circles, three counters (4, 3.14159, 3) over a range bar from 3 to 4, the round one lit. At
"map" the series map grows, turns a sixth, lights geometry and settles in the corner."""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, POSES, GOOD, BAD
import world as Wd
from world import Pt, PANEL_X

T_WALK0, T_WALK1 = 0.35, 4.85
T_WRONG, T_NOT, T_FOUR = C("wrong"), C.word_time("h2", "three"), C("four")
T_DEF, T_TRICK, T_MIST = C.word_time("h3", "definition"), C("trick"), C.word_time("h3", "mistake")
T_WHY, T_RULE = C("why4"), C("rule")
T_PROM, T_THEO, T_EVERY, T_ROUND = C.start("h6"), C("theorem"), C("every"), C("round")
T_MAP = C("map")
T_END = C.end("h7") + 0.9
ACR0, ACR1 = T_NOT - 0.6, T_NOT + 1.0          # the across line, eight blocks through the fountain

ROUTE = [Pt(*p) for p in Wd.diamond_route()]
walker = Wd.Walker(ROUTE, T_WALK0, T_WALK1, height=150.0, seed=8.8, expr="determined", pace="scurry",
                   ease=lambda u: u)

# after the walk: Pip at the top corner, facing the counters
TOPX, TOPY = Pt(0, -4)
pip = A.host(150.0, TOPX, TOPY, 1.0, seed=8.8)
pip.key(-1.0, POSES["stand"])
pip.turn(T_WALK1 + 0.4, -1.0)
pip.key(T_WALK1 + 0.5, POSES["point"], hold=1.6)
pip.key(T_FOUR - 0.2, POSES["cheer"], hold=0.8)
pip.key(T_DEF - 0.2, POSES["present"], hold=2.0)
pip.key(T_WHY - 0.4, POSES["shrug"], hold=1.2)
pip.key(T_RULE - 0.3, POSES["point_up"], hold=1.2)
pip.look_w(-1.0, T_FOUR + 1.0, (PANEL_X, 600.0))
pip.look_w(T_FOUR + 1.0, T_WHY - 0.5, (1500.0, 280.0))
pip.look_w(T_WHY - 0.5, T_END, (960.0, 300.0))
pip.expr(-1.0, "happy")
pip.expr(T_FOUR, "surprised")
pip.mark(T_FOUR + 0.05, "!", 1.0)
pip.expr(T_DEF, "happy")
pip.expr(T_WHY, "think")
pip.mark(T_WHY + 0.05, "?", 1.3)
pip.bake(t_end=T_END + 1.0)


def city(ctx, t, a):
    Wd.blocks(ctx, a)
    Wd.fountain(ctx, t, a)
    # the white diamond through the flags, and the yellow route walked so far
    Wd.stroke(ctx, Wd.poly([Pt(0, -4), Pt(4, 0), Pt(0, 4), Pt(-4, 0)]), WHITE, 0.9 * a, 5)
    u = clamp((t - T_WALK0) / (T_WALK1 - T_WALK0))
    if u > 0:
        pth, _ = Wd.path_upto(ROUTE, u)
        Wd.stroke(ctx, pth, YEL, a, 5)
    for n, (i, j) in enumerate(Wd.CORNERS4):
        Wd.flag(ctx, *Pt(i, j), t, -0.4 + 0.03 * n, a)
    # across: eight blocks straight through the fountain
    aa = a * appear(t, ACR0, 0.2)
    if aa > 0.003:
        v = clamp((t - ACR0) / (ACR1 - ACR0)) * 8
        p0, p1 = Pt(-4, 0), Pt(-4 + v, 0)
        ctx.g.drawLine(*p0, *p1, kit.paint(ODD, 0.5 * aa, 12))
        ctx.c.drawLine(*p0, *p1, kit.paint(ODD, aa, 6))
    # Pip: walking, then standing at the top corner
    if t < T_WALK1 + 0.45:
        walker.draw(ctx, t, a)
    else:
        A.draw_pip(ctx, pip, t, a)
    # fast-forward while he walks
    fa = a * vis(t, T_WALK0, T_WALK1, 0.2, 0.3)
    if fa > 0.003:
        x, y = 1560.0, 250.0
        for k in range(2):
            ctx.c.drawPath(Wd.poly([(x + 30 * k, y - 22), (x + 30 * k + 30, y), (x + 30 * k, y + 22)]), kit.paint(CREAM, fa))
        A.text(ctx, "fast-forward", x + 30, y + 62, 30, CREAM, fa, "c", "disp_sb")


def panel(ctx, t, a):
    x = PANEL_X
    A.fm(ctx, "π = around ÷ across", x, 250, 60, WHITE, a, "c", cols={0: YEL})
    n_ar = int(clamp((t - T_WALK0) / (T_WALK1 - T_WALK0)) * 32 + 1e-6)
    n_ac = int(clamp((t - ACR0) / (ACR1 - ACR0)) * 8 + 1e-6)
    ca = a
    A.counter(ctx, x - 120, 420, 210, f"{n_ar}", YEL, ca, label="around (blocks)", h=88)
    A.counter(ctx, x + 120, 420, 210, f"{n_ac}" if t > ACR0 else "-", ODD, ca, label="across", h=88)
    if t > T_FOUR - 0.6:
        A.fm(ctx, "32 ÷ 8 = 4", x, 560, 76, WHITE, a * appear(t, T_FOUR - 0.6, 0.4), "c", cols={9: ODD})
    # the pi counter: what everyone expects, struck out, then 4
    pa = a * appear(t, T_NOT - 0.3, 0.3)
    if pa > 0.003:
        if t < T_FOUR - 0.1:
            Wd.pi_counter(ctx, t, pa, "3.14…", DIM)
            if t > T_NOT + 0.5:
                A.P.crossout(ctx, x - 150, 785, x + 150, 735, t, T_NOT + 0.5, pa, 7, BAD)
        else:
            Wd.pi_counter(ctx, t, pa, "4.00000", ODD, ring_t=T_FOUR)


def chips(ctx, t, a):
    ca = a * (1 - appear(t, T_WHY - 0.6, 0.4))
    x = 1500.0
    Wd.tick_chip(ctx, "same definition", x, 190, 40, t, T_DEF - 0.1, ca)
    Wd.tick_chip(ctx, "no trick", x, 265, 40, t, T_TRICK - 0.1, ca)
    Wd.tick_chip(ctx, "no mistake", x, 340, 40, t, T_MIST - 0.1, ca)
    wa = a * vis(t, T_WHY - 0.15, T_RULE - 0.4, 0.2, 0.3)
    if wa > 0.003:
        sc, al = kit.pop(t, T_WHY - 0.15)
        A.text(ctx, "why", 1440, 300, 90 * sc, WHITE, wa * al, "r", "black")
        A.text(ctx, "4?", 1460, 300, 120 * sc, ODD, wa * al, "l", "black")
    ra = a * vis(t, T_RULE - 0.2, T_PROM + 0.2, 0.3, 0.4)
    if ra > 0.003:
        sc, al = kit.pop(t, T_RULE - 0.2)
        Wd.rule_card(ctx, ra * al, "?", CREAM, x=1500.0, y=150.0, sub="the rule for distance")
        A.text(ctx, "(you never chose it)", 1500, 390, 32, DIM, ra * appear(t, T_RULE + 0.6, 0.4), "c", "disp_m")


def promise(ctx, t, a):
    """thumbnail B: three rules, three circles, three counters, over the range they all live in"""
    if a <= 0.003:
        return
    cols = [(480.0, "diamond", "4.00000", ODD), (960.0, "circle", "3.14159", YEL), (1440.0, "hexagon", "3.00000", Wd.HEXC)]
    for k, (cx, kind, s, rgb) in enumerate(cols):
        sc, al = kit.pop(t, T_PROM + 0.1 + 0.25 * k)
        ka = a * al
        hot = appear(t, T_ROUND - 0.3, 0.4) if kind == "circle" else 0.0
        dim_ = 0.55 * appear(t, T_ROUND - 0.3, 0.4) if kind != "circle" else 0.0
        Wd.shape_icon(ctx, kind, cx, 400, 165 * sc, ka * (1 - dim_), WHITE, w=6 + 3 * hot)
        if hot > 0.01:
            ctx.g.drawCircle(cx, 400, 175, kit.paint(YEL, 0.5 * hot * ka, 14))
        A.counter(ctx, cx, 680, 330, s, rgb, ka * (1 - dim_), h=96, size=58)
        A.text(ctx, "π", cx - 205, 700, 64, YEL, ka * (1 - dim_), "c", "pib")
    if t > T_ROUND - 0.2:
        Wd.tick_chip(ctx, "the only round one", 960, 140, 44, t, T_ROUND - 0.2, a)
    A.name_card(ctx, "a theorem", "1932", 1700, 160, t, T_THEO - 0.1, T_ROUND + 2.0, CREAM, a)
    # every value pi can take: a bar from 3 to 4 with the three marks
    ba = a * appear(t, T_EVERY - 0.2, 0.5)
    if ba > 0.003:
        x0, x1, y = 420.0, 1500.0, 880.0
        X = lambda v: lerp(x0, x1, (v - 3.0))
        ctx.c.drawRoundRect(skia.Rect.MakeLTRB(x0, y - 14, x1, y + 14), 14, 14, kit.paint(kit.hx("#22355E"), ba))
        ctx.c.drawRoundRect(skia.Rect.MakeLTRB(x0, y - 14, x1, y + 14), 14, 14, kit.paint(CREAM, ba, 2.5))
        A.text(ctx, "3", x0 - 40, y + 18, 52, Wd.HEXC, ba, "c", "black")
        A.text(ctx, "4", x1 + 40, y + 18, 52, ODD, ba, "c", "black")
        for v, rgb in ((3.0, Wd.HEXC), (math.pi, YEL), (4.0, ODD)):
            ctx.c.drawCircle(X(v), y, 17, kit.paint(rgb, ba))
            ctx.c.drawCircle(X(v), y, 17, kit.paint(INK0, ba, 3))
        A.text(ctx, "every value π can take", 960, y + 80, 40, CREAM, ba, "c", "disp_sb")


def draw_HOOK(ctx, t):
    a = vis(t, -1.0, T_END, 0.01, 0.5)
    pr = vis(t, T_PROM - 0.3, T_MAP - 0.5, 0.5, 0.5)          # the promise dims the city
    with kit.layer(ctx, 1.0 - 0.93 * pr):
        city(ctx, t, a)
        panel(ctx, t, a)
        chips(ctx, t, a)
    promise(ctx, t, a * pr)
