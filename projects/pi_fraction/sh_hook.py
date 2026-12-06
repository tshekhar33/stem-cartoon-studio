"""HOOK (0:00-0:32). The first frame is the thumbnail's picture, moving: 355/113 and π side by side, their decimals
typing out underneath, the first seven digits lit; on "equal" the ≈ between them turns into a red ≠. The fraction
machine slides in and Pip cranks it: 3, 22/7, 333/106, each a row on the digits board (1, 3, 5 digits right); on
"this one" 355/113 (7 digits); on "jams" the machine shakes and its lamp goes red. Two questions; the promise (a hidden
number in the window, and a square inside a square inside a square: a game that never ends); then the series map turns
one more sixth and lights the numbers region."""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, POSES, GOOD, BAD
import world as Wd

W_ = C.word_time
T_FRAC, T_EQUAL = C("fraction"), C("equal")
T_H2, T_CONV, T_CLOSER = C.start("h2"), C("converge"), C("closer")
T_355, T_SEVEN, T_JAM = C("c355"), W_("h3", "seven"), C("jams")
T_GOOD, T_EXACT = C("good"), C("exactly")
T_H5, T_HIDDEN, T_GAME = C.start("h5"), C("hidden"), C("game")
T_MAP = C("map")
T_END = C.end("h6") + 0.9

SLIDE0, SLIDE1 = T_H2 - 0.6, T_H2 + 0.4               # the machine slides in, the big picture becomes the board
CRANKS = [W_("h2", "fractions") - 0.3, T_CONV + 0.4, T_CLOSER - 0.3, T_355 - 0.35]
BX, BY = 1070.0, 300.0

pip = A.host(290.0, 1740.0, Wd.MY + Wd.MH + 5.0, -1.0, seed=3.9)       # waits at the side, then walks to the crank
pip.key(-1.0, POSES["stand"])
pip.key(0.6, POSES["point"], hold=1.6)
T_ARRIVE = pip.walk(T_EQUAL + 0.45, Wd.CRANK[0] + 130.0, pace="brisk")
pip.key(T_EQUAL - 0.2, POSES["gasp"], hold=0.8)
for tc in CRANKS:
    pip.key(tc - 0.12, POSES["lever_up"], hold=0.05)
    pip.key(tc + 0.16, POSES["lever_down"], hold=0.05)
pip.key(T_355 + 0.5, POSES["cheer"], hold=0.6)
pip.key(T_JAM - 0.1, POSES["gasp"], hold=0.8)
pip.key(T_GOOD - 0.3, POSES["shrug"], hold=1.2)
pip.key(T_EXACT - 0.3, POSES["point_up"], hold=1.0)
pip.key(T_HIDDEN - 0.3, POSES["present"], hold=1.4)
pip.key(T_GAME - 0.2, POSES["point"], hold=1.4)
pip.look_w(-1.0, SLIDE0, (700.0, 360.0))
pip.look_w(SLIDE0, T_H5, (Wd.MX + Wd.MW * 0.5, Wd.MY + 200))
pip.look_w(T_H5, T_END, (1300.0, 420.0))
pip.expr(-1.0, "happy")
pip.expr(T_EQUAL, "surprised")
pip.mark(T_EQUAL + 0.05, "!", 0.9)
pip.expr(T_H2, "determined")
pip.expr(T_355, "grin")
pip.mark(T_355 + 0.1, "spark", 1.0)
pip.expr(T_JAM, "surprised")
pip.expr(T_GOOD, "think")
pip.mark(T_GOOD + 0.05, "?", 1.2)
pip.expr(T_HIDDEN, "happy")
pip.bake(t_end=T_END + 1.0)


def current(t):
    for k in range(3, -1, -1):
        if t >= CRANKS[k] + 0.15:
            return Wd.FRACS[k], k
    return Wd.FRACS[0], -1


def big_picture(ctx, t, a):
    """the thumbnail, moving: 355/113 and π, the decimals lined up, ≈ turning into ≠"""
    if a <= 0.003:
        return
    sc, al = kit.pop(t, -1.0)                                 # on screen from the first frame
    A.fm(ctx, "355/113", 560, 400, 150 * sc, WHITE, a * al)
    A.pi_glyph(ctx, 1360, 430, 230 * sc, a * al)
    neq = appear(t, T_EQUAL - 0.15, 0.25)
    A.text(ctx, "≈", 960, 420, 150, CREAM, a * (1 - neq), "c", "pib")
    if neq > 0.003:
        s2, a2 = kit.pop(t, T_EQUAL - 0.15)
        A.text(ctx, "≠", 960, 420, 170 * s2, BAD, a * neq * a2, "c", "pib", glow=0.7)
    # the decimals typing out
    n = 4 + int(clamp(t / 1.6) * 8)                           # "3.14" from the first frame, typing on
    pi_s, fr_s = Wd.PI_S[:n], Wd.decimals(355, 113, 12)[:n]
    x0 = 620.0
    A.text(ctx, "π", x0 - 40, 640, 64, YEL, a, "r", "pib")
    A.text(ctx, pi_s, x0, 640, 64, YEL, a, "l", "mono_sb")
    A.text(ctx, "355/113", x0 - 40, 740, 40, WHITE, a, "r", "lmb")
    Wd.digit_row(ctx, x0, 740, fr_s, 64, a, GOOD, BAD, k=min(8, n))
    if n >= 9:
        A.pop_chip(ctx, "7 digits right", 960, 850, 44, t, 2.6, WHITE, GOOD, a)


def board(ctx, t, a):
    if a <= 0.003:
        return
    A.card(ctx, BX - 40, BY - 70, 760, 470, a, DIM, INK0, 20, 3)
    A.text(ctx, "digits that match π", BX + 340, BY - 20, 34, DIM, a, "c", "disp_sb")
    y = BY + 60
    A.text(ctx, "π", BX + 10, y, 50, YEL, a, "l", "pib")
    A.text(ctx, Wd.PI_S[:12] + "…", BX + 80, y, 46, YEL, a, "l", "mono_sb")
    for r_, (n, d) in enumerate(Wd.FRACS):
        tk = CRANKS[r_] + 0.25
        if t < tk:
            continue
        ra = a * appear(t, tk, 0.3)
        yy = y + 78 * (r_ + 1)
        s = Wd.decimals(n, d, 12)
        k = Wd.matching(s)
        A.text(ctx, f"{n}/{d}", BX + 10, yy, 36, WHITE, ra, "l", "lmb")
        Wd.digit_row(ctx, BX + 230, yy, s + "…", 46, ra, GOOD, DIM, k=k)
        A.text(ctx, f"{Wd.digits_right(k)}", BX + 690, yy, 40, GOOD, ra, "r", "black")
    if t > T_GOOD - 0.3:
        A.pop_chip(ctx, "why so good?", BX + 340, BY + 450, 40, t, T_GOOD - 0.3, WHITE, YEL, a)
    if t > T_EXACT - 0.3:
        A.pop_chip(ctx, "ever exactly π?", BX + 340, BY + 520, 40, t, T_EXACT - 0.3, WHITE, BAD, a)


def promise(ctx, t, a):
    """a hidden number in the machine's window; a square inside a square: a game that never ends"""
    if a <= 0.003:
        return
    ha = a * appear(t, T_HIDDEN - 0.3, 0.4)
    if ha > 0.003:
        A.card(ctx, 1110, 250, 620, 250, ha, YEL, INK0, 20, 3)
        A.text(ctx, "a hidden number", 1420, 320, 40, CREAM, ha, "c", "disp_sb")
        pulse = 1.0 + 0.06 * math.sin(2 * math.pi * 1.3 * t)
        A.text(ctx, "? ? ?", 1420, 440, 96 * pulse, YEL, ha, "c", "black", glow=0.7)
    ga = a * appear(t, T_GAME - 0.3, 0.4)
    if ga > 0.003:
        A.card(ctx, 1110, 560, 620, 330, ga, Wd.ORANGE, INK0, 20, 3)
        A.text(ctx, "a game that never ends", 1420, 625, 40, CREAM, ga, "c", "disp_sb")
        cx, cy, s = 1420.0, 760.0, 200.0
        spin = 0.0
        for k in range(7):                                  # smaller and smaller copies, each turned
            pts = [(cx + s / 2 * math.cos(math.radians(45 + 90 * j + spin)), cy + s / 2 * math.sin(math.radians(45 + 90 * j + spin)))
                   for j in range(4)]
            ka = ga * appear(t, T_GAME - 0.2 + 0.12 * k, 0.2)
            Wd.stroke(ctx, Wd.poly(pts), YEL if k % 2 == 0 else CREAM, ka, 3)
            s *= math.sqrt(2) - 1 + 0.2
            spin += 22.5 + 10 * math.sin(t)


def draw_HOOK(ctx, t):
    a = vis(t, -1.0, T_END, 0.01, 0.5)
    mv = smoother(clamp((t - SLIDE0) / (SLIDE1 - SLIDE0)))
    big_picture(ctx, t, a * (1 - mv))
    (n, d), k = current(t)
    roll = clamp((t - CRANKS[k]) / 0.25) if k >= 0 else 1.0
    jam = appear(t, T_JAM - 0.05, 0.2)
    shake = 4.0 * math.sin(47 * t) * vis(t, T_JAM - 0.1, T_JAM + 0.9, 0.05, 0.3)
    hid = appear(t, T_HIDDEN - 0.3, 0.3)
    frac = (n, d) if hid < 0.5 else None
    Wd.machine(ctx, t, a * mv, frac, roll, Wd.crank_angle(t, CRANKS), spin=(T_H2 - 0.3 < t < T_JAM), shake=shake,
               jam=jam * (1 - hid), x=lerp(-700.0, Wd.MX, mv))
    if hid > 0.003:
        A.text(ctx, "?", Wd.MX + Wd.MW / 2, Wd.MY + 300, 200, YEL, a * hid, "c", "black", glow=0.7)
    board(ctx, t, a * mv * (1 - appear(t, T_H5 - 0.3, 0.4)))
    promise(ctx, t, a * vis(t, T_H5 - 0.4, T_MAP - 0.4, 0.4, 0.5))
    A.draw_pip(ctx, pip, t, a)
