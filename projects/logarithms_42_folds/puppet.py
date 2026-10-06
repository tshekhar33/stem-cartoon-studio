"""Two original paper characters, drawn procedurally with 2-bone IK limbs.

Pleat: a tall folded-paper figure (rounded-rectangle torso with a diagonal crease, round head with a folded flap,
       ink-stroke limbs, paper-disc hands).
Bit:   a short round fan-folded figure with big eyes (audience stand-in).
Pose dict (all optional): x, y (ground point), face (+1/-1), lean (deg), crouch (0..1), hand_l / hand_r (absolute
targets in the same space as x, y; None = rest), walk (phase in cycles, None = standing), look (dx, dy),
blink (0..1), brow (-1 worried .. +1 raised), mouth ('smile'|'o'|'flat'|None), tilt (deg), scale.
"""
import math
import skia
from pw import PAPER, PAPER_SHADE, PAPER_EDGE, INK, paint, sk, shadow, rrect, mix

def ik2(sx, sy, tx, ty, a, b, bend=1.0):
    dx, dy = tx - sx, ty - sy
    d = max(1e-3, math.hypot(dx, dy)); d2 = min(d, a + b - 1e-3)
    ux, uy = dx / d, dy / d
    tx2, ty2 = sx + ux * d2, sy + uy * d2
    cosA = max(-1.0, min(1.0, (a * a + d2 * d2 - b * b) / (2 * a * d2)))
    A = math.acos(cosA) * bend
    ang = math.atan2(uy, ux) + A
    return (sx + a * math.cos(ang), sy + a * math.sin(ang)), (tx2, ty2)

def blink_amount(t, seed=0.0):
    """natural blinks every ~3.2 s (deterministic)."""
    ph = (t + seed * 1.7) % 3.3
    return max(0.0, 1.0 - abs(ph - 0.12) / 0.07) if ph < 0.25 else 0.0

def _limb(c, p0, p1, p2, w0, w1, a):
    path = skia.Path(); path.moveTo(*p0); path.lineTo(*p1); path.lineTo(*p2)
    c.drawPath(path, paint(INK, a, stroke=(w0 + w1) / 2))

def draw_pleat(c, pose, t=0.0, a=1.0):
    x, y = pose.get("x", 0.0), pose.get("y", 0.0)
    s = pose.get("scale", 1.0); face = pose.get("face", 1)
    lean = pose.get("lean", 0.0); crouch = pose.get("crouch", 0.0)
    walk = pose.get("walk", None)
    LEG_A, LEG_B, ARM_A, ARM_B = 62, 60, 58, 56
    TW, TH, HR = 92, 126, 43
    c.save(); c.translate(x, y); c.scale(s, s)
    # ground shadow
    sh = skia.Paint(AntiAlias=True, Color=sk(INK, 0.13 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6))
    c.drawOval(skia.Rect.MakeLTRB(-46, -7, 46, 7), sh)
    sd = pose.get("seed", 0.0)
    bob = 2.2 * math.sin(t * 2.0 + sd * 3.1); fL, fR = (-14.0, 0.0), (14.0, 0.0)      # idle breathing
    if walk is not None:
        ph = walk * 2 * math.pi
        stride = 30
        fL = (-6 + stride * math.sin(ph) * face, -max(0.0, 14 * math.cos(ph)))
        fR = (6 - stride * math.sin(ph) * face, -max(0.0, -14 * math.cos(ph)))
        bob = -3.5 * abs(math.cos(ph))
    hip = (0.0, -(LEG_A + LEG_B) * (1.0 - 0.28 * crouch) + 6 + bob)
    # legs (knees bend forward = face direction)
    for f in (fL, fR):
        knee, foot = ik2(hip[0], hip[1], f[0], f[1] - 4, LEG_A, LEG_B, bend=-face)
        _limb(c, hip, knee, foot, 7.0, 6.0, a)
        c.drawLine(foot[0], foot[1], foot[0] + 12 * face, foot[1], paint(INK, a, stroke=6.0))
    # torso (paper, diagonal crease), rotated by lean about the hip
    c.save(); c.translate(*hip); c.rotate(lean * face)
    body = rrect(-TW / 2, -TH, TW, TH, 14)
    shadow(c, body, 0.10 * a, 2, 3, 4)
    c.drawPath(body, paint(PAPER, a))
    tri = skia.Path(); tri.moveTo(-TW / 2 + 6, -TH + 4); tri.lineTo(TW / 2 - 2, -6); tri.lineTo(TW / 2 - 2, -TH + 14)
    tri.close()
    c.save(); c.clipPath(body, doAntiAlias=True); c.drawPath(tri, paint(PAPER_SHADE, a)); c.restore()
    c.drawLine(-TW / 2 + 6, -TH + 4, TW / 2 - 2, -6, paint(PAPER_EDGE, a, stroke=1.4))
    c.drawPath(body, paint(INK, a, stroke=2.8))
    ear = skia.Path(); ear.moveTo(TW / 2 - 24, -TH); ear.lineTo(TW / 2, -TH + 24); ear.lineTo(TW / 2 - 24, -TH + 24); ear.close()
    c.drawPath(ear, paint(PAPER_SHADE, a)); c.drawPath(ear, paint(INK, a, stroke=2.0))      # dog-ear corner
    shL, shR = (-TW / 2 + 9, -TH + 16), (TW / 2 - 9, -TH + 16)
    neck = (0.0, -TH - 4)
    c.restore()
    # world-space shoulder points (apply hip + lean rotation)
    def wpt(p):
        ang = math.radians(lean * face)
        return (hip[0] + p[0] * math.cos(ang) - p[1] * math.sin(ang), hip[1] + p[0] * math.sin(ang) + p[1] * math.cos(ang))
    SL, SR, NK = wpt(shL), wpt(shR), wpt(neck)
    # head
    tilt = pose.get("tilt", 0.0) + 2.0 * math.sin(t * 1.15 + sd * 2.3)
    hc = (NK[0] + 4 * face, NK[1] - HR)
    c.save(); c.translate(*hc); c.rotate(tilt * face)
    head = skia.Path(); head.addCircle(0, 0, HR)
    shadow(c, head, 0.10 * a, 2, 3, 4)
    c.drawPath(head, paint(PAPER, a))
    flap = skia.Path(); flap.moveTo(-HR * 0.05, -HR * 1.0); flap.lineTo(HR * 0.92, -HR * 0.38); flap.lineTo(HR * 0.34, -HR * 0.22); flap.close()
    c.drawPath(flap, paint(PAPER_SHADE, a)); c.drawPath(flap, paint(INK, a, stroke=1.8))
    c.drawPath(head, paint(INK, a, stroke=2.6))
    look = pose.get("look", (0.0, 0.0)); bl = max(pose.get("blink", 0.0), blink_amount(t, pose.get("seed", 0.0)))
    for ex in (-11, 13):
        exx = ex * face + 6 * face + look[0]; eyy = -4 + look[1]
        hgt = max(0.8, 5.2 * (1 - bl))
        c.drawOval(skia.Rect.MakeLTRB(exx - 4.6, eyy - hgt, exx + 4.6, eyy + hgt), paint(INK, a))
    br = pose.get("brow", 0.0)
    for ex, sgn in ((-11, -1), (13, 1)):
        bx = ex * face + 6 * face
        c.drawLine(bx - 7, -17 - br * 3 + sgn * br * 2 * face, bx + 7, -17 - br * 3 - sgn * br * 2 * face, paint(INK, a, stroke=2.4))
    m = pose.get("mouth", "smile")
    if m == "smile":
        mp = skia.Path(); mp.moveTo(-7 + 8 * face, 12); mp.quadTo(1 + 8 * face, 19, 9 + 8 * face, 12)
        c.drawPath(mp, paint(INK, a, stroke=2.2))
    elif m == "o":
        c.drawOval(skia.Rect.MakeLTRB(-4 + 8 * face, 9, 6 + 8 * face, 20), paint(INK, a, stroke=2.2))
    elif m == "flat":
        c.drawLine(-6 + 8 * face, 14, 8 + 8 * face, 14, paint(INK, a, stroke=2.2))
    c.restore()
    # arms (targets are absolute in the caller's space -> convert to local)
    def local(pt):
        return ((pt[0] - x) / s, (pt[1] - y) / s) if pt is not None else None
    swing = (3.0 * math.sin(t * 1.7 + sd)) if walk is None else 16 * math.sin(walk * 2 * math.pi)
    for side, S0, key, rest in ((-1, SL, "hand_l", (-30 - swing * face, 6)), (1, SR, "hand_r", (30 + swing * face, 6))):
        tgt = local(pose.get(key))
        if tgt is None: tgt = (S0[0] + rest[0] * 0.55, S0[1] + ARM_A + ARM_B - 26 + rest[1])
        elbow, hand = ik2(S0[0], S0[1], tgt[0], tgt[1], ARM_A, ARM_B, bend=side)
        _limb(c, S0, elbow, hand, 6.4, 5.4, a)
        hp = skia.Path(); hp.addCircle(hand[0], hand[1], 8.5)
        c.drawPath(hp, paint(PAPER, a)); c.drawPath(hp, paint(INK, a, stroke=2.2))
    c.restore()

def draw_bit(c, pose, t=0.0, a=1.0):
    x, y = pose.get("x", 0.0), pose.get("y", 0.0)
    s = pose.get("scale", 1.0); face = pose.get("face", 1); walk = pose.get("walk", None)
    R = 52
    c.save(); c.translate(x, y); c.scale(s, s)
    sh = skia.Paint(AntiAlias=True, Color=sk(INK, 0.13 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))
    c.drawOval(skia.Rect.MakeLTRB(-38, -6, 38, 6), sh)
    bob = 2.0 * math.sin(t * 2.4 + pose.get("seed", 0.0) * 2.0); fL, fR = (-12.0, 0.0), (12.0, 0.0)
    if walk is not None:
        ph = walk * 2 * math.pi
        fL = (-8 + 16 * math.sin(ph) * face, -max(0.0, 9 * math.cos(ph)))
        fR = (8 - 16 * math.sin(ph) * face, -max(0.0, -9 * math.cos(ph)))
        bob = -3 * abs(math.cos(ph))
    hip = (0.0, -38 + bob)
    for f in (fL, fR):
        knee, foot = ik2(hip[0], hip[1], f[0], f[1] - 3, 21, 20, bend=-face)
        _limb(c, hip, knee, foot, 5.0, 4.4, a)
        c.drawLine(foot[0], foot[1], foot[0] + 9 * face, foot[1], paint(INK, a, stroke=5.0))
    cy = hip[1] - R + 8
    body = skia.Path(); body.addCircle(0, cy, R)
    shadow(c, body, 0.11 * a, 2, 3, 4)
    c.drawPath(body, paint(PAPER, a))
    c.save(); c.clipPath(body, doAntiAlias=True)
    for k in range(8):                                             # fan folds: alternating wedge shading
        if k % 2: continue
        a0 = math.radians(-90 + k * 45); a1 = math.radians(-90 + (k + 1) * 45)
        w = skia.Path(); w.moveTo(0, cy); w.lineTo(R * 1.5 * math.cos(a0), cy + R * 1.5 * math.sin(a0))
        w.lineTo(R * 1.5 * math.cos(a1), cy + R * 1.5 * math.sin(a1)); w.close()
        c.drawPath(w, paint(PAPER_SHADE, a * 0.75))
    c.restore()
    for k in range(8):
        ang = math.radians(-90 + k * 45)
        c.drawLine(0, cy, R * math.cos(ang), cy + R * math.sin(ang), paint(PAPER_EDGE, a, stroke=1.0))
    c.drawPath(body, paint(INK, a, stroke=2.6))
    look = pose.get("look", (0.0, 0.0)); bl = max(pose.get("blink", 0.0), blink_amount(t, 0.9 + pose.get("seed", 0.0)))
    for ex in (-15, 15):
        exx = ex + 8 * face + look[0]; eyy = cy - 10 + look[1]
        eye = skia.Path(); eye.addCircle(exx, eyy, 11)
        c.drawPath(eye, paint((1, 1, 1), a)); c.drawPath(eye, paint(INK, a, stroke=2.0))
        hgt = max(0.8, 5.6 * (1 - bl))
        c.drawOval(skia.Rect.MakeLTRB(exx + 2 * face + look[0] * 0.3 - 4.8, eyy - hgt + 1, exx + 2 * face + look[0] * 0.3 + 4.8, eyy + hgt + 1), paint(INK, a))
    m = pose.get("mouth", "smile")
    if m == "o": c.drawOval(skia.Rect.MakeLTRB(-5 + 8 * face, cy + 10, 6 + 8 * face, cy + 22), paint(INK, a, stroke=2.2))
    elif m == "smile":
        mp = skia.Path(); mp.moveTo(-8 + 8 * face, cy + 12); mp.quadTo(8 * face, cy + 20, 8 + 8 * face, cy + 12)
        c.drawPath(mp, paint(INK, a, stroke=2.2))
    def local(pt): return ((pt[0] - x) / s, (pt[1] - y) / s) if pt is not None else None
    for side, key in ((-1, "hand_l"), (1, "hand_r")):
        S0 = (side * (R - 8), cy + 8)
        tgt = local(pose.get(key)) or (S0[0] + side * 18, S0[1] + 30)
        elbow, hand = ik2(S0[0], S0[1], tgt[0], tgt[1], 26, 24, bend=side)
        _limb(c, S0, elbow, hand, 4.8, 4.2, a)
        hp = skia.Path(); hp.addCircle(hand[0], hand[1], 7)
        c.drawPath(hp, paint(PAPER, a)); c.drawPath(hp, paint(INK, a, stroke=2.0))
    c.restore()

def pleat_shoulders(pose):
    """approximate absolute shoulder points for reach planning."""
    x, y, s, face = pose.get("x", 0.0), pose.get("y", 0.0), pose.get("scale", 1.0), pose.get("face", 1)
    hip_y = -(62 + 60) * (1.0 - 0.28 * pose.get("crouch", 0.0)) + 6
    return (x + (-37 + 9) * s, y + (hip_y - 132 + 16) * s), (x + (37 - 9) * s, y + (hip_y - 132 + 16) * s)
