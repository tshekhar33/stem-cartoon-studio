"""Short 1, "In this city π = 4" (1080x1920, about 41 s): the hub's geometry stop, staged for a tall frame.

Cold open on the payoff ("Thirty-two divided by eight is four", g7), then the build from the empty city (g1-g6), then
"not the staircase trick: we changed the rule" (g8-g9) and a silent second on π = 4.00000 before the loop. The city,
its flags, the taxi's route, the across line and Pip are the hub's own (sh_geo.py), drawn under one transform; the
panel (the definition, the counters, the staircase inset, the rule card, the π counter) is redrawn here as a column
above the city. Every time is a hub time from the measured narration.

Preview:  PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/all_of_math/short_city.py --scale 0.5 \\
              --audio projects/all_of_math/audio/short_city_mix.wav --out renders/all_of_math_v1/shorts/short_city_proof.mp4
"""
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, GOOD, BAD
import sh_geo as G
import short_base as SB
from short_base import T, PI

# the city: hub (1110, 640) to (540, 1118), 1.08x; it spans about y 846-1366 in the tall frame
CITY = (G.CX, G.CY, 540.0, 1118.0, 1.08)
X = 540.0                                        # the panel's column


def panel_v(ctx, t, a):
    """the hub's left column (sh_geo.panel), restacked for 9:16"""
    da = a * vis(t, G.T_DEFLINE - 0.1, G.T_DEF - 0.3, 0.4, 0.4)
    if da > 0.003:
        A.card(ctx, X - 300, 250, 600, 140, da, A.SKY, INK0, 18, 3)
        A.text(ctx, "a circle:", X, 300, 38, A.SKY, da, "c", "disp_sb")
        A.text(ctx, "every point the same distance", X, 343, 34, WHITE, da, "c", "disp_m")
        A.text(ctx, "from a centre", X, 378, 34, WHITE, da, "c", "disp_m")
    pa = a * vis(t, G.T_DEF - 0.2, G.T_END, 0.4, 0.4)
    if pa > 0.003:
        sc, al = kit.pop(t, G.T_DEF - 0.2)
        A.fm(ctx, "π = around ÷ across", X, 340, 62 * sc, WHITE, pa * al, "c", cols={0: YEL})
    ca = a * vis(t, G.T_AR - 0.6, G.T_STAIR - 0.6, 0.3, 0.5)
    if ca > 0.003:
        n_ar = int(clamp((t - G.TAXI0) / (G.TAXI1 - G.TAXI0)) * 32 + 1e-6)
        n_ac = int(clamp((t - G.ACR0) / (G.ACR1 - G.ACR0)) * 8 + 1e-6)
        A.counter(ctx, X - 135, 490, 230, f"{n_ar}", YEL, ca, label="around", h=88)
        A.counter(ctx, X + 135, 490, 230, f"{n_ac}" if t > G.ACR0 else "-", ODD, ca, label="across", h=88)
        if t > G.T_IS4 - 0.6:
            A.fm(ctx, "32 ÷ 8 = 4", X, 625, 76, WHITE, ca * appear(t, G.T_IS4 - 0.6, 0.4), "c", cols={9: ODD})
    pc = a * vis(t, G.T_IS4 - 0.1, G.T_END, 0.2, 0.4)
    if pc > 0.003:
        A.counter(ctx, X, 790, 440, "4.00000", ODD, pc, h=104, size=62)       # the title band names it
        if t > G.T_IS4 - 0.1:
            kit.ring(ctx, X, 790, t, G.T_IS4, ODD, 40, 300, 0.9)
    # the staircase inset: the famous wrong picture, crossed out
    sa = a * vis(t, G.T_STAIR - 0.5, G.T_RULE + 0.1, 0.4, 0.4)
    if sa > 0.003:
        ix, iy, r = X, 525, 80
        A.card(ctx, ix - 250, iy - 125, 500, 245, sa, BAD, INK0, 18, 3)
        ctx.c.drawCircle(ix, iy + 8, r, kit.paint(WHITE, sa, 3))
        pth = skia.Path()
        n = 24
        for k in range(n + 1):
            th = 2 * math.pi * k / n
            px, py = ix + r * math.cos(th), iy + 8 + r * math.sin(th)
            th2 = 2 * math.pi * (k + 1) / n
            qx, qy = ix + r * math.cos(th2), iy + 8 + r * math.sin(th2)
            if k == 0:
                pth.moveTo(px, py)
            pth.lineTo(qx, py); pth.lineTo(qx, qy)
        ctx.c.drawPath(pth, kit.paint(ODD, sa, 2.5))
        A.text(ctx, "the staircase trick", ix, iy - 92, 30, WHITE, sa, "c", "disp_sb")
        A.text(ctx, "a mistake", ix + 170, iy + 18, 30, BAD, sa, "c", "disp_sb")
        A.P.crossout(ctx, ix - 120, iy + 95, ix + 120, iy - 80, t, G.T_STAIR + 0.6, sa, 8, BAD)
    oka = a * vis(t, G.T_STAIR + 2.6, G.T_STR - 0.4, 0.3, 0.5)
    A.chip(ctx, "nothing is wrong here", X, 688, 32, WHITE, GOOD, oka)
    ra = a * vis(t, G.T_RULE + 0.15, G.T_FIND - 1.5, 0.3, 0.5)
    if ra > 0.003:
        A.card(ctx, X - 260, 435, 520, 210, ra, ODD, INK0, 18, 3)
        A.text(ctx, "the rule for distance", X, 495, 36, DIM, ra, "c", "disp_sb")
        A.text(ctx, "blocks", X, 580, 64, ODD, ra, "c", "disp_sb")



def flags_v(ctx, t, a):
    """sh_geo.flags with the "3 + 1 = 4 blocks" chip moved inside the frame (in the hub it sits right of the route)"""
    c = ctx.c
    for n, (i, j) in enumerate(G.CORNERS):
        tk = G.FLAG0 + 0.11 * n
        if t < tk:
            continue
        x, y = G.Pt(i, j)
        sc, al = kit.pop(t, tk)
        fa = a * al
        c.drawLine(x, y, x, y - 46 * sc, kit.paint(A.CREAM, fa, 3))
        pth = skia.Path(); pth.moveTo(x, y - 46 * sc); pth.lineTo(x + 26 * sc, y - 38 * sc); pth.lineTo(x, y - 30 * sc)
        pth.close()
        c.drawPath(pth, kit.paint(YEL, fa))
        c.drawCircle(x, y, 5, kit.paint(YEL, fa))
    ra = a * vis(t, G.T_FOURB - 0.2, G.T_DEFLINE, 0.3, 0.5)
    if ra > 0.003:
        p0, p1, p2 = G.Pt(0, 0), G.Pt(3, 0), G.Pt(3, -1)
        c.drawLine(*p0, *p1, kit.paint(YEL, ra, 6))
        c.drawLine(*p1, *p2, kit.paint(YEL, ra, 6))
        A.chip(ctx, "3 + 1 = 4 blocks", p2[0] - 40, p2[1] - 150, 38, WHITE, YEL, ra)


def city_cam(t):
    """big and high while the panel is empty (g1-g3), then down to make room for it (from g4)"""
    fx, fy, sx, sy, z = CITY
    u = smooth(clamp((t - (G.T_DEFLINE - 1.2)) / 1.1))
    return fx, fy, sx, lerp(790.0, sy, u), lerp(1.2, z, u)


def city_v(ctx, t, a):
    with kit.cam(ctx, *city_cam(t)):
        G.city(ctx, t, a)
        G.street_glow(ctx, t, a)
        G.outline(ctx, t, a, 0.0)
        G.taxi(ctx, t, a)
        flags_v(ctx, t, a)
        A.draw_pip(ctx, G.pip, t, a)


class Film(SB.ShortFilm):
    # hub seconds: the payoff (g7) as a cold open; the build (g1-g6); the staircase and the rule (g8-g9), ending in
    # the natural pause before g10 so the last second is silent on pi = 4.00000
    SEGMENTS = [(86.25, 89.65), (58.85, 86.25), (90.20, 100.65)]
    CAPTION_SIDS = ["g7", "g1", "g2", "g3", "g4", "g5", "g6", "g8", "g9"]
    TITLE = [[T("In this city, "), PI(), T(" = 4")]]

    def scene(self, ctx, th, k):
        a = 1.0
        city_v(ctx, th, a)
        panel_v(ctx, th, a)
