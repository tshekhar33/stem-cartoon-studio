"""ARC (chapter 1, 0:37-1:06, "The arc is the angle"). The radius is 1; the angle in radians is the arc length: Pip
takes the end of the magenta arc and pulls it straight up the line x = 1, a tape measure 0.524 long, just above the
height 0.5. sin⁻¹(0.5) = π/6 ≈ 0.524, the tape rolls back and the arc is named arc-sine. Then the notation trap: a
trapdoor opens in front of Pip at "trap"; sin⁻¹(0.5) = 0.524 against 1/sin(0.5) = 2.086 (0.5 in radians), and Pip
hops over the hole to stamp the second one."""
import math

import skia

from film_base import *
import kit
import reverse as R
from reverse import CYAN, MAGENTA, WHITE, DIM, YEL, GREEN, ORANGE, RED, POSES

T0 = C("a1") - 2.5
T_RAD, T_ANG, T_ARCW = C.word_time("a1", "radius"), C.word_time("a1", "angle"), C("length")
T_SI, T_GIVES, T_PI6W, T_ROUGH = C("sininv"), C.word_time("a2", "gives"), C.word_time("a2", "pi"), \
    C.word_time("a2", "roughly")
T_NAME = C("arcsine")
T_TRAPS, T_TRAP = C("trap"), C.word_time("a3", "trap")
T_LEFT, T_RECIP, T_DIFF = C.word_time("a3", "sine"), C("recip"), C.word_time("a3", "completely")
T_END = C("k1") - 3.0 + 0.9

U = R.Circ(700.0, 580.0, 370.0)
L = math.pi / 6
UN0, UN1 = T_ARCW + 0.1, T_ARCW + 1.5            # the tape straightens
RE0, RE1 = T_NAME - 1.6, T_NAME - 0.3            # and rolls back
TRAP_A = T_TRAPS - 0.35                         # the circle leaves, the trap board arrives


def unroll(t):
    return kf(t, [(UN0, 0.0), (UN1, 1.0), (RE0, 1.0), (RE1, 0.0)], smoother)


def tape_pt(s, u):
    """point at arc length s (units) of the arc, morphing from the circle (u=0) to the line x = 1 (u=1)"""
    cx_, cy_ = U.cx + U.r * math.cos(s), U.cy - U.r * math.sin(s)
    lx, ly = U.cx + U.r, U.cy - U.r * s
    # the end swings out a little on the way, like a tape lifted off
    bulge = 40.0 * math.sin(math.pi * u) * (s / L)
    return (lerp(cx_, lx, u) + bulge, lerp(cy_, ly, u))


def tape_end(t):
    return tape_pt(L, unroll(t))


# ---- Pip by the circle, on the x-axis beyond x = 1
pip = R.pip(205.0, U.cx + U.r + 34.0, U.cy, -1.0, seed=3.1)
pip.key(T0, POSES["stand"])
pip.key(T_RAD + 0.2, POSES["point"], hold=0.8)
pip.key(T_ARCW - 0.35, POSES["lever_up"])
pip.grip_w(UN0 + 0.45, RE0 + 0.3, "N", tape_end, fade=0.35)
pip.key(T_SI + 0.4, POSES["hold_up"], hold=4.0)
pip.key(RE1 + 0.05, POSES["stand"])
pip.walk(RE1 + 0.15, U.cx + U.r + 150.0, pace="brisk")
pip.turn(T_NAME + 0.45, -1.0)
pip.key(T_NAME + 0.55, POSES["cheer"], hold=0.6)
pip.key(T_NAME + 1.6, POSES["present"], hold=0.6)
pip.look_w(T0, T_ARCW - 0.4, lambda t: U.P(15) if t < T_RAD else (U.cx + 0.5 * U.r, U.cy))
pip.look_w(T_ARCW - 0.4, RE1, tape_end)
pip.look_w(RE1, TRAP_A, lambda t: U.P(15))
pip.expr(T0, "neutral")
pip.expr(T_ARCW - 0.3, "determined")
pip.expr(UN1, "happy")
pip.mark(UN1 + 0.05, "!", 0.9)
pip.expr(T_ROUGH, "think")
pip.expr(T_NAME, "grin")
pip.mark(T_NAME + 0.55, "spark", 1.1)
pip.bake(t_end=TRAP_A + 1.0)

# ---- Pip at the trap: walks on, the trapdoor opens in front of him, he windmills, steps back, then hops over it
GY = 905.0
DOOR = (905.0, 1065.0)
T_OPEN = T_TRAP + 0.05
pipT = R.pip(190.0, 330.0, GY, 1.0, seed=4.4)
pipT.key(TRAP_A - 0.5, POSES["stand"])
t_arr = pipT.walk(TRAP_A - 0.3, DOOR[0] - 70.0, pace="brisk")
pipT.key(T_OPEN + 0.08, POSES["gasp"])
pipT.key(T_OPEN + 0.30, POSES["cheer"])
pipT.key(T_OPEN + 0.50, POSES["gasp"])
pipT.key(T_OPEN + 0.70, POSES["cheer"])
pipT.key(T_OPEN + 0.95, POSES["stand"])
pipT.add(T_OPEN, T_OPEN + 1.0, lambda t: {"lean": 9.0 * math.sin(2 * math.pi * 3.0 * (t - T_OPEN)) * (1 - (t - T_OPEN)),
                                           "head": -6.0})
pipT.walk(T_OPEN + 1.2, DOOR[0] - 190.0, pace="stroll")
pipT.turn(T_OPEN + 2.5, 1.0)
pipT.look_w(TRAP_A, T_OPEN, (DOOR[0] + 60, GY - 30))
pipT.look_w(T_OPEN, T_LEFT + 0.3, ((DOOR[0] + DOOR[1]) / 2, GY + 40))
pipT.look_w(T_LEFT + 0.3, T_RECIP, (480.0, 430.0))
pipT.look_w(T_RECIP, T_END, (1440.0, 430.0))
T_HOP = T_DIFF - 1.15
pipT.hop(T_HOP, h=95.0, dx=DOOR[1] - DOOR[0] + 240.0, dur=0.62)
pipT.key(T_DIFF - 0.2, POSES["lever_up"])
pipT.key(T_DIFF + 0.05, POSES["lever_down"], hold=0.4)
PLX = (DOOR[0] - 190.0) + (DOOR[1] - DOOR[0] + 240.0) + 50.0      # the plunger, just ahead of where Pip lands


def handle(t):
    return (PLX, GY - kf(t, [(T_DIFF - 0.02, 150.0), (T_DIFF + 0.1, 112.0)], smoother))


pipT.grip_w(T_DIFF - 0.35, T_DIFF + 0.55, "N", lambda t: (handle(t)[0] - 10, handle(t)[1]))
pipT.grip_w(T_DIFF - 0.35, T_DIFF + 0.55, "F", lambda t: (handle(t)[0] + 14, handle(t)[1]))
pipT.key(T_DIFF + 0.9, POSES["hands_hips"])
pipT.expr(TRAP_A, "neutral")
pipT.expr(T_OPEN + 0.02, "surprised")
pipT.mark(T_OPEN + 0.05, "!", 1.0)
pipT.mark(T_OPEN + 0.6, "sweat", 1.2)
pipT.expr(T_OPEN + 1.4, "worried")
pipT.expr(T_LEFT + 0.3, "think")
pipT.expr(T_RECIP + 0.2, "surprised")
pipT.expr(T_HOP - 0.3, "determined")
pipT.expr(T_DIFF + 0.3, "happy")
pipT.bake(t_end=T_END + 1.0)
T_STAMP = T_DIFF + 0.08


def draw_tape(ctx, u, a):
    n = 48
    pts = [tape_pt(L * i / (n - 1), u) for i in range(n)]
    pth = skia.Path(); pth.moveTo(*pts[0])
    for q in pts[1:]:
        pth.lineTo(*q)
    ctx.c.drawPath(pth, R.paint(MAGENTA, a, 20)); ctx.g.drawPath(pth, R.paint(MAGENTA, 0.7 * a, 40))
    # tape ticks every 0.05 units
    for k in range(1, 11):
        s = 0.05 * k
        if s > L:
            break
        i0 = tape_pt(s - 0.004, u); i1 = tape_pt(s + 0.004, u)
        q = tape_pt(s, u)
        dx, dy = i1[0] - i0[0], i1[1] - i0[1]
        Ln = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / Ln, dx / Ln
        w = 8.0 if k % 2 == 0 else 5.0
        ctx.c.drawLine(q[0] - nx * w, q[1] - ny * w, q[0] + nx * w, q[1] + ny * w, R.paint(WHITE, 0.85 * a, 2.5))


def trapdoor(ctx, t, a):
    c = ctx.c
    u = smoother(clamp((t - T_OPEN) / 0.35))
    x0, x1 = DOOR
    c.drawLine(40, GY + 4, x0, GY + 4, R.paint(WHITE, 0.5 * a, 4))
    c.drawLine(x1, GY + 4, 1880, GY + 4, R.paint(WHITE, 0.5 * a, 4))
    if u > 0:
        c.drawRect(skia.Rect.MakeLTRB(x0, GY + 2, x1, GY + 160), R.paint(R.INK0, a * u))
        ang = 82.0 * u + 6.0 * math.sin(2 * math.pi * 2.2 * (t - T_OPEN)) * math.exp(-(t - T_OPEN) * 3.0)
        c.save(); c.translate(x0, GY + 4); c.rotate(ang)
        c.drawRect(skia.Rect.MakeLTRB(0, -4, x1 - x0, 6), R.paint(RED, 0.9 * a))
        c.restore()
        kit.text(ctx, "trap", (x0 + x1) / 2, GY + 70, 34, RED, a * u, "c", "disp_sb")
    else:
        c.drawLine(x0, GY + 4, x1, GY + 4, R.paint(WHITE, 0.5 * a, 4))


def draw_ARC(ctx, t):
    c = ctx.c
    sa = vis(t, T0 - 1.0, TRAP_A + 0.35, 0.3, 0.45)
    if sa > 0.003:
        R.axes(ctx, U, sa, 62.0)
        c.drawLine(U.cx + U.r, U.cy, U.cx + U.r + 260, U.cy, R.paint(WHITE, 0.45 * sa, 2.4))
        R.circle(ctx, U, sa)
        u = unroll(t)
        # the bead and its beam at height 0.5, from the hook
        P30 = U.P(30)
        if u < 0.02:
            R.beam(ctx, (U.cx, U.Y(0.5)), (P30[0] - 4, P30[1]), t, CYAN, sa, 9)
        else:
            R.beam(ctx, (U.cx, U.Y(0.5)), (U.cx + U.r - 4, U.Y(0.5)), t, CYAN, sa * 0.9, 9, False)
            if u > 0.95:
                R.text(ctx, "0.5", U.cx + 0.58 * U.r, U.Y(0.5) + 44, 40, CYAN, sa * appear(t, UN1), "c", "disp_sb")
        R.prop_bead(ctx, U.cx, U.Y(0.5), CYAN, sa, 15.0, t)
        R.sector(ctx, U, 0, 30, MAGENTA, 0.12 * sa * (1 - u))
        # radius 1
        ra = appear(t, T_RAD - 0.1, 0.4) * sa
        if ra > 0:
            g = 1.0 + 1.5 * math.exp(-max(0.0, t - T_RAD) * 2.5)
            R.glow_line(ctx, (U.cx, U.cy), U.P(0), YEL, ra, 4 * g, 0.5)
            R.text(ctx, "1", U.cx + U.r / 2, U.cy + 48, 44, YEL, ra, "c", "disp_sb")
        # the angle at the centre
        aa = appear(t, T_ANG - 0.1, 0.4) * sa
        if aa > 0:
            R.glow_line(ctx, (U.cx, U.cy), P30, WHITE, 0.45 * aa, 2.5, 0)
            R.angle_mark(ctx, U, 0, 30, 76, WHITE, aa, 3.5)
        draw_tape(ctx, u, sa)
        R.dot(ctx, *U.P(0), 9, MAGENTA, sa)
        if u > 0.95:
            e = tape_end(t)
            R.text(ctx, "0.524", e[0] - 26, e[1] - 24, 44, MAGENTA, sa * appear(t, UN1), "r", "disp_sb")
        if t > T_NAME - 0.25:                                         # the name, written along the arc
            na = appear(t, T_NAME - 0.25, 0.5) * sa
            R.text_on_arc(ctx, U, "arc-sine", 37, -3, 1.135, 46, MAGENTA, na)
        pip.draw(c, t, alpha=sa)
        # the right panel
        R.pop_chip(ctx, "radius 1", 1500, 230, 48, t, T_RAD, YEL, YEL, sa)
        R.word(ctx, "the angle in radians", 1500, 345, 52, WHITE, t, T_ANG, sa)
        R.word(ctx, "= the arc length", 1500, 420, 52, MAGENTA, t, T_ARCW, sa, glow=0.3)
        if t > T_SI - 0.1:
            node = R.Row(R.inv("sin", "(0.5)"),
                         R.Row(R.op("="), R.r("π/6", MAGENTA), a=lambda tt: appear(tt, T_PI6W)),
                         R.r(" ≈ 0.524", a=lambda tt: appear(tt, T_ROUGH + 0.3)))
            R.mbox(ctx, node, 1500, 600, 64, WHITE, MAGENTA, t, T_SI - 0.1, sa)
        if t > T_NAME - 0.1:
            R.word(ctx, "arcsin(0.5) = π/6", 1500, 770, 56, MAGENTA, t, T_NAME, sa, glow=0.3)
            R.word(ctx, "the arc whose sine is 0.5", 1500, 840, 36, DIM, t, T_NAME + 0.4, sa)
    # ------------------------------------------------------------------ the notation trap
    ta = vis(t, TRAP_A, T_END, 0.45, 0.4)
    if ta > 0.003:
        dx, dy = R.shake(t, T_STAMP, 12.0)
        shk = kit.cam(ctx, 0, 0, dx, dy, 1.0); shk.__enter__()
        R.stamp(ctx, "NOTATION TRAP", 960, 170, 64, t, T_TRAP, RED, ta, -3.0)
        left = R.Row(R.inv("sin", "(0.5)", mark=YEL), R.op("="), R.r("0.524"))
        right = R.Row(R.Frac(R.r("1"), R.Row(R.r("sin"), R.r("(0.5)"))), R.op("="), R.r("2.086"))
        R.mbox(ctx, left, 520, 410, 76, WHITE, MAGENTA, t, T_LEFT, ta)
        R.word(ctx, "inverse: the arc whose sine is 0.5", 520, 530, 36, DIM, t, T_LEFT + 0.6, ta)
        R.mbox(ctx, right, 1420, 410, 76, WHITE, RED, t, T_RECIP, ta)
        R.word(ctx, "one over sine  (0.5 in radians)", 1420, 570, 36, DIM, t, T_RECIP + 0.6, ta)
        R.word(ctx, "≠", 970, 430, 120, YEL, t, T_RECIP + 1.2, ta, glow=0.4)
        R.word(ctx, "the −1 means reverse, not one over", 960, 650, 42, YEL, t, T_RECIP + 2.0, ta)
        if t > T_STAMP:
            R.stamp(ctx, "NOT THE SAME", 1420, 262, 46, t, T_STAMP, RED, ta, 5.0)
        trapdoor(ctx, t, ta)
        if t > T_HOP + 0.3:                                          # the plunger
            pa = appear(t, T_HOP + 0.3) * ta
            hx_, hy_ = handle(t)
            c.drawRect(skia.Rect.MakeLTRB(PLX - 34, GY - 58, PLX + 34, GY), R.paint(R.INK0, pa))
            c.drawRect(skia.Rect.MakeLTRB(PLX - 34, GY - 58, PLX + 34, GY), R.paint(RED, pa, 4))
            c.drawLine(PLX, GY - 58, PLX, hy_, R.paint(WHITE, 0.8 * pa, 6))
            c.drawLine(PLX - 34, hy_, PLX + 34, hy_, R.paint(WHITE, pa, 10))
        pipT.draw(c, t, alpha=ta)
        shk.__exit__()
    R.chapter_card(ctx, t, T0, C("a1") - 0.05, "1", "The arc is the angle")
