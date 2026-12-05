"""Short 2, "Two random numbers, and π falls out" (1080x1920, about 30 s): the hub's probability stop, staged tall.

Two hats of whole numbers and Pip (p1); three draws, each pair rising out of the hats into a column of verdicts (p2);
a tally of 1,200 seeded draws filling dot by dot to about 61 % (p3); then straight to the result (p7): the chance is
6/π². The why (the sieve over the primes and the calculus tower, p4-p6) is left to the hub film, the Short's related
video. The hats, the balls and the tally data are the hub's own (sh_chance.py); the layout is redrawn for 9:16. Every
time is a hub time from the measured narration.

Preview:  PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/all_of_math/short_chance.py --scale 0.5 \\
              --audio projects/all_of_math/audio/short_chance_mix.wav --out renders/all_of_math_v1/shorts/short_chance_proof.mp4
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, CREAM, INK0, GOOD, BAD, POSES
import sh_chance as H
import short_base as SB
from short_base import T, PI

def hats_cam(t):
    """hub (510, 640) to the tall frame: big and high while the pairs are drawn, then down and smaller to make room
    for the tally"""
    u = smooth(clamp((t - (H.T_TALLY - 0.9)) / 1.0))
    return 510.0, 640.0, 540.0, lerp(985.0, 1100.0, u), lerp(1.25, 1.0, u)


def to_v(x, y, t):
    fx, fy, sx, sy, z = hats_cam(t)
    return sx + (x - fx) * z, sy + (y - fy) * z


# Pip as in the hub, looking up at the verdicts and the tally (above him here, to his right in the hub)
pip = A.host(240.0, 510.0, 900.0, 1.0, seed=8.1)
pip.key(-1.0, POSES["stand"])
pip.key(H.T_HATS - 0.2, POSES["present"], hold=0.8)
for td in H.DRAWS:
    pip.key(td, POSES["hold_up"], hold=0.6)
    pip.key(td + 0.9, POSES["point"], hold=0.6)
pip.key(H.T_TALLY - 0.4, POSES["cheer"], hold=0.4)
pip.key(H.T_P61 - 0.2, POSES["point"], hold=1.4)
pip.key(H.T_P4, POSES["think"], hold=1.6)
pip.key(H.T_6P2 - 0.2, POSES["cheer"], hold=1.0)
pip.look_w(-1.0, H.T_TALLY - 0.6, (430.0, 120.0))
pip.look_w(H.T_TALLY - 0.6, H.T_END, (510.0, 100.0))
pip.expr(-1.0, "happy")
pip.expr(H.T_PR1, "determined")
pip.expr(H.T_PR3, "surprised")
pip.expr(H.T_P61, "happy")
pip.expr(H.T_P4, "think")
pip.expr(H.T_6P2, "grin")
pip.mark(H.T_6P2 + 0.1, "spark", 1.0)
pip.bake(t_end=H.T_END + 1.0)

ROWS = [385.0, 493.0, 601.0]                     # the verdict rows
BX = (235.0, 350.0)                              # the pair's balls
CHIP_X = 705.0
GS, GC, GR = 15.0, H.GC, H.GR                    # the tally grid: 48 x 25 dots, 720 px wide
GX, GY = 540.0 - GC * GS / 2, 430.0


def hats_v(ctx, t, a):
    with kit.cam(ctx, *hats_cam(t)):
        ctx.c.drawRoundRect(skia.Rect.MakeXYWH(140, 662, 740, 26), 8, 8, kit.paint(H.P_WOOD, a))
        H.hat(ctx, *H.HL, a, "whole numbers")
        H.hat(ctx, *H.HR, a, "whole numbers")


def pairs_v(ctx, t, a):
    """each pair rises out of the hats and settles in a row, with its verdict"""
    for k, ((m, n), g, tk) in enumerate(H.PAIRS):
        td = H.DRAWS[k]
        if t < td:
            continue
        u = smooth(clamp((t - td) / 0.8))
        settle = smooth(clamp((t - (tk - 0.1)) / 0.6))
        fade = 1.0 - appear(t, H.T_TALLY - 0.8, 0.5)
        (lx, ly), (rx, ry) = to_v(H.HL[0], H.HL[1] - 260, td), to_v(H.HR[0], H.HR[1] - 260, td)
        x1, x2 = lerp(lx, BX[0], settle), lerp(rx, BX[1], settle)
        y1 = lerp(ly, ROWS[k], settle) - 120 * u * (1 - settle)
        ba = a * appear(t, td, 0.3) * fade
        H.ball(ctx, x1, y1, m, ba)
        H.ball(ctx, x2, y1, n, ba)
        if t > tk - 0.1:
            good = g == 1
            A.pop_chip(ctx, "share nothing" if good else f"share {g}", CHIP_X, ROWS[k] + 16, 50, t, tk + 0.2, WHITE,
                       GOOD if good else BAD, ba)


def tally_v(ctx, t, a):
    if a <= 0.003:
        return
    c = ctx.c
    u = clamp((t - (H.T_TALLY - 0.4)) / (H.T_P61 - H.T_TALLY + 0.4))
    n = int(len(H.TALLY) * (u ** 0.85))
    A.card(ctx, GX - 30, GY - 90, GC * GS + 60, GR * GS + 130, a, DIM, INK0, 16, 2)
    A.text(ctx, "green: the pair shares no factor", 540, GY - 40, 32, DIM, a, "c", "disp_sb")
    for i in range(n):
        x = GX + (i % GC) * GS + GS / 2
        y = GY + (i // GC) * GS + GS / 2
        c.drawCircle(x, y, GS * 0.36, kit.paint(GOOD if H.TALLY[i] else BAD, 0.9 * a))
    share = sum(H.TALLY[:n]) / max(1, n)
    s = f"{100 * share:.1f} %" if n >= 200 else "…"
    if t > H.T_P61 - 0.1:
        s = "≈ 61 %"
    A.counter(ctx, 540, GY + GR * GS + 85, 360, s, YEL if t > H.T_P61 - 0.1 else CREAM, a, h=90, size=52)


def result_v(ctx, t, a):
    if t < H.T_6P2 - 0.4:
        return
    sa = a * appear(t, H.T_6P2 - 0.4, 0.4)
    A.fm(ctx, "chance = 6/π² ≈ 0.6079", 540, 1015, 70, YEL, sa)
    kit.ring(ctx, 540, 995, t, H.T_6P2, YEL, 40, 380, 0.9)


class Film(SB.ShortFilm):
    # hub seconds: p1-p3 with their natural pauses (the hats, three pairs, the 61 % tally), then p7 (6/pi^2) and a
    # silent second on the result before p8
    SEGMENTS = [(324.90, 347.90), (371.80, 379.00)]
    CAPTION_SIDS = ["p1", "p2", "p3", "p7"]
    TITLE = [[T("Two random numbers,")], [T("and "), PI(), T(" falls out")]]

    def scene(self, ctx, th, k):
        hats_v(ctx, th, 1.0 - appear(th, H.T_TALLY - 0.6, 0.5))
        pairs_v(ctx, th, 1.0)
        tally_v(ctx, th, appear(th, H.T_TALLY - 0.6, 0.4))
        result_v(ctx, th, 1.0)
        with kit.cam(ctx, *hats_cam(th)):
            A.draw_pip(ctx, pip, th, 1.0)
