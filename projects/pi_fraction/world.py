"""The world of film 2 ("This Fraction Fakes π to 6 Decimal Places"): the hub's fraction machine (sh_num.py), its
digits board, and what is inside the machine: the measuring game, drawn as five stacked bars.

- Row k measures one length with another and keeps the leftover; the next row magnifies the ruler of row k to the full
  width and measures it with that leftover (Euclid's algorithm on pi and 1). The fits come out 3, 7, 15, 1, 292; the
  pieces of the last row are about 4 px wide, so 292 of them make a fine comb (verify_fraction.py checks every number).
- The square's game: a square, its diagonal, the side swung onto the diagonal (once), the leftover laid along the side
  (twice), and the leftover square: a smaller copy of the first, so the game never ends.
- The series map: in the corner from "watch the map", one more sixth of a turn (film 2), the numbers region lit.
"""
import math
from decimal import Decimal, getcontext

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, RCOL, POSES, GOOD, BAD

getcontext().prec = 60
PI_D = Decimal("3.14159265358979323846264338327950288419716939937510582")
PI_S = "3.14159265358979323846264338327950288"
ORANGE = RCOL[1]                                      # the numbers region's colour (the machine)
FRACS = [(3, 1), (22, 7), (333, 106), (355, 113)]
NEXT_BETTER = (52163, 16604)                          # the first fraction closer to pi than 355/113


def poly(pts, closed=True):
    pth = skia.Path()
    pth.moveTo(*pts[0])
    for p in pts[1:]:
        pth.lineTo(*p)
    if closed:
        pth.close()
    return pth


def stroke(ctx, pth, rgb, a, w, glow=0.5):
    if a <= 0.003:
        return
    if glow:
        ctx.g.drawPath(pth, kit.paint(rgb, glow * a, w * 2.4))
    ctx.c.drawPath(pth, kit.paint(rgb, a, w))


# ================================================================================================ digits
def decimals(n, d, k=12):
    return str(Decimal(n) / Decimal(d))[:k]


def matching(s):
    """matching characters with pi's decimal string, the point included"""
    k = 0
    while k < len(s) and k < len(PI_S) and s[k] == PI_S[k]:
        k += 1
    return k


def digits_right(k):
    """matching digits, not counting the point: 3 -> 1, 3.14 -> 3, 3.1415 -> 5, 3.141592 -> 7"""
    return k - 1 if k >= 2 else k


def digit_row(ctx, x, y, s, size, a, lit_rgb=GOOD, rest_rgb=DIM, k=None):
    """a decimal string with its first k characters (matching pi) lit"""
    if a <= 0.003:
        return 0.0
    k = matching(s) if k is None else k
    w0 = kit.width(s[:k], size, "mono_sb")
    A.text(ctx, s[:k], x, y, size, lit_rgb, a, "l", "mono_sb")
    A.text(ctx, s[k:], x + w0, y, size, rest_rgb, a, "l", "mono_sb")
    return w0 + kit.width(s[k:], size, "mono_sb")


# ================================================================================================ the machine
MX, MY, MW, MH = 170.0, 230.0, 620.0, 560.0
CRANK = (MX + MW + 22.0, MY + MH * 0.55)


def machine(ctx, t, a, frac, roll=1.0, crank_ang=0.0, spin=False, shake=0.0, jam=0.0, x=MX, y=MY, s=1.0,
            label="FRACTION MACHINE"):
    """the hub's fraction machine: cabinet, window with a fraction, three gears, a crank; jam lights a red lamp"""
    if a <= 0.003:
        return
    c = ctx.c
    c.save(); c.translate(x + shake, y); c.scale(s, s); c.translate(-MX, -MY)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(MX, MY, MW, MH), 30, 30)
    c.drawRRect(rr, kit.paint(kit.hx("#22355E"), a))
    c.drawRRect(rr, kit.paint(ORANGE, a, 5))
    A.text(ctx, label, MX + MW / 2, MY + 52, 32, ORANGE, a, "c", "disp_sb")
    wx, wy, ww, wh = MX + 50, MY + 85, MW - 100, 300
    win = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(wx, wy, ww, wh), 18, 18)
    c.drawRRect(win, kit.paint(A.LCD_BG, a))
    c.drawRRect(win, kit.paint(DIM, a, 3))
    if frac is not None:
        n, d = frac
        size = 96 if max(n, d) < 10000 else 74
        fa = a * (0.3 + 0.7 * roll)
        A.fm(ctx, str(n), wx + ww / 2, wy + 128 + 20 * (1 - roll), size, WHITE, fa)
        w_ = A.fm_width(str(max(n, d)), size) * 1.1
        c.drawLine(wx + ww / 2 - w_ / 2, wy + 156, wx + ww / 2 + w_ / 2, wy + 156, kit.paint(WHITE, fa, 5))
        A.fm(ctx, str(d), wx + ww / 2, wy + 252 + 20 * (1 - roll), size, WHITE, fa)
    for k in range(3):
        gx, gy = MX + 110 + 150 * k, MY + MH - 78
        ang = ((ctx.t if hasattr(ctx, "t") else 0.0) * 140 * (1 + k % 2) * (1 if k % 2 else -1)) % 360 if spin else 0.0
        c.save(); c.translate(gx, gy); c.rotate(ang)
        for j in range(8):
            c.save(); c.rotate(45 * j)
            c.drawRect(skia.Rect.MakeXYWH(-7, -38, 14, 14), kit.paint(DIM, 0.8 * a))
            c.restore()
        c.drawCircle(0, 0, 28, kit.paint(DIM, 0.8 * a))
        c.drawCircle(0, 0, 9, kit.paint(kit.hx("#22355E"), a))
        c.restore()
    # the jam lamp and a puff of steam
    if jam > 0.003:
        lx, ly = MX + MW - 40, MY + 30
        blink = 0.6 + 0.4 * math.sin(2 * math.pi * 3.0 * (ctx.t if hasattr(ctx, "t") else 0.0))
        c.drawCircle(lx, ly, 16, kit.paint(BAD, a * jam * blink))
        ctx.g.drawCircle(lx, ly, 26, kit.paint(BAD, 0.6 * a * jam * blink))
        A.text(ctx, "JAMMED", MX + MW / 2, MY - 22, 44, BAD, a * jam, "c", "black", glow=0.6)
    # the crank
    hx_, hy_ = CRANK[0] + 46 * math.cos(math.radians(crank_ang - 90)), CRANK[1] + 46 * math.sin(math.radians(crank_ang - 90))
    c.drawLine(*CRANK, hx_, hy_, kit.paint(CREAM, a, 10))
    c.drawCircle(*CRANK, 12, kit.paint(CREAM, a))
    c.drawCircle(hx_, hy_, 12, kit.paint(ORANGE, a))
    c.restore()


def crank_angle(t, times):
    ang = 0.0
    for tc in times:
        ang += 360 * smooth(clamp((t - tc) / 0.3))
    return ang


# ================================================================================================ the measuring game
GAME_LEFT, GAME_W, BAR_H = 300.0, 1194.0, 34.0
ROW_Y = [230.0, 370.0, 510.0, 650.0, 790.0]


def _leftovers():
    r = [Decimal(1), PI_D - 3]
    fits = [3]
    for _ in range(4):
        q = int(r[-2] / r[-1])
        fits.append(q)
        r.append(r[-2] - q * r[-1])
    return fits, r


FITS, LEFT = _leftovers()                              # [3, 7, 15, 1, 292]; r0 = 1 (the stick), r1, r2, r3, r4, r5
# row k measures X_k with Y_k: X = [pi, 1, r1, r2, r3], Y = [1, r1, r2, r3, r4], leftover Z = [r1, r2, r3, r4, r5]
ROWS = []
for _k in range(5):
    _X = PI_D if _k == 0 else LEFT[_k - 1]
    _Y = LEFT[_k]
    _Z = LEFT[_k + 1]
    ROWS.append((FITS[_k], float(_Y / _X) * GAME_W, float(_Z / _X) * GAME_W))
ROW_FRAC = ["3", "22/7", "333/106", "355/113", "…"]
ROW_LABEL = ["π", "the stick", "the piece", "leftover", "leftover"]
PIECE_COL = [CREAM, YEL, kit.hx("#7FE3C0"), kit.hx("#9EC9FF"), kit.hx("#FF9EC4")]


def game_row(ctx, k, t, t_bar, t_fit0, t_fit1, a, show_frac=None, hot_left=0.0, label=True):
    """row k: the bar (what is measured), the pieces laid one by one between t_fit0 and t_fit1, the leftover"""
    if a <= 0.003 or t < t_bar:
        return
    c = ctx.c
    n, pw, lw = ROWS[k]
    y = ROW_Y[k]
    ba = a * appear(t, t_bar, 0.4)
    grow = smooth(clamp((t - t_bar) / 0.6))
    x0 = GAME_LEFT
    c.drawRoundRect(skia.Rect.MakeXYWH(x0, y - BAR_H / 2, GAME_W * grow, BAR_H), 6, 6, kit.paint(kit.hx("#1B2A4A"), ba))
    if k == 0:                                               # pi's length, lit: the thing being measured
        c.drawRoundRect(skia.Rect.MakeXYWH(x0, y - BAR_H / 2, GAME_W * grow, BAR_H), 6, 6, kit.paint(YEL, 0.28 * ba))
        ctx.g.drawRoundRect(skia.Rect.MakeXYWH(x0, y - BAR_H / 2, GAME_W * grow, BAR_H), 6, 6, kit.paint(YEL, 0.25 * ba))
    c.drawRoundRect(skia.Rect.MakeXYWH(x0, y - BAR_H / 2, GAME_W * grow, BAR_H), 6, 6,
                    kit.paint(YEL if k == 0 else DIM, (0.9 if k == 0 else 1.0) * ba, 2.5 if k == 0 else 2))
    if label:
        A.text(ctx, ROW_LABEL[k], x0 - 24, y + (20 if k == 0 else 12), 60 if k == 0 else 34, YEL if k == 0 else DIM, ba,
               "r", "pib" if k == 0 else "disp_sb")
    # the pieces
    if t > t_fit0:
        u = clamp((t - t_fit0) / max(0.05, t_fit1 - t_fit0))
        m = int(round(u * n + 0.4999)) if u < 1 else n
        rgb = PIECE_COL[k]
        if n > 40:                                           # the comb: draw as thin ticks
            for j in range(min(m, n)):
                xx = x0 + j * pw
                shade = 1.0 if j % 10 == 9 else (0.62 if j % 2 else 0.86)          # every tenth piece brighter
                c.drawRect(skia.Rect.MakeXYWH(xx + 0.5, y - BAR_H / 2 + 3, max(0.8, pw - 1.6), BAR_H - 6),
                           kit.paint(rgb, shade * ba))
        else:
            for j in range(min(m, n)):
                xx = x0 + j * pw
                sc, al = kit.pop(t, t_fit0 + (t_fit1 - t_fit0) * j / max(1, n))
                r = skia.Rect.MakeXYWH(xx + 1.5, y - BAR_H / 2 + 3, pw - 3, BAR_H - 6)
                c.drawRoundRect(r, 4, 4, kit.paint(rgb, 0.92 * ba * al))
                c.drawRoundRect(r, 4, 4, kit.paint(INK0, ba * al, 1.5))
        # the count
        A.text(ctx, f"×{min(m, n)}", x0 + GAME_W + 30, y + 16, 46, rgb, ba, "l", "black")
        if u >= 1:
            # the leftover, lit
            lx = x0 + n * pw
            la = ba * (0.6 + 0.4 * hot_left)
            c.drawRect(skia.Rect.MakeXYWH(lx, y - BAR_H / 2 - 6 * hot_left, max(2.0, lw), BAR_H + 12 * hot_left),
                       kit.paint(BAD, la))
            ctx.g.drawRect(skia.Rect.MakeXYWH(lx - 4, y - BAR_H / 2 - 6, max(2.0, lw) + 8, BAR_H + 12), kit.paint(BAD, 0.4 * la))
    if show_frac is not None and t > show_frac:
        sc, al = kit.pop(t, show_frac)
        A.fm(ctx, ROW_FRAC[k], 1770, y + 20, 52 * sc, WHITE, ba * al)


def magnifier(ctx, k, t, t0, a):
    """from row k's last whole piece (the ruler) down to row k + 1's full width: the zoom"""
    if a <= 0.003 or t < t0:
        return
    n, pw, lw = ROWS[k]
    u = smooth(clamp((t - t0) / 0.5))
    y0, y1 = ROW_Y[k] + BAR_H / 2, ROW_Y[k + 1] - BAR_H / 2
    xa = GAME_LEFT + (n - 1) * pw
    xb = GAME_LEFT + n * pw
    ym = lerp(y0, y1, u)
    p = poly([(xa, y0), (xb, y0), (lerp(xb, GAME_LEFT + GAME_W, u), ym), (lerp(xa, GAME_LEFT, u), ym)])
    ctx.c.drawPath(p, kit.paint(PIECE_COL[k], 0.10 * a * u))
    ctx.c.drawLine(xa, y0, lerp(xa, GAME_LEFT, u), ym, kit.paint(PIECE_COL[k], 0.5 * a, 2))
    ctx.c.drawLine(xb, y0, lerp(xb, GAME_LEFT + GAME_W, u), ym, kit.paint(PIECE_COL[k], 0.5 * a, 2))


# ================================================================================================ the square's game
SQ = (560.0, 220.0, 520.0)                              # the square: left, top, side (px)


def square_points():
    x0, y0, s = SQ
    Asq, Bsq, Csq, Dsq = (x0, y0 + s), (x0 + s, y0 + s), (x0 + s, y0), (x0, y0)   # A bottom-left, B bottom-right
    return Asq, Bsq, Csq, Dsq


def sqrt2_chain(n=6):
    """lengths of the square's game, side = 1: d, s, d - s, s - 2(d - s), ... each pair a smaller copy"""
    r2 = math.sqrt(2.0)
    return [r2, 1.0] + [(r2 - 1) ** k * (r2 - 1) for k in range(n)]


# ================================================================================================ the series map
def map_overlay(ctx, t, t_map, t_end_hud, hide0=None, hide1=None, rot0=-60.0, rot1=-120.0, region=1,
                caption="the map turns a sixth every episode"):
    """from "watch the map": the map grows from the corner, turns one more sixth, lights this film's region and goes
    back to the corner, where it stays"""
    t0, t1 = t_map - 0.5, t_map + 2.4
    if t < t0 or t > t_end_hud:
        return
    g = smooth(clamp((t - t0) / 0.6)) * (1 - smooth(clamp((t - (t1 - 0.6)) / 0.6)))
    rot = lerp(rot0, rot1, smooth(clamp((t - (t_map + 0.3)) / 1.0)))
    lit = {region: smooth(clamp((t - (t_map + 0.9)) / 0.5))}
    a = 1.0
    if hide0 is not None:
        a *= 1 - vis(t, hide0, hide1, 0.4, 0.4)
    if a <= 0.003:
        return
    cx, cy, r = (lerp(A.HUD[i], A.BIG[i], g) for i in range(3))
    if g > 0.003:
        ctx.c.drawRect(skia.Rect.MakeWH(W, H), kit.paint(INK0, 0.5 * g))
    A.draw_map(ctx, cx, cy, r, rot, t, a, lit, {0: 1.0}, icons=1.0 if g > 0.2 else 0.0)
    if g > 0.003:
        A.text(ctx, caption, 960, 975, 40, CREAM, g, "c", "disp_sb")


def tick_chip(ctx, s, x, y, size, t, t0, a=1.0, ok=True, rgb=None):
    """a chip with a drawn tick (or cross) before the words"""
    if t < t0 or a <= 0.003:
        return
    sc, al = kit.pop(t, t0)
    fa = a * al
    rgb = rgb or (GOOD if ok else BAD)
    w = kit.width(s, size * sc, "disp_sb") + size * 1.7
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - size * 0.92 * sc, w, size * 1.28 * sc),
                               size * 0.3, size * 0.3)
    ctx.c.drawRRect(rr, kit.paint(INK0, 0.92 * fa))
    ctx.c.drawRRect(rr, kit.paint(rgb, fa, 3))
    cx, cy, r = x - w / 2 + size * 0.75, y - size * 0.28 * sc, size * 0.36 * sc
    if ok:
        pth = poly([(cx - r * 0.8, cy), (cx - r * 0.2, cy + r * 0.6), (cx + r * 0.9, cy - r * 0.7)], False)
    else:
        pth = poly([(cx - r * 0.7, cy - r * 0.7), (cx + r * 0.7, cy + r * 0.7)], False)
        pth.moveTo(cx + r * 0.7, cy - r * 0.7); pth.lineTo(cx - r * 0.7, cy + r * 0.7)
    ctx.c.drawPath(pth, kit.paint(rgb, fa, size * 0.13))
    A.text(ctx, s, x - w / 2 + size * 1.35, y, size * sc, WHITE, fa, "l", "disp_sb")
