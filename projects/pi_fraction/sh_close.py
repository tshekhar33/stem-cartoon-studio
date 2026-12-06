"""CLOSE (1:23-1:46, "how close is close?"). Zu Chongzhi's scroll: 355/113, about 1,500 years ago, the "close ratio".
Then the Earth: a fence drawn all the way round (40,030 km with π); built with 355/113 instead it comes out 3.4 m too
long, and a magnifier at the join shows the overlap, about two Pips long. Then the machine again: to beat 355/113 it
has to reach 52163/16604 (a bottom number over sixteen thousand), only a hair closer (off by 0.000000266 against
0.000000267), and it jams."""
import math

import skia

from film_base import *
import kit
import atlas as A
from atlas import WHITE, DIM, YEL, ODD, INK0, CREAM, POSES, GOOD, BAD
import world as Wd

W_ = C.word_time
T0 = C.end("g8") + 0.1
T_Z1, T_CHINA, T_RATIO = C.start("z1"), C("china"), W_("z1", "ratio")
T_Z2, T_FENCE, T_EARTH, T_INSTEAD, T_METRES = C.start("z2"), W_("z2", "fence"), C("earth"), W_("z2", "instead"), C("metres")
T_Z3, T_BEAT, T_THOUSAND, T_JAM = C.start("z3"), W_("z3", "beat"), C("thousand"), W_("z3", "jam")
T_END = C.end("z3") + 0.9

EX, EY, ER = 700.0, 560.0, 290.0                       # the Earth
SCROLL = (880.0, 220.0, 680.0, 520.0)
MAG = (1390.0, 320.0, 200.0)                         # the magnifier at the fence's join
CRANKS = [T_BEAT + 0.3]

pip = A.host(250.0, 1760.0, Wd.MY + Wd.MH + 5.0, -1.0, seed=3.9)        # at the machine's floor all chapter
pip.key(-1.0, POSES["stand"])
pip.key(T_CHINA - 0.3, POSES["present"], hold=1.6)
pip.key(T_FENCE - 0.2, POSES["point"], hold=2.0)
pip.key(T_METRES - 0.3, POSES["gasp"], hold=1.0)
pip.walk(T_Z3 - 0.6, Wd.CRANK[0] + 130.0, pace="brisk")
for tc in CRANKS:
    pip.key(tc - 0.12, POSES["lever_up"], hold=0.05)
    pip.key(tc + 0.16, POSES["lever_down"], hold=0.05)
pip.key(T_JAM - 0.2, POSES["facepalm"], hold=1.0)
pip.look_w(-1.0, T_Z2, (1300.0, 420.0))
pip.look_w(T_Z2, T_Z3 - 0.5, (EX + 200, EY - 100))
pip.look_w(T_Z3 - 0.5, T_END, (Wd.MX + Wd.MW * 0.5, Wd.MY + 200))
pip.expr(-1.0, "happy")
pip.expr(T_METRES, "surprised")
pip.mark(T_METRES + 0.05, "!", 1.0)
pip.expr(T_Z3, "determined")
pip.expr(T_JAM, "worried")
pip.bake(t_end=T_END + 1.0)


# two small Pips for scale in the magnifier (each about 1.7 m: 85 px for 3.4 m / 2)
mini1 = A.host(85.0, MAG[0] - 60 + 42, MAG[1] + 80, 1.0, seed=1.1)
mini2 = A.host(85.0, MAG[0] - 60 + 127, MAG[1] + 80, -1.0, seed=2.2)
for _m in (mini1, mini2):
    _m.key(-1.0, POSES["stand"]); _m.expr(-1.0, "surprised"); _m.bake(t_end=T_END + 1.0)


def scroll(ctx, t, a):
    sa = a * vis(t, T0 + 0.3, T_Z2 - 0.1, 0.5, 0.5)
    if sa <= 0.003:
        return
    x, y, w, h = SCROLL
    paper = kit.hx("#E9DFC4")
    ctx.c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w, h), 14, 14, kit.paint(paper, sa))
    for yy in (y, y + h):                                  # the rollers
        ctx.c.drawRoundRect(skia.Rect.MakeXYWH(x - 26, yy - 16, w + 52, 32), 16, 16, kit.paint(kit.hx("#8A5A34"), sa))
    ink = kit.hx("#1C1A16")
    A.fm(ctx, "355/113", x + w / 2, y + h / 2 + 40, 150, ink, sa)
    A.text(ctx, "the close ratio", x + w / 2, y + h - 60, 44, kit.hx("#8C2F1E"), sa * appear(t, T_RATIO - 0.6, 0.4), "c",
           "serif_mi")
    A.name_card(ctx, "Zu Chongzhi, China", "about 1,500 years ago", 520, 480, t, T_CHINA - 0.6, T_Z2 - 0.2, Wd.ORANGE, a)


def earth(ctx, t, a):
    ea = a * vis(t, T_Z2 - 0.4, T_Z3 - 0.4, 0.5, 0.5)
    if ea <= 0.003:
        return
    c = ctx.c
    sh = skia.GradientShader.MakeRadial((EX - 80, EY - 90), ER * 1.2, [skia.Color4f(*kit.hx("#3C8FD6"), ea),
                                                                      skia.Color4f(*kit.hx("#163D73"), ea)])
    c.drawCircle(EX, EY, ER, skia.Paint(AntiAlias=True, Shader=sh))
    for (dx, dy, rx, ry) in ((-90, -60, 110, 70), (80, 40, 90, 120), (-40, 140, 70, 40), (150, -150, 60, 40)):
        c.drawOval(skia.Rect.MakeXYWH(EX + dx - rx, EY + dy - ry, 2 * rx, 2 * ry), kit.paint(kit.hx("#3FA36B"), 0.85 * ea))
    # the fence with pi: all the way round
    u = smooth(clamp((t - (T_FENCE - 0.2)) / 1.4))
    R = ER + 26
    pth = skia.Path(); pth.addArc(skia.Rect.MakeXYWH(EX - R, EY - R, 2 * R, 2 * R), -90, 360 * u - 0.01)
    Wd.stroke(ctx, pth, CREAM, ea, 5)
    A.text(ctx, "with π: 40,030 km", EX, EY - R - 30, 38, CREAM, ea * appear(t, T_EARTH, 0.4), "c", "disp_sb")
    # with 355/113: a little longer, so it overlaps at the join
    v = smooth(clamp((t - (T_INSTEAD - 0.3)) / 1.4))
    if v > 0:
        R2 = ER + 46
        pth2 = skia.Path(); pth2.addArc(skia.Rect.MakeXYWH(EX - R2, EY - R2, 2 * R2, 2 * R2), -90, 366 * v)
        Wd.stroke(ctx, pth2, YEL, ea, 5)
        A.text(ctx, "with 355/113", EX + R2 + 20, EY + 40, 36, YEL, ea * appear(t, T_INSTEAD, 0.4), "l", "disp_sb")
    # the magnifier at the join: the π fence ends at the post; the 355/113 fence runs 3.4 m past it
    ma = ea * appear(t, T_METRES - 0.9, 0.4)
    if ma > 0.003:
        jx, jy = EX, EY - ER - 36
        mx, my, mr = MAG
        c.drawLine(jx + 12, jy - 6, mx - mr * 0.85, my + mr * 0.5, kit.paint(CREAM, 0.5 * ma, 2))
        c.drawCircle(jx, jy, 16, kit.paint(CREAM, ma, 3))
        c.drawCircle(mx, my, mr, kit.paint(INK0, 0.94 * ma))
        c.save(); c.clipPath(skia.Path().addCircle(mx, my, mr - 2), skia.ClipOp.kIntersect, True)
        gy = my + 80
        c.drawLine(mx - 200, gy, mx + 200, gy, kit.paint(kit.hx("#3FA36B"), ma, 4))
        x0, x1 = mx - 60, mx + 110                         # the post, and 3.4 m on (two Pips of 85 px)
        c.drawLine(x0, gy, x0, gy - 120, kit.paint(WHITE, ma, 6))
        c.drawLine(mx - 200, gy - 95, x0, gy - 95, kit.paint(CREAM, ma, 6))          # with pi: ends at the post
        c.drawLine(mx - 200, gy - 60, x1, gy - 60, kit.paint(YEL, ma, 6))            # with 355/113: too long
        c.drawLine(x1, gy - 72, x1, gy - 48, kit.paint(YEL, ma, 6))
        c.restore()
        A.draw_pip(ctx, mini1, t, ma); A.draw_pip(ctx, mini2, t, ma)
        c.drawLine(x0, gy + 22, x1, gy + 22, kit.paint(BAD, ma, 4))
        for xx in (x0, x1):
            c.drawLine(xx, gy + 10, xx, gy + 34, kit.paint(BAD, ma, 4))
        sc, al = kit.pop(t, T_METRES - 0.3)
        A.text(ctx, "3.4 m too long", mx, my - mr - 26, 46 * sc, BAD, ma * al, "c", "black")
        A.text(ctx, "out of 40,030 km: about two Pips", mx, my + mr + 46, 32, CREAM, ma, "c", "disp_sb")


def jam(ctx, t, a):
    ja = a * appear(t, T_Z3 - 0.5, 0.5)
    if ja <= 0.003:
        return
    k = 1 if t > CRANKS[0] + 0.15 else 0
    frac = Wd.NEXT_BETTER if k else (355, 113)
    roll = clamp((t - CRANKS[0]) / 0.25) if k else 1.0
    jm = appear(t, T_JAM - 0.2, 0.2)
    shake = 4.0 * math.sin(47 * t) * vis(t, T_JAM - 0.25, T_JAM + 0.8, 0.05, 0.3)
    Wd.machine(ctx, t, ja, frac, roll, Wd.crank_angle(t, CRANKS), spin=(T_Z3 < t < T_JAM), shake=shake, jam=jm)
    # the board: 355/113 and the first fraction that beats it
    bx, by = 1070.0, 300.0
    A.card(ctx, bx - 40, by - 70, 760, 430, ja, DIM, INK0, 20, 3)
    A.text(ctx, "how far from π", bx + 340, by - 20, 34, DIM, ja, "c", "disp_sb")
    A.text(ctx, "355/113", bx + 10, by + 70, 40, WHITE, ja, "l", "lmb")
    A.text(ctx, "0.000000267", bx + 300, by + 70, 46, CREAM, ja, "l", "mono_sb")
    if k:
        ra = ja * appear(t, CRANKS[0] + 0.2, 0.3)
        A.text(ctx, "52163/16604", bx + 10, by + 160, 40, WHITE, ra, "l", "lmb")
        A.text(ctx, "0.000000266", bx + 300, by + 160, 46, GOOD, ra, "l", "mono_sb")
        A.text(ctx, "only a hair closer", bx + 340, by + 230, 34, GOOD, ra, "c", "disp_sb")
    if t > T_THOUSAND - 0.4:
        A.pop_chip(ctx, "bottom number: 16,604", bx + 340, by + 320, 42, t, T_THOUSAND - 0.4, WHITE, YEL, ja)


def draw_CLOSE(ctx, t):
    a = vis(t, T0 - 0.5, T_END, 0.5, 0.5)
    scroll(ctx, t, a)
    earth(ctx, t, a)
    jam(ctx, t, a)
    A.draw_pip(ctx, pip, t, a)
