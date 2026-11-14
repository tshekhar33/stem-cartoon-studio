"""Pip, the presenter of "Odds That Lie": a stick figure rigged in 3D and drawn in 2D.

Why 3D: turning, walking in profile and reaching toward the viewer all foreshorten the way a real body does.
What makes the motion read as human:
- walking plans real footsteps; planted feet never slide, legs are solved with two-bone IK, the pelvis bobs
  (lowest when both feet are down), sways over the standing foot, and the arms swing against the legs;
- standing, the weight drifts from foot to foot (the knees follow through IK), the chest breathes, the eyes blink;
- every gesture eases in and out from wherever the hand already is (layered blending, no snapping), and the
  scene adds anticipation (a wind-up) and follow-through where it matters (throws);
- while talking, the mouth opens with the narration's loudness, and the head nods and the hands beat on
  stressed words (from ElevenLabs' word times).
All motion is a function of absolute scene time: schedule actions ahead (t in seconds), then add pip.mob().
"""
import json
from pathlib import Path
import numpy as np
from manim import VGroup, VMobject, Line, Circle, Dot, Ellipse, Polygon, always_redraw, CapStyleType

ROUND = dict(cap_style=CapStyleType.ROUND)

INK = '#16243A'; FAR = '#5E6E86'; FACE = '#FFFDF7'

# proportions in rig units (scale 1 = about 3.75 scene units tall)
HEAD_R, NECK, SPINE = .34, .12, 1.0
SH_W, SH_DROP, HIP_W = .31, .07, .12
UARM, FARM, HAND_R = .74, .66, .075
THIGH, SHIN, ANKLE_H, FOOT = .95, .93, .07, .25
STAND_H = (THIGH + SHIN) * .985 + ANKLE_H        # pelvis height standing: knees all but straight
D = np.pi / 180


def smooth(u):
    u = min(1., max(0., u)); return u * u * u * (u * (6 * u - 15) + 10)


def ease(u):                                       # ease in-out (cubic), for gestures
    u = min(1., max(0., u)); return 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2


def ease_back(u):                                  # a little overshoot, then settle (follow-through)
    u = min(1., max(0., u)); c = 1.4; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2


def bump(u): return float(np.sin(np.pi * u)) if 0 < u < 1 else 0.


def rot_y(a):
    c, s = np.cos(a), np.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def rot_x(a):                                      # +a tips +Y toward +Z (forward)
    c, s = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def rot_z(a):                                      # +a tips +Y toward -X
    c, s = np.cos(a), np.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def ik2(a, target, l1, l2, pole):
    """Two-bone IK: joint positions (mid, end) from root a toward target, bending toward pole."""
    d = target - a; dist = np.linalg.norm(d)
    if dist < 1e-6: d, dist = np.array([0., -1., 0.]), 1e-6
    dr = d / dist; dist = min(max(dist, abs(l1 - l2) + 1e-3), l1 + l2 - 1e-4)
    ca = (l1 * l1 + dist * dist - l2 * l2) / (2 * l1 * dist); sa = np.sqrt(max(0., 1 - ca * ca))
    pn = pole - np.dot(pole, dr) * dr
    if np.linalg.norm(pn) < 1e-6: pn = np.cross(dr, [0, 0, 1.]) if abs(dr[2]) < .9 else np.cross(dr, [1., 0, 0])
    pn = pn / np.linalg.norm(pn)
    return a + l1 * (ca * dr + sa * pn), a + dist * dr


class Track:
    """A keyed value. Each key starts at t and blends from whatever the value is then to v over dur."""
    def __init__(self, v0): self.keys = [(-1e9, np.array(v0, float), 0., ease)]

    def set(self, t, v, dur=.4, fn=ease):
        self.keys.append((t, np.array(v, float), dur, fn)); self.keys.sort(key=lambda k: k[0]); return t + dur

    def __call__(self, t):
        v = self.keys[0][1]
        for tk, vk, dk, fn in self.keys[1:]:
            if t < tk: break
            v = v + (vk - v) * (1. if dk <= 0 else fn((t - tk) / dk))
        return v


class Walk:
    """Footstep plan for a walk from x0 to x1 (rig units) starting at t0."""
    def __init__(self, t0, x0, x1, yaw0, yaw1, step=1.05, speed=1.9):
        self.t0, self.x0, self.x1 = t0, x0, x1
        self.dir = 1. if x1 > x0 else -1.; dist = abs(x1 - x0)
        n = max(1, int(round(dist / step))); s = dist / n; dt = s / speed
        self.n, self.s, self.dt = n, s, dt; self.T = (n + 1) * dt; self.t1 = t0 + self.T + .55 * dt
        self.wyaw = 90. * self.dir
        first = 'L' if self.dir > 0 else 'R'; other = 'R' if first == 'L' else 'L'
        st0, st1 = stance(x0, yaw0), stance(x1, yaw1)
        lat = {f: rot_y(self.wyaw * D) @ np.array([HIP_W * (1 if f == 'L' else -1), 0, 0]) for f in 'LR'}
        self.steps = {'L': [], 'R': []}; pos = dict(st0)
        for k in range(1, n + 1):
            f = first if k % 2 else other
            to = np.array([x0 + self.dir * k * s, 0, 0]) + lat[f]
            self.steps[f].append((t0 + (k - 1) * dt + .06 * dt, t0 + k * dt - .02 * dt, pos[f], to)); pos[f] = to
        last = first if n % 2 else other; close = other if last == first else first
        self.steps[close].append((t0 + n * dt + .05 * dt, t0 + (n + 1) * dt - .08 * dt, pos[close], st1[close])); pos[close] = st1[close]
        self.steps[last].append((t0 + (n + 1) * dt - .2 * dt, t0 + (n + 1) * dt + .5 * dt, pos[last], st1[last]))
        self.first = first

    def pelvis_x(self, t):
        u = min(max((t - self.t0) / self.T, 0.), 1.); r = 1. / (self.n + 1)       # trapezoid velocity: ramp one step
        vmax = 1. / (1. - r)
        if u < r: p = vmax * u * u / (2 * r)
        elif u > 1 - r: p = 1. - vmax * (1 - u) ** 2 / (2 * r)
        else: p = vmax * (u - r / 2)
        return self.x0 + (self.x1 - self.x0) * p

    def gait(self, t):
        """(pelvis bob, lateral sway sign, arm-swing amplitude factor, phase info) at t."""
        k = (t - self.t0) / self.dt; env = smooth(k) * smooth((self.T / self.dt) - k)
        return env, k

    def foot(self, f, t):
        """(base point on the floor, lift, pitch) for foot f at t, or None outside the walk."""
        steps = self.steps[f]; base = steps[0][2]; lift = 0.; pitch = 0.
        for a, b, p0, p1 in steps:
            if t < a:
                if a - t < .18: pitch = -22. * smooth(1 - (a - t) / .18)          # heel peels up before toe-off
                base = p0; break
            if t <= b:
                u = (t - a) / (b - a); g = smooth(u); hgt = .13 + .05 * min(1., np.linalg.norm(p1 - p0) / 2)
                return p0 + (p1 - p0) * g, hgt * bump(u) ** 1.1, -22. + 34. * smooth(u * 1.15)
            base = p1; pitch = 12. * (1 - smooth((t - b) / .12)) if t - b < .12 else 0.
        return base, lift, pitch


def stance(x, yaw):
    """Standing foot positions (feet a little apart, toes splayed) for root x and facing yaw."""
    R = rot_y(yaw * D)
    return {'L': np.array([x, 0, 0]) + R @ np.array([.19, 0, .02]), 'R': np.array([x, 0, 0]) + R @ np.array([-.19, 0, .02])}


EXPR = {   # mouth curve (corners up > 0), width, minimum opening, brow raise, brow tilt (inner up > 0), one brow extra
    'smile': (1., .15, 0., 0., 0., 0.), 'grin': (1.3, .18, .35, .02, 0., 0.), 'neutral': (.15, .13, 0., 0., 0., 0.),
    'surprised': (None, .09, .55, .06, .02, 0.), 'worried': (-.6, .13, 0., .03, .05, 0.), 'think': (-.15, .1, 0., 0., 0., .06),
    'sly': (.7, .14, 0., -.01, -.03, .04),
}


class Pip:
    def __init__(self, time_fn, x=0., floor=-3.9, scale=1., yaw=0., env=None, beats=(), seed=4):
        self.T, self.s, self.floor = time_fn, scale, floor
        self.walks = []; self.plants = [(-1e9, x / scale, yaw)]
        self.yaw, self.lean, self.twist = Track(yaw), Track(3.), Track(0.)
        self.crouch, self.shrug_, self.hop = Track(0.), Track(0.), Track(0.)
        self.headk = Track([0., 0., 0.])           # extra head yaw, pitch (down > 0), tilt, in degrees
        self.lookk = Track([0., 0., 0.])           # look-at: weight, world yaw, pitch (blended, so nothing jumps)
        self.expr_keys = [(-1e9, 'smile')]
        self.arm_keys = {'L': [(-1e9, 'rest', {}, 0.)], 'R': [(-1e9, 'rest', {}, 0.)]}
        self.env, self.beats = env, sorted(beats)
        rng = np.random.default_rng(seed); bt, self.blinks = 1.1, []
        while bt < 400: self.blinks.append(bt); bt += rng.uniform(2.2, 4.8)
        self.talk_from = []                        # (t0, t1) ranges where mouth follows the voice

    # ---------------- scheduling ----------------
    def walk_to(self, t, x, yaw_end=0., speed=1.9):
        x0 = self.root_x(t); w = Walk(t, x0, x / self.s, float(self.yaw(t)), yaw_end, speed=speed)
        self.walks.append(w); self.plants.append((w.t1, x / self.s, yaw_end)); self.plants.sort(key=lambda p: p[0])
        self.yaw.set(t, w.wyaw, .45); self.yaw.set(w.t0 + w.T - .35 * w.dt, yaw_end, .55)
        self.lean.set(t, 7., .4); self.lean.set(w.t0 + w.T - .2 * w.dt, 3., .5)
        return w.t1

    def face(self, t, yaw, dur=.45): return self.yaw.set(t, yaw, dur)

    def arm(self, t, side, mode, dur=.4, **p):
        for sd in ('LR' if side == 'both' else side):
            self.arm_keys[sd].append((t, mode, p, dur)); self.arm_keys[sd].sort(key=lambda k: k[0])
        return t + dur

    def expression(self, t, name): self.expr_keys.append((t, name)); self.expr_keys.sort(key=lambda k: k[0])

    def look(self, t, point=None, dur=.35):
        """Turn the head toward a scene point (None: back to the viewer)."""
        if point is None:
            k = self.lookk(t); return self.lookk.set(t, [0., k[1], 0.], dur)
        hx, hy = self.root_x(t) * self.s, self.floor + 3.4 * self.s
        dx, dy = point[0] - hx, point[1] - hy
        return self.lookk.set(t, [1., np.clip(dx / 2.2, -1, 1) * 65., -np.clip(dy / 3., -1, 1) * 22.], dur)

    def nod(self, t, amt=9.): self.beats.append(t); self.beats.sort()

    def shrug(self, t, hold=.7):
        self.shrug_.set(t, 1., .25); self.shrug_.set(t + .25 + hold, 0., .35)
        self.headk.set(t, [0, 0, 9.], .3); self.headk.set(t + .25 + hold, [0, 0, 0], .4)

    def talking(self, t0, t1): self.talk_from.append((t0, t1))

    def jump(self, t, h=.35):
        self.crouch.set(t, .18, .16); self.crouch.set(t + .16, 0., .12)
        self.hop.set(t + .16, h, .22, lambda u: np.sin(u * np.pi / 2)); self.hop.set(t + .38, 0., .22, lambda u: 1 - np.cos(u * np.pi / 2))
        self.crouch.set(t + .6, .14, .1); self.crouch.set(t + .7, 0., .3)

    # ---------------- evaluation ----------------
    def walk_at(self, t):
        for w in self.walks:
            if w.t0 <= t <= w.t1: return w
        return None

    def root_x(self, t):
        w = self.walk_at(t)
        if w: return w.pelvis_x(t)
        x = self.plants[0][1]
        for tp, xp, _ in self.plants:
            if tp <= t: x = xp
        return x

    def plant(self, t):
        p = self.plants[0]
        for q in self.plants:
            if q[0] <= t: p = q
        return p

    def mouth_open(self, t):
        if self.env is None or not any(a <= t <= b for a, b in self.talk_from): return 0.
        e, fps = self.env; i = int(t * fps)
        return float(e[i]) if 0 <= i < len(e) else 0.

    def beat(self, t):
        return sum(bump((t - b) / .38) for b in self.beats if b <= t < b + .38)

    def _arm_target(self, side, mode, p, t, B):
        sg = 1. if side == 'L' else -1.; Rb, sh = B['Rb'], B['sh'][side]
        S, fl = self.s, self.floor
        def world(P): return np.array([P[0] / S, (P[1] - fl) / S, P[2] / S if len(P) > 2 else 0.])
        pole = Rb @ np.array([sg * .35, -.3, -1.]); finger = False
        if mode == 'rest':
            sw = B['swing'][side]
            h = sh + Rb @ np.array([sg * .1, -1.36 + .14 * max(0., sw), .06 + sw])          # forward swing bends the elbow
        elif mode == 'talk':
            n = B['noise'][side]
            h = sh + Rb @ np.array([sg * (-.06 + .06 * n[0]), -.78 + .06 * n[1] - .08 * B['beat'] * (1 if side == 'L' else .6), .58 + .05 * n[2]])
            pole = Rb @ np.array([sg * .3, -1., -.45])
        elif mode == 'present':
            h = sh + Rb @ np.array([sg * .8, -.72 + .05 * B['noise'][side][1], .5]); pole = Rb @ np.array([sg * .7, -1., -.2])
        elif mode == 'point':
            P = world(p['at']); d = P - sh; L = np.linalg.norm(d)
            h = sh + d / L * min(L, (UARM + FARM) * .97); pole = Rb @ np.array([sg * .3, -1., -.4]); finger = True
        elif mode == 'hold':
            h = world(p['at']); pole = Rb @ np.array([sg * .8, -1., -.3]) if 'pole' not in p else np.array(p['pole'], float)
        elif mode == 'hips':
            h = B['pelvis'] + Rb @ np.array([sg * .27, .1, .03]); pole = Rb @ np.array([sg * 1., .2, -.4])
        elif mode == 'chin':
            h = B['head'] + B['Rh'] @ np.array([-sg * .02, -.36, .2]); pole = Rb @ np.array([sg * .3, -1., .2])
        elif mode == 'fold':
            h = B['chest'] + Rb @ np.array([-sg * .18, -.58, .34]); pole = Rb @ np.array([sg * .9, -1., .1])
        elif mode == 'cross':
            h = B['chest'] + Rb @ np.array([-sg * .3, -.44, .34]); pole = Rb @ np.array([sg * 1., -.5, .3])
        elif mode == 'shrug':
            h = sh + Rb @ np.array([sg * .58, -.84, .36]); pole = Rb @ np.array([sg * .3, -1., -.5])
        elif mode == 'up':
            h = sh + Rb @ np.array([sg * .22, 1.3, .08]); pole = Rb @ np.array([sg * 1., -.2, -.3])
        elif mode == 'wave':
            h = sh + Rb @ np.array([sg * (.38 + .13 * np.sin(2 * np.pi * 2.1 * t)), 1.08, .12]); pole = Rb @ np.array([sg * 1., -.6, -.2])
        elif mode == 'cheer':
            h = sh + Rb @ np.array([sg * .62, 1.12, .1]); pole = Rb @ np.array([sg * 1., -.3, -.3])
        elif mode == 'count':
            h = sh + Rb @ np.array([sg * .3, -.1, .5]); pole = Rb @ np.array([sg * 1., -.8, -.2])
        elif mode == 'facepalm':
            h = B['head'] + B['Rh'] @ np.array([sg * .02, .02, .3]); pole = Rb @ np.array([sg * .4, -1., .3])
        else:
            raise ValueError(mode)
        if 'dy' in p: h = h + np.array([0., p['dy'], 0.])                    # a quick lift (a flick, a beat)
        return h, pole, finger

    def _arm(self, side, t, B):
        keys = self.arm_keys[side]
        h, pole, fin = self._arm_target(side, keys[0][1], keys[0][2], t, B)
        fw = 1. if fin else 0.
        for tk, mode, p, dk in keys[1:]:
            if t < tk: break
            u = 1. if dk <= 0 else (p.get('fn', ease))((t - tk) / dk)
            h2, pole2, fin2 = self._arm_target(side, mode, p, t, B)
            h, pole, fw = h + (h2 - h) * u, pole + (pole2 - pole) * u, fw + ((1. if fin2 else 0.) - fw) * u
        return h, pole, fw

    def pose(self, t):
        """All joints at time t, in rig units (x along the floor, y up from the floor, z toward the viewer)."""
        w = self.walk_at(t); yaw = float(self.yaw(t)); px, pyaw = (self.plant(t)[1], self.plant(t)[2])
        rx = self.root_x(t); B = {}
        env, k = (w.gait(t) if w else (0., 0.))
        idle = 1. - env
        Ryaw = rot_y(yaw * D)
        shift = .045 * np.sin(2 * np.pi * t / 6.3 + .7) * idle                 # weight drifts foot to foot
        sway = (.035 * np.sin(np.pi * k) * env) if w else 0.
        bob = (-.045 * (1 + np.cos(2 * np.pi * k)) / 2 * env) if w else 0.
        hop = float(self.hop(t))
        pelvis = np.array([rx, STAND_H - .012 - abs(shift) * .35 - float(self.crouch(t)) + bob + hop, 0.]) + Ryaw @ np.array([shift + sway, 0, 0])
        tw, lean = float(self.twist(t)), float(self.lean(t))
        Rb = Ryaw @ rot_y(tw * D)
        Rt = Rb @ rot_x(lean * D) @ rot_z(-shift * 1.6)
        breath = .012 * np.sin(2 * np.pi * t / 3.9)
        chest = pelvis + Rt @ np.array([0, SPINE + breath, 0]); mid = pelvis + Rb @ rot_x(lean * .35 * D) @ np.array([0, SPINE / 2, 0])
        sc = chest + Rt @ np.array([0, -SH_DROP + .09 * float(self.shrug_(t)), 0])
        sh = {'L': sc + Rt @ np.array([SH_W, 0, 0]), 'R': sc + Rt @ np.array([-SH_W, 0, 0])}
        # head: look at the viewer by default (partly un-turning the body), plus look targets, nods, shrug tilt
        lk = self.lookk(t); hk = self.headk(t); bt = self.beat(t)
        world_yaw = yaw + tw
        want = (1 - lk[0]) * world_yaw * (.6 if w else .45) + lk[0] * lk[1]    # world yaw the face aims at (viewer = 0)
        rel = np.clip(want - world_yaw, -62., 62.) + hk[0]
        pitch = lk[0] * lk[2] + hk[1] + 7. * bt - lean * .5
        Rh = Rb @ rot_y(rel * D) @ rot_x(pitch * D) @ rot_z((hk[2] + shift * 25) * D)
        neck_top = chest + Rt @ np.array([0, NECK * .6, 0])
        head = neck_top + Rh @ np.array([0, NECK * .4 + HEAD_R, 0])
        B.update(Rb=Rb, Rt=Rt, Rh=Rh, sh=sh, chest=chest, head=head, pelvis=pelvis, beat=bt)
        # arm swing while walking: the arm opposite the stepping leg swings forward
        swing = {'L': 0., 'R': 0.}
        if w:
            step = int(np.floor(k)); u = k - step; A = .42 * env
            if 0 <= step < w.n + 1:
                mover = w.first if step % 2 == 0 else ('R' if w.first == 'L' else 'L')
                for sd in 'LR':
                    swing[sd] = (-A * np.cos(np.pi * u)) if sd != mover else (A * np.cos(np.pi * u))
        B['swing'] = swing
        B['noise'] = {sd: np.array([np.sin(t * f1 + o) * .6 + np.sin(t * f2 + o * 2) * .4 for f1, f2 in ((1.3, 2.9), (1.7, 3.3), (1.1, 2.3))])
                      for sd, o in (('L', 0.), ('R', 2.1))}
        arms = {}
        for sd in 'LR':
            h, pole, fw = self._arm(sd, t, B)
            elbow, wrist = ik2(sh[sd], h, UARM, FARM, pole)
            arms[sd] = (elbow, wrist, fw)
        # legs: hips to planted (or swinging) feet
        Rp = Ryaw @ rot_y(tw * .3 * D)
        hips = {'L': pelvis + Rp @ np.array([HIP_W, 0, 0]), 'R': pelvis + Rp @ np.array([-HIP_W, 0, 0])}
        st = stance(px, pyaw); legs = {}
        for sd in 'LR':
            if w: base, lift, fp = w.foot(sd, t)
            else: base, lift, fp = st[sd], 0., 0.
            fyaw = (w.wyaw if (w and abs(yaw - w.wyaw) < 30) else pyaw) + (8 if sd == 'L' else -8)
            Rf = rot_y(fyaw * D)
            heel_up = max(0., -np.sin(fp * D)) * FOOT * .9
            ankle = base + np.array([0, ANKLE_H + lift + heel_up + hop, 0])
            toe = ankle + Rf @ rot_x(-fp * D) @ np.array([0, -ANKLE_H * .8, FOOT])
            pole = Rp @ np.array([(1 if sd == 'L' else -1) * .15, 0, 1.])
            knee, ank = ik2(hips[sd], ankle, THIGH, SHIN, pole)
            legs[sd] = (hips[sd], knee, ank, ank + (toe - ankle))
        return dict(pelvis=pelvis, mid=mid, chest=chest, neck=neck_top, head=head, Rh=Rh, sh=sh, arms=arms, legs=legs, yaw=yaw, hop=hop)

    def expr_at(self, t):
        e = self.expr_keys[0][1]
        for tk, name in self.expr_keys:
            if tk <= t: e = name
        return e

    # ---------------- drawing ----------------
    def P(self, v): return np.array([v[0] * self.s, self.floor + v[1] * self.s, 0.])

    def draw(self, t):
        q = self.pose(t); S = self.s; lw = 13 * S; g = VGroup()
        pz = q['pelvis'][2]
        g.add(Ellipse(width=1.05 * S, height=.16 * S, stroke_width=0).set_fill(INK, .13).move_to(self.P([q['pelvis'][0], 0, 0])))
        segs = []                                          # (depth, mobject)
        def seg(a, b, z, width=lw):
            far = z < pz - .03
            segs.append((z, Line(self.P(a), self.P(b), stroke_width=width, color=FAR if far else INK, **ROUND)))
        for sd in 'LR':
            hp, kn, an, toe = q['legs'][sd]
            z = (hp[2] + kn[2] + an[2]) / 3
            for a, b in ((hp, kn), (kn, an), (an, toe)): seg(a, b, z)
        for sd in 'LR':
            el, wr, fw = q['arms'][sd]; sh = q['sh'][sd]; z = (el[2] + wr[2]) / 2 + .001
            seg(sh, el, z); seg(el, wr, z)
            far = z < pz - .03; col = FAR if far else INK
            fa = (wr - el) / max(1e-6, np.linalg.norm(wr - el))
            segs.append((z + .0005, Circle(radius=HAND_R * S, stroke_width=0).set_fill(col, 1).move_to(self.P(wr + fa * .04))))
            if fw > .05:
                segs.append((z + .0006, Line(self.P(wr + fa * .05), self.P(wr + fa * (.05 + .17 * fw)), stroke_width=lw * .62, color=col, **ROUND)))
        body = VMobject(stroke_width=lw, color=INK, **ROUND).set_points_smoothly([self.P(q['pelvis']), self.P(q['mid']), self.P(q['chest']), self.P(q['neck'])])
        shl = Line(self.P(q['sh']['L']), self.P(q['sh']['R']), stroke_width=lw, color=INK, **ROUND)
        segs.append((pz, VGroup(shl, body)))
        hd = self.draw_head(q, t); segs.append((pz + .01, hd))
        for _, m in sorted(segs, key=lambda x: x[0]): g.add(m)
        return g

    def draw_head(self, q, t):
        S = self.s; C, Rh = q['head'], q['Rh']; g = VGroup()
        g.add(Circle(radius=HEAD_R * S, color=INK, stroke_width=9 * S).set_fill(FACE, 1).move_to(self.P(C)))
        def on(u, v, out=1.):
            z = np.sqrt(max(0., HEAD_R ** 2 - u * u - v * v)); loc = np.array([u, v, z * out]); return C + Rh @ loc, (Rh @ loc)[2]
        name = self.expr_at(t); curve, wdt, omin, brow, tilt, one = EXPR[name]
        blink = any(b <= t < b + .13 for b in self.blinks)
        for sg in (1, -1):                                   # eyes and brows
            p, z = on(sg * .115, .05)
            if z < .04: continue
            if blink: g.add(Line(self.P(p + np.array([-.045, 0, 0])), self.P(p + np.array([.045, 0, 0])), stroke_width=7 * S, color=INK, **ROUND))
            else: g.add(Dot(self.P(p), radius=.05 * S, color=INK))
            up = brow + (one if sg > 0 else 0.)
            b0, _ = on(sg * .08, .15 + up + tilt); b1, _ = on(sg * .16, .15 + up - tilt * .6)
            g.add(Line(self.P(b0), self.P(b1), stroke_width=6 * S, color=INK, **ROUND))
        o = max(omin, self.mouth_open(t)); mc, zc = on(0., -.13)
        if zc > .03:
            if curve is None:                                # surprised: an "O"
                pts = [on(.045 * np.cos(a) * (1 + .3 * o), -.13 + .055 * np.sin(a) * (1 + .5 * o))[0] for a in np.linspace(0, 2 * np.pi, 16)]
                g.add(Polygon(*[self.P(p) for p in pts], stroke_width=4 * S, color=INK).set_fill(INK, 1))
            else:
                us = np.linspace(-wdt / 2, wdt / 2, 9)
                top = [on(u, -.13 + curve * .036 * (2 * u / wdt) ** 2 - curve * .013)[0] for u in us]
                if o < .08:
                    g.add(VMobject(stroke_width=5.5 * S, color=INK).set_points_smoothly([self.P(p) for p in top]))
                else:
                    bot = [on(u, -.13 + curve * .036 * (2 * u / wdt) ** 2 - curve * .013 - o * .1 * (1 - (2 * u / wdt) ** 2))[0] for u in us[::-1]]
                    g.add(Polygon(*[self.P(p) for p in top + bot], stroke_width=4 * S, color=INK).set_fill('#5A2A2A', 1))
        return g

    def hand(self, t, side):
        """Scene position of a hand (for props held in it)."""
        q = self.pose(t); return self.P(q['arms'][side][1])

    def mob(self): return always_redraw(lambda: self.draw(self.T()))


def voice_envelope(wav, fps=100):
    """Mouth opening (0..1) per 1/fps s from the narration's loudness: fast attack, slower release."""
    import soundfile as sf
    x, sr = sf.read(str(wav)); x = x.mean(1) if x.ndim > 1 else x
    hop = sr // fps; n = len(x) // hop
    rms = np.sqrt(np.array([np.mean(x[i * hop:(i + 1) * hop] ** 2) for i in range(n)]) + 1e-12)
    db = 20 * np.log10(rms); lo, hi = np.percentile(db, 30), np.percentile(db, 97)
    v = np.clip((db - lo - 4) / (hi - lo - 4), 0, 1)
    out = np.zeros_like(v); a = 0.
    for i, x_ in enumerate(v):
        a = a + (x_ - a) * (.6 if x_ > a else .25); out[i] = a
    return out, fps


def stress_beats(word_times, lines, min_gap=.9):
    """Head-nod / hand-beat times: long words and numbers, at most one every min_gap s."""
    nums = {'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'twelve', 'hundred', 'thousand', 'half', 'never', 'always'}
    out = []
    for lid in lines:
        for w, t in word_times[lid]:
            c = w.lower().strip(".,?!:;'…\"")
            if (len(c) >= 7 or c in nums or any(ch.isdigit() for ch in c)) and (not out or t - out[-1] >= min_gap):
                out.append(t)
    return out
