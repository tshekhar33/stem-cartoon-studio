"""Pip, upgraded for "The Visual Proof That Makes Inverse Trig Obvious" (the owner asked for richer stick-figure
animation). Built on rig v3 (src/mograph/stickrig3.py, unchanged), which already gives measured gait, heel-toe feet,
pose blends with anticipation and overshoot, look-at, IK grips and idle breathing. This adds:

- a face: eyes with whites and pupils that follow what Pip looks at, automatic blinks, brows and a mouth, and
  keyed expressions (neutral, happy, grin, surprised, worried, determined, tired, think, dizzy, yawn);
- reaction marks drawn upright above the head: "!", "?", a sweat drop, sparkles, dizzy stars;
- hops with anticipation, stretch on take-off and squash on landing;
- a scarf that trails behind with the body's speed (secondary motion);
- mounts: walking round the outside or inside of a circle (the arc he walks is the angle) and up a straight line
  at any angle (a wall), with world-to-local conversion for looks, grips and props;
- extra poses: cheer, gasp, present, facepalm, yawn, tuck, land, lever, push, hold_up, carry.

    p = Pip(140, x=0, ground=0, face=-1, mount=OnCircle(cx, cy, r, theta0=0, x0=0))
    p.walk(2.0, -200)          # walks 200 px of arc counter-clockwise
    p.expr(2.0, "happy"); p.mark(3.1, "!")
    p.hop(4.0, h=60)
    p.bake(); p.draw(c, t)
"""
import math

import numpy as np
import skia

from mograph.ease import clamp, lerp, smooth, smoother, out_back
import mograph.stickrig3 as rig
from mograph.stickrig3 import Actor3, POSES, P

rig.HEAD_R = 0.115          # a slightly bigger head than rig v3's 0.100, so the face reads at small sizes

PIP = (1.0, 0.62, 0.41)
INK = (0.07, 0.09, 0.15)
WHITE_E = (0.985, 0.975, 0.95)
SCARF = (0.13, 0.79, 0.74)
YEL = (1.0, 0.88, 0.11)
ORANGE = (1.0, 0.48, 0.10)
SWEAT = (0.55, 0.85, 1.0)

rig.PACES["run"] = (250.0, 0.58)
rig.PACES["dash"] = (300.0, 0.62)

POSES["cheer"] = P(sN=165, eN=12, sF=158, eF=16, head=-14, lean=-4)
POSES["gasp"] = P(sN=42, eN=128, sF=36, eF=122, lean=-8, head=-6, curve=-0.02)
POSES["present"] = P(sN=64, eN=12, sF=10, eF=40, head=-3, lean=3)
POSES["facepalm"] = P(sN=40, eN=150, head=22, lean=7, curve=0.06)
POSES["yawn"] = P(sN=150, eN=62, sF=146, eF=66, head=-20, lean=-6, curve=-0.03)
POSES["tuck"] = P(hN=62, kN=96, hF=44, kF=88, aN=10, aF=10, sN=118, eN=30, sF=96, eF=40, lean=8, idle=0.0)
POSES["land"] = P(hN=38, kN=62, hF=30, kF=66, lean=18, sN=46, eN=34, sF=30, eF=36, curve=0.08, idle=0.3)
POSES["lever_up"] = P(sN=128, eN=20, sF=110, eF=24, head=-14, lean=-2)
POSES["lever_down"] = P(sN=58, eN=12, sF=50, eF=16, head=8, lean=16, hN=14, kN=18, hF=6, kF=20, curve=0.08)
POSES["push"] = P(sN=78, eN=22, sF=66, eF=30, lean=14, head=-4)
POSES["hold_up"] = P(sN=160, eN=8, sF=150, eF=12, head=-18, lean=-2)
POSES["carry"] = P(sN=110, eN=40, head=-8)
POSES["hold_chest"] = P(sN=60, eN=70, sF=55, eF=74, head=4)
POSES["slide"] = P(hN=84, kN=18, hF=78, kF=24, aN=-10, aF=-10, lean=-22, sN=150, eN=12, sF=140, eF=16, head=-6,
                   idle=0.0)
POSES["sit"] = P(hN=86, kN=92, hF=80, kF=96, aN=4, aF=4, lean=-6, sN=20, eN=40, sF=14, eF=36, idle=0.6)

# expression parameters: smile (-1 frown .. 1), open (mouth), tilt (+ inner brow ends up: worried; - down: cross),
# raise (brows up), lid (eye opening), gx/gy (gaze bias), spiral (dizzy eyes)
EXPR = {
    "neutral": dict(smile=0.18, open=0.0, tilt=0.0, raise_=0.0, lid=1.0, gx=0.0, gy=0.0, spiral=0.0),
    "happy": dict(smile=0.95, open=0.12, tilt=0.15, raise_=0.15, lid=0.82, gx=0.0, gy=0.0, spiral=0.0),
    "grin": dict(smile=1.0, open=0.5, tilt=0.1, raise_=0.25, lid=0.9, gx=0.0, gy=0.0, spiral=0.0),
    "surprised": dict(smile=0.0, open=0.8, tilt=0.2, raise_=1.0, lid=1.3, gx=0.0, gy=0.0, spiral=0.0),
    "worried": dict(smile=-0.55, open=0.05, tilt=0.95, raise_=0.25, lid=1.05, gx=0.0, gy=0.0, spiral=0.0),
    "determined": dict(smile=-0.1, open=0.0, tilt=-0.9, raise_=-0.15, lid=0.85, gx=0.0, gy=0.0, spiral=0.0),
    "tired": dict(smile=-0.3, open=0.18, tilt=0.5, raise_=-0.1, lid=0.5, gx=0.0, gy=0.3, spiral=0.0),
    "think": dict(smile=-0.05, open=0.0, tilt=0.35, raise_=0.35, lid=0.95, gx=0.2, gy=-0.7, spiral=0.0),
    "dizzy": dict(smile=-0.2, open=0.3, tilt=0.4, raise_=0.2, lid=1.0, gx=0.0, gy=0.0, spiral=1.0),
    "yawn": dict(smile=0.0, open=1.0, tilt=0.4, raise_=0.4, lid=0.2, gx=0.0, gy=0.0, spiral=0.0),
}
EK = list(EXPR["neutral"].keys())


def _paint(rgb, a=1.0, stroke=None):
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f(rgb[0], rgb[1], rgb[2], clamp(a)))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke)
        p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


# ================================================================================================ mounts
class OnCircle:
    """Feet on a circle (centre cx, cy; radius R to the soles). Local x is arc length from x0 at angle theta0
    (degrees). outside=True: head points away from the centre, local +x walks clockwise (face -1 walks
    counter-clockwise). outside=False: head points to the centre, local +x walks counter-clockwise."""

    def __init__(self, cx, cy, R, theta0=0.0, x0=0.0, outside=True):
        self.cx, self.cy, self.R, self.th0, self.x0, self.out = cx, cy, R, math.radians(theta0), x0, outside

    def theta(self, xl):
        s = (xl - self.x0) / self.R
        return self.th0 - s if self.out else self.th0 + s

    def xf(self, xl, t=0.0):
        th = self.theta(xl)
        p = (self.cx + self.R * math.cos(th), self.cy - self.R * math.sin(th))
        rot = 90.0 - math.degrees(th) if self.out else -90.0 - math.degrees(th)
        return p, rot

    def x_at(self, theta_deg):
        """local x where the feet stand at angle theta (degrees)"""
        d = math.radians(theta_deg) - self.th0
        return self.x0 + (-d if self.out else d) * self.R


class OnLine:
    """Feet on a straight line through (ax, ay) with direction phi (degrees, screen; 0 = rightwards, -90 = up the
    screen). Local x is distance from x0 along it; the head points to the left of the direction of travel."""

    def __init__(self, ax, ay, phi, x0=0.0):
        self.ax, self.ay, self.phi, self.x0 = ax, ay, phi, x0

    def xf(self, xl, t=0.0):
        r = math.radians(self.phi)
        d = xl - self.x0
        return (self.ax + d * math.cos(r), self.ay + d * math.sin(r)), self.phi


class OnGround:
    """plain ground: local x is world x, feet at height y"""

    def __init__(self, y, x0=0.0, dx=0.0):
        self.y, self.x0, self.dx = y, x0, dx

    def xf(self, xl, t=0.0):
        return (xl + self.dx, self.y), 0.0


class Mounts:
    """a sequence of mounts with flights between them: Pip leaps (with an optional somersault) from one surface to
    the next. Pip must not walk during a flight; each later mount must map his local x at take-off to the landing
    point (build it with x0 = that local x)."""

    def __init__(self, first):
        self.segs = [(-1e9, first)]
        self.flights = []

    def then(self, t0, t1, mount, lift=140.0, spin=0.0):
        self.flights.append((t0, t1, len(self.segs) - 1, len(self.segs), lift, spin))
        self.segs.append((t1, mount))
        return self

    def xf(self, xl, t=0.0):
        for a, b, i, j, lift, spin in self.flights:
            if a <= t < b:
                pa, ra = self.segs[i][1].xf(xl, t)
                pb, rb = self.segs[j][1].xf(xl, t)
                u = (t - a) / (b - a)
                e = smooth(u)
                d = (rb - ra + 180.0) % 360.0 - 180.0 + 360.0 * spin
                p = (lerp(pa[0], pb[0], e), lerp(pa[1], pb[1], e) - 4.0 * lift * u * (1 - u))
                return p, ra + d * smoother(u)
        m = self.segs[0][1]
        for t0, mm in self.segs:
            if t >= t0:
                m = mm
        return m.xf(xl, t)


def _rot(p, deg):
    r = math.radians(deg)
    return (p[0] * math.cos(r) - p[1] * math.sin(r), p[0] * math.sin(r) + p[1] * math.cos(r))


# ================================================================================================ Pip
class Pip(Actor3):
    def __init__(self, H=150.0, x=0.0, ground=0.0, face=1.0, mount=None, scarf=True, seed=1.7):
        super().__init__(H=H, x=x, ground=ground, face=face, color=PIP, cap=True, seed=seed)
        self.mount = mount
        self.scarf = scarf
        self.exprs = [(-1e9, "neutral")]
        self.marks = []
        self.squashes = []
        self.xoff = []                 # (t, dx): persistent offsets from hops that travel
        self.spins = []                # (t0, dur, turns): somersaults about the body's middle
        self.blinks = []               # extra forced blinks

    # -- authoring -----------------------------------------------------------------------------------------------
    def expr(self, t, name):
        self.exprs.append((t, name))
        self.blinks.append(t - 0.04)
        return self

    def mark(self, t0, kind, dur=1.1):
        self.marks.append((t0, dur, kind))
        return self

    def blink(self, t):
        self.blinks.append(t)
        return self

    def squash(self, t0, amount=0.16, dur=0.45):
        self.squashes.append((t0, dur, amount))
        return self

    def _dx_before(self, t):
        return sum(d for tt, d in self.xoff if tt <= t)

    def walk(self, t0, x1, pace="walk", cadence=None, x0=None):
        """walk to world-local x1, accounting for travelling hops made earlier"""
        off = self._dx_before(t0)
        return super().walk(t0, x1 - off, pace, cadence, None if x0 is None else x0 - off)

    def hop(self, t, h=70.0, dx=0.0, dur=0.55, land_pose="stand", spin=0.0):
        """anticipation crouch, take-off stretch, a parabola of height h (and travel dx), landing squash"""
        self.key(t - 0.02, POSES["land"])
        self.key(t + dur * 0.45, POSES["tuck"])
        self.key(t + dur, POSES["land"])
        self.key(t + dur + 0.28, POSES[land_pose])
        self.squash(t - 0.16, 0.12, 0.16)
        self.squash(t, -0.14, 0.22)                 # negative: stretch
        self.squash(t + dur, 0.20, 0.42)
        if spin:
            self.spins.append((t, dur, spin))

        def fn(tt, t=t, dur=dur, h=h, dx=dx):
            u = clamp((tt - t) / dur)
            return (dx * smoother(u), -4.0 * h * u * (1 - u))
        self.offset(t, t + dur, fn)
        if dx:
            self.offset(t + dur, 1e9, lambda tt, dx=dx: (dx, 0.0))
            self.xoff.append((t + dur, dx))
        return t + dur + 0.28

    def slide(self, t0, dur, dx, pose="slide"):
        """slide (no steps) by dx along the surface, accelerating, sitting with arms up"""
        self.key(t0 - 0.15, POSES[pose])
        self.key(t0 + dur, POSES[pose])

        def fn(tt, t0=t0, dur=dur, dx=dx):
            u = clamp((tt - t0) / dur)
            return (dx * u * u, 0.0)
        self.offset(t0, t0 + dur, fn)
        self.offset(t0 + dur, 1e9, lambda tt, dx=dx: (dx, 0.0))
        self.xoff.append((t0 + dur, dx))
        return t0 + dur

    def look_w(self, t0, t1, target, fade=0.25, k=1.0):
        """look at a world point (or a function of t returning one), for mounted actors too"""
        def loc(tt, target=target):
            q = target(tt) if callable(target) else target
            return None if q is None else self.from_world(tt, q)
        return self.look(t0, t1, loc, fade, k)

    def grip_w(self, t0, t1, hand, target, fade=0.22):
        def loc(tt, target=target):
            q = target(tt) if callable(target) else target
            return None if q is None else self.from_world(tt, q)
        return self.grip(t0, t1, hand, loc, fade)

    # -- frames ----------------------------------------------------------------------------------------------------
    def frame(self, t):
        """(foot point in world, rotation in degrees, local root x)"""
        x, _ = self.root(t)
        if self.mount is None:
            return (x, self.ground), 0.0, x
        p, rot = self.mount.xf(x, t)
        return p, rot, x

    def x_now(self):
        """local x at the end of what is authored so far (walk targets plus travelling hops)"""
        return self._x_at_authoring() + sum(d for _, d in self.xoff)

    def flight(self, t0, t1, land_pose="stand"):
        """the body side of a Mounts flight: crouch, tuck in the air, land with a squash"""
        self.key(t0 - 0.02, POSES["land"])
        self.key(t0 + 0.4 * (t1 - t0), POSES["tuck"])
        self.key(t1, POSES["land"])
        self.key(t1 + 0.28, POSES[land_pose])
        self.squash(t0 - 0.16, 0.12, 0.16)
        self.squash(t0, -0.14, 0.22)
        self.squash(t1, 0.2, 0.42)
        return t1 + 0.28

    def to_world(self, t, q):
        p, rot, x = self.frame(t)
        d = _rot((q[0] - x, q[1] - self.ground), rot)
        return (p[0] + d[0], p[1] + d[1])

    def from_world(self, t, q):
        p, rot, x = self.frame(t)
        d = _rot((q[0] - p[0], q[1] - p[1]), -rot)
        return (x + d[0], self.ground + d[1])

    def hand_w(self, t, side="N"):
        return self.to_world(t, self.hand(t, side))

    def head_w(self, t):
        J = self.joints(t)
        return self.to_world(t, J["head"])

    def feet_w(self, t):
        return self.frame(t)[0]

    # -- expression state --------------------------------------------------------------------------------------------
    def _expr(self, t):
        ex = sorted(self.exprs)
        cur = EXPR[ex[0][1]]
        out = dict(cur)
        for i in range(1, len(ex)):
            tk, name = ex[i]
            if t < tk:
                break
            u = smooth(clamp((t - tk) / 0.22))
            prev = out
            nxt = EXPR[name]
            out = {k: lerp(prev[k], nxt[k], u) for k in EK}
        return out

    def _blink(self, t):
        k = 0.0
        # automatic: one blink every 2.8-4.6 s, pseudo-random per actor
        period = 3.7
        n = math.floor((t + self.seed * 3.1) / period)
        jitter = (math.sin(n * 12.9898 + self.seed * 78.233) * 43758.5453) % 1.0
        tb = n * period - self.seed * 3.1 + 0.9 * jitter
        for b in (tb, *self.blinks):
            d = t - b
            if 0 <= d <= 0.16:
                k = max(k, 1.0 - abs(d - 0.07) / 0.09)
        if (n % 4) == 1 and 0.22 <= t - tb <= 0.38:        # sometimes a double blink
            k = max(k, 1.0 - abs(t - tb - 0.3) / 0.08)
        return clamp(k)

    def _squash(self, t):
        k = 0.0
        for t0, dur, amt in self.squashes:
            u = (t - t0) / dur
            if 0 <= u <= 1:
                k += amt * math.sin(math.pi * u) * (1.0 - 0.4 * u)
        return k

    # -- drawing ---------------------------------------------------------------------------------------------------------
    def draw(self, c, t, alpha=1.0, shadow=True, desat=0.0, face=True, marks=True, mount=None, mirror=False):
        """mount: draw on another surface than self.mount (a twin); mirror: flip left-right about the feet"""
        if alpha <= 0.002:
            return
        if mount is None:
            p, rot, x = self.frame(t)
        else:
            x, _ = self.root(t)
            p, rot = mount.xf(x, t)
        c.save()
        c.translate(p[0], p[1])
        if rot:
            c.rotate(rot)
        if mirror:
            c.scale(-1.0, 1.0)
        c.translate(-x, -self.ground)
        k = self._squash(t)
        if abs(k) > 1e-4:
            c.translate(x, self.ground); c.scale(1.0 + 0.6 * k, 1.0 - k); c.translate(-x, -self.ground)
        J = self.joints(t)
        for t0, dur, turns in self.spins:
            u = (t - t0) / dur
            if 0 <= u <= 1:
                px = (J["pelvis"][0] + J["neck"][0]) / 2; py = (J["pelvis"][1] + J["neck"][1]) / 2
                c.translate(px, py); c.rotate(360.0 * turns * smoother(u) * (1 if J["face"] >= 0 else -1))
                c.translate(-px, -py)
        if self.scarf:
            self._draw_scarf(c, t, J, alpha, desat)
        super().draw(c, t, alpha=alpha, shadow=shadow, desat=desat)
        if face:
            self._draw_face(c, t, J, alpha)
        c.restore()
        if marks and mount is None:
            self._draw_marks(c, t, alpha)

    def _draw_scarf(self, c, t, J, alpha, desat):
        H = self.H
        f = J["face"]
        fs = 1.0 if f >= 0 else -1.0
        x1, _ = self.root(t)
        x0, _ = self.root(t - 0.06)
        vx = (x1 - x0) / 0.06
        nk = J["neck"]
        sh = J["shoulder"]
        base = (lerp(nk[0], sh[0], 0.5) - fs * 0.012 * H, lerp(nk[1], sh[1], 0.5))
        speed = clamp(abs(vx) / (1.6 * H))
        back = -1.0 if vx > 1e-3 else (1.0 if vx < -1e-3 else -fs)   # streams opposite to motion
        ang0 = back * (0.25 + 1.05 * speed)                     # radians from straight down, + = toward +x
        pts = [base]
        seg = 0.075 * H
        a = ang0
        for i in range(4):
            fl = (0.10 + 0.32 * speed) * math.sin(2 * math.pi * (1.3 + 2.6 * speed) * t - 0.9 * i + self.seed)
            a = a + back * 0.10 * speed + fl * (0.5 + 0.25 * i)
            q = pts[-1]
            pts.append((q[0] + seg * math.sin(a), q[1] + seg * math.cos(a)))
        col = tuple(v * (1 - desat) + 0.6 * desat for v in SCARF)
        dark = tuple(v * 0.72 for v in col)
        layer = alpha < 0.999
        if layer:
            c.saveLayerAlpha(None, int(alpha * 255))
        path = skia.Path()
        w0, w1 = 0.034 * H, 0.012 * H
        left, right = [], []
        for i, q in enumerate(pts):
            j = min(i, len(pts) - 2)
            dx, dy = pts[j + 1][0] - pts[j][0], pts[j + 1][1] - pts[j][1]
            L = math.hypot(dx, dy) or 1.0
            nx, ny = -dy / L, dx / L
            w = lerp(w0, w1, i / (len(pts) - 1)) * 0.5
            left.append((q[0] + nx * w, q[1] + ny * w)); right.append((q[0] - nx * w, q[1] - ny * w))
        path.moveTo(*left[0])
        for q in left[1:]:
            path.lineTo(*q)
        for q in reversed(right):
            path.lineTo(*q)
        path.close()
        c.drawPath(path, _paint(dark))
        # the knot at the neck
        c.drawCircle(base[0], base[1], 0.028 * H, _paint(col))
        if layer:
            c.restore()

    def _draw_face(self, c, t, J, alpha):
        H = self.H
        hx, hy = J["head"]
        hr = rig.HEAD_R * H
        f = J["face"]
        fs = 1.0 if f >= 0 else -1.0
        sq = clamp(abs(f))
        e = self._expr(t)
        bl = self._blink(t)
        # gaze: toward the active look target, in head space
        gx, gy = e["gx"] * fs, e["gy"]
        for a, b, target, fade, kk in self.looks:
            if a - fade <= t <= b + fade:
                tg = target(t) if callable(target) else target
                if tg is None:
                    continue
                w = smooth(clamp((t - (a - fade)) / fade)) * smooth(clamp((b + fade - t) / fade))
                dx, dy = tg[0] - hx, tg[1] - hy
                L = math.hypot(dx, dy) or 1.0
                gx, gy = lerp(gx, dx / L, w), lerp(gy, dy / L, w)
        c.save()
        c.translate(hx, hy)
        c.rotate(math.degrees(J["head_ang"]))
        a = alpha
        ey = -0.04 * hr
        eyes = [(fs * lerp(-0.30, 0.14, sq), 0.86 if sq > 0.5 else 1.0), (fs * lerp(0.30, 0.55, sq), 1.0)]
        lid = e["lid"] * (1.0 - bl)
        rx, ry = 0.15 * hr, 0.20 * hr
        for ex_, s in eyes:
            cx = ex_ * hr
            if e["spiral"] > 0.5:
                sp = skia.Path()
                for i in range(40):
                    th = i / 39 * 4 * math.pi + 5 * t
                    rr = 0.16 * hr * i / 39
                    q = (cx + rr * math.cos(th), ey + rr * math.sin(th))
                    sp.moveTo(*q) if i == 0 else sp.lineTo(*q)
                c.drawPath(sp, _paint(INK, a, max(1.2, 0.045 * hr)))
                continue
            h = ry * s * max(0.0, lid)
            if h < 0.035 * hr:                                # closed: a lash line
                c.drawLine(cx - rx * s, ey, cx + rx * s, ey, _paint(INK, a, max(1.2, 0.05 * hr)))
                continue
            oval = skia.Rect.MakeLTRB(cx - rx * s, ey - h, cx + rx * s, ey + h)
            c.drawOval(oval, _paint(WHITE_E, a))
            c.save(); c.clipRect(oval)
            pr = 0.095 * hr * s
            px = cx + clamp(gx, -1, 1) * 0.06 * hr + fs * 0.025 * hr * sq
            py = ey + clamp(gy, -1, 1) * 0.07 * hr
            c.drawCircle(px, py, pr, _paint(INK, a))
            c.drawCircle(px - 0.03 * hr, py - 0.035 * hr, 0.03 * hr * s, _paint(WHITE_E, 0.9 * a))
            c.restore()
            c.drawOval(oval, _paint(INK, 0.55 * a, max(1.0, 0.035 * hr)))
            # brow
            by = ey - ry * 1.25 - e["raise_"] * 0.12 * hr
            tilt = e["tilt"] * 0.10 * hr
            x0b, x1b = cx - rx * 1.05 * s, cx + rx * 1.05 * s
            # inner end is the one toward the face centre (between the eyes)
            mid = fs * lerp(0.0, 0.34, sq) * hr
            if abs(x0b - mid) < abs(x1b - mid):
                y0b, y1b = by - tilt, by + 0.25 * tilt
            else:
                y0b, y1b = by + 0.25 * tilt, by - tilt
            c.drawLine(x0b, y0b, x1b, y1b, _paint(INK, 0.9 * a, max(1.2, 0.055 * hr)))
        # mouth
        mx = fs * lerp(0.0, 0.40, sq) * hr
        my = 0.46 * hr
        mw = 0.24 * hr
        sm = e["smile"]
        op_ = e["open"]
        if op_ > 0.08:
            hh = op_ * 0.20 * hr
            pth = skia.Path()
            pth.moveTo(mx - mw, my - 0.1 * sm * hr)
            pth.quadTo(mx, my + (0.10 * sm) * hr - hh * 0.2, mx + mw, my - 0.1 * sm * hr)
            pth.quadTo(mx, my + (0.10 * sm) * hr + hh * 2.0, mx - mw, my - 0.1 * sm * hr)
            pth.close()
            c.drawPath(pth, _paint(INK, a))
        else:
            pth = skia.Path()
            pth.moveTo(mx - mw, my - 0.08 * sm * hr)
            pth.quadTo(mx, my + 0.16 * sm * hr, mx + mw, my - 0.08 * sm * hr)
            c.drawPath(pth, _paint(INK, a, max(1.3, 0.06 * hr)))
        c.restore()

    def _draw_marks(self, c, t, alpha):
        H = self.H
        for t0, dur, kind in self.marks:
            u = (t - t0) / dur
            if not (0 <= u <= 1):
                continue
            hw = self.head_w(t)
            top = (hw[0], hw[1] - 0.24 * H)
            fade = clamp((1 - u) / 0.25) * alpha
            sc = 0.6 + 0.4 * out_back(clamp(u / 0.25))
            if kind in ("!", "?"):
                rgb = YEL if kind == "!" else ORANGE
                wob = 6.0 * math.sin(2 * math.pi * 3 * (t - t0)) * (1 - u)
                y = top[1] - 0.12 * H * smooth(clamp(u / 0.3))
                _glyph(c, kind, top[0] + 0.12 * H, y, 0.36 * H * sc, rgb, fade, wob)
            elif kind == "sweat":
                x = top[0] + 0.17 * H
                y = top[1] + 0.12 * H + 0.10 * H * smooth(u)
                r = 0.035 * H
                pth = skia.Path()
                pth.moveTo(x, y - 2.2 * r)
                pth.quadTo(x + 1.2 * r, y - 0.2 * r, x, y + r)
                pth.quadTo(x - 1.2 * r, y - 0.2 * r, x, y - 2.2 * r)
                c.drawPath(pth, _paint(SWEAT, 0.95 * fade))
                c.drawCircle(x - 0.35 * r, y - 0.2 * r, 0.3 * r, _paint(WHITE_E, 0.8 * fade))
            elif kind == "spark":
                for i in range(5):
                    ang = -math.pi / 2 + (i - 2) * 0.55
                    d = 0.16 * H + 0.22 * H * smooth(clamp(u / 0.6))
                    x = hw[0] + d * math.cos(ang) * 1.1
                    y = hw[1] - 0.05 * H + d * math.sin(ang)
                    _star(c, x, y, 0.05 * H * (1 - 0.6 * u) * (1.2 if i == 2 else 0.9), YEL, fade, t * 3 + i)
            elif kind == "dizzy":
                for i in range(3):
                    ph = 2 * math.pi * (1.4 * (t - t0) + i / 3)
                    x = hw[0] + 0.17 * H * math.cos(ph)
                    y = top[1] + 0.07 * H + 0.05 * H * math.sin(ph)
                    _star(c, x, y, 0.045 * H, YEL, fade, ph)
            elif kind == "zz":
                for i in range(3):
                    v = clamp(u * 1.5 - i * 0.25)
                    if v > 0:
                        _glyph(c, "z", top[0] + 0.15 * H + 0.06 * H * i, top[1] - 0.10 * H * i - 0.08 * H * v,
                               (0.14 + 0.05 * i) * H, (0.85, 0.9, 1.0), fade * (1 - 0.5 * v), 0.0)


_FONT = None


def _glyph(c, s, x, y, size, rgb, a, rot):
    global _FONT
    if _FONT is None:
        _FONT = skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Black.otf")
    font = skia.Font(_FONT, size)
    w = font.measureText(s)
    c.save(); c.translate(x, y); c.rotate(rot)
    out = skia.Paint(AntiAlias=True, Color=skia.Color4f(*INK, 0.85 * a), Style=skia.Paint.kStroke_Style,
                     StrokeWidth=size * 0.12)
    out.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawString(s, -w / 2, size * 0.35, font, out)
    c.drawString(s, -w / 2, size * 0.35, font, _paint(rgb, a))
    c.restore()


def _star(c, x, y, r, rgb, a, rot):
    pth = skia.Path()
    for i in range(8):
        rr = r if i % 2 == 0 else r * 0.42
        th = rot + i * math.pi / 4
        q = (x + rr * math.cos(th), y + rr * math.sin(th))
        pth.moveTo(*q) if i == 0 else pth.lineTo(*q)
    pth.close()
    c.drawPath(pth, _paint(rgb, a))
