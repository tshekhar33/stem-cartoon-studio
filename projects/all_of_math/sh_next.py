"""NEXT (7:12-7:42, "which one surprised you?" and the end screen). The six regions as a row of cards, each lighting
on its word (the city, the fraction, the pond, the rollers, the tower, the dice), and a comment prompt. Then the next
film: the grid city with "pi = 4", and the question "which pi did your school teach you?" at the top while two end
screen slots stay clear (YouTube puts the next video and the playlist there). Pip hosts, pointing at the next film."""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, RCOL, POSES, GOOD

T0 = C.end("w6") + 0.05
WORDS = [C.word_time("x1", w) for w in ("city", "fraction", "pond", "rollers", "tower")] + [C("dice")]
T_ONE = C.word_time("x1", "one", 1)          # "One word is enough" (the first "one" is "Which one")
T_X2, T_FILM, T_TEACH = C.start("x2"), C("film"), C("teach")
T_END = C.duration + 1.0
SLOTS = A.end_slots()
T_SLOTS = T_X2 - 0.2

pip = A.host(250.0, 960.0, 960.0, 1.0, seed=5.9)
pip.key(-1.0, POSES["stand"])
for tk in WORDS:
    pip.key(tk - 0.2, POSES["point_up"], hold=0.3)
pip.key(T_ONE - 0.2, POSES["present"], hold=1.0)
pip.turn(T_X2 - 0.3, -1.0)
pip.key(T_FILM - 0.3, POSES["point"], hold=3.0)
pip.key(T_TEACH - 0.2, POSES["shrug"], hold=1.2)
pip.key(T_TEACH + 1.5, POSES["wave_a"], hold=0.3)
pip.key(T_TEACH + 2.0, POSES["wave_b"], hold=0.3)
pip.key(T_TEACH + 2.5, POSES["wave_a"], hold=0.3)
pip.key(T_TEACH + 3.0, POSES["point"], hold=6.0)
pip.look_w(-1.0, T_X2, (960.0, 400.0))
pip.look_w(T_X2, T_END, (510.0, 460.0))
pip.expr(-1.0, "happy")
pip.expr(T_TEACH, "think")
pip.expr(T_TEACH + 1.4, "grin")
pip.bake(t_end=T_END + 1.0)


def draw_NEXT(ctx, t):
    a = vis(t, T0 - 1.0, T_END, 0.4, 0.4)
    # the six cards
    ca = a * (1 - appear(t, T_SLOTS - 0.4, 0.5))
    if ca > 0.003:
        names = ["the city", "the fraction", "the pond", "the rollers", "the tower", "the dice"]
        for k in range(6):
            x = 410 + 220 * k
            hot = vis(t, WORDS[k] - 0.1, WORDS[k] + 0.9, 0.15, 0.4)
            sc, al = kit.pop(t, T0 + 0.2 + 0.1 * k)
            y = 330 - 24 * hot
            A.card(ctx, x - 100, y, 200, 230, ca * al, RCOL[k], A.TILE, 16, 3 + 3 * hot)
            A.icon(ctx, k, x, y + 90, 110, ca * al, t)
            A.text(ctx, names[k], x, y + 205, 32, RCOL[k], ca * al, "c", "disp_sb")
        if t > T_ONE - 0.3:
            A.pop_chip(ctx, "Which surprised you most? One word in the comments", 960, 700, 48, t, T_ONE - 0.2, WHITE, YEL, ca)
    # the next film and the end-screen slots
    sa = a * appear(t, T_SLOTS, 0.6)
    if sa > 0.003:
        (l0, t0, r0, b0), (l1, t1, r1, b1) = SLOTS
        for (l, tp, r, b) in SLOTS:
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(l, tp, r, b), 18, 18)
            p = kit.paint(CREAM, 0.5 * sa, 3); p.setPathEffect(skia.DashPathEffect.Make([18, 12], -(t * 30) % 30))
            ctx.c.drawRRect(rr, kit.paint(INK0, 0.55 * sa))
            ctx.c.drawRRect(rr, p)
        # a teaser inside the first slot (YouTube overlays the video there)
        cx, cy = (l0 + r0) / 2, (t0 + b0) / 2 - 10
        A.city(ctx, cx - 120, cy, 300, sa * appear(t, T_FILM - 0.4, 0.5), draw=smooth(clamp((t - T_FILM + 0.4) / 1.0)))
        A.fm(ctx, "π = 4", cx + 190, cy + 30, 96, ODD, sa * appear(t, T_FILM, 0.4))
        A.text(ctx, "Next: the city where π = 4", cx, b0 + 70, 44, WHITE, sa, "c", "disp_sb")
        A.draw_map(ctx, (l1 + r1) / 2, (t1 + b1) / 2, 170, 0.0, t, sa * 0.85)
        A.text(ctx, "The whole series", (l1 + r1) / 2, b1 + 70, 44, WHITE, sa, "c", "disp_sb")
        if t > T_TEACH - 1.8:
            A.text(ctx, "If a city can change π, which π did your school teach you?", 960, 180, 50, YEL,
                   sa * appear(t, T_TEACH - 1.8, 0.5), "c", "disp_sb")
    A.draw_pip(ctx, pip, t, a)
