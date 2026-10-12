"""END shots: RECAP (falling and orbits are one chapter; ball, station, Moon: same fall, different sideways speed),
BOOKEND (the Moon is falling right now), SQUARE (5, 20, 45: squares; area under a straight line: calculus),
ENDCARD."""
import math
import skia
from film_base import *
import nl, kit
from nl import paint, text, CHALK, GREY, DIMG, PIP, NOVA, VEL, ACC, FORCE, GOLD
import mograph.stickrig as R
from mograph.stickrig import Actor, P
import sh_hook

# =================================================================================================================
# RECAP
def chapter_card(c, x, y, title, a, sc=1.0, rgb=CHALK):
    c.save(); c.translate(x, y); c.scale(sc, sc)
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-180, -120, 360, 240), 16, 16)
    c.drawRRect(rr, paint(nl.hx("#1A2140"), 0.95 * a)); c.drawRRect(rr, paint(rgb, 0.8 * a, 3))
    kit.eyebrow(c, "chapter", 0, -60, a, "c", 22, GREY)
    text(c, title, 0, 20, "sans_b", 54, rgb, a, "c")
    c.restore()


def draw_RECAP(ctx, t):
    c = ctx.c
    a1 = vis(t, C("chapter") - 0.4, C("eball") - 0.2, 0.3, 0.4)
    if a1 > 0:
        m = smooth(clamp((t - C("arent")) / 0.7))
        chapter_card(c, lerp(640, 960, m), 430, "Falling", a1 * (1 - 0.0 * m), 1.0, kit.BALL_A)
        chapter_card(c, lerp(1280, 960, m), 430, "Orbits", a1 * (1 - m), 1.0, VEL)
        if m < 0.5:
            text(c, "?", 960, 460, "sans_b", 90, GOLD, a1 * appear(t, C("chapter") + 1.0, 0.3) * (1 - 2 * m), "c")
        kit.label(c, "An orbit is a fall that keeps missing.", 960, 760, t, C("orbitfall"), 52, GOLD, "sans_b", a=a1)
    a2 = vis(t, C("eball") - 0.2, 1e9, 0.3, 0.3)
    if a2 > 0:
        items = [("eball", "ball off a table", "2 m/s"), ("estation", "Space Station", "7.7 km/s"),
                 ("emoon", "the Moon", "1 km/s")]
        for k, (tag, name, spd) in enumerate(items):
            x = 400 + k * 560
            sc, al = kit.pop(t, C(tag))
            if al <= 0:
                continue
            al *= a2
            y = 470
            if k == 0:
                kit.bench(c, x - 120, x + 20, y + 40, y + 160, al)
                kit.lettered_ball(c, x + 40, y + 20, 18, "", kit.BALL_B, al)
            elif k == 1:
                kit.iss(c, x, y, 0.9, 0.0, al)
            else:
                kit.moon(c, x, y, 70, al)
            text(c, name, x, y - 150, "sans_sb", 36, CHALK, al, "c")
            fa = appear(t, C("samefall"), 0.3)
            nl.arrow(c, x, y + 90, x, y + 200, FORCE, al * fa, 6, 18)
            sa = appear(t, C("onlyside") + 0.25 * k, 0.3)
            nl.arrow(c, x + 90, y, x + 90 + 140, y, VEL, al * sa, 6, 18)
            text(c, spd, x + 160, y - 22, "mono", 32, VEL, al * sa, "c")
        kit.label(c, "the same fall", 960, 830, t, C("samefall"), 44, FORCE, "sans_b", a=a2)
        kit.label(c, "only the sideways speed differs", 960, 900, t, C("onlyside"), 40, VEL, "sans_sb", a=a2)


# =================================================================================================================
# BOOKEND (the opening shot returns)
def draw_BOOKEND(ctx, t):
    c = ctx.c
    t0 = C("fallingnow")
    sh_hook.draw_orbit_arc(c, 1.0)
    kit.earth(c, sh_hook.EC[0], sh_hook.EC[1], sh_hook.ER, 1.0, rot=0.02 * t)
    k = smooth(clamp((t - C("keeps")) / 1.4))
    (mx, my), ang = sh_hook.moon_pos(t, sh_hook.ANG0 - 0.05, 0.010 + 0.05 * k, t0)
    kit.moon(c, mx, my, 70)
    ux, uy = (sh_hook.EC[0] - mx) / sh_hook.ORB_R, (sh_hook.EC[1] - my) / sh_hook.ORB_R
    ph = (t - t0) % 1.0
    beat = math.exp(-ph * 7.0)
    L = 190 + 30 * beat
    nl.arrow(c, mx + ux * 82, my + uy * 82, mx + ux * (82 + L), my + uy * (82 + L), FORCE, 1.0, 7 + 2 * beat, 24)
    tx, ty = -uy, ux
    if tx < 0:
        tx, ty = -tx, -ty
    va = appear(t, C("keeps"), 0.3)
    nl.arrow(c, mx + tx * 82, my + ty * 82, mx + tx * 260, my + ty * 260, VEL, va, 6, 20)
    kit.label(c, "The Moon is falling toward us right now.", 120, 190, t, t0, 52, CHALK, "sans_sb", "l")
    kit.label(c, "It just keeps missing.", 120, 270, t, C("keeps"), 52, GOLD, "sans_b", "l")
    sh_hook.pip_small.draw(c, t)


# =================================================================================================================
# SQUARE
PX_CM = 7.0
SX, SY = 420.0, 230.0


def draw_SQUARE(ctx, t):
    c = ctx.c
    a = vis(t, C("distances") - 0.3, 1e9, 0.3, 0.3)
    # A's strobe column, as in the photograph
    for i, (lbl, tag) in enumerate((("", None), ("5", "d5"), ("20", "d20"), ("45", "d45"))):
        y = SY + 0.5 * G_ACC * (i * 0.1) ** 2 * 100 * PX_CM
        al = a * (1.0 if tag is None else appear(t, C(tag), 0.2))
        kit.lettered_ball(c, SX, y, 15, "A" if i == 0 else "", kit.BALL_A, al)
        if tag:
            text(c, lbl + " cm", SX - 40, y + 10, "sans_b", 34, GOLD, al, "r")
            # squares: 1, 4, 9 blocks of 5
            gs = appear(t, C("grow") + 0.35 * (i - 1), 0.3) * a
            if gs > 0:
                n = i
                cell = 18
                for p_ in range(n):
                    for q in range(n):
                        c.drawRect(skia.Rect.MakeXYWH(SX + 60 + q * (cell + 3), y - n * (cell + 3) / 2 + p_ * (cell + 3), cell, cell),
                                   paint(GOLD, 0.7 * gs))
                text(c, f"5 x {n * n}", SX + 80 + n * (cell + 3) + 40, y + 10, "mono", 30, CHALK, gs, "l")
    kit.label(c, "they grow with the square of the time", 640, 860, t, C("grow"), 38, CHALK, a=a * vis(t, C("grow"), C("whysq") + 0.2, 0.2, 0.4))
    # v-t graph: the area under a straight line
    gr = vis(t, C("whysq") - 0.2, 1e9, 0.3, 0.3)
    if gr > 0:
        x0, y0, w, h = 1040.0, 820.0, 700.0, 520.0
        kit.axes(c, x0, y0, w, h, gr, "time", "speed")
        g = clamp((t - C("whysq")) / 0.8)
        c.drawLine(x0, y0, x0 + w * 0.9 * g, y0 - h * 0.85 * g, paint(VEL, gr, 5))
        ar = clamp((t - C("area")) / 0.8)
        if ar > 0:
            pth = skia.Path(); pth.moveTo(x0, y0); pth.lineTo(x0 + w * 0.9 * ar, y0 - h * 0.85 * ar); pth.lineTo(x0 + w * 0.9 * ar, y0)
            pth.close(); c.drawPath(pth, paint(GOLD, 0.35 * gr))
            text(c, "area = distance fallen", x0 + w * 0.62, y0 - 60, "sans_sb", 32, GOLD, gr * ar, "c")
        kit.label(c, "Why squared?", x0 + w / 2, 200, t, C("whysq"), 48, CHALK, "sans_sb", a=gr)
        cal = appear(t, C("calculus"), 0.4)
        if cal > 0:
            gl = skia.Paint(AntiAlias=True, Color=nl.sk(GOLD, 0.35 * cal), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18))
            f_size = 76
            c.drawRect(skia.Rect.MakeXYWH(x0 + 60, 228, 520, 20), gl)
            kit.label(c, "where calculus begins", x0 + w / 2, 290, t, C("calculus"), 56, GOLD, "sans_b", a=gr)


# =================================================================================================================
# ENDCARD
ep = Actor("pip", PIP, H=260, gy=880, x=420)
ep.key(0.0, R.STAND, x=420)
T_EC = C.end("e6") + 0.6
ep.key(T_EC + 0.8, R.WAVE_A, ease=R.SOFT, hold=0.2)
for k in range(4):
    ep.key(T_EC + 1.3 + 0.5 * k, R.WAVE_B if k % 2 == 0 else R.WAVE_A, ease=R.SOFT, hold=0.0)
ep.key(T_EC + 3.8, R.STAND)


def draw_ENDCARD(ctx, t):
    c = ctx.c
    nl.floor_line(c, 880)
    kit.moon(c, 1500, 330, 90)
    rr = skia.Rect.MakeXYWH(1500 - 900, 330, 1800, 1800)
    pa = paint(GREY, 0.4, 2.4); pa.setPathEffect(skia.DashPathEffect.Make([10, 12], 0))
    c.drawArc(rr, 200, 140, False, pa)
    kit.label(c, "The Moon is falling.", 960, 600, t, T_EC + 0.2, 84, CHALK, "sans_b")
    kit.label(c, "It just keeps missing.", 960, 690, t, T_EC + 0.9, 48, GOLD, "sans_sb")
    ep.draw(c, t)
