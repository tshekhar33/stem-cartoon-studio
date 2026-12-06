"""NEXT (2:52-3:20, "a size or a move?" and the end screen). π on a ruler: its digits run off the end and the ruler is
crossed out ("a size"); then a turning arrow sweeps half a turn ("a move"). Next week's object: the five-hour clock
(the hub's pond ring): times 2, twice, lands on 4, which is −1 there, and a half-turn arc labelled π. The film ends
on that pitch, with nothing after it (CHANNEL_GROWTH_PLAYBOOK.md section 11). The end screen keeps two slots clear:
"Next: the clock where 2 × 2 = −1" with the clock turning inside it, and the series map."""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, POSES, GOOD, BAD
import world as Wd

W_ = C.word_time
T0 = C.end("l2") + 0.1
T_X1, T_SIZE, T_MOVE = C.start("x1"), C("size"), C("move")
T_X2, T_CLOCK, T_ROOT, T_TURN = C.start("x2"), C("clock"), W_("x2", "root"), C("turn")
T_SLOTS = C.end("x2") + 0.1
T_END = C.duration + 1.0
SLOTS = A.end_slots()

pip = A.host(220.0, 960.0, 990.0, 1.0, seed=3.9)
pip.key(-1.0, POSES["stand"])
pip.key(T_SIZE - 0.3, POSES["shrug"], hold=1.0)
pip.key(T_MOVE - 0.3, POSES["point_up"], hold=1.0)
pip.key(T_CLOCK - 0.3, POSES["present"], hold=1.6)
pip.key(T_TURN - 0.4, POSES["cheer"], hold=0.8)
pip.key(T_SLOTS + 0.5, POSES["wave_a"], hold=0.3)
pip.key(T_SLOTS + 1.0, POSES["wave_b"], hold=0.3)
pip.key(T_SLOTS + 1.5, POSES["wave_a"], hold=0.3)
pip.key(T_SLOTS + 2.0, POSES["point"], hold=9.0)
pip.look_w(-1.0, T_SLOTS, (960.0, 420.0))
pip.look_w(T_SLOTS, T_END, (510.0, 460.0))
pip.expr(-1.0, "happy")
pip.expr(T_SIZE, "think")
pip.expr(T_MOVE, "grin")
pip.expr(T_TURN, "grin")
pip.mark(T_TURN + 0.1, "spark", 1.0)
pip.bake(t_end=T_END + 1.0)


def size_or_move(ctx, t, a):
    sa = a * vis(t, T0 + 0.2, T_X2 + 0.3, 0.4, 0.5)
    if sa <= 0.003:
        return
    c = ctx.c
    # a size: a ruler, and pi's digits running off its end
    rx, ry, rw = 260.0, 360.0, 640.0
    c.drawRoundRect(skia.Rect.MakeXYWH(rx, ry, rw, 70), 8, 8, kit.paint(kit.hx("#E9DFC4"), sa))
    for k in range(0, 33):
        h_ = 34 if k % 4 == 0 else 18
        c.drawLine(rx + 10 + k * 19.4, ry, rx + 10 + k * 19.4, ry + h_, kit.paint(INK0, sa, 2))
    n = 7 + int(clamp((t - (T_X1 + 0.2)) / 2.0) * 22)
    A.text(ctx, Wd.PI_S[:n] + "…", rx, ry - 30, 40, YEL, sa, "l", "mono_sb")
    A.text(ctx, "a size?", rx + rw / 2, ry + 140, 50, CREAM, sa, "c", "disp_sb")
    if t > T_SIZE - 0.1:
        A.P.crossout(ctx, rx - 20, ry + 90, rx + rw + 20, ry - 10, t, T_SIZE - 0.1, sa, 9, BAD)
    # a move: an arrow sweeping half a turn
    ma = sa * appear(t, T_MOVE - 0.5, 0.4)
    if ma > 0.003:
        cx, cy, r = 1360.0, 420.0, 170.0
        c.drawCircle(cx, cy, r, kit.paint(DIM, 0.5 * ma, 3))
        u = smooth(clamp((t - (T_MOVE - 0.4)) / 1.0))
        arc = skia.Path(); arc.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), 0, -180 * u)
        Wd.stroke(ctx, arc, YEL, ma, 9)
        ang = math.radians(-180 * u)
        hx_, hy_ = cx + r * math.cos(ang), cy + r * math.sin(ang)
        c.drawLine(cx, cy, hx_, hy_, kit.paint(WHITE, ma, 6))
        A.text(ctx, "a move?", cx, cy + r + 80, 50, YEL, ma, "c", "disp_sb")


def clock_scene(ctx, t, a, cx=960.0, cy=470.0, s=520.0):
    ca = a * appear(t, T_X2 - 0.15, 0.6)                    # on "Next week": the pitch never plays to an empty frame
    if ca <= 0.003:
        return
    hot = None
    A.clock(ctx, cx, cy, s, ca, hot, arrows=smooth(clamp((t - (T_ROOT - 0.8)) / 1.0)))
    A.text(ctx, "a five-hour clock", cx, cy - s * 0.58, 44, CREAM, ca, "c", "disp_sb")
    if t > T_ROOT - 0.3:
        A.fm(ctx, "2 × 2 = 4 = −1", cx + s * 0.72, cy - 40, 60, WHITE, ca * appear(t, T_ROOT - 0.3, 0.4), "l",
             cols={11: YEL, 12: YEL})
    if t > T_TURN - 0.8:
        u = smooth(clamp((t - (T_TURN - 0.8)) / 0.9))
        r = s * 0.48
        arc = skia.Path(); arc.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), -90, 180 * u)
        Wd.stroke(ctx, arc, YEL, ca, 8)
        A.fm(ctx, "π = half a turn", cx + s * 0.72, cy + 80, 60, YEL, ca * appear(t, T_TURN - 0.3, 0.4), "l")


def draw_NEXT(ctx, t):
    a = vis(t, T0 - 0.5, T_END, 0.5, 0.4)
    size_or_move(ctx, t, a)
    big = a * (1 - appear(t, T_SLOTS - 0.3, 0.5))
    clock_scene(ctx, t, big)
    sa = a * appear(t, T_SLOTS, 0.6)
    if sa > 0.003:
        (l0, t0, r0, b0), (l1, t1, r1, b1) = SLOTS
        for (l, tp, r, b) in SLOTS:
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, tp, r, b), 18, 18)
            p = kit.paint(CREAM, 0.5 * sa, 3); p.setPathEffect(skia.DashPathEffect.Make([18, 12], -(t * 30) % 30))
            ctx.c.drawRRect(rr, p)
        # next week's clock, turning inside the first slot (YouTube overlays the video there)
        cx, cy = (l0 + r0) / 2, (t0 + b0) / 2 - 40
        A.clock(ctx, cx, cy, 280, sa, None, arrows=1.0)
        A.fm(ctx, "2 × 2 = −1", cx, cy + 190, 50, YEL, sa)
        A.text(ctx, "Next: the clock where 2 × 2 = −1", (l0 + r0) / 2, b0 + 70, 42, WHITE, sa, "c", "disp_sb")
        A.draw_map(ctx, (l1 + r1) / 2, (t1 + b1) / 2, 170, -120.0, t, sa * 0.85, {1: 1.0}, {0: 1.0})
        A.text(ctx, "The whole series", (l1 + r1) / 2, b1 + 70, 42, WHITE, sa, "c", "disp_sb")
        A.text(ctx, "Next week: π is half a turn", 960, 180, 50, YEL, sa * appear(t, T_SLOTS + 0.4, 0.5), "c", "disp_sb")
    A.draw_pip(ctx, pip, t, a)
