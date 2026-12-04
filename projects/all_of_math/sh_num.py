"""NUMBERS (chapter 2, 2:01-2:52, "the fraction that fakes pi"). Pip cranks a fraction machine; its window shows the
fractions closest to pi in turn (3, 22/7, 333/106, 355/113) and a board beside it lines each one's decimals up under
pi's, the matching digits lit: 1, 3, 5, 7 digits. 355/113 gets Zu Chongzhi's card. "Keep cranking": the machine races
through the next best fractions (103993/33102 ... 1146408/364913), each still short. "Number theory says no": Lambert's
card and an IRRATIONAL stamp. pi's digits stream past with no repeating block; NASA's 15 decimals ride a spacecraft
across the top; and the last line turns the machine's slices into a turning arrow: maybe pi is better as a move."""
import math
from decimal import Decimal, getcontext

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, RCOL, POSES, GOOD, BAD

getcontext().prec = 40
PI_S = "3.14159265358979323846264338327950288"
T0 = A.interlude(1)[0] + 0.35
T_MACH, T_F3, T_F22, T_F333, T_F355, T_CHINA = C("machine"), C("f3"), C("f22"), C("f333"), C("f355"), C("china")
T_EXACT, T_NO, T_IRR, T_PAT, T_15, T_MOVE = C("exactly"), C("no"), C("irrational"), C("pattern"), C("fifteen"), C("move")
T_CRANK = C.start("n4")
T_LAMB = C.word_time("n5", "lambert")
T_END = A.interlude(2)[0] + 1.4

FRACS = [(3, 1), (22, 7), (333, 106), (355, 113)]
MORE = [(103993, 33102), (104348, 33215), (208341, 66317), (312689, 99532), (833719, 265381), (1146408, 364913)]
MX, MY, MW, MH = 170.0, 230.0, 620.0, 560.0           # the machine
CRANK = (MX + MW + 22.0, MY + MH * 0.55)
BX, BY = 1070.0, 300.0                                  # the digits board


def decimals(n, d, k=12):
    return str(Decimal(n) / Decimal(d))[:k]


def matching(s):
    """matching characters of the decimal string (the point included)"""
    k = 0
    while k < len(s) and k < len(PI_S) and s[k] == PI_S[k]:
        k += 1
    return k


def digits_right(k):
    """matching digits, not counting the point: 3 -> 1, 3.14 -> 3, 3.1415 -> 5, 3.141592 -> 7"""
    return k - 1 if k >= 2 else k


def current(t):
    """the fraction in the window"""
    if t < T_F22 - 0.15:
        return FRACS[0], 0
    if t < T_F333 - 0.15:
        return FRACS[1], 1
    if t < T_F355 - 0.15:
        return FRACS[2], 2
    if t < T_CRANK + 0.4:
        return FRACS[3], 3
    k = min(len(MORE) - 1, int((t - T_CRANK - 0.4) / 0.42))
    return MORE[k], 4 + k


CRANKS = [T_F3 - 0.35, T_F22 - 0.35, T_F333 - 0.35, T_F355 - 0.35] + [T_CRANK + 0.4 + 0.42 * k - 0.25 for k in range(6)]

# ---- Pip at the crank
pip = A.host(290.0, CRANK[0] + 130.0, MY + MH + 5.0, -1.0, seed=3.9)
pip.key(-1.0, POSES["stand"])
pip.key(T_MACH - 0.2, POSES["present"], hold=0.6)
for tc in CRANKS:
    pip.key(tc - 0.12, POSES["lever_up"], hold=0.05)
    pip.key(tc + 0.16, POSES["lever_down"], hold=0.05)
pip.key(T_F355 + 0.6, POSES["cheer"], hold=0.6)
pip.key(T_CHINA - 0.4, POSES["stand"])
pip.key(T_EXACT - 0.3, POSES["point_up"], hold=0.8)
pip.key(T_NO - 0.1, POSES["gasp"], hold=0.6)
pip.key(T_IRR - 0.2, POSES["shrug"], hold=1.2)
pip.key(T_PAT - 0.3, POSES["look_down"], hold=1.6)
pip.key(T_15 - 0.5, POSES["point_up"], hold=1.2)
pip.key(T_MOVE - 0.5, POSES["present"], hold=1.0)
pip.look_w(-1.0, T_EXACT, (MX + MW * 0.5, MY + 120))
pip.look_w(T_EXACT, T_PAT - 0.4, (BX + 300, BY + 120))
pip.look_w(T_PAT - 0.4, T_15 - 0.6, (900.0, 880.0))
pip.look_w(T_15 - 0.6, T_MOVE - 0.6, (1100.0, 150.0))
pip.look_w(T_MOVE - 0.6, T_END, (MX + MW * 0.5, MY + MH * 0.5))
pip.expr(-1.0, "happy")
pip.expr(T_F3, "determined")
pip.expr(T_F355, "grin")
pip.mark(T_F355 + 0.1, "spark", 1.0)
pip.expr(T_EXACT, "determined")
pip.expr(T_NO, "surprised")
pip.mark(T_NO + 0.05, "!", 1.0)
pip.expr(T_IRR, "worried")
pip.expr(T_15, "happy")
pip.bake(t_end=T_END + 1.0)


def machine(ctx, t, a):
    c = ctx.c
    (n, d), idx = current(t)
    # cabinet
    shake_ = 0.0
    if T_CRANK + 0.3 < t < T_NO + 0.4:
        shake_ = 3.0 * math.sin(41 * t) * (1.0 if t < T_NO else 1 - (t - T_NO) / 0.4)
    c.save(); c.translate(shake_, 0)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(MX, MY, MW, MH), 30, 30)
    c.drawRRect(rr, kit.paint(kit.hx("#22355E"), a))
    c.drawRRect(rr, kit.paint(RCOL[1], a, 5))
    A.text(ctx, "FRACTION MACHINE", MX + MW / 2, MY + 52, 32, RCOL[1], a, "c", "disp_sb")
    # the window
    wx, wy, ww, wh = MX + 50, MY + 85, MW - 100, 300
    win = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(wx, wy, ww, wh), 18, 18)
    c.drawRRect(win, kit.paint(A.LCD_BG, a))
    c.drawRRect(win, kit.paint(DIM, a, 3))
    roll = clamp((t - (CRANKS[idx] if idx < len(CRANKS) else 0)) / 0.25)
    fa = a * (0.3 + 0.7 * roll)
    big = idx >= 4
    size = 96 if not big else 70
    A.fm(ctx, str(n), wx + ww / 2, wy + 128 + 20 * (1 - roll), size, WHITE, fa)
    w_ = A.fm_width(str(max(n, d)), size) * 1.1
    c.drawLine(wx + ww / 2 - w_ / 2, wy + 156, wx + ww / 2 + w_ / 2, wy + 156, kit.paint(WHITE, fa, 5))
    A.fm(ctx, str(d), wx + ww / 2, wy + 252 + 20 * (1 - roll), size, WHITE, fa)
    if T_EXACT - 0.2 < t < T_IRR + 0.4:
        A.fm(ctx, "= π ?", wx + ww - 10, wy + 40, 46, YEL, a * vis(t, T_EXACT - 0.2, T_IRR + 0.4, 0.3, 0.3), "r")
    # the hopper and gears
    for k in range(3):
        gx, gy = MX + 110 + 150 * k, MY + MH - 78
        ang = (t * 140 * (1 + k % 2) * (1 if k % 2 else -1)) % 360 if T_F3 - 0.5 < t < T_NO + 0.5 else 0.0
        c.save(); c.translate(gx, gy); c.rotate(ang)
        for j in range(8):
            c.save(); c.rotate(45 * j)
            c.drawRect(skia.Rect.MakeXYWH(-7, -38, 14, 14), kit.paint(DIM, 0.8 * a))
            c.restore()
        c.drawCircle(0, 0, 28, kit.paint(DIM, 0.8 * a))
        c.drawCircle(0, 0, 9, kit.paint(kit.hx("#22355E"), a))
        c.restore()
    c.restore()
    # the crank, turned by Pip's hand
    ang = 0.0
    for tc in CRANKS:
        ang += 360 * smooth(clamp((t - tc) / 0.3))
    hx_, hy_ = CRANK[0] + 46 * math.cos(math.radians(ang - 90)), CRANK[1] + 46 * math.sin(math.radians(ang - 90))
    c.drawLine(*CRANK, hx_, hy_, kit.paint(CREAM, a, 10))
    c.drawCircle(*CRANK, 12, kit.paint(CREAM, a))
    c.drawCircle(hx_, hy_, 12, kit.paint(RCOL[1], a))


def board(ctx, t, a):
    ba = a * vis(t, T_F3 - 0.5, T_CRANK + 0.6, 0.4, 0.4)
    if ba <= 0.003:
        return
    A.card(ctx, BX - 40, BY - 70, 760, 470, ba, DIM, INK0, 20, 3)
    A.text(ctx, "digits that match π", BX + 340, BY - 20, 34, DIM, ba, "c", "disp_sb")
    y = BY + 60
    A.text(ctx, "π", BX + 10, y, 50, YEL, ba, "l", "pib")
    A.text(ctx, PI_S[:12] + "…", BX + 80, y, 46, YEL, ba, "l", "mono_sb")
    rows = [(FRACS[k], tk) for k, tk in enumerate((T_F3, T_F22, T_F333, T_F355))]
    for r_, ((n, d), tk) in enumerate(rows):
        if t < tk - 0.15:
            continue
        ra = ba * appear(t, tk - 0.15, 0.3)
        yy = y + 78 * (r_ + 1)
        s = decimals(n, d, 12)
        k = matching(s)
        A.text(ctx, f"{n}/{d}", BX + 10, yy, 36, WHITE, ra, "l", "lmb")
        w0 = kit.width(s[:k], 46, "mono_sb")
        A.text(ctx, s[:k], BX + 230, yy, 46, GOOD, ra, "l", "mono_sb")
        A.text(ctx, s[k:] + "…", BX + 230 + w0, yy, 46, DIM, ra, "l", "mono_sb")
        A.text(ctx, f"{digits_right(k)}", BX + 690, yy, 40, GOOD, ra, "r", "black")
    if t > T_CHINA - 0.6:
        A.name_card(ctx, "Zu Chongzhi, China", "about 480", BX + 340, BY + 480, t, T_CHINA - 0.6, T_CRANK + 0.6, RCOL[1])


def race(ctx, t, a):
    """keep cranking: bigger fractions, still not exact"""
    ra = a * vis(t, T_CRANK + 0.7, T_IRR + 0.6, 0.3, 0.5)
    if ra <= 0.003:
        return
    (n, d), idx = current(t)
    s = decimals(n, d, 18)
    k = matching(s)
    A.card(ctx, BX - 40, BY - 70, 760, 300, ra, DIM, INK0, 20, 3)
    A.text(ctx, "π", BX + 10, BY + 10, 50, YEL, ra, "l", "pib")
    A.text(ctx, PI_S[:16] + "…", BX + 80, BY + 10, 42, YEL, ra, "l", "mono_sb")
    w0 = kit.width(s[:k], 42, "mono_sb")
    A.text(ctx, s[:k], BX + 80, BY + 90, 42, GOOD, ra, "l", "mono_sb")
    A.text(ctx, s[k:] + "…", BX + 80 + w0, BY + 90, 42, BAD, ra, "l", "mono_sb")
    A.text(ctx, f"{n}/{d}", BX + 340, BY + 170, 40, WHITE, ra, "c", "lmb")


def verdict(ctx, t, a):
    if t > T_LAMB - 0.5:
        A.name_card(ctx, "Johann Lambert", "1761", BX + 340, 740, t, T_LAMB - 0.5, T_PAT - 0.6, RCOL[1])
    if t > T_NO - 0.1:
        sa = a * vis(t, T_NO - 0.1, T_PAT - 0.6, 0.1, 0.4)
        A.stamp(ctx, "NO", MX + MW - 90, MY + 120, 110, t, T_NO, BAD, sa, -8)
    if t > T_IRR - 0.1:
        sa = a * vis(t, T_IRR - 0.1, T_PAT - 0.6, 0.1, 0.4)
        A.stamp(ctx, "IRRATIONAL", BX + 340, BY + 340, 76, t, T_IRR, YEL, sa, -5)


def stream(ctx, t, a):
    """pi's digits stream past: no repeating block anywhere"""
    sa = a * vis(t, T_PAT - 1.2, T_MOVE - 0.8, 0.4, 0.5)
    if sa <= 0.003:
        return
    digits = "1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679"
    off = (t - (T_PAT - 1.2)) * 160.0
    x0 = 1900 - off
    A.text(ctx, "3." + digits, x0, 880, 54, YEL, sa, "l", "mono_sb", glow=0.4)
    # a bracket hunting for a repeat, finding none
    if t > T_PAT - 0.3:
        bx = 600 + 260 * math.sin(2.1 * (t - T_PAT))
        ctx.c.drawRoundRect(skia.Rect.MakeXYWH(bx, 820, 230, 80), 14, 14, kit.paint(A.SKY, 0.8 * sa, 3))
        A.text(ctx, "repeat?", bx + 115, 805, 34, A.SKY, sa, "c", "disp_sb")
        A.text(ctx, "no", bx + 115, 936, 36, BAD, sa * vis(t, T_PAT + 0.4, T_MOVE, 0.3, 0.3), "c", "disp_sb")


def nasa(ctx, t, a):
    na = a * vis(t, C.start("n7") - 0.2, T_MOVE - 0.6, 0.3, 0.5)
    if na <= 0.003:
        return
    u = clamp((t - C.start("n7")) / 6.0)
    x, y = lerp(1150, 1780, u), 150 + 30 * math.sin(3 * u)
    c = ctx.c
    c.save(); c.translate(x, y); c.rotate(-12)
    c.drawRoundRect(skia.Rect.MakeXYWH(-40, -16, 80, 32), 14, 14, kit.paint(CREAM, na))
    c.drawRect(skia.Rect.MakeXYWH(-80, -30, 34, 60), kit.paint(A.SKY, 0.8 * na))
    c.drawRect(skia.Rect.MakeXYWH(46, -30, 34, 60), kit.paint(A.SKY, 0.8 * na))
    c.restore()
    for k in range(6):
        px = x - 60 - 40 * k
        c.drawCircle(px, y + 10 + 8 * k * 0.3, 4, kit.paint(CREAM, na * (1 - k / 6)))
    if t > T_15 - 0.6:
        ca = na * appear(t, T_15 - 0.6, 0.4)
        A.counter(ctx, 1460, 330, 700, "3.141592653589793", YEL, ca, label="NASA navigation: 15 decimal places",
                  h=100, size=48)


def move(ctx, t, a):
    ma = a * vis(t, T_MOVE - 1.2, T_END, 0.4, 0.4)
    if ma <= 0.003:
        return
    cx, cy, r = MX + MW / 2, MY + MH / 2, 150
    u = smooth(clamp((t - (T_MOVE - 1.0)) / 1.4))
    # the pieces (a cut-up disc) give way to one turning arrow
    for k in range(8):
        a0 = 45 * k
        off = 30 * (1 - u)
        pth = skia.Path()
        mx_, my_ = cx + off * math.cos(math.radians(a0 + 22.5)), cy + off * math.sin(math.radians(a0 + 22.5))
        pth.moveTo(mx_, my_)
        pth.arcTo(skia.Rect.MakeXYWH(mx_ - r, my_ - r, 2 * r, 2 * r), a0 + 2, 41, False)
        pth.close()
        ctx.c.drawPath(pth, kit.paint(RCOL[1], 0.5 * ma * (1 - u)))
    pth = skia.Path()
    pth.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), -90, 300 * u)
    ctx.g.drawPath(pth, kit.paint(YEL, 0.5 * ma * u, 14))
    ctx.c.drawPath(pth, kit.paint(YEL, ma * u, 8))
    if u > 0.1:
        ang = math.radians(-90 + 300 * u)
        tip = (cx + r * math.cos(ang), cy + r * math.sin(ang))
        back = (cx + r * math.cos(ang - 0.15), cy + r * math.sin(ang - 0.15))
        kit.arrow(ctx, back, tip, YEL, ma * u, 8, 30)


def draw_NUMBERS(ctx, t):
    a = vis(t, T0 - 0.5, T_END, 0.5, 0.5)
    ma = a * (1 - appear(t, T_MOVE - 1.3, 0.5))
    machine(ctx, t, ma)
    board(ctx, t, a)
    race(ctx, t, a)
    verdict(ctx, t, a)
    stream(ctx, t, a)
    nasa(ctx, t, a)
    move(ctx, t, a)
    A.draw_pip(ctx, pip, t, a)
