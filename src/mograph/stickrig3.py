"""Stick-figure rig v3: a joint-angle skeleton driven by normative human gait curves.

What is new against rig v2 (stickrig.py, kept unchanged for the films already made with it):
  - Legs are driven by hip, knee and ankle angles taken from a person's measured gait cycle (normal adult walking,
    sagittal plane), fitted with a short Fourier series, instead of a sine-arc foot path.
  - Feet with heel-toe roll. The pelvis height comes from the ground contact of the lowest sole point (so the body
    bobs because the legs do), and the forward motion comes from a pivot lock on that contact point (no foot slide).
  - Walk duration comes from distance and pace (steps per minute, step length); the stride is tuned so the figure arrives
    exactly at the target x. Start: a weight shift before the first step. Stop: knees absorb and settle.
  - Poses are authored as angles; feet stay flat and planted while the body moves between poses.
  - Drawing: tapered limbs, feet and hands, darker far limbs, a rim light on the lit side, contact shadows, an
    optional pilot cap that shows the facing direction.

    a = Actor3(H=300, x=400, ground=880, color=PIP, cap=True)
    t = a.walk(1.0, 1100)              # returns the arrival time
    a.key(t + 0.6, POSES["tap"])
    a.look(t, t + 2, (1300, 400))
    a.bake()                          # once, after authoring
    a.draw(canvas, t)
"""
import math

import numpy as np
import skia

from .ease import clamp, lerp, smooth, smoother
from .stickrig import ik2, io_back, lead

# ---- proportions (fractions of standing height H, feet to top of head) ---------------------------------------------
THIGH, SHIN, ANKLE_H, FOOT = 0.235, 0.235, 0.030, 0.085
TORSO, NECK, HEAD_R = 0.275, 0.018, 0.100
UPPER, FORE = 0.158, 0.150
SHOULDER_AT = 0.90                 # shoulders sit this far up the torso curve
PELVIC_TILT = 10.0                 # deg: gait-lab hip angles are thigh-to-pelvis; the pelvis tips forward ~10 deg

R_THIGH, R_SHIN, R_UPPER, R_FORE = (0.030, 0.022), (0.022, 0.016), (0.021, 0.016), (0.016, 0.013)
R_TORSO, R_NECK, R_HAND, R_HEEL, R_TOE = (0.031, 0.035), (0.024, 0.018), 0.017, 0.016, 0.010

CHANNELS = ("hN", "kN", "aN", "hF", "kF", "aF", "sN", "eN", "sF", "eF", "lean", "curve", "head", "idle")
CI = {k: i for i, k in enumerate(CHANNELS)}


def _deg(v):
    return v * math.pi / 180.0


# ---- normative gait curves (degrees; heel strike of this leg at phase 0) -----------------------------------------
# Approximations of normal adult walking (Winter; Perry & Burnfield): hip flexion (thigh relative to pelvis),
# knee flexion, ankle dorsiflexion. Arms: shoulder flexion opposing the same-side hip, elbow flexion.
WALK_KEYS = {
    "hip": [(0, 28), (10, 25), (30, 8), (52, -11), (62, -5), (72, 12), (86, 33), (100, 28)],
    "knee": [(0, 4), (14, 18), (38, 4), (48, 8), (62, 40), (72, 62), (84, 38), (96, 4), (100, 4)],
    "ankle": [(0, 0), (7, -6), (30, 7), (48, 11), (62, -17), (72, -6), (82, 2), (100, 0)],
}


def _fourier(keys, n=7, samples=400):
    """Least-squares Fourier fit of a periodic key list [(percent, value)] -> callable f(phase in [0, 1))."""
    xs = np.array([k[0] for k in keys], float) / 100.0
    ys = np.array([k[1] for k in keys], float)
    grid = np.linspace(0, 1, samples, endpoint=False)
    vals = np.interp(grid, xs, ys, period=1.0)
    # smooth the piecewise-linear interpolation with a low-order Fourier series (no corners, periodic)
    F = np.fft.rfft(vals) / samples
    F[n + 1:] = 0

    def f(ph):
        ph = ph % 1.0
        out = F[0].real
        for k in range(1, n + 1):
            out += 2 * (F[k].real * math.cos(2 * math.pi * k * ph) - F[k].imag * math.sin(2 * math.pi * k * ph))
        return out
    return f


HIP_F, KNEE_F, ANKLE_F = (_fourier(WALK_KEYS[k]) for k in ("hip", "knee", "ankle"))


def gait_frame(phase, amp=1.0, stride=1.0):
    """Angles for a walk at `phase` (near leg's cycle). amp blends from standing (0) to full gait (1); stride scales
    the hip excursion (longer or shorter steps). Returns a channel dict (thigh angles from vertical)."""
    st = POSES["stand"]
    out = dict(st)
    for leg, ph in (("N", phase), ("F", phase + 0.5)):
        hip = (HIP_F(ph) - 8.5) * stride + 8.5 - PELVIC_TILT
        knee = KNEE_F(ph) * (0.70 + 0.30 * stride)
        ankle = ANKLE_F(ph)
        out["h" + leg] = lerp(st["h" + leg], hip, amp)
        out["k" + leg] = lerp(st["k" + leg], knee, amp)
        out["a" + leg] = lerp(st["a" + leg], ankle, amp)
        # the arm on this side swings against this leg, lagging a little
        hip_l = HIP_F(ph - 0.04)
        sh = -0.62 * (hip_l - 11.0) * (0.65 + 0.35 * stride)
        el = 16.0 + 0.45 * max(0.0, sh) + 4.0 * math.sin(2 * math.pi * (ph - 0.1))
        out["s" + leg] = lerp(st["s" + leg], sh, amp)
        out["e" + leg] = lerp(st["e" + leg], el, amp)
    out["lean"] = lerp(st["lean"], 4.0 + 3.0 * max(0.0, stride - 1.0) + 1.0 * math.cos(4 * math.pi * phase), amp)
    out["head"] = lerp(st["head"], -2.0 - 0.6 * math.cos(4 * math.pi * phase), amp)   # head steadier than the body
    out["idle"] = 1.0 - amp
    return out


# ---- poses (angles in degrees; thigh h from vertical, + forward; knee k flexion; ankle a dorsiflexion or None = keep
# the foot flat; shoulder s from vertical, + forward; elbow e flexion; lean + forward; head + nod down) -------------
def P(**kw):
    d = dict(hN=2.0, kN=3.0, aN=None, hF=-2.5, kF=3.0, aF=None, sN=4.0, eN=12.0, sF=-3.0, eF=10.0,
             lean=2.0, curve=0.03, head=0.0, idle=1.0)
    d.update(kw)
    for leg in ("N", "F"):
        if d["a" + leg] is None:            # flat foot: ankle cancels the shin angle
            d["a" + leg] = -(d["h" + leg] - d["k" + leg])
    return d


# Pace presets: (steps a minute, step length in H). Calibrated on the reference figure, which walks at about
# 190 steps a minute and 1.3 body heights a second (a stylised brisk walk; real adults ~110 and 0.75 H/s).
PACES = {"stroll": (120.0, 0.36), "walk": (165.0, 0.44), "brisk": (185.0, 0.48), "scurry": (215.0, 0.40)}

POSES = {}
POSES["stand"] = P()
POSES["look_up"] = P(head=-24, lean=-3, curve=-0.02)
POSES["look_down"] = P(head=20, lean=6, curve=0.06)
POSES["point"] = P(sN=82, eN=6, head=-2)
POSES["point_up"] = P(sN=150, eN=10, head=-26, lean=-3)
POSES["shrug"] = P(sN=22, eN=100, sF=18, eF=96, head=7, curve=0.06)
POSES["think"] = P(sN=28, eN=138, head=9, curve=0.06)
POSES["tap"] = P(sN=68, eN=34, lean=5, head=-6)
POSES["hold_low"] = P(sN=14, eN=62)                                       # a lantern or tape held at the waist
POSES["crouch"] = P(hN=72, kN=112, hF=62, kF=118, lean=52, curve=0.16, head=-18, sN=58, eN=24, sF=40, eF=30,
                    idle=0.35)
POSES["hinge"] = P(hN=48, kN=34, hF=40, kF=30, lean=70, curve=0.12, head=-12, sN=70, eN=10, sF=55, eF=14, idle=0.4)
POSES["hands_hips"] = P(sN=-14, eN=118, sF=-18, eF=112)
POSES["wave_a"] = P(sN=150, eN=40, head=-4)
POSES["wave_b"] = P(sN=150, eN=5, head=-4)


def pose_vec(d):
    return np.array([float(d[k]) for k in CHANNELS])


def vec_pose(v):
    return {k: float(v[i]) for i, k in enumerate(CHANNELS)}


# ---- forward kinematics ---------------------------------------------------------------------------------------------
def leg_points(h, k, a, H):
    """Leg in the facing frame, hip at the origin, +x forward, +y down. Returns knee, ankle, heel, toe, sole points."""
    hr, al = _deg(h), _deg(h - k)
    knee = (THIGH * H * math.sin(hr), THIGH * H * math.cos(hr))
    ank = (knee[0] + SHIN * H * math.sin(al), knee[1] + SHIN * H * math.cos(al))
    be = _deg(h - k + a)                                  # foot angle: + = toe up
    fd = (math.cos(be), -math.sin(be))
    nd = (math.sin(be), math.cos(be))                     # sole normal, pointing down
    heel = (ank[0] - 0.22 * FOOT * H * fd[0] + ANKLE_H * H * nd[0], ank[1] - 0.22 * FOOT * H * fd[1] + ANKLE_H * H * nd[1])
    toe = (ank[0] + 0.78 * FOOT * H * fd[0] + ANKLE_H * H * nd[0], ank[1] + 0.78 * FOOT * H * fd[1] + ANKLE_H * H * nd[1])
    return knee, ank, heel, toe


def lowest(ch, H):
    """(relative x, relative y) of the lowest sole point among both feet, hip at the origin, facing +x."""
    best = None
    for leg in ("N", "F"):
        _, _, heel, toe = leg_points(ch["h" + leg], ch["k" + leg], ch["a" + leg], H)
        for p in (heel, toe):
            if best is None or p[1] > best[1] + 1e-9:
                best = p
    return best


# ---- the actor -------------------------------------------------------------------------------------------------------
class _Seg:
    __slots__ = ("t0", "t1", "kind", "fn", "ease", "anchor")

    def __init__(self, t0, t1, kind, fn, ease=None, anchor="low"):
        self.t0, self.t1, self.kind, self.fn, self.ease, self.anchor = t0, t1, kind, fn, ease, anchor


# Optional on-disk cache of solved walks (step count and stride for a distance, height and pace). Set
# WALK_CACHE_PATH before authoring; the solve is deterministic, so the cache only saves start-up time.
WALK_CACHE_PATH = None
_WC = {}


def _walk_cache():
    if WALK_CACHE_PATH and not _WC.get("_loaded"):
        import json, os
        if os.path.exists(WALK_CACHE_PATH):
            try:
                _WC.update(json.load(open(WALK_CACHE_PATH)))
            except ValueError:
                pass
        _WC["_loaded"] = True
    return _WC


def _walk_cache_store(key, n, stride):
    _WC[key] = [n, stride]
    if WALK_CACHE_PATH:
        import json
        json.dump({k: v for k, v in _WC.items() if k != "_loaded"}, open(WALK_CACHE_PATH, "w"))


class Actor3:
    def __init__(self, H=300.0, x=400.0, ground=880.0, face=1.0, color=(1.0, 0.62, 0.41), cap=False,
                 cap_color=(0.11, 0.16, 0.26), band_color=(0.957, 0.773, 0.259), far_shade=0.70,
                 light=(-0.55, -0.83), rim=(0.97, 0.95, 0.91), seed=1.7):
        self.H, self.ground, self.color, self.cap = H, ground, color, cap
        self.cap_color, self.band_color, self.far_shade = cap_color, band_color, far_shade
        self.light, self.rim, self.seed = light, rim, seed
        self.x_start, self.face0 = x, face
        self.segs = []
        self.faces = [(-1e9, face)]               # (time, facing) keys; turns blend over 0.32 s
        self.looks, self.grips, self.adds, self.offsets = [], [], [], []
        self._last_t, self._last_pose = 0.0, dict(POSES["stand"])
        self._table = None

    # -- authoring ----------------------------------------------------------------------------------------------------
    def key(self, t, pose, ease=None, hold=0.0, anchor="low"):
        """Arrive at `pose` (an angle dict) at time t, blending from wherever the actor was; hold it `hold` s."""
        v = pose_vec(pose)
        self.segs.append(_Seg(t, t + hold, "pose", lambda tt, v=v: v, ease, anchor))
        self._last_t, self._last_pose = t + hold, dict(pose)
        return t + hold

    def turn(self, t, face):
        self.faces.append((t, face))
        return self

    def walk(self, t0, x1, pace="walk", cadence=None, x0=None):
        """Walk from the current x (or x0) to x1 starting at t0. Returns arrival time.
        pace: "stroll" | "walk" | "brisk" | "scurry" (steps a minute and step length, see PACES), or give cadence.
        The number of steps and the stride scale are chosen so the arrival is exact; the facing turns to x1."""
        H = self.H
        start_x = self._x_at_authoring() if x0 is None else x0
        D = abs(x1 - start_x)
        face = 1.0 if x1 >= start_x else -1.0
        if face != self._face_at(t0):
            self.turn(t0 - 0.30, face)
        pc, step_h = PACES[pace]
        cadence = pc if cadence is None else cadence
        nominal = step_h * H
        n = max(2, int(round(D / nominal)))
        sps = cadence / 60.0
        dur = n / sps

        def dist(stride, n_):
            # pivot-lock integration: the contact point (lowest sole point) stays still in the world
            dur_ = n_ / sps
            steps = int(dur_ * 240) + 1
            x = 0.0
            prev_ch = self._walk_channels(0.0, dur_, stride, n_)
            for i in range(1, steps + 1):
                ch = self._walk_channels(min(dur_, i / 240.0), dur_, stride, n_)
                p_new = lowest(ch, H)
                # contact point chosen at the new state; compare its relative x before and after
                leg, which = _contact(ch, H)
                q_old = _point(prev_ch, H, leg, which)
                x -= (p_new[0] - q_old[0])
                prev_ch = ch
            return x

        key = f"{H:.3f}|{D:.3f}|{cadence:.3f}|{step_h:.4f}"
        cached = _walk_cache().get(key)
        lo, hi = 0.45, 1.6
        if cached:
            n, lo = int(cached[0]), float(cached[1])
            hi = lo
        for _ in range(0 if cached else 3):               # widen the step count if the stride is out of range
            if dist(lo, n) > D:
                n = max(1, n - 1)
            elif dist(hi, n) < D:
                n += 1
            else:
                break
        for _ in range(0 if cached else 28):
            mid = 0.5 * (lo + hi)
            if dist(mid, n) < D:
                lo = mid
            else:
                hi = mid
        stride = 0.5 * (lo + hi)
        if not cached:
            _walk_cache_store(key, n, stride)
        dur = n / sps
        self.segs.append(_Seg(t0, t0 + dur, "walk",
                              lambda tt, t0=t0, dur=dur, stride=stride, n=n: pose_vec(
                                  self._walk_channels(tt - t0, dur, stride, n)), None, "contact"))
        self._last_t, self._last_pose = t0 + dur, self._walk_channels(dur, dur, stride, n)
        self._walk_targets = getattr(self, "_walk_targets", []) + [(t0, t0 + dur, start_x, x1)]
        return t0 + dur

    @staticmethod
    def _walk_channels(tt, dur, stride, n):
        """Phase runs 0 -> n/2 cycles; amplitude ramps in over the first ~0.55 step and out over the last ~0.7 step."""
        u = clamp(tt / max(1e-6, dur))
        phase = 0.5 * n * u
        step = 1.0 / n
        amp = smoother(clamp(u / (0.55 * step))) * smoother(clamp((1.0 - u) / (0.70 * step)))
        return gait_frame(phase, amp, stride)

    def look(self, t0, t1, target, fade=0.25, k=1.0):
        self.looks.append((t0, t1, target, fade, k))
        return self

    def grip(self, t0, t1, hand, target, fade=0.22):
        self.grips.append((t0, t1, hand, target, fade))
        return self

    def add(self, t0, t1, fn):
        """additive channel deltas fn(t) -> {channel: degrees} (nods, waves, shrugs)."""
        self.adds.append((t0, t1, fn))
        return self

    def offset(self, t0, t1, fn):
        """world-space root offset fn(t) -> (dx, dy), e.g. riding in a moving cab."""
        self.offsets.append((t0, t1, fn))
        return self

    def _face_at(self, t):
        f = self.faces[0][1]
        for i, (tk, fk) in enumerate(self.faces[1:], 1):
            pf = self.faces[i - 1][1]
            if t < tk:
                break
            u = smoother(clamp((t - tk) / 0.32))
            f = lerp(pf, fk, u)
        return f

    def _x_at_authoring(self):
        wt = getattr(self, "_walk_targets", [])
        return wt[-1][3] if wt else self.x_start

    # -- evaluation ------------------------------------------------------------------------------------------------------
    def channels(self, t):
        segs = sorted(self.segs, key=lambda s: s.t0)
        if not segs:
            return pose_vec(POSES["stand"])
        if t <= segs[0].t0:
            return segs[0].fn(segs[0].t0)
        for i, s in enumerate(segs):
            if s.t0 <= t <= s.t1:
                return s.fn(t)
            nxt = segs[i + 1] if i + 1 < len(segs) else None
            if nxt is None:
                return s.fn(s.t1)
            if s.t1 < t < nxt.t0:
                a, b = s.fn(s.t1), nxt.fn(nxt.t0)
                u = (t - s.t1) / max(1e-6, nxt.t0 - s.t1)
                return self._blend(a, b, u, nxt.ease)
        return segs[-1].fn(segs[-1].t1)

    @staticmethod
    def _blend(a, b, u, ease):
        out = np.empty(len(CHANNELS))
        if ease is None:
            e_leg, e_body, e_head, e_arm = smoother(u), io_back(u, 0.45), smoother(lead(u, 0.22)), io_back(lead(u, -0.12), 0.5)
        else:
            e_leg = e_body = ease(u); e_head = ease(lead(u, 0.2)); e_arm = ease(lead(u, -0.1))
        for i, k in enumerate(CHANNELS):
            e = e_leg
            if k in ("lean", "curve"):
                e = e_body
            elif k == "head":
                e = e_head
            elif k[0] in "se":
                e = e_arm
            out[i] = a[i] + (b[i] - a[i]) * e
        return out

    def _raw(self, t):
        ch = vec_pose(self.channels(t))
        for t0, t1, fn in self.adds:
            if t0 <= t <= t1:
                for k, dv in fn(t).items():
                    ch[k] += dv
        idle = ch["idle"]
        if idle > 0:                                          # breathing, a slow weight shift, small head drift
            sd = self.seed
            br = math.sin(2 * math.pi * 0.26 * t + sd)
            ws = math.sin(2 * math.pi * 0.19 * t + 2.1 * sd)
            ch["kN"] += 1.3 * idle * br; ch["kF"] += 1.3 * idle * br
            ch["hN"] += 1.2 * idle * ws; ch["hF"] += 1.2 * idle * ws
            ch["aN"] -= 1.2 * idle * ws; ch["aF"] -= 1.2 * idle * ws
            ch["lean"] += 0.7 * idle * math.sin(2 * math.pi * 0.21 * t + 1.3 * sd)
            ch["head"] += 1.6 * idle * math.sin(2 * math.pi * 0.14 * t + 2.7 * sd)
            ch["sN"] += 1.0 * idle * br; ch["sF"] += 1.0 * idle * math.sin(2 * math.pi * 0.26 * t + sd + 0.7)
            ch["curve"] += 0.008 * idle * br
        return ch

    def bake(self, t_end=None, rate=240):
        """Integrate the root: x by the pivot lock, y by ground contact. Call once after authoring."""
        segs = sorted(self.segs, key=lambda s: s.t0)
        t0 = min([s.t0 for s in segs] + [0.0]) - 0.5
        t1 = (max([s.t1 for s in segs] + [0.0]) + 3.0) if t_end is None else t_end
        n = int((t1 - t0) * rate) + 2
        ts = t0 + np.arange(n) / rate
        xs = np.empty(n); ys = np.empty(n)
        x = self.x_start
        prev = None
        for i, t in enumerate(ts):
            ch = self._raw(t)
            f = self._face_at(t)
            low = lowest(ch, self.H)
            if prev is not None:
                leg, which = _contact(ch, self.H)
                q_old = _point(prev, self.H, leg, which)
                q_new = _point(ch, self.H, leg, which)
                x -= (q_new[0] - q_old[0]) * (1 if f >= 0 else -1) * min(1.0, abs(f) * 1.0 + 0.0)
            xs[i] = x
            ys[i] = self.ground - low[1]
            prev = ch
        # pin walk endpoints exactly (removes the small drift from face blends and pose holds)
        for (wa, wb, xa, xb) in getattr(self, "_walk_targets", []):
            ia, ib = int((wa - t0) * rate), int((wb - t0) * rate)
            ia, ib = max(0, ia), min(n - 1, ib)
            if ib > ia:
                err_a, err_b = xs[ia] - xa, xs[ib] - xb
                corr = np.zeros(n)
                corr[:ia] = err_a
                corr[ia:ib + 1] = np.linspace(err_a, err_b, ib - ia + 1)
                corr[ib + 1:] = err_b
                xs -= corr
        self._table = (t0, rate, xs, ys)
        return self

    def root(self, t):
        if self._table is None:
            self.bake()
        t0, rate, xs, ys = self._table
        f = (t - t0) * rate
        i = int(clamp(math.floor(f), 0, len(xs) - 2)); u = clamp(f - i, 0, 1)
        x = xs[i] + (xs[i + 1] - xs[i]) * u
        y = ys[i] + (ys[i + 1] - ys[i]) * u
        for a, b, fn in self.offsets:
            if a <= t <= b:
                dx, dy = fn(t); x += dx; y += dy
        return x, y

    def joints(self, t):
        H = self.H
        ch = self._raw(t)
        f = self._face_at(t)
        fs = 1.0 if f >= 0 else -1.0
        px, py = self.root(t)

        def W(p):                                              # facing frame -> world
            return (px + f * p[0], py + p[1])
        legs = {}
        for leg in ("N", "F"):
            knee, ank, heel, toe = leg_points(ch["h" + leg], ch["k" + leg], ch["a" + leg], H)
            legs[leg] = (W(knee), W(ank), W(heel), W(toe))
        # torso: a gentle bow from pelvis to neck
        lr = _deg(ch["lean"])
        ux, uy = math.sin(lr), -math.cos(lr)
        T = TORSO * H
        neck = (ux * T, uy * T)
        bow = ch["curve"] * T
        ctrl = (neck[0] / 2 + math.cos(lr) * bow, neck[1] / 2 + math.sin(lr) * bow)
        def bez(u):
            a = (1 - u) ** 2; b = 2 * (1 - u) * u; c = u * u
            return (b * ctrl[0] + c * neck[0], b * ctrl[1] + c * neck[1])
        sh = bez(SHOULDER_AT)
        spine = [W(bez(u)) for u in (0.0, 0.33, 0.66, 1.0)]
        # head continues the spine's end tangent, then tilts (+ nods toward facing)
        tx, ty = neck[0] - ctrl[0], neck[1] - ctrl[1]
        ang = math.atan2(tx, -ty) + _deg(ch["head"])
        # look-at
        for a, b, target, fade, kk in self.looks:
            if a - fade <= t <= b + fade:
                w = smooth(clamp((t - (a - fade)) / fade)) * smooth(clamp((b + fade - t) / fade)) * kk
                tg = target(t) if callable(target) else target
                if tg is None:
                    continue
                nw = W(neck)
                dxh, dyh = (tg[0] - nw[0]) * fs, tg[1] - nw[1]
                elev = math.atan2(-dyh, max(abs(dxh), 1.0))
                want = clamp(math.atan2(tx, -ty) - 0.55 * elev + 0.05, -0.55, 0.65)
                ang = lerp(ang, want, w)
        hdir = (math.sin(ang), -math.cos(ang))
        head = (neck[0] + hdir[0] * (NECK * H + HEAD_R * H), neck[1] + hdir[1] * (NECK * H + HEAD_R * H))
        arms = {}
        for side in ("N", "F"):
            s, e = _deg(ch["s" + side]), _deg(ch["e" + side])
            elb = (sh[0] + UPPER * H * math.sin(s), sh[1] + UPPER * H * math.cos(s))
            hand = (elb[0] + FORE * H * math.sin(s + e), elb[1] + FORE * H * math.cos(s + e))
            arms[side] = [W(elb), W(hand)]
        shw = W(sh)
        for a, b, side, target, fade in self.grips:
            if a - fade <= t <= b + fade:
                w = smooth(clamp((t - (a - fade)) / fade)) * smooth(clamp((b + fade - t) / fade))
                tg = target(t) if callable(target) else target
                if tg is None:
                    continue
                hx = lerp(arms[side][1][0], tg[0], w); hy = lerp(arms[side][1][1], tg[1], w)
                elb, hand = ik2(shw[0], shw[1], hx, hy, UPPER * H, FORE * H, fs)
                arms[side] = [elb, hand]
        return dict(pelvis=(px, py), spine=spine, neck=W(neck), shoulder=shw, head=W(head), head_ang=ang * f, face=f,
                    legs=legs, arms=arms, ground=self.ground)

    def hand(self, t, side="N"):
        return self.joints(t)["arms"][side][1]

    # -- drawing ------------------------------------------------------------------------------------------------------------
    def draw(self, c, t, alpha=1.0, shadow=True, desat=0.0):
        if alpha <= 0.002:
            return
        J = self.joints(t)
        H = self.H
        base = _desat(self.color, desat)
        far = tuple(v * self.far_shade for v in base)
        far = tuple(lerp(v, w, 0.12) for v, w in zip(far, (0.09, 0.14, 0.23)))
        if shadow:
            for leg in ("N", "F"):
                _, ank, heel, toe = J["legs"][leg]
                lift = max(0.0, J["ground"] - max(heel[1], toe[1]))
                k = clamp(1.0 - lift / (0.25 * H))
                if k > 0.02:
                    cx = (heel[0] + toe[0]) / 2
                    w = 0.075 * H
                    p = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, 0.38 * alpha * k),
                                   MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.012 * H))
                    c.drawOval(skia.Rect.MakeLTRB(cx - w, J["ground"] - 0.012 * H, cx + w, J["ground"] + 0.010 * H), p)
        layer = alpha < 0.999
        if layer:
            c.saveLayerAlpha(None, int(alpha * 255))
        lx, ly = self.light
        ro = 0.0065 * H
        rim = skia.Paint(AntiAlias=True, Color=skia.Color4f(*self.rim, 0.42))

        def limb_shapes(leg_or_arm, side):
            shapes = []
            if leg_or_arm == "leg":
                knee, ank, heel, toe = J["legs"][side]
                pv = J["pelvis"]
                shapes += [(pv, knee, R_THIGH), (knee, ank, R_SHIN)]
                mid = ((heel[0] + toe[0]) / 2, (heel[1] + toe[1]) / 2)
                lift = (ank[0] - mid[0], ank[1] - mid[1])
                hl = (heel[0] + 0.35 * lift[0], heel[1] + 0.35 * lift[1])
                tl = (toe[0] + 0.25 * lift[0], toe[1] + 0.25 * lift[1])
                shapes += [(hl, tl, (R_HEEL, R_TOE)), (ank, hl, (R_SHIN[1], R_HEEL))]
            else:
                elb, hand = J["arms"][side]
                shapes += [(J["shoulder"], elb, R_UPPER), (elb, hand, R_FORE)]
            return shapes

        def paint_shapes(shapes, col, with_rim):
            p = skia.Paint(AntiAlias=True, Color=skia.Color4f(*col, 1.0))
            if with_rim:
                for a, b, r in shapes:
                    _capsule(c, (a[0] + lx * ro, a[1] + ly * ro), (b[0] + lx * ro, b[1] + ly * ro), r[0] * H, r[1] * H, rim)
            for a, b, r in shapes:
                _capsule(c, a, b, r[0] * H, r[1] * H, p)

        # far side first
        paint_shapes(limb_shapes("arm", "F"), far, False)
        hF = J["arms"]["F"][1]
        c.drawCircle(hF[0], hF[1], R_HAND * H, skia.Paint(AntiAlias=True, Color=skia.Color4f(*far, 1.0)))
        paint_shapes(limb_shapes("leg", "F"), far, False)
        # torso and near leg
        sp = J["spine"]
        torso = [(sp[0], sp[1], (R_TORSO[0], lerp(R_TORSO[0], R_TORSO[1], 0.4))),
                 (sp[1], sp[2], (lerp(R_TORSO[0], R_TORSO[1], 0.4), R_TORSO[1])),
                 (sp[2], sp[3], (R_TORSO[1] * 0.9, R_NECK[1]))]
        paint_shapes(limb_shapes("leg", "N") + torso, base, True)
        # head and cap
        hx, hy = J["head"]
        hr = HEAD_R * H
        c.drawCircle(hx + lx * ro, hy + ly * ro, hr, rim)
        c.drawCircle(hx, hy, hr, skia.Paint(AntiAlias=True, Color=skia.Color4f(*base, 1.0)))
        if self.cap:
            _cap(c, hx, hy, hr, J["head_ang"], J["face"], _desat(self.cap_color, desat), _desat(self.band_color, desat),
                 self.rim)
        # near arm last
        paint_shapes(limb_shapes("arm", "N"), base, True)
        hN = J["arms"]["N"][1]
        c.drawCircle(hN[0] + lx * ro, hN[1] + ly * ro, R_HAND * H, rim)
        c.drawCircle(hN[0], hN[1], R_HAND * H, skia.Paint(AntiAlias=True, Color=skia.Color4f(*base, 1.0)))
        if layer:
            c.restore()


def _contact(ch, H):
    """(leg, 'heel' or 'toe') of the lowest sole point."""
    best, key = None, None
    for leg in ("N", "F"):
        _, _, heel, toe = leg_points(ch["h" + leg], ch["k" + leg], ch["a" + leg], H)
        for name, p in (("heel", heel), ("toe", toe)):
            if best is None or p[1] > best + 1e-9:
                best, key = p[1], (leg, name)
    return key


def _point(ch, H, leg, which):
    _, _, heel, toe = leg_points(ch["h" + leg], ch["k" + leg], ch["a" + leg], H)
    return heel if which == "heel" else toe


def _desat(rgb, k):
    if k <= 0:
        return rgb
    g = 0.3 * rgb[0] + 0.59 * rgb[1] + 0.11 * rgb[2]
    return tuple(lerp(v, g, k) for v in rgb)


def _capsule(c, a, b, ra, rb, paint):
    """Tapered capsule from a (radius ra) to b (radius rb)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy)
    c.drawCircle(a[0], a[1], ra, paint)
    c.drawCircle(b[0], b[1], rb, paint)
    if L < 1e-6 or L <= abs(ra - rb):
        return
    ux, uy = dx / L, dy / L
    s = (ra - rb) / L
    k = math.sqrt(max(0.0, 1 - s * s))
    path = skia.Path()
    for sign in (1, -1):
        nx, ny = -uy * sign, ux * sign
        ox, oy = nx * k + ux * s, ny * k + uy * s
        if sign == 1:
            path.moveTo(a[0] + ox * ra, a[1] + oy * ra)
            path.lineTo(b[0] + ox * rb, b[1] + oy * rb)
        else:
            path.lineTo(b[0] + ox * rb, b[1] + oy * rb)
            path.lineTo(a[0] + ox * ra, a[1] + oy * ra)
    path.close()
    c.drawPath(path, paint)


def _cap(c, hx, hy, hr, ang, face, crown_col, band_col, rim_col):
    """Peaked pilot cap: a flat crown that flares toward the top, a coloured band, and a visor pointing where the
    figure faces. Through a turn (|face| < 1) the crown narrows and the visor foreshortens to a front view."""
    c.save()
    c.translate(hx, hy)
    c.rotate(math.degrees(ang))
    fs = 1.0 if face >= 0 else -1.0
    sq = max(0.12, abs(face))
    fill = skia.Paint(AntiAlias=True, Color=skia.Color4f(*crown_col, 1.0))
    edge = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.0, hr * 0.045),
                      Color=skia.Color4f(*rim_col, 0.55))
    edge.setStrokeJoin(skia.Paint.kRound_Join)
    yb, yt = -hr * 0.50, -hr * 1.18                     # band line and crown top
    lean = fs * hr * 0.16 * sq                          # the crown tips forward a little
    crown = skia.Path()
    crown.moveTo(-hr * 0.86, yb)
    crown.lineTo(-hr * 1.02 + lean, yt + hr * 0.10)
    crown.quadTo(lean, yt - hr * 0.06, hr * 1.02 + lean, yt + hr * 0.10)
    crown.lineTo(hr * 0.86, yb)
    crown.close()
    c.drawPath(crown, fill)
    c.drawPath(crown, edge)
    band = skia.Rect.MakeLTRB(-hr * 0.88, yb - hr * 0.17, hr * 0.88, yb + hr * 0.01)
    c.drawRect(band, skia.Paint(AntiAlias=True, Color=skia.Color4f(*band_col, 1.0)))
    visor = skia.Path()
    xa = fs * hr * 0.55
    xb = fs * hr * (0.62 + 0.62 * sq)
    visor.moveTo(xa, yb - hr * 0.02)
    visor.quadTo(fs * hr * (0.95 + 0.35 * sq), yb - hr * 0.04, xb, yb + hr * 0.20)
    visor.lineTo(fs * hr * 0.70, yb + hr * 0.16)
    visor.close()
    c.drawPath(visor, fill)
    c.drawPath(visor, edge)
    c.restore()
