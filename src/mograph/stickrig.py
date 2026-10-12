"""Stick-figure rig v2: lines-and-circles actors that move like people.

Construction (fractions of the standing figure height H): a filled circle head, one thick slightly curved torso
stroke, two-segment arms and legs with round caps, no hands or feet, one flat colour (far limbs a shade darker).

Motion: pose-to-pose keys with per-channel lead/lag (head leads, arms trail, body overshoots a little),
two-bone IK for every limb (knees point forward, elbows back), planted-foot locomotion planned in body distance
(feet never slide), a breathing idle so holds are never dead, a strain tremble, look-at and grip overrides.

    a = Actor("pip", color=(1.0, .62, .41), H=300, gy=860, x=400)
    a.key(0.0, STAND)
    a.walk(0.6, 2.8, 1100)                  # planted steps, arrives standing at x = 1100
    a.key(3.1, CROUCH); a.key(3.4, REACH_UP, ease=SNAP)
    a.look(3.0, 5.0, lambda t: ball(t))      # head tracks a world point
    a.draw(canvas, t)
"""
import math
import numpy as np
import skia
from .ease import clamp, lerp, smooth, smoother, out_back, out_cubic, in_out_cubic

# ---- proportions (fractions of H) ---------------------------------------------------------------------------
HEAD_R, NECK_GAP, TORSO, SHOULDER_AT = 0.095, 0.020, 0.320, 0.86
THIGH, SHIN, UPPER, FORE = 0.235, 0.235, 0.168, 0.162
W_TORSO, W_LIMB = 0.058, 0.047
LEG = THIGH + SHIN
LEGK = LEG / 0.49            # pose templates are authored for a 0.49 H leg and a 0.325 H arm; scaled here
ARMK = (UPPER + FORE) / 0.325

FIELDS = ("x", "gy", "hp", "yoff", "lean", "curve", "head", "fNx", "fNy", "fFx", "fFy",
          "hNx", "hNy", "hFx", "hFy", "face", "idle", "tremble", "spin")
IX = {k: i for i, k in enumerate(FIELDS)}
NF = len(FIELDS)
_FEET = [IX[k] for k in ("fNx", "fNy", "fFx", "fFy")]
_HANDS = [IX[k] for k in ("hNx", "hNy", "hFx", "hFy")]
_BODY = [IX[k] for k in ("lean", "curve")]
_ROOT = [IX[k] for k in ("x", "gy", "hp", "yoff", "face", "idle", "tremble", "spin")]


def P(**kw):
    """Pose template: a dict of channel values (H units; angles in radians, + = toward facing).
    Feet are relative to the pelvis (dy down); `grounded` feet use dy = hp. Hands are relative to the shoulder."""
    d = dict(STAND_D)
    d.update(kw)
    for k in ("fNy", "fFy"):
        if d.get(k) is None:
            d[k] = d["hp"]
    for k in ("hp", "fNx", "fNy", "fFx", "fFy"):
        d[k] = d[k] * LEGK
    for k in ("hNx", "hNy", "hFx", "hFy"):
        d[k] = d[k] * ARMK
    return d


STAND_D = dict(x=0.0, gy=0.0, hp=0.478, yoff=0.0, lean=0.025, curve=0.03, head=0.0,
               fNx=0.035, fNy=None, fFx=-0.035, fFy=None, hNx=0.03, hNy=0.312, hFx=-0.035, hFy=0.312,
               face=1.0, idle=1.0, tremble=0.0, spin=0.0)

# ---- pose library ---------------------------------------------------------------------------------------------
STAND = P()
STAND_WIDE = P(fNx=0.09, fFx=-0.07, hp=0.472)
LOOK_UP = P(head=-0.34, lean=-0.03, curve=-0.04)
SHRUG = P(hNx=0.13, hNy=0.10, hFx=0.10, hFy=0.12, head=0.12, curve=0.06)
POINT = P(hNx=0.30, hNy=-0.04, lean=0.0, head=-0.05)                 # near arm straight out, forward
POINT_UP = P(hNx=0.14, hNy=-0.28, head=-0.35, lean=-0.03)
HANDS_HIPS = P(hNx=-0.02, hNy=0.16, hFx=0.04, hFy=0.15)
THINK = P(hNx=0.07, hNy=-0.10, hFx=0.05, hFy=0.12, head=0.16, curve=0.07)   # hand to chin
WAVE_A = P(hNx=0.12, hNy=-0.27, head=-0.06)
WAVE_B = P(hNx=0.24, hNy=-0.19, head=-0.06)
SURPRISE = P(hNx=0.20, hNy=-0.18, hFx=0.12, hFy=-0.20, lean=-0.12, curve=-0.10, head=-0.15, hp=0.482)
CROUCH = P(hp=0.33, lean=0.42, curve=0.16, head=-0.30, fNx=0.07, fFx=-0.07, hNx=-0.06, hNy=0.24, hFx=-0.10, hFy=0.23,
           idle=0.4)
PICKUP = P(hp=0.36, lean=1.40, curve=0.24, head=0.35, fNx=0.07, fFx=-0.04, hNx=0.03, hNy=0.32, hFx=-0.01, hFy=0.31,
           idle=0.3)                                                    # hip hinge: hips back, knees fold, head low
HOLD_FRONT = P(hNx=0.17, hNy=0.13, hFx=0.15, hFy=0.14, lean=0.0)          # small object held in front
CARRY = P(hNx=0.19, hNy=0.10, hFx=0.17, hFy=0.11, lean=-0.06, curve=-0.05, hp=0.47)   # box against the chest
REACH_UP = P(hp=0.49, lean=-0.06, curve=-0.07, head=-0.34, hNx=0.06, hNy=-0.32, hFx=-0.06, hFy=0.26,
             fNx=0.04, fFx=-0.05, idle=0.3)
THROW_FOLLOW = P(hp=0.485, lean=-0.03, curve=-0.05, head=-0.36, hNx=0.12, hNy=-0.30, hFx=-0.08, hFy=0.25, idle=0.5)
CATCH = P(hNx=0.14, hNy=-0.20, hFx=0.10, hFy=-0.18, head=-0.30, lean=-0.02)
PUSH = P(hp=0.40, lean=0.66, curve=-0.02, head=0.18, fNx=0.10, fFx=-0.44, hNx=0.23, hNy=0.03, hFx=0.21, hFy=0.05,
         idle=0.2)
PUSH_SET = P(hp=0.44, lean=0.34, curve=0.0, head=0.10, fNx=0.08, fFx=-0.22, hNx=0.24, hNy=0.02, hFx=0.22, hFy=0.04)
PULL = P(hp=0.42, lean=-0.42, curve=0.06, head=0.05, fNx=0.24, fFx=-0.06, hNx=0.30, hNy=0.06, hFx=0.29, hFy=0.08,
         idle=0.2)
SQUASH = P(hp=0.43, lean=0.18, curve=0.30, head=0.38, fNx=0.05, fFx=-0.05, hNx=0.03, hNy=0.30, hFx=-0.02, hFy=0.30,
           idle=0.3)                                                    # heavy: knees give, spine bends into a C
SIT = P(hp=0.255, lean=-0.05, curve=0.05, head=0.0, fNx=0.25, fFx=0.22, fNy=0.255, fFy=0.255,
        hNx=0.17, hNy=0.26, hFx=0.14, hFy=0.27)
SIT_LEAN = P(hp=0.255, lean=0.22, curve=0.12, head=0.05, fNx=0.24, fFx=0.21, fNy=0.255, fFy=0.255,
             hNx=0.21, hNy=0.20, hFx=0.18, hFy=0.21)
SKATE = P(hp=0.45, lean=0.08, curve=0.04, fNx=0.10, fFx=-0.10, hNx=0.10, hNy=0.24, hFx=-0.12, hFy=0.24)
SKATE_PUSHED = P(hp=0.44, lean=-0.22, curve=-0.10, head=-0.08, fNx=0.12, fFx=-0.10, hNx=0.24, hNy=0.05,
                 hFx=-0.20, hFy=0.10, idle=0.3)
JUMP_TUCK = P(hp=0.30, lean=0.55, curve=0.20, head=-0.25, fNx=0.05, fFx=-0.05, hNx=-0.12, hNy=0.22, hFx=-0.16,
              hFy=0.20, idle=0.0)
JUMP_REACH = P(hp=0.50, lean=0.10, curve=-0.12, head=-0.30, fNx=-0.08, fNy=0.47, fFx=-0.20, fFy=0.40,
               hNx=0.16, hNy=-0.30, hFx=0.08, hFy=-0.31, idle=0.0)
SKYDIVE = P(hp=0.50, lean=1.42, curve=-0.22, head=-0.95, fNx=-0.40, fNy=-0.08, fFx=-0.36, fFy=-0.11,
            hNx=0.18, hNy=-0.17, hFx=0.12, hFy=-0.21, idle=0.0)
FLOAT_A = P(hp=0.47, lean=-0.10, curve=-0.06, head=-0.10, fNx=0.10, fNy=0.43, fFx=-0.12, fFy=0.40,
            hNx=0.22, hNy=-0.02, hFx=-0.16, hFy=0.03, idle=0.0)
FLOAT_B = P(hp=0.46, lean=0.12, curve=0.08, head=0.10, fNx=0.02, fNy=0.40, fFx=-0.03, fFy=0.45,
            hNx=0.10, hNy=-0.20, hFx=-0.20, hFy=-0.08, idle=0.0)
SLUMP = P(hp=0.075, lean=0.30, curve=0.30, head=0.50, fNx=0.36, fFx=0.30, fNy=0.075, fFy=0.075,
          hNx=0.20, hNy=0.16, hFx=0.17, hFy=0.17)                       # sitting on the floor, defeated
RUN_D = dict(hp=0.455 * LEGK, lean=0.30, curve=0.04, head=-0.08)
WALK_D = dict(hp=0.468 * LEGK, lean=0.07, curve=0.035, head=-0.02)

# ---- easing -----------------------------------------------------------------------------------------------------
def io_back(t, s=0.7):
    """in-out with a small anticipation dip and overshoot (body channels)."""
    t = clamp(t); c2 = s * 1.525
    if t < 0.5:
        return ((2 * t) ** 2 * ((c2 + 1) * 2 * t - c2)) / 2
    return ((2 * t - 2) ** 2 * ((c2 + 1) * (2 * t - 2) + c2) + 2) / 2


def SNAP(t):                     # explosive move: fast start, soft landing
    return out_cubic(t) if t < 1 else 1.0


SOFT = smoother


def lead(u, k):
    """channel lead (k > 0, arrives early) or lag (k < 0, starts late)."""
    if k >= 0:
        return clamp(u / max(1e-6, 1.0 - k))
    return clamp((u + k) / (1.0 + k))


# ---- geometry -----------------------------------------------------------------------------------------------------
def ik2(sx, sy, tx, ty, a, b, want):
    """two-bone IK. want = +1/-1 picks the side via sign(cross(target - root, joint - root)). Returns joint, end."""
    dx, dy = tx - sx, ty - sy
    d = math.hypot(dx, dy)
    if d < 1e-6:
        return (sx, sy + a), (sx, sy)
    dd = min(d, (a + b) * 0.9995)
    ux, uy = dx / d, dy / d
    ex, ey = sx + ux * dd, sy + uy * dd
    ca = clamp((a * a + dd * dd - b * b) / (2 * a * dd), -1.0, 1.0)
    al = math.acos(ca)
    base = math.atan2(uy, ux)
    for s in (1.0, -1.0):
        ang = base + s * al
        jx, jy = sx + a * math.cos(ang), sy + a * math.sin(ang)
        cr = dx * (jy - sy) - dy * (jx - sx)
        if cr * want >= 0:
            return (jx, jy), (ex, ey)
    return (jx, jy), (ex, ey)


def qbez(p0, p1, p2, t):
    u = 1 - t
    return (u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0], u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1])


_TF = {}


def _bold_face():
    if "b" not in _TF:
        _TF["b"] = skia.Typeface.MakeFromFile("/usr/share/fonts/truetype/ibm-plex/IBMPlexSans-Bold.ttf")
    return _TF["b"]


def shade(rgb, f):
    return tuple(max(0.0, min(1.0, c * f)) for c in rgb)


def _paint(rgb, a=1.0, stroke=None):
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f(rgb[0], rgb[1], rgb[2], clamp(a)))
    if stroke is not None:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke)
        p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


# ---- locomotion ---------------------------------------------------------------------------------------------------
STYLES = {
    # step: step length (H); lift: swing-foot height (H); win: swing window (a, b) in steps before the plant;
    # bob: pelvis bob (H); phase0: body distance (steps) of the lowest pelvis after a plant; arm: arm swing (rad)
    "walk": dict(step=0.40, lift=0.075, win=(1.30, 0.50), bob=0.016, phase0=0.0, arm=0.40, ramp=0.42, base=WALK_D),
    "brisk": dict(step=0.46, lift=0.085, win=(1.30, 0.50), bob=0.018, phase0=0.0, arm=0.52, ramp=0.36, base=WALK_D),
    "shuffle": dict(step=0.17, lift=0.035, win=(1.30, 0.50), bob=0.006, phase0=0.0, arm=0.0, ramp=0.30,
                    base=WALK_D),
    "run": dict(step=0.62, lift=0.26, win=(1.50, 0.20), bob=0.030, phase0=0.15, arm=0.62, ramp=0.34, base=RUN_D),
}


class Locomotion:
    """Planted-foot walk/run from x0 to x1 over [t0, t1], starting and ending feet-together.
    The plan is made in body distance, so the stance foot is exactly still in world space."""

    def __init__(self, t0, t1, x0, x1, gy, H, style="walk", arms=None, extra=None, stop=True, start=True,
                 rest=None, stance=None, step=None):
        self.t0, self.t1, self.x0, self.x1, self.gy, self.H = t0, t1, x0, x1, gy, H
        self.st = dict(STYLES[style]); self.style = style
        if step is not None:
            self.st["step"] = step
        self.face = 1.0 if x1 >= x0 else -1.0
        self.D = D = abs(x1 - x0)
        self.arms = arms; self.extra = extra or {}
        self.rest = dict(rest) if rest is not None else dict(STAND)
        self.stop, self.start = stop, start
        T = max(1e-3, t1 - t0)
        r = min(self.st["ramp"], 0.3 * T)
        self.r_in = r if start else 0.0
        self.r_out = r if stop else 0.0
        self.vmax = D / max(1e-6, T - 0.5 * (self.r_in + self.r_out))
        snom = self.st["step"] * H
        n = max(2, int(round(D / snom)) + 1)
        self.s = s = D / (n - 1) if D > 1 else snom
        a, b = self.st["win"]
        st_ = stance if stance is not None else (self.rest["fNx"], self.rest["fFx"])
        off = {0: st_[0] * H, 1: st_[1] * H}
        plants = {0: [off[0]], 1: [off[1]]}
        swings = {0: [], 1: []}
        for j in range(1, n + 1):
            foot = (j + 1) % 2                     # step 1 = near foot (0)
            last2 = stop and j >= n - 1
            to = D + off[foot] if last2 else j * s + off[foot]
            d0, d1 = j * s - a * s, j * s - b * s
            if stop and j == n - 1:
                d1 = D - b * s
            if stop and j == n:
                prev = swings[1 - foot][-1][1] if swings[1 - foot] else 0.0
                d1 = D; d0 = max(D - 0.42 * s, prev + 0.04 * s)
            if start:
                d0 = max(0.0, d0)
            d1 = max(d1, d0 + 0.05 * s)
            swings[foot].append((d0, d1, plants[foot][-1], to, 0.6 if (stop and j == n) else 1.0))
            plants[foot].append(to)
        self.swings = swings

    def dist(self, t):
        T = self.t1 - self.t0; tt = clamp(t - self.t0, 0, T)
        v, ri, ro = self.vmax, self.r_in, self.r_out
        if ri > 0 and tt < ri:
            d, sp = 0.5 * v * tt * tt / ri, v * tt / ri
        else:
            d = 0.5 * v * ri + v * (min(tt, T - ro) - ri); sp = v
            if ro > 0 and tt > T - ro:
                u = tt - (T - ro)
                d += v * u - 0.5 * v * u * u / ro; sp = v * (1 - u / ro)
        return min(d, self.D), sp

    def foot(self, k, d):
        sw = self.swings[k]
        pos, h = sw[0][2], 0.0
        for d0, d1, fr, to, lk in sw:
            if d < d0:
                pos = fr; break
            if d <= d1:
                u = (d - d0) / max(1e-6, d1 - d0)
                if self.style == "run":
                    # heel kicks up toward the seat early in the swing, then the knee drives forward and down
                    pos = fr + (to - fr) * (0.5 - 0.5 * math.cos(math.pi * u ** 0.85))
                    h = lk * self.st["lift"] * self.H * math.sin(math.pi * u ** 0.62)
                else:
                    pos = fr + (to - fr) * (0.5 - 0.5 * math.cos(math.pi * u))
                    h = lk * self.st["lift"] * self.H * math.sin(math.pi * u) ** 0.9
                return pos, h, u
            pos = to
        return pos, h, None

    def pose(self, t):
        H, st = self.H, self.st
        d, sp = self.dist(t)
        env = clamp(sp / max(1e-6, self.vmax))
        if self.D < 1:
            env = 0.0
        base = st["base"]
        R = self.rest
        out = dict(R)
        for k, v in base.items():
            out[k] = lerp(R[k], v, env)
        for k, v in self.extra.items():
            out[k] = v
        ph = (d / max(1e-6, self.s)) - st["phase0"]
        hp = out["hp"] - st["bob"] * env * math.cos(2 * math.pi * ph) * (1 if self.style != "run" else -1)
        # walking: lowest at the plant (cos=1 at integer phase). running: lowest at mid-stance, high in flight.
        if self.style == "run":
            hp = out["hp"] + st["bob"] * env * math.cos(2 * math.pi * (ph + 0.5))
        out["hp"] = hp
        out["x"] = self.x0 + self.face * d
        out["gy"] = self.gy; out["face"] = self.face; out["idle"] = 0.0
        rel = []
        for k, name in ((0, "N"), (1, "F")):
            pos, h, u = self.foot(k, d)
            dx = (pos - d) / H
            out["f%sx" % name] = dx
            out["f%sy" % name] = hp - h / H
            rel.append(dx)
        # accelerating leans forward, braking leans back
        T = self.t1 - self.t0; tt = t - self.t0
        acc = 0.0
        if self.r_in > 0 and tt < self.r_in:
            acc = 1.0
        elif self.r_out > 0 and tt > T - self.r_out:
            acc = -1.0
        out["lean"] += 0.05 * acc * (1.0 if self.style != "run" else 1.6) * (1 - abs(2 * env - 1)) * 2
        if self.arms is not None:
            for k in ("hNx", "hNy", "hFx", "hFy"):
                out[k] = self.arms[k]
        else:
            amp = st["arm"] * env
            sN = clamp(rel[0] / max(1e-6, 0.6 * self.s / H), -1.25, 1.25)
            sF = clamp(rel[1] / max(1e-6, 0.6 * self.s / H), -1.25, 1.25)
            for name, sw_ in (("N", sF), ("F", sN)):          # each arm swings with the opposite leg
                th = amp * sw_
                if self.style == "run":
                    al = th + 0.15
                    ex, ey = UPPER * math.sin(al), UPPER * math.cos(al)
                    bend = 1.45
                    hx, hy = ex + FORE * math.sin(al + bend), ey + FORE * math.cos(al + bend)
                    out["h%sx" % name], out["h%sy" % name] = lerp(R["h%sx" % name], hx, env), lerp(R["h%sy" % name], hy, env)
                else:
                    L = 0.312 - 0.035 * max(0.0, math.sin(th))
                    out["h%sx" % name] = lerp(R["h%sx" % name], L * math.sin(th) + 0.02, env)
                    out["h%sy" % name] = lerp(R["h%sy" % name], L * math.cos(th), env)
        out["head"] += 0.02 * env * math.sin(4 * math.pi * ph)
        return out


# ---- actor --------------------------------------------------------------------------------------------------------
def _vec(d):
    return np.array([float(d[k]) for k in FIELDS])


class _Key:
    __slots__ = ("t0", "t1", "fn", "ease", "kind")

    def __init__(self, t0, t1, fn, ease, kind):
        self.t0, self.t1, self.fn, self.ease, self.kind = t0, t1, fn, ease, kind


class Actor:
    def __init__(self, name, color, H=300.0, gy=860.0, x=400.0, face=1.0, seed=None, far_shade=0.78, alpha=1.0):
        self.name, self.color, self.H, self.gy0, self.x0, self.face0 = name, color, H, gy, x, face
        self.seed = (sum(map(ord, name)) % 97) / 9.7 if seed is None else seed
        self.far_shade, self.alpha = far_shade, alpha
        self.items = []                                    # _Key list sorted by t0
        self.looks, self.grips, self.emotes, self.offsets, self.adds = [], [], [], [], []
        self._last = dict(STAND, x=x, gy=gy, face=face)
        self._cache = (None, None)

    # -- authoring ----------------------------------------------------------------------------------------
    def key(self, t, pose, x=None, gy=None, face=None, ease=None, hold=0.0, **over):
        """arrive at `pose` at time t (blending from the previous item), hold for `hold` seconds."""
        d = dict(pose)
        d["x"] = self._last["x"] if x is None else x
        d["gy"] = self._last["gy"] if gy is None else gy
        d["face"] = self._last["face"] if face is None else face
        d.update(over)
        v = _vec(d)
        self.items.append(_Key(t, t + hold, (lambda tt, v=v: v), ease, "key"))
        self._last = d
        return self

    def walk(self, t0, t1, x1, style="walk", arms=None, extra=None, stop=True, start=True, rest=None, stance=None,
             step=None):
        x0 = self._last["x"]; gy = self._last["gy"]
        L = Locomotion(t0, t1, x0, x1, gy, self.H, style, arms, extra, stop, start, rest, stance, step)
        self.items.append(_Key(t0, t1, (lambda tt, L=L: _vec(L.pose(tt))), None, "walk"))
        self._last = dict(L.pose(t1)); self._last["x"] = x1
        return L

    def clip(self, t0, t1, fn):
        """procedural segment: fn(t) -> pose dict (complete)."""
        self.items.append(_Key(t0, t1, (lambda tt, fn=fn: _vec(fn(tt))), None, "clip"))
        self._last = dict(fn(t1))
        return self

    def look(self, t0, t1, target, fade=0.22, k=1.0):
        """head turns toward a world point (x, y) or callable t -> (x, y); head leads the blend."""
        self.looks.append((t0, t1, target, fade, k))
        return self

    def grip(self, t0, t1, hand, target, fade=0.16):
        """hand ('N' or 'F') pinned to a world point or callable t -> (x, y)."""
        self.grips.append((t0, t1, hand, target, fade))
        return self

    def offset(self, t0, t1, fn):
        """world-space root offset fn(t) -> (dx, dy) added to the pelvis (e.g. riding a moving cart)."""
        self.offsets.append((t0, t1, fn))
        return self

    def add(self, t0, t1, fn):
        """additive channel offsets fn(t) -> {channel: delta} during [t0, t1] (head shakes, nods, wobbles)."""
        self.adds.append((t0, t1, fn))
        return self

    def emote(self, t0, t1, kind):
        """'?', '!', 'strain', 'idea' marks above the head."""
        self.emotes.append((t0, t1, kind))
        return self

    # -- evaluation ------------------------------------------------------------------------------------------
    def _items(self):
        return sorted(self.items, key=lambda k: k.t0)

    def channels(self, t):
        it = self._items()
        if not it:
            return _vec(self._last)
        if t <= it[0].t0:
            return it[0].fn(it[0].t0)
        for i, k in enumerate(it):
            if k.t0 <= t <= k.t1:
                return k.fn(t)
            nxt = it[i + 1] if i + 1 < len(it) else None
            if nxt is None:
                return k.fn(k.t1)
            if k.t1 < t < nxt.t0:
                a, b = k.fn(k.t1), nxt.fn(nxt.t0)
                u = (t - k.t1) / max(1e-6, nxt.t0 - k.t1)
                return self._blend(a, b, u, nxt.ease)
        return it[-1].fn(it[-1].t1)

    @staticmethod
    def _blend(a, b, u, ease):
        out = np.empty(NF)
        if ease is None:
            e_root = smoother(u); e_body = io_back(u, 0.55); e_head = smoother(lead(u, 0.25))
            e_arm = io_back(lead(u, -0.10), 0.6); e_feet = smoother(u)
        else:
            e = ease
            e_root = e(u); e_body = e(u); e_head = e(lead(u, 0.2)); e_arm = e(lead(u, -0.08)); e_feet = e(u)
        for i in range(NF):
            out[i] = a[i] + (b[i] - a[i]) * e_root
        for i in _BODY:
            out[i] = a[i] + (b[i] - a[i]) * e_body
        i = IX["head"]; out[i] = a[i] + (b[i] - a[i]) * e_head
        for i in _HANDS:
            out[i] = a[i] + (b[i] - a[i]) * e_arm
        for i in _FEET:
            out[i] = a[i] + (b[i] - a[i]) * e_feet
        return out

    def joints(self, t, nolook=False):
        """skeleton at time t. nolook=True skips look-at (for props that feed a look target: no recursion)."""
        ck = (t, len(self.items), len(self.looks), len(self.grips), len(self.offsets), nolook)
        if self._cache[0] == ck:
            return self._cache[1]
        v = self.channels(t)
        g = dict(zip(FIELDS, v))
        for t0, t1, fn in self.adds:
            if t0 <= t <= t1:
                for k_, dv in fn(t).items():
                    g[k_] += dv
        H = self.H
        # idle breathing and strain tremble (deterministic)
        sd = self.seed
        idle, trem = g["idle"], g["tremble"]
        if idle > 0:
            br = math.sin(t * 2 * math.pi / 3.4 + sd)
            g["hp"] += 0.0035 * idle * br
            g["lean"] += 0.010 * idle * math.sin(t * 2 * math.pi / 5.1 + sd * 1.7)
            g["head"] += 0.035 * idle * math.sin(t * 2 * math.pi / 6.3 + sd * 2.3)
            g["hNy"] += 0.005 * idle * br; g["hFy"] += 0.005 * idle * math.sin(t * 2 * math.pi / 3.4 + sd + 0.6)
            g["curve"] += 0.010 * idle * br
        if trem > 0:
            n1 = math.sin(t * 71.0 + sd) * 0.6 + math.sin(t * 53.0 + 2 * sd) * 0.4
            n2 = math.sin(t * 61.0 + 3 * sd) * 0.6 + math.sin(t * 89.0 + sd) * 0.4
            g["x"] += 0.0045 * H * trem * n1
            g["lean"] += 0.012 * trem * n2
            g["hNx"] += 0.004 * trem * n2; g["hFx"] += 0.004 * trem * n1
            g["head"] += 0.02 * trem * n1
        f = g["face"]
        fs = 1.0 if f >= 0 else -1.0
        ox = oy = 0.0
        for t0, t1, fn in self.offsets:
            if t0 <= t <= t1:
                dx, dy = fn(t); ox += dx; oy += dy
        px = g["x"] + ox
        py = g["gy"] - (g["hp"] + g["yoff"]) * H + oy
        spin = g["spin"]
        lean = g["lean"]
        ux, uy = math.sin(lean) * f, -math.cos(lean)
        nbx, nby = -math.cos(lean) * f, -math.sin(lean)
        T = TORSO * H
        neck = (px + ux * T, py + uy * T)
        ctrl = ((px + neck[0]) / 2 + nbx * g["curve"] * T, (py + neck[1]) / 2 + nby * g["curve"] * T)
        sh = qbez((px, py), ctrl, neck, SHOULDER_AT)
        # head: continue the torso's end tangent, then tilt
        tx, ty = neck[0] - ctrl[0], neck[1] - ctrl[1]
        tl = math.hypot(tx, ty) or 1.0
        ang = math.atan2(tx / tl * fs, -ty / tl)                       # angle from vertical, toward facing
        hang = ang + g["head"]
        # look-at override (head leads with its own fade)
        for t0, t1, target, fade, kk in (() if nolook else self.looks):
            if t0 - fade <= t <= t1 + fade:
                w = smooth(clamp((t - (t0 - fade)) / fade)) * smooth(clamp((t1 + fade - t) / fade)) * kk
                tg = target(t) if callable(target) else target
                if tg is None:
                    continue
                dxh, dyh = (tg[0] - neck[0]) * fs, tg[1] - neck[1]
                elev = math.atan2(-dyh, max(abs(dxh), 1.0))            # + = target above the eyes
                rel = clamp(-0.55 * elev + 0.06, -0.42, 0.55)          # look up = tilt back, look down = nod
                hang = lerp(hang, ang + rel, w)
        hux, huy = math.sin(hang) * f, -math.cos(hang)
        hr = HEAD_R * H
        head = (neck[0] + hux * (NECK_GAP * H + hr), neck[1] + huy * (NECK_GAP * H + hr))
        # feet and hands (pose space -> world)
        footN = (px + f * g["fNx"] * H, py + g["fNy"] * H)
        footF = (px + f * g["fFx"] * H, py + g["fFy"] * H)
        handN = (sh[0] + f * g["hNx"] * H, sh[1] + g["hNy"] * H)
        handF = (sh[0] + f * g["hFx"] * H, sh[1] + g["hFy"] * H)
        for t0, t1, hand, target, fade in self.grips:
            if t0 - fade <= t <= t1 + fade:
                w = smooth(clamp((t - (t0 - fade)) / fade)) * smooth(clamp((t1 + fade - t) / fade))
                tg = target(t) if callable(target) else target
                if tg is None:
                    continue
                if hand == "N":
                    handN = (lerp(handN[0], tg[0], w), lerp(handN[1], tg[1], w))
                else:
                    handF = (lerp(handF[0], tg[0], w), lerp(handF[1], tg[1], w))
        kneeN, footN = ik2(px, py, footN[0], footN[1], THIGH * H, SHIN * H, -fs)
        kneeF, footF = ik2(px, py, footF[0], footF[1], THIGH * H, SHIN * H, -fs)
        elbN, handN = ik2(sh[0], sh[1], handN[0], handN[1], UPPER * H, FORE * H, fs)
        elbF, handF = ik2(sh[0], sh[1], handF[0], handF[1], UPPER * H, FORE * H, fs)
        J = dict(pelvis=(px, py), neck=neck, ctrl=ctrl, shoulder=sh, head=head, head_r=hr, head_ang=hang,
                 kneeN=kneeN, footN=footN, kneeF=kneeF, footF=footF, elbN=elbN, handN=handN, elbF=elbF, handF=handF,
                 face=f, spin=spin, gy=g["gy"] + oy, airborne=g["yoff"])
        self._cache = (ck, J)
        return J

    # -- drawing --------------------------------------------------------------------------------------------
    def draw(self, c, t, alpha=None, shadow=True, color=None):
        a = self.alpha if alpha is None else alpha
        if a <= 0.001:
            return
        J = self.joints(t)
        H = self.H
        col = color or self.color
        far = shade(col, self.far_shade)
        wl, wt = W_LIMB * H, W_TORSO * H
        spin = J["spin"]
        if spin:
            c.save(); c.rotate(math.degrees(spin), J["pelvis"][0], J["pelvis"][1])
        if shadow:
            lift = max(0.0, J["gy"] - max(J["footN"][1], J["footF"][1]))
            k = clamp(1.0 - lift / (0.9 * H))
            if k > 0.01 and not spin:
                xs = (J["footN"][0] + J["footF"][0]) / 2
                w = 0.17 * H + abs(J["footN"][0] - J["footF"][0]) * 0.6
                p = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, 0.42 * a * k),
                               MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.018 * H))
                c.drawOval(skia.Rect.MakeLTRB(xs - w, J["gy"] - 0.016 * H, xs + w, J["gy"] + 0.016 * H), p)

        def limb(p0, p1, p2, rgb):
            path = skia.Path(); path.moveTo(*p0); path.lineTo(*p1); path.lineTo(*p2)
            c.drawPath(path, _paint(rgb, a, wl))

        pv, sh = J["pelvis"], J["shoulder"]
        limb(sh, J["elbF"], J["handF"], far)
        limb(pv, J["kneeF"], J["footF"], far)
        limb(pv, J["kneeN"], J["footN"], col)
        tor = skia.Path(); tor.moveTo(*pv); tor.quadTo(*J["ctrl"], *J["neck"])
        c.drawPath(tor, _paint(col, a, wt))
        c.drawCircle(J["head"][0], J["head"][1], J["head_r"], _paint(col, a))
        limb(sh, J["elbN"], J["handN"], col)
        if spin:
            c.restore()
        self._draw_emotes(c, t, J, a)

    def _draw_emotes(self, c, t, J, a):
        H = self.H
        hx, hy, hr = J["head"][0], J["head"][1], J["head_r"]
        for t0, t1, kind in self.emotes:
            if not (t0 <= t <= t1 + 0.2):
                continue
            pin = out_back(clamp((t - t0) / 0.22), 2.2)
            pout = 1.0 - smooth(clamp((t - t1) / 0.2))
            s = pin * pout
            if s <= 0:
                continue
            col = (0.95, 0.94, 0.90)
            if kind in ("?", "!"):
                f = skia.Font(_bold_face(), 0.20 * H * s)
                w = f.measureText(kind)
                bob = 0.01 * H * math.sin((t - t0) * 6)
                c.drawString(kind, hx + 0.6 * hr * J["face"] - w / 2, hy - hr - 0.06 * H + bob, f, _paint(col, a * pout))
            elif kind == "strain":
                for i, angd in enumerate((-55, -25, 5)):
                    ang = math.radians(angd) - math.pi / 2 * 0
                    ph = (t - t0) * 9 + i * 1.3
                    r0 = hr * (1.35 + 0.08 * math.sin(ph)); r1 = r0 + 0.07 * H * s
                    dx, dy = math.sin(math.radians(angd + 20)) * -J["face"], -math.cos(math.radians(angd + 20))
                    c.drawLine(hx + dx * r0, hy + dy * r0, hx + dx * r1, hy + dy * r1, _paint(col, a * 0.9 * pout, 0.012 * H))
            elif kind == "idea":
                rr = 0.045 * H * s
                c.drawCircle(hx, hy - hr - 0.12 * H, rr, _paint((1.0, 0.82, 0.40), a * pout))
                for i in range(6):
                    an = i * math.pi / 3 + t
                    c.drawLine(hx + math.cos(an) * rr * 1.4, hy - hr - 0.12 * H + math.sin(an) * rr * 1.4,
                               hx + math.cos(an) * rr * 2.0, hy - hr - 0.12 * H + math.sin(an) * rr * 2.0,
                               _paint((1.0, 0.82, 0.40), a * pout, 0.008 * H))
