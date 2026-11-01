"""Style test for "What Is Calculus, Really?": the Dusk Railway world, the freeze, and Pip on rig v3.

Part 1 (0-11 s) is the first beats of Act 1 without narration:
  - an EMU passes behind Pip with real motion blur and catenary sparks;
  - time freezes: the world desaturates and every world clock stops, but Pip keeps moving;
  - Pip walks to the speedometer and taps the glass; "0 m / 0 s" appears.
Part 2 (11-20 s) puts rig v2 and rig v3 side by side, walking in place. Each foot's path is traced relative to
the hip, so the difference in the gait is visible as a shape.

Render a preview first:
  .venv/bin/python -m mograph.render --film projects/calculus_what_is/style_test.py --scale 0.5 \
      --out renders/calculus_what_is_v1/style_test_preview_540p.mp4
"""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src"))
import skia

from mograph import typo
from mograph.ease import clamp, lerp, smooth, smoother, out_back, out_cubic
from mograph.stickrig3 import Actor3, POSES
from mograph import stickrig as R2

typo.FONT_FILES.update({
    "disp_l": "/usr/share/fonts/opentype/inter/InterDisplay-Light.otf",
    "disp_m": "/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf",
    "serif_i": "/usr/share/fonts/truetype/ibm-plex/IBMPlexSerif-Italic.ttf",
})


def hx(h):
    return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))


NAVY_T, NAVY, NAVY_D = hx("#0E1A2C"), hx("#16243A"), hx("#0B1422")
CREAM, TEAL, GREEN, YELLOW, CORAL, SLATE = hx("#F7F3E8"), hx("#18A6A6"), hx("#56B881"), hx("#F4C542"), hx("#EF6A67"), hx("#5B6B82")
PIP = hx("#FF9E69")
COACH = hx("#1C2A44")
W, H = 1920.0, 1080.0

T_FREEZE = 3.3
PART2 = 12.2
END = 21.2
TRAIN_V = 520.0              # px/s (mid-ground)
RAIL_Y, ROOF_Y, WIRE_Y = 700.0, 336.0, 268.0
GROUND = 935.0
PIP_H = 232.0


def paint(rgb, a=1.0, stroke=None, blur=0.0):
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f(rgb[0], rgb[1], rgb[2], clamp(a)))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke)
        p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def world_t(t):
    """World clocks stop at the freeze; Pip's clock does not."""
    return min(t, T_FREEZE)


def freeze_amt(t):
    return smoother(clamp((t - T_FREEZE) / 0.45))


def speed_kmh(t):
    """The needle: 30 km/h at the start of the shot, 72 at the freeze (the train is pulling out)."""
    return 30.0 + 42.0 * smoother(clamp(world_t(t) / T_FREEZE))


_XF = [285.0]
for _i in range(1, int(T_FREEZE * 240) + 2):          # train position = integral of its speed (px/s = 520 at 72 km/h)
    _XF.append(_XF[-1] + TRAIN_V * speed_kmh((_i - 0.5) / 240.0) / 72.0 / 240.0)


def train_front(t):
    f = clamp(world_t(t), 0.0, T_FREEZE) * 240.0
    i = int(min(f, len(_XF) - 2))
    return _XF[i] + (_XF[i + 1] - _XF[i]) * (f - i)


PASS_T = next(i / 240.0 for i, x in enumerate(_XF) if x >= 900.0)


# ------------------------------------------------------------------ Pip (rig v3)
pip = Actor3(H=PIP_H, x=900.0, ground=GROUND, face=-1.0, color=PIP, cap=True)
pip.key(0.0, POSES["stand"])
pip.look(0.0, PASS_T + 0.1, lambda t: (train_front(t) + 40, 520.0))   # follows the cab in
pip.turn(PASS_T - 0.05, 1.0)
pip.look(PASS_T + 0.1, T_FREEZE + 0.15, lambda t: (train_front(t) + 40, 520.0))
pip.key(T_FREEZE + 0.35, POSES["stand"])
pip.look(T_FREEZE + 0.35, T_FREEZE + 1.15, (1040.0, 250.0))           # the sparks hanging in the air
pip.key(T_FREEZE + 0.9, POSES["look_up"], hold=0.4)
DIAL0, DIAL1 = (1500.0, 250.0), (1532.0, 640.0)
pip.look(T_FREEZE + 1.3, 11.4, lambda t: dial_center(t))
t_arrive = pip.walk(4.45, 1440.0, pace="walk")
pip.key(t_arrive + 0.35, POSES["stand"])
TAP_T = t_arrive + 0.55
pip.key(TAP_T + 0.25, POSES["tap"], hold=0.55)
pip.grip(TAP_T, TAP_T + 0.8, "N", (1480.0, 700.0), fade=0.28)
pip.key(TAP_T + 1.35, POSES["stand"])
SHRUG_T = TAP_T + 1.9
pip.key(SHRUG_T, POSES["shrug"], hold=0.6)
pip.add(SHRUG_T - 0.2, SHRUG_T + 0.9, lambda t: {"head": 6 * math.sin(clamp((t - SHRUG_T + 0.2) / 1.1) * math.pi)})
pip.key(SHRUG_T + 1.2, POSES["stand"])
pip.bake(t_end=PART2 + 0.5)


def dial_center(t):
    u = smoother(clamp((t - (T_FREEZE + 1.15)) / 1.1))
    return (lerp(DIAL0[0], DIAL1[0], u), lerp(DIAL0[1], DIAL1[1], u))


# ------------------------------------------------------------------ comparison walkers (part 2)
CMP_H = 300.0
SLOW = 0.6
v2 = R2.Actor("v2", PIP, H=CMP_H, gy=520.0, x=0.0)
v2.key(0.0, R2.STAND)
v2.walk(0.2, 30.0, 1.33 * CMP_H * 29.8, style="brisk")
v3 = Actor3(H=CMP_H, x=0.0, ground=990.0, face=1.0, color=PIP, cap=True)
v3.key(0.0, POSES["stand"])
v3.walk(0.2, 1.33 * CMP_H * 29.8, pace="walk")
v3.bake(t_end=32.0)


# ------------------------------------------------------------------ world drawing
STARS = [(random.Random(i).random() * W, random.Random(i + 999).random() * 520, 0.5 + random.Random(i + 77).random() * 1.4,
          random.Random(i + 5).random()) for i in range(170)]


def draw_sky(c):
    sh = skia.GradientShader.MakeLinear([(0, 0), (0, 760)], [skia.Color4f(*NAVY_T, 1), skia.Color4f(*NAVY, 1)])
    c.drawRect(skia.Rect(0, 0, W, 760), skia.Paint(Shader=sh))
    glow = skia.GradientShader.MakeLinear([(0, 560), (0, 720)], [skia.Color4f(*TEAL, 0.0), skia.Color4f(*TEAL, 0.13)])
    c.drawRect(skia.Rect(0, 560, W, 720), skia.Paint(Shader=glow))
    for x, y, r, b in STARS:
        c.drawCircle(x, y, r, paint(CREAM, 0.15 + 0.5 * b * (1 - y / 600)))


def draw_catenary(c, t):
    xs = [130 + 560 * i for i in range(5)]
    for x in xs:
        c.drawLine(x, 150, x, RAIL_Y - 4, paint(CREAM, 0.28, 5))
        c.drawLine(x, 196, x + 80, 196, paint(CREAM, 0.25, 3))
        c.drawLine(x, 196, x + 80, WIRE_Y, paint(CREAM, 0.2, 2))
    c.drawLine(0, WIRE_Y, W, WIRE_Y, paint(CREAM, 0.45, 2))          # contact wire
    msg = skia.Path()
    msg.moveTo(0, 196)
    for a, b in zip(xs[:-1], xs[1:]):
        msg.quadTo((a + b) / 2, 246, b, 196)
    c.drawPath(msg, paint(CREAM, 0.30, 1.6))
    for a, b in zip(xs[:-1], xs[1:]):                                   # droppers
        for k in range(1, 6):
            x = a + (b - a) * k / 6
            uu = k / 6
            y = 196 + 4 * 25 * uu * (1 - uu)
            c.drawLine(x, y, x, WIRE_Y, paint(CREAM, 0.18, 1.0))


def coach(c, x0, x1, cab_right):
    body = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, ROOF_Y, x1, RAIL_Y - 26), 18, 18)
    if cab_right:
        p = skia.Path()
        p.moveTo(x0 + 14, ROOF_Y); p.lineTo(x1 - 120, ROOF_Y)
        p.quadTo(x1 - 30, ROOF_Y + 8, x1 - 8, ROOF_Y + 110)
        p.lineTo(x1, RAIL_Y - 50); p.quadTo(x1, RAIL_Y - 26, x1 - 26, RAIL_Y - 26)
        p.lineTo(x0 + 14, RAIL_Y - 26); p.lineTo(x0, RAIL_Y - 40); p.lineTo(x0, ROOF_Y + 14); p.close()
        c.drawPath(p, paint(COACH)); c.drawPath(p, paint(CREAM, 0.75, 2.5))
        win = skia.Path()
        win.moveTo(x1 - 175, ROOF_Y + 40); win.lineTo(x1 - 70, ROOF_Y + 40); win.lineTo(x1 - 26, ROOF_Y + 140)
        win.lineTo(x1 - 175, ROOF_Y + 140); win.close()
        c.drawPath(win, paint(YELLOW, 0.22)); c.drawPath(win, paint(CREAM, 0.6, 2))
    else:
        c.drawRRect(body, paint(COACH)); c.drawRRect(body, paint(CREAM, 0.75, 2.5))
    # windows, doors, stripe
    n = 10
    for k in range(n):
        wx = x0 + 70 + k * (x1 - x0 - 240) / (n - 1)
        if cab_right and wx > x1 - 230:
            continue
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(wx, ROOF_Y + 60, 78, 74), 9, 9)
        c.drawRRect(r, paint(YELLOW, 0.20)); c.drawRRect(r, paint(CREAM, 0.45, 1.6))
    for dx in (0.28, 0.72):
        dxp = x0 + (x1 - x0) * dx
        c.drawRect(skia.Rect.MakeXYWH(dxp - 26, ROOF_Y + 30, 52, RAIL_Y - 26 - ROOF_Y - 34), paint(CREAM, 0.35, 1.6))
    c.drawLine(x0 + 8, ROOF_Y + 205, x1 - (30 if cab_right else 8), ROOF_Y + 205, paint(TEAL, 0.9, 7))
    for bx in (x0 + 120, x1 - 150):                                     # bogies
        for wx in (bx - 34, bx + 34):
            c.drawCircle(wx, RAIL_Y - 18, 16, paint(NAVY_D)); c.drawCircle(wx, RAIL_Y - 18, 16, paint(CREAM, 0.6, 2))


def draw_train(c, ctx, t):
    xf = train_front(t)
    L, gap = 1250.0, 18.0
    for i in range(3):
        x1 = xf - i * (L + gap)
        coach(c, x1 - L, x1, i == 0)
    # pantograph on the leading coach
    px = xf - 520
    c.drawLine(px - 40, ROOF_Y, px, WIRE_Y + 6, paint(CREAM, 0.8, 3))
    c.drawLine(px + 40, ROOF_Y, px, WIRE_Y + 6, paint(CREAM, 0.8, 3))
    c.drawLine(px - 34, WIRE_Y + 4, px + 34, WIRE_Y + 4, paint(CREAM, 0.9, 4))
    # headlight
    hl = (xf - 8, ROOF_Y + 240)
    c.drawCircle(*hl, 9, paint(CREAM, 1.0))
    ctx.g.drawCircle(*hl, 26, paint(YELLOW, 0.9))
    return px


def draw_sparks(c, ctx, t, px_now):
    tw = world_t(t)
    for k in range(int(tw / 0.045) - 14, int(tw / 0.045) + 1):
        t_b = k * 0.045
        age = tw - t_b
        if age < 0 or age > 0.6 or t_b < 0.2:
            continue
        rnd = random.Random(k * 7919)
        x0 = train_front(t_b) - 520 + rnd.uniform(-10, 10)
        vx, vy = rnd.uniform(-160, 40) - 60, rnd.uniform(-220, -40)
        x = x0 + vx * age
        y = WIRE_Y + vy * age + 0.5 * 900 * age * age
        a = (1 - age / 0.6)
        c.drawCircle(x, y, 2.4, paint(YELLOW, a))
        ctx.g.drawCircle(x, y, 6, paint(YELLOW, 0.7 * a))


def draw_platform(c):
    sh = skia.GradientShader.MakeLinear([(0, 760), (0, H)], [skia.Color4f(*hx("#1B2B44"), 1), skia.Color4f(*NAVY_D, 1)])
    c.drawRect(skia.Rect(0, 760, W, H), skia.Paint(Shader=sh))
    c.drawLine(0, 760, W, 760, paint(CREAM, 0.7, 3))
    c.drawLine(0, 776, W, 776, paint(YELLOW, 0.85, 6))                 # platform-edge safety line
    for k in range(-6, 26):                                            # paving joints in perspective
        x = 80 * k
        c.drawLine(x, 790, x * 1.25 - 240, H, paint(CREAM, 0.05, 1.2))
    for y in (840, 905, 990):
        c.drawLine(0, y, W, y, paint(CREAM, 0.04, 1.2))
    c.drawOval(skia.Rect.MakeLTRB(200, GROUND - 26, 1760, GROUND + 30), paint(CREAM, 0.035, blur=30))


def draw_rails(c):
    c.drawLine(0, RAIL_Y, W, RAIL_Y, paint(CREAM, 0.55, 3))
    c.drawLine(0, RAIL_Y + 12, W, RAIL_Y + 12, paint(CREAM, 0.35, 2))
    for k in range(0, 40):
        x = k * 52
        c.drawLine(x, RAIL_Y + 4, x + 16, RAIL_Y + 16, paint(CREAM, 0.12, 4))


def draw_km_post(c):
    x, y = 360.0, 760.0
    c.drawLine(x, y, x, y - 120, paint(CREAM, 0.8, 5))
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 34, y - 180, 68, 64), 8, 8)
    c.drawRRect(r, paint(CREAM, 0.95))
    typo.draw_text(_CtxProxy(c), "12", x, y - 133, "disp_b", 36, NAVY, 1.0, "c", reg=False)


class _CtxProxy:
    """typo.draw_text wants a ctx with .c and .g; this one draws into a given canvas (no glow)."""

    def __init__(self, c, g=None):
        self.c, self.g = c, (g if g is not None else c)

    def reg(self, *a, **k):
        pass


def draw_dial(ctx, t):
    a_in = smoother(clamp((t - 0.8) / 0.5))
    if a_in <= 0:
        return
    c, g = ctx.c, ctx.g
    cx, cy = dial_center(t)
    r = 108.0 * (1.0 - 0.25 * smoother(clamp((t - (T_FREEZE + 1.15)) / 1.1)))
    sz = r / 108.0
    # leader line to the cab window
    xf = train_front(t)
    wx, wy = xf - 110, ROOF_Y + 90
    c.drawLine(wx, wy, cx - r * 0.7, cy + r * 0.7, paint(CREAM, 0.35 * a_in * (1 - freeze_amt(t) * 0.5), 1.6))
    c.drawCircle(cx, cy, r + 6, paint(NAVY_D, 0.92 * a_in))
    c.drawCircle(cx, cy, r, paint(CREAM, 0.9 * a_in, 3))
    a0, a1 = math.radians(140), math.radians(400)
    for k in range(0, 13):
        an = a0 + (a1 - a0) * k / 12
        r_in = r - (22 if k % 3 == 0 else 13) * sz
        c.drawLine(cx + r_in * math.cos(an), cy + r_in * math.sin(an), cx + (r - 6) * math.cos(an), cy + (r - 6) * math.sin(an),
                   paint(CREAM, 0.85 * a_in, 3 if k % 3 == 0 else 2))
    arc = skia.Path()
    arc.addArc(skia.Rect(cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14), math.degrees(a0), math.degrees(a1 - a0))
    c.drawPath(arc, paint(TEAL, 0.35 * a_in, 6))
    # needle: speed rises to 72 by the freeze (0-120 scale)
    sp = speed_kmh(t) + 0.8 * math.sin(world_t(t) * 9.0) * (1 - freeze_amt(t))
    an = a0 + (a1 - a0) * sp / 120.0
    tip = (cx + (r - 26 * sz) * math.cos(an), cy + (r - 26 * sz) * math.sin(an))
    c.drawLine(cx, cy, *tip, paint(YELLOW, a_in, 6))
    g.drawLine(cx, cy, *tip, paint(YELLOW, 0.7 * a_in, 8))
    c.drawCircle(cx, cy, 12, paint(CREAM, a_in))
    typo.draw_text(ctx, f"{sp:0.0f}", cx, cy + 52 * sz, "disp_b", 38 * sz, YELLOW, a_in, "c", glow=0.5, reg=False)
    typo.draw_text(ctx, "km/h", cx, cy + 76 * sz, "disp_m", 19 * sz, CREAM, 0.7 * a_in, "c", reg=False)
    # freeze ripple from the hub
    for k, d in enumerate((0.0, 0.18)):
        u = clamp((t - T_FREEZE - d) / 1.1)
        if 0 < u < 1:
            rr = 20 + 900 * out_cubic(u)
            c.drawCircle(cx, cy, rr, paint(YELLOW, 0.55 * (1 - u), 3))
            g.drawCircle(cx, cy, rr, paint(YELLOW, 0.35 * (1 - u), 6))
    # tap ripple on the glass
    u = clamp((t - (TAP_T + 0.45)) / 0.7)
    if 0 < u < 1:
        c.drawCircle(1480.0, 700.0, 8 + 50 * out_cubic(u), paint(CREAM, 0.8 * (1 - u), 2.5))


def draw_equation(ctx, t):
    t0 = TAP_T + 0.55
    a = smoother(clamp((t - t0) / 0.35)) * (1 - smoother(clamp((t - (PART2 - 0.6)) / 0.4)))
    if a <= 0:
        return
    rise = 14 * (1 - out_cubic(clamp((t - t0) / 0.45)))
    b = smoother(clamp((t - t0 - 0.7) / 0.35)) * a
    x, y = 1020.0, 112.0 + rise
    plate = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 300, y - 78, x + 300, y + 22 + 74 * b), 22, 22)
    ctx.c.drawRRect(plate, paint(NAVY_D, 0.78 * a))
    ctx.c.drawRRect(plate, paint(CREAM, 0.18 * a, 1.5))
    typo.draw_text(ctx, "0 m \u00F7 0 s", x, y, "disp_b", 76, CORAL, a, "c", glow=0.35, reg=False)
    typo.draw_text(ctx, "= 72 ?", x, y + 72, "disp_b", 58, YELLOW, b, "c", glow=0.5, reg=False)


def saturation_filter(s):
    """Colour matrix for saturation s (1 = unchanged, 0 = grey), with a slight cool shift as s drops."""
    lr, lg, lb = 0.2126, 0.7152, 0.0722
    m = [lr * (1 - s) + s, lg * (1 - s), lb * (1 - s), 0, 0,
         lr * (1 - s), lg * (1 - s) + s, lb * (1 - s), 0, 0,
         lr * (1 - s), lg * (1 - s), lb * (1 - s) + s, 0, 0.02 * (1 - s),
         0, 0, 0, 1, 0]
    return skia.ColorFilters.Matrix(m)


# ------------------------------------------------------------------ part 2: gait comparison
def draw_comparison(ctx, t):
    c = ctx.c
    tt = (t - PART2) * SLOW + 4.0                     # skip the start-up, slowed to 0.6x
    a = smoother(clamp((t - PART2) / 0.5)) * (1 - smoother(clamp((t - (END - 0.5)) / 0.5)))
    c.drawRect(skia.Rect(0, 0, W, H), paint(NAVY_D, a))
    if a <= 0.01:
        return
    typo.draw_text(ctx, "SAME FIGURE, NEW MOTION", 96, 120, "disp_l", 40, CREAM, 0.9 * a, tracking=3.0, reg=False)
    typo.draw_text(ctx, "foot paths traced against the hip, 0.6× speed", 96, 168, "disp_m", 26, SLATE, a, reg=False)
    lanes = [("rig v2", "sine-arc foot path, no feet", 520.0, "v2"),
             ("rig v3", "measured gait curves, heel–toe roll, locked feet", 990.0, "v3")]
    for name, sub, gy, which in lanes:
        cx = 620.0
        c.drawLine(160, gy, 1120, gy, paint(CREAM, 0.35 * a, 2))
        typo.draw_text(ctx, name, 1220, gy - 170, "disp_b", 52, YELLOW if which == "v3" else CREAM, a, reg=False)
        typo.draw_text(ctx, sub, 1220, gy - 124, "disp_m", 28, CREAM, 0.75 * a, reg=False)
        if which == "v2":
            J = v2.joints(tt)
            px = J["pelvis"][0]
            trail = [v2.joints(tt - k / 60.0) for k in range(0, 66)]
            pts = [(cx + (Jk["footN"][0] - Jk["pelvis"][0]), Jk["footN"][1]) for Jk in trail]
            c.save(); c.translate(cx - px, 0)
            v2.draw(c, tt, alpha=a)
            c.restore()
        else:
            J = v3.joints(tt)
            px = J["pelvis"][0]
            trail = [v3.joints(tt - k / 60.0) for k in range(0, 66)]
            pts = [(cx + (Jk["legs"]["N"][1][0] - Jk["pelvis"][0]), Jk["legs"]["N"][1][1]) for Jk in trail]
            c.save(); c.translate(cx - px, 0)
            v3.draw(c, tt, alpha=a)
            c.restore()
        path = skia.Path()
        path.moveTo(*pts[0])
        for p in pts[1:]:
            path.lineTo(*p)
        c.drawPath(path, paint(TEAL, 0.9 * a, 4))
        ctx.g.drawPath(path, paint(TEAL, 0.5 * a, 5))
        c.drawCircle(*pts[0], 8, paint(YELLOW, a))


# ------------------------------------------------------------------ the film
class Film:
    fps = 30
    duration = END

    def __init__(self, scale=1.0):
        self.scale = scale

    def blur_samples(self, t):
        return [(-1 / 90, 0.14), (-1 / 180, 0.2), (0.0, 0.32), (1 / 180, 0.2), (1 / 90, 0.14)]

    def bloom(self, t):
        return (0.32, 0.24)

    def post_params(self, t):
        return dict(grain=0.012, chroma=0.3, vignette=0.8)

    def draw(self, ctx, t):
        c = ctx.c
        if t < PART2 + 0.6:
            fz = freeze_amt(t)
            # camera: slow drift, a push-in after the freeze
            push = 1.0 + 0.06 * smoother(clamp((t - (T_FREEZE + 1.2)) / 4.0))
            ox = 6 * math.sin(t * 0.37) - 160 * smoother(clamp((t - (T_FREEZE + 1.2)) / 4.0))
            oy = 4 * math.sin(t * 0.29 + 1)
            c.save(); ctx.g.save()
            for cv in (c, ctx.g):
                cv.translate(W / 2 + ox, H / 2 + oy); cv.scale(push, push); cv.translate(-W / 2, -H / 2)
            # world layer (desaturates at the freeze)
            lp = skia.Paint(ColorFilter=saturation_filter(1 - 0.85 * fz))
            c.saveLayer(None, lp)
            draw_sky(c)
            draw_catenary(c, t)
            draw_rails(c)
            px = draw_train(c, ctx, t)
            draw_sparks(c, ctx, t, px)
            draw_platform(c)
            draw_km_post(c)
            c.restore()
            if fz > 0:                                    # a cool hush over the frozen world
                c.drawRect(skia.Rect(-200, -200, W + 200, H + 200), paint(hx("#06101F"), 0.30 * fz))
            draw_dial(ctx, t)
            pip.draw(c, t)
            draw_equation(ctx, t)
            c.restore(); ctx.g.restore()
            fade_in = 1 - smoother(clamp(t / 0.45))
            if fade_in > 0:
                c.drawRect(skia.Rect(0, 0, W, H), paint((0, 0, 0), fade_in))
            # title tag
            ta = smoother(clamp((t - 0.6) / 0.4)) * (1 - smoother(clamp((t - 2.6) / 0.4)))
            typo.draw_text(ctx, "STYLE TEST · DUSK RAILWAY · RIG V3", 64, 1030, "disp_m", 24, CREAM, 0.7 * ta,
                           tracking=2.5, reg=False)
        if t >= PART2 - 0.1:
            draw_comparison(ctx, t)
