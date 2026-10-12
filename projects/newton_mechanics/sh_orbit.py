"""ORBIT shots: THROW (harder and harder, flat floor, the Earth curves 5 m in 8 km, 8 km/s), ORBIT (falling the
whole time, at right angles, the Space Station), ISS_IN (astronauts float: falling together)."""
import math
import numpy as np
import skia
from film_base import *
import nl, kit
from nl import paint, text, CHALK, GREY, DIMG, PIP, NOVA, VEL, ACC, FORCE, GOLD
import mograph.stickrig as R
from mograph.stickrig import Actor, P


def cam(c, cx, cy, z):
    c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-cx, -cy)


# =================================================================================================================
# THROW
GY = 900.0
TW0, TW1, TTOP = 120.0, 330.0, 420.0              # tower
PPM_T = 60.0
H_T = (GY - TTOP) / PPM_T                          # 8 m
TF_T = math.sqrt(2 * H_T / G_ACC)
REL = (TW1 + 26.0, TTOP - 140.0)                   # release point (Pip's hand height)
THROWS = [(C("harder"), 3.0), (C("faster"), 7.4), (C("faster2"), 13.3), (C("flat") - 0.1, 30.0)]
H_REL = (GY - REL[1]) / PPM_T
TF_R = math.sqrt(2 * H_REL / G_ACC)

tp = Actor("pip", PIP, H=150, gy=TTOP, x=TW1 - 40)
tp.key(0.0, R.HOLD_FRONT, x=TW1 - 40)
for k, (tt, v) in enumerate(THROWS):
    wind = P(hNx=-0.20, hNy=0.10, hFx=0.18, hFy=0.16, lean=-0.08, head=0.0, fNx=0.10, fFx=-0.14, idle=0.2)
    rel = P(hNx=0.33, hNy=0.02, hFx=-0.10, hFy=0.24, lean=0.22, head=0.10, fNx=0.12, fFx=-0.16, idle=0.3)
    tp.key(tt - 0.32, wind, ease=R.SOFT, hold=0.08)
    tp.key(tt + 0.02, rel, ease=R.SNAP, hold=0.35)
    tp.key(tt + 0.8, R.HOLD_FRONT, hold=0.2)
tp.look(C("goback"), C("notflat"), lambda t: throw_ball(t))


def throw_ball(t):
    """position of the most recent ball in flight (or in hand)."""
    cur = None
    for tt, v in THROWS:
        if t >= tt:
            cur = (tt, v)
    if cur is None:
        h = tp.joints(t, nolook=True)["handN"]
        return (h[0] + 4, h[1] - 8)
    tt, v = cur
    tau = clamp(t - tt, 0, TF_R)
    return (REL[0] + v * tau * PPM_T, REL[1] + 0.5 * G_ACC * tau * tau * PPM_T)


def throw_cam(t):
    keys = [(0.0, (900.0, 600.0, 1.0)), (C("flat") - 0.3, (900.0, 600.0, 1.0)), (C("flat") + 1.2, (1500.0, 640.0, 0.55)),
            (C("notflat") + 0.3, (1500.0, 640.0, 0.55)), (C("notflat") + 1.6, (1600.0, 900.0, 0.45))]
    return kfv(t, keys, in_out_cubic)


def ground_R(t):
    """radius of the ground arc (px): flat until 'isn't flat', then visibly curved (exaggerated)."""
    u = smooth(clamp((t - C("notflat")) / 1.4))
    return lerp(2.0e6, 4200.0, u ** 0.4) if u > 0 else 2.0e6


def draw_ground(c, t, x0=-1800.0, x1=5200.0, base=(TW0, GY)):
    Rg = ground_R(t)
    cx, cy = base[0], base[1] + Rg
    pts = []
    for k in range(121):
        x = x0 + (x1 - x0) * k / 120
        dx = x - cx
        if abs(dx) >= Rg:
            continue
        y = cy - math.sqrt(Rg * Rg - dx * dx)
        pts.append((x, y))
    pth = skia.Path(); pth.moveTo(*pts[0])
    for p in pts[1:]:
        pth.lineTo(*p)
    fill = skia.Path(pth); fill.lineTo(pts[-1][0], cy + 3000); fill.lineTo(pts[0][0], cy + 3000); fill.close()
    c.drawPath(fill, paint(nl.BG_FLOOR, 0.9))
    c.drawPath(pth, paint(CHALK, 0.65, 3.0 / 0.6))
    return Rg


def draw_THROW(ctx, t):
    c = ctx.c
    cx, cy, z = throw_cam(t)
    dg = vis(t, C("imagine") - 0.3, 1e9, 0.5, 0.3)
    if dg >= 0.999:
        draw_curve_step(c, t, 1.0)
        return
    if dg > 0.001:
        c.saveLayerAlpha(None, int(255 * (1 - dg)))
    c.save(); cam(c, cx, cy, z)
    Rg = draw_ground(c, t)
    nl.ledge(c, TW0, TW1, TTOP, bottom=GY + 40)
    # trajectories (kept as dotted traces)
    for tt, v in THROWS:
        if t < tt:
            continue
        tau_end = clamp(t - tt, 0, TF_R)
        k = 0.0
        while k <= tau_end:
            x, y = REL[0] + v * k * PPM_T, REL[1] + 0.5 * G_ACC * k * k * PPM_T
            c.drawCircle(x, y, 4.0 / z ** 0.5, paint(kit.BALL_B, 0.55))
            k += 0.06
        kit.ring(c, REL[0] + v * TF_R * PPM_T, GY, t, tt + TF_R, rgb=kit.BALL_B, r1=60 / z)
    tp.draw(c, t)
    p = throw_ball(t)
    kit.lettered_ball(c, p[0], p[1], 12, "", kit.BALL_B)
    lab = vis(t, C("flat") - 0.1, C("notflat") + 0.2, 0.3, 0.4)
    if lab > 0:
        text(c, "flat floor: it always lands", 1500, GY + 110, "sans_sb", 34 / z, CHALK, lab, "c")
    # the Earth isn't flat: 8 km across, 5 m down (exaggerated)
    ex = vis(t, C("over8") - 0.2, C("firstsec") + 0.2, 0.3, 0.4)
    if ex > 0 and Rg < 1e5:
        bx, by = TW0, GY
        L = 2600.0
        drop = Rg - math.sqrt(Rg * Rg - L * L)
        g = clamp((t - C("over8")) / 0.8)
        kit.dashed(c, [(bx, by), (bx + L * g, by)], CHALK, ex, 3 / z)
        kit.dim_h(c, by - 60, bx, bx + L, "8 km", VEL, ex, -1, 40 / z, g, 20)
        if t > C("curves"):
            g2 = clamp((t - C("curves")) / 0.7)
            kit.dim_v(c, bx + L + 30, by, by + drop, "5 m", ACC, ex, 1, 40 / z, g2, 20)
            text(c, "(heights exaggerated)", bx + L / 2, by + 260, "sans_m", 28 / z, GREY, ex * g2, "c")
    c.restore()
    if dg > 0.001:
        c.restore()
    # first second of falling: about 5 m (screen-space inset)
    fs = vis(t, C("firstsec") - 0.2, C("imagine") - 0.2, 0.3, 0.4)
    if fs > 0:
        x0, y0 = 1450.0, 260.0
        tau = clamp((t - C("firstsec") - 0.3) / 1.6) * 1.0
        yb = y0 + 0.5 * G_ACC * tau * tau * 52
        kit.lettered_ball(c, x0, yb, 16, "", kit.BALL_B, fs)
        kit.dim_v(c, x0 + 70, y0, y0 + 0.5 * G_ACC * 52, "about 5 m", ACC, fs, 1, 34, clamp((t - C("five")) / 0.5))
        kit.stopwatch(c, x0 - 160, y0 + 120, 54, tau, fs, f"{tau:.1f} s", full=1.0)
    # throwing at 8 km/s, no air: diagram on the curved Earth
    if dg > 0:
        draw_curve_step(c, t, dg)


EC2, ER2 = (960.0, 2900.0), 2250.0                 # big Earth arc for the one-second step (screen space)


def draw_curve_step(c, t, a):
    kit.earth(c, EC2[0], EC2[1], ER2, a, rot=0.012 * t, land=True)
    # thin drifting cloud streaks just above the surface (keeps the long hold alive)
    for k, (dr, sp, al) in enumerate(((22.0, 14.0, 0.22), (46.0, -9.0, 0.14))):
        pc = paint(CHALK, al * a, 3); pc.setPathEffect(skia.DashPathEffect.Make([90, 140], t * sp))
        rr = skia.Rect.MakeXYWH(EC2[0] - ER2 - dr, EC2[1] - ER2 - dr, 2 * (ER2 + dr), 2 * (ER2 + dr))
        c.drawArc(rr, 235, 70, False, pc)
    top = (EC2[0] - 520, EC2[1] - math.sqrt(ER2 ** 2 - 520 ** 2))
    # mountain + Pip
    mx, my = top
    nx, ny = (mx - EC2[0]) / ER2, (my - EC2[1]) / ER2
    tx, ty = -ny, nx
    if tx < 0:
        tx, ty = -tx, -ty
    mt = skia.Path(); mt.moveTo(mx - tx * 90, my - ty * 90); mt.lineTo(mx + nx * 120, my + ny * 120); mt.lineTo(mx + tx * 90, my + ty * 90)
    mt.close(); c.drawPath(mt, paint(kit.PROP_FILL, a)); c.drawPath(mt, paint(CHALK, 0.8 * a, 3))
    peak = (mx + nx * 120, my + ny * 120)
    L = 900.0                                       # "8 km" on screen
    sag = L * L / (2 * (ER2 + 120))                 # ground drop below the tangent at distance L
    g = clamp((t - C("kms8")) / 0.4)
    nl.arrow(c, peak[0] + 10, peak[1], peak[0] + 10 + 190 * g, peak[1], VEL, a, 6, 20)
    kit.label(c, "8 km every second", peak[0] + 120, peak[1] - 34, t, C("kms8"), 32, VEL,
              a=a * vis(t, C("kms8"), C("onesec_o7") + 0.2, 0.2, 0.3))
    kit.pill(c, "no air", peak[0] - 40, peak[1] - 110, t, C("noairway"), 28, CHALK, a=a)
    # the one-second step
    if t > C("onesec_o7") - 0.1:
        g1 = smooth(clamp((t - C("onesec_o7")) / 1.0))
        kit.dashed(c, [peak, (peak[0] + L * g1, peak[1])], CHALK, a * 0.8, 3)
        kit.dim_h(c, peak[1] - 70, peak[0], peak[0] + L, "8 km in one second", VEL, a, -1, 30, g1, 14)
        if t > C("falls5"):
            g2 = clamp((t - C("falls5")) / 0.5)
            kit.dim_v(c, peak[0] + L + 24, peak[1], peak[1] + sag, "falls 5 m", FORCE, a, 1, 30, g2, 14)
        if t > C("groundaway"):
            g3 = clamp((t - C("groundaway")) / 0.6)
            # ground under the start vs under the end: both 5 m below the straight line
            gx = peak[0] + L
            dxg = gx - EC2[0]
            gy_end = EC2[1] - math.sqrt(ER2 ** 2 - dxg ** 2)
            kit.dim_v(c, gx - 30, gy_end - sag * 1.0, gy_end, "", ACC, a * g3, -1, 30, g3, 14)
            kit.label(c, "the ground curves 5 m away", peak[0] + L / 2, peak[1] + sag + 120, t, C("groundaway"), 32, ACC, a=a)
        bx = peak[0] + L * g1
        by = peak[1] + sag * smooth(clamp((t - C("falls5")) / 0.8)) if t > C("falls5") else peak[1]
        kit.lettered_ball(c, bx, by, 14, "", kit.BALL_B, a)
    tp_small = 0


# =================================================================================================================
# ORBIT
OC, OR_E, OR_O = (960.0, 560.0), 230.0, 330.0
OMEGA_O = 2 * math.pi / 9.0                        # one lap in 9 s (screen)
T_O0 = C("falling") - 0.5


def orbit_pos(t):
    a = -math.pi / 2 + OMEGA_O * (t - T_O0)
    return (OC[0] + OR_O * math.cos(a), OC[1] + OR_O * math.sin(a)), a


def draw_ORBIT(ctx, t):
    c = ctx.c
    # atmosphere (from "above the air")
    at = appear(t, C("above"), 0.5)
    if at > 0:
        c.drawCircle(OC[0], OC[1], OR_E + 42, paint(VEL, 0.12 * at))
        kit.label(c, "air", OC[0] + OR_E + 26, OC[1] + 8, t, C("above"), 26, VEL, align="l", a=at)
    kit.earth(c, OC[0], OC[1], OR_E, 1.0, rot=0.05 * t)
    # orbit trace
    tr = clamp((t - T_O0) / 9.0)
    rr = skia.Rect.MakeXYWH(OC[0] - OR_O, OC[1] - OR_O, 2 * OR_O, 2 * OR_O)
    c.drawArc(rr, -90, 360 * tr, False, paint(kit.BALL_B, 0.5, 3))
    if t > C("orbit"):
        p_ = paint(GOLD, 0.6 * appear(t, C("orbit"), 0.4), 2); p_.setPathEffect(skia.DashPathEffect.Make([12, 10], 0))
        c.drawCircle(OC[0], OC[1], OR_O, p_)
    (x, y), ang = orbit_pos(t)
    ux, uy = math.cos(ang), math.sin(ang)
    tx, ty = -uy, ux                                    # direction of motion (counter-clockwise on screen)
    # gravity toward the centre, velocity along the tangent
    nl.arrow(c, x, y, x - ux * 110, y - uy * 110, FORCE, 1.0, 6, 18)
    va = appear(t, C("nospeed") - 0.4, 0.4)
    if va > 0:
        nl.arrow(c, x, y, x + tx * 130, y + ty * 130, VEL, va, 6, 18)
        rv = vis(t, C("right") - 0.1, 1e9, 0.3, 0.3)
        if rv > 0:
            s = 22
            pth = skia.Path(); pth.moveTo(x - ux * s, y - uy * s); pth.lineTo(x - ux * s + tx * s, y - uy * s + ty * s)
            pth.lineTo(x + tx * s, y + ty * s)
            c.drawPath(pth, paint(CHALK, rv, 2.5))
    is_iss = appear(t, C("iss"), 0.4)
    if is_iss < 1:
        kit.lettered_ball(c, x, y, 13, "", kit.BALL_B, 1 - is_iss)
    if is_iss > 0:
        kit.iss(c, x, y, 0.42, ang + math.pi / 2, is_iss)
    # labels (screen space, right column)
    X = 1460
    kit.label(c, "falling the whole time", X, 300, t, C("falling"), 36, FORCE, a=vis(t, C("falling"), C("nospeed"), 0.2, 0.4))
    kit.label(c, "never closer to the ground", X, 360, t, C("never"), 32, CHALK, a=vis(t, C("never"), C("nospeed"), 0.2, 0.4))
    kit.pill(c, "ORBIT: falling forever, always missing", 960, 980, t, C("orbit"), 34, GOLD, a=vis(t, C("orbit"), C("above"), 0.2, 0.4))
    kit.label(c, "gravity doesn't speed it up", X, 300, t, C("nospeed"), 34, VEL, a=vis(t, C("nospeed"), C("above"), 0.2, 0.4))
    kit.label(c, "pull at right angles: it only turns", X, 360, t, C("right"), 32, CHALK, a=vis(t, C("right"), C("above"), 0.2, 0.4))
    kit.label(c, "Space Station", X, 300, t, C("iss"), 36, CHALK, a=vis(t, C("iss"), 1e9, 0.2, 0.4))
    kit.label(c, "nearly 8 km every second", X, 360, t, C("issspeed"), 34, VEL, a=vis(t, C("issspeed"), 1e9, 0.2, 0.4))


# =================================================================================================================
# ISS_IN
nv = Actor("nova", NOVA, H=300, gy=900, x=760)


def _float(t):
    out = {}
    for f in R.FIELDS:
        ph = {"fNx": 0.0, "fNy": 0.4, "fFx": 1.3, "fFy": 1.9, "hNx": 2.2, "hNy": 2.7, "hFx": 3.4, "hFy": 3.9,
              "head": 1.0, "lean": 0.6, "curve": 1.6}.get(f, 0.0)
        k = 0.5 - 0.5 * math.cos(2 * math.pi * t / 6.0 + ph)
        out[f] = lerp(R.FLOAT_A[f], R.FLOAT_B[f], k)
    out["x"] = 760 + 26 * math.sin(t * 0.35)
    out["gy"] = 900.0; out["face"] = 1.0; out["idle"] = 0.0; out["tremble"] = 0.0
    out["yoff"] = (150 + 22 * math.sin(t * 0.8)) / 300.0
    out["spin"] = 0.12 * math.sin(t * 0.45)
    return out


nv.clip(0.0, 1e5, _float)
MOD = (240.0, 170.0, 1100.0, 760.0)


def draw_ISS_IN(ctx, t):
    c = ctx.c
    x0, y0, x1, y1 = MOD[0], MOD[1], MOD[0] + MOD[2], MOD[1] + MOD[3]
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 110, 110)
    c.drawRRect(rr, paint(kit.PROP_FILL, 0.65)); c.drawRRect(rr, paint(CHALK, 0.55, 3))
    for i in range(5):
        x = x0 + 120 + i * 215
        c.drawLine(x, y0 + 12, x, y1 - 12, paint(DIMG, 0.35, 2))
    # floating pen
    px, py = 1120 - 18 * (t - 267), 360 + 14 * math.sin(t * 1.1); ang = t * 0.6
    c.drawLine(px - 36 * math.cos(ang), py - 36 * math.sin(ang), px + 36 * math.cos(ang), py + 36 * math.sin(ang),
               paint(GOLD, 0.95, 7))
    kit.label(c, "astronauts float", 790, 140, t, C("float"), 36, CHALK, a=vis(t, C("float"), C("notbecause") + 1.0, 0.2, 0.4))
    J = nv.joints(t)
    # falling together: same pull on station and astronaut
    ft = vis(t, C("falltog") - 0.1, C("feet") + 0.2, 0.3, 0.3)
    if ft > 0:
        nl.arrow(c, x1 - 120, y1 - 40, x1 - 120, y1 + 80, FORCE, ft, 8, 22)
        nl.arrow(c, J["pelvis"][0], J["pelvis"][1] + 10, J["pelvis"][0], J["pelvis"][1] + 110, FORCE, ft, 6, 18)
        kit.label(c, "falling together", 790, 1010, t, C("falltog") + 0.2, 34, FORCE, a=ft)
    nv.draw(c, t, shadow=False)
    # nothing pushing on their feet: a scale reading zero
    sc = vis(t, C("feet") - 0.2, 1e9, 0.3, 0.3)
    if sc > 0:
        fx = (J["footN"][0] + J["footF"][0]) / 2
        nl.chalk_rect(c, fx - 70, y1 - 60, 140, 34, sc, r=6)
        text(c, "0", fx, y1 - 33, "mono", 28, GOLD, sc, "c")
        kit.label(c, "nothing pushing on their feet", 790, 1010, t, C("feet") + 0.1, 32, CHALK, a=sc)
    # inset: 400 km up, gravity still about 90 %
    gi = vis(t, C("km400") - 0.2, C("falltog") - 0.2, 0.3, 0.4)
    if gi > 0:
        cx, cy = 1610.0, 520.0
        kit.earth(c, cx, cy + 120, 160, gi, land=True)
        c.drawCircle(cx, cy + 120, 190, paint(GREY, 0.5 * gi, 2))
        kit.iss(c, cx, cy + 120 - 190, 0.28, 0.0, gi)
        kit.label(c, "400 km up", cx, cy - 120, t, C("km400"), 32, CHALK, a=gi)
        g = clamp((t - C("ninety")) / 0.8)
        bx0, by0 = cx - 140, cy + 360
        c.drawRect(skia.Rect.MakeXYWH(bx0, by0, 280, 30), paint(CHALK, 0.6 * gi, 2))
        c.drawRect(skia.Rect.MakeXYWH(bx0, by0, 280 * 0.9 * g, 30), paint(FORCE, 0.85 * gi))
        kit.label(c, "gravity: about 90 %", cx, by0 + 74, t, C("ninety"), 30, FORCE, a=gi)
        kit.label(c, "not zero gravity", cx, cy - 170, t, C("notbecause") + 0.1, 30, GOLD, a=gi)
