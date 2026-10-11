"""Motion test reel for the stick-figure rig v2 (for user approval before the film is staged).

Eight short sets, each testing one family of human motion:
1 walk, stop, breathe, look up       2 pick up, throw, track, catch     3 effort: static friction, then shuffle push
4 sit down, talk, stand up           5 run, jump, skydive arch           6 float (astronaut)
7 skateboard push-apart (pair)       8 elevator: heavier, normal, lighter

    python -m mograph.render --film projects/newton_mechanics/rig_test.py --scale 0.5 --out rig_test.mp4
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import skia
import nl
from nl import paint, text, eyebrow, CHALK, GREY, PIP, NOVA, VEL, FORCE, ACC, GOLD
from mograph.ease import clamp, lerp, smooth, smoother, out_cubic, out_back, window
import mograph.stickrig as R
from mograph.stickrig import Actor, P

GY = 820.0
HH = 300.0


def in_hand(J, key="handN", r=17.0):
    x, y = J[key]
    return (x, y - r * 0.6)


# ---------------------------------------------------------------------------------------------------------------
class SetWalk:
    title, dur = "walk · stop · breathe · look", 6.4

    def __init__(self):
        a = self.a = Actor("pip", PIP, H=HH, gy=GY, x=-180)
        a.key(0.0, R.STAND, x=-180)
        a.walk(0.15, 3.35, 820)
        a.key(3.75, R.STAND, hold=0.2)
        a.look(4.05, 5.15, (1250, 140))
        a.emote(4.2, 5.2, "?")
        a.key(5.55, R.SHRUG, hold=0.35)
        a.key(6.25, R.STAND)

    def draw(self, c, t):
        nl.floor_line(c, GY)
        self.a.draw(c, t)


class SetThrow:
    title, dur = "pick up · throw · head tracks · catch · drop", 8.2
    G = 1050.0

    def __init__(self):
        a = self.a = Actor("pip", PIP, H=HH, gy=GY, x=720)
        self.bx0 = 1010.0
        a.key(0.0, R.STAND, x=720)
        a.walk(0.15, 1.15, 905, style="walk")
        a.look(0.3, 1.9, (self.bx0, GY - 17))
        a.key(1.62, R.PICKUP, x=905, hold=0.12)
        self.t_pick = 1.66
        a.grip(1.40, self.t_pick + 0.05, "N", (self.bx0, GY - 17))
        a.key(2.25, R.HOLD_FRONT, ease=R.SOFT, hold=0.25)
        wind = P(hp=0.40, lean=0.22, curve=0.10, head=-0.28, fNx=0.07, fFx=-0.07, hNx=0.02, hNy=0.25, hFx=-0.10,
                 hFy=0.22, idle=0.2)
        a.key(2.95, wind, ease=R.SOFT, hold=0.10)                      # anticipation crouch
        self.t_rel = 3.30
        a.key(self.t_rel, R.REACH_UP, ease=R.SNAP)                      # explosive extension
        a.key(3.75, R.THROW_FOLLOW, hold=0.55)
        self.t_catch = self.t_rel + 1.75
        a.key(self.t_catch - 0.18, R.CATCH, ease=R.SOFT)
        hc = a.joints(self.t_catch)["handN"]                            # catch point (before any grip)
        hr = a.joints(self.t_rel)["handN"]
        self.p_rel, self.p_catch = (hr[0], hr[1] - 10), (hc[0], hc[1] - 10)
        T = self.t_catch - self.t_rel
        self.vx = (self.p_catch[0] - self.p_rel[0]) / T
        self.vy = (self.p_rel[1] - self.p_catch[1] + 0.5 * self.G * T * T) / T
        absorb = P(hp=0.44, lean=0.05, curve=0.06, head=0.0, hNx=0.17, hNy=0.02, hFx=0.15, hFy=0.04)
        a.key(self.t_catch + 0.22, absorb, ease=R.SOFT)                  # give with the catch
        a.key(self.t_catch + 0.75, R.HOLD_FRONT, hold=0.5)
        self.t_drop = self.t_catch + 1.45
        a.look(self.t_rel - 0.15, self.t_catch + 0.1, self.ball)
        a.look(self.t_drop - 0.1, self.dur, self.ball)
        a.key(self.t_drop + 0.25, R.STAND)
        a.emote(self.t_drop + 0.6, self.dur, "!")

    def ball(self, t):
        a = self.a
        if t < self.t_pick:
            return (self.bx0, GY - 17)
        if t < self.t_rel:
            return in_hand(a.joints(t, nolook=True))
        if t < self.t_catch:
            u = t - self.t_rel
            return (self.p_rel[0] + self.vx * u, self.p_rel[1] - self.vy * u + 0.5 * self.G * u * u)
        if t < self.t_drop:
            return in_hand(a.joints(t, nolook=True))
        p0 = in_hand(a.joints(self.t_drop, nolook=True))
        u = t - self.t_drop
        y0, h = p0[1], GY - 17 - p0[1]
        tf = math.sqrt(2 * h / self.G)
        x = p0[0] + 60 * u
        if u < tf:
            return (x, y0 + 0.5 * self.G * u * u)
        v = self.G * tf * 0.55; u2 = u - tf
        while v > 40:
            tb = 2 * v / self.G
            if u2 < tb:
                return (x, GY - 17 - (v * u2 - 0.5 * self.G * u2 * u2))
            u2 -= tb; v *= 0.55
        return (x, GY - 17)

    def draw(self, c, t):
        nl.floor_line(c, GY)
        self.a.draw(c, t)
        bx, by = self.ball(t)
        nl.ball(c, bx, by)


class SetPush:
    title, dur = "effort: static friction holds, then the shuffle push", 9.6

    def __init__(self):
        a = self.a = Actor("pip", PIP, H=HH, gy=GY, x=180)
        self.cx0, self.cw, self.ch = 1040.0, 240.0, 210.0
        a.key(0.0, R.STAND, x=180)
        a.walk(0.15, 2.3, 935)
        a.key(2.75, R.PUSH_SET, x=935, hold=0.15)
        a.key(4.0, R.PUSH, x=920, ease=R.SOFT, tremble=0.7, hold=2.0)   # lean builds; back foot slides to brace
        a.emote(4.0, 6.2, "strain")
        self.t_go = 6.2
        PUSHW = dict(R.PUSH)
        ext = {k: R.PUSH[k] for k in ("hp", "lean", "curve", "head")}
        ext["lean"] = 0.58; ext["tremble"] = 0.15
        self.L = a.walk(self.t_go, 9.0, 920 + 300, style="shuffle", rest=dict(PUSHW, tremble=0.7), extra=ext,
                        arms={k: R.PUSH[k] for k in ("hNx", "hNy", "hFx", "hFy")})
        a.key(9.45, R.PUSH_SET, x=1220)
        for hand, dy in (("N", -142), ("F", -128)):
            a.grip(2.65, 9.6, hand, (lambda t, dy=dy: (self.crate_x(t), GY + dy)))

    def crate_x(self, t):
        if t <= self.t_go:
            return self.cx0
        return self.cx0 + self.L.dist(t)[0]

    def draw(self, c, t):
        nl.floor_line(c, GY)
        x = self.crate_x(t)
        nl.crate(c, x, GY, self.cw, self.ch)
        # applied force vs friction (colour-coded): equal while it holds, friction drops once it slides
        f = smooth(clamp((t - 3.0) / 1.0)) * (1 - smooth(clamp((t - 9.2) / 0.3)))
        if f > 0:
            fa = 150 * smooth(clamp((t - 3.0) / 1.5))
            nl.arrow(c, x + 20, GY - 105, x + 20 + fa, GY - 105, FORCE, f, 6, 20)
            fr = fa if t < self.t_go else lerp(fa, fa * 0.6, smooth(clamp((t - self.t_go) / 0.4)))
            nl.arrow(c, x + self.cw - 10, GY - 8, x + self.cw - 10 - fr, GY - 8, ACC, f, 6, 20)
            text(c, "push", x + 30, GY - 122, "sans_sb", 24, FORCE, f)
            text(c, "friction", x + self.cw - 14, GY - 26, "sans_sb", 24, ACC, f, "r")
        self.a.draw(c, t)


class SetSit:
    title, dur = "sit down · talk · stand up · walk off", 8.0
    CX = 1010.0

    def __init__(self):
        a = self.a = Actor("pip", PIP, H=HH, gy=GY, x=1700, face=-1)
        a.key(0.0, R.STAND, x=1700, face=-1)
        a.walk(0.15, 2.4, 945)
        a.key(2.75, R.STAND, hold=0.1)
        mid = P(hp=0.34, lean=0.62, curve=0.16, head=-0.12, fNx=0.14, fFx=0.10, hNx=0.16, hNy=0.18, hFx=0.12,
                hFy=0.20, idle=0.2)
        a.key(3.3, mid, x=982, ease=R.SOFT)                             # lean forward, hips back toward the seat
        a.key(3.75, R.SIT, x=1012, ease=R.SOFT, hold=0.45)              # settle upright
        a.key(4.6, R.SIT_LEAN, hold=0.5)
        a.key(5.5, R.SIT, hold=0.25)
        a.key(6.15, mid, x=982, ease=R.SOFT)                            # head and chest lead the rise
        a.key(6.55, R.STAND, x=945, ease=R.SOFT)
        a.walk(6.8, 8.0, 520, stop=False)
        seat = HH * (R.SIT["hp"] - R.W_TORSO / 2)
        self.seat = seat

    def draw(self, c, t):
        nl.floor_line(c, GY)
        nl.chair(c, self.CX + 8, GY, self.seat, face=-1, w=118)
        self.a.draw(c, t)


class SetJump:
    title, dur = "run · take off · reach · skydive arch", 7.4
    TOP = 700.0
    EDGE = 1320.0

    def __init__(self):
        a = self.a = Actor("pip", PIP, H=HH, gy=self.TOP, x=-260)
        a.key(0.0, R.STAND, x=-260, gy=self.TOP)
        self.L = a.walk(0.1, 2.05, 1150, style="run", stop=False)
        self.t_off = 2.30
        self.x_off = 1262.0
        a.key(self.t_off, R.JUMP_TUCK, x=self.x_off)
        self.vx, self.v0, self.g, self.vt = 330.0, 760.0, 1500.0, 1250.0
        a.clip(self.t_off + 0.06, self.dur, self.air)

    def yfall(self, u):
        """height gained (px, up +) after take-off: up throw then drag-limited fall."""
        v0, g, vt = self.v0, self.g, self.vt
        ta = v0 / g
        if u < ta:
            return v0 * u - 0.5 * g * u * u
        h = v0 * v0 / (2 * g); w = u - ta
        return h - (vt * vt / g) * math.log(math.cosh(g * w / vt))

    def air(self, t):
        u = t - self.t_off
        k = smoother(clamp((u - 0.0) / 0.32))
        k2 = smoother(clamp((u - 0.45) / 0.75))
        out = {}
        for f in R.FIELDS:
            v1 = lerp(R.JUMP_TUCK[f], R.JUMP_REACH[f], k)
            out[f] = lerp(v1, R.SKYDIVE[f], k2)
        out["lean"] = lerp(lerp(R.JUMP_TUCK["lean"], R.JUMP_REACH["lean"], k), R.SKYDIVE["lean"], R.io_back(clamp((u - 0.45) / 0.75), 0.5))
        out["x"] = self.x_off + self.vx * u * (1 - 0.45 * smooth(clamp((u - 0.6) / 1.5)))
        out["gy"] = self.TOP; out["face"] = 1.0
        out["yoff"] = self.yfall(u) / self.a.H
        out["tremble"] = 0.25 * k2; out["idle"] = 0.0
        wob = math.sin(u * 5.3) * 0.03 * k2
        out["hNy"] += wob; out["hFy"] -= wob; out["fNy"] += wob * 0.6
        return out

    def cam(self, t):
        if t < self.t_off:
            return 0.0, 0.0
        J = self.a.joints(t)
        return max(0.0, J["pelvis"][0] - 1150.0), max(0.0, J["pelvis"][1] - 470.0)

    def draw(self, c, t):
        cx, cy = self.cam(t)
        c.save(); c.translate(-cx, -cy)
        nl.ledge(c, -100, self.EDGE, self.TOP, bottom=self.TOP + 3200)
        self.a.draw(c, t, shadow=t < self.t_off + 0.05)
        c.restore()
        if cy > 40:                                                     # wind streaks while falling
            k = clamp((cy - 40) / 400)
            for i in range(14):
                x = 200 + (i * 211) % 1600
                ph = ((t * 1.9 + i * 0.37) % 1.0)
                y = 1180 - ph * 1400
                c.drawLine(x, y, x, y + 90, paint(CHALK, 0.18 * k, 2.0))


class SetFloat:
    title, dur = "float: everything falls together (astronaut)", 6.4

    def __init__(self):
        a = self.a = Actor("nova", NOVA, H=HH, gy=GY, x=900)
        a.clip(0.0, self.dur, self.drift)

    def drift(self, t):
        out = {}
        for f in R.FIELDS:
            ph = {"fNx": 0.0, "fNy": 0.4, "fFx": 1.3, "fFy": 1.9, "hNx": 2.2, "hNy": 2.7, "hFx": 3.4, "hFy": 3.9,
                  "head": 1.0, "lean": 0.6, "curve": 1.6}.get(f, 0.0)
            k = 0.5 - 0.5 * math.cos(2 * math.pi * t / 5.6 + ph)
            out[f] = lerp(R.FLOAT_A[f], R.FLOAT_B[f], k)
        out["x"] = 860 + 40 * t
        out["gy"] = GY; out["face"] = 1.0; out["idle"] = 0.0; out["tremble"] = 0.0
        out["yoff"] = (90 + 26 * math.sin(t * 0.9)) / HH
        out["spin"] = 0.10 * math.sin(t * 0.55) + 0.05 * t
        return out

    def draw(self, c, t):
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(230, 190, 1690, 930), 120, 120)
        c.drawRRect(rr, paint(nl.PROP_FILL, 0.55))
        c.drawRRect(rr, paint(CHALK, 0.45, 3.0))
        for i in range(5):
            x = 330 + i * 300
            c.drawLine(x, 190, x, 930, paint(nl.DIMG, 0.35, 2.0))
        # a floating pen keeps its own slow spin
        px, py = 1290 - 20 * t, 430 + 18 * math.sin(t * 1.1); ang = t * 0.7
        c.drawLine(px - 40 * math.cos(ang), py - 40 * math.sin(ang), px + 40 * math.cos(ang), py + 40 * math.sin(ang),
                   paint(GOLD, 0.95, 7.0))
        self.a.draw(c, t, shadow=False)


class SetSkate:
    title, dur = "push apart on skateboards: equal and opposite", 6.6

    def __init__(self):
        b = HH * 0.065                                                  # board deck height under the feet
        self.gyb = GY - 24
        p = self.p = Actor("pip", PIP, H=HH, gy=self.gyb, x=862)
        n = self.n = Actor("nova", NOVA, H=HH, gy=self.gyb, x=1058, face=-1)
        self.t_push = 1.55
        for act, face, x in ((p, 1, 862), (n, -1, 1058)):
            act.key(0.0, R.SKATE, x=x, face=face)
            reach = P(hp=0.45, lean=0.10, curve=0.02, head=0.02, fNx=0.10, fFx=-0.10, hNx=0.27, hNy=0.03, hFx=0.25,
                      hFy=0.05)
            act.key(0.9, reach, hold=0.4)
            act.key(self.t_push + 0.18, R.SKATE_PUSHED, ease=R.SNAP, hold=0.6)
            act.key(self.t_push + 1.5, R.SKATE, hold=2.0)
            act.offset(self.t_push, self.dur, (lambda t, face=face: (-face * self.slide(t), 0.0)))
        mid = (960.0, self.gyb - 0.62 * HH)
        p.grip(0.85, self.t_push + 0.02, "N", (mid[0] - 3, mid[1])); p.grip(0.85, self.t_push + 0.02, "F", (mid[0] - 3, mid[1] + 12))
        n.grip(0.85, self.t_push + 0.02, "N", (mid[0] + 3, mid[1])); n.grip(0.85, self.t_push + 0.02, "F", (mid[0] + 3, mid[1] + 12))

    def slide(self, t):
        u = max(0.0, t - self.t_push)
        v0, dec = 420.0, 70.0
        tu = min(u, v0 / dec)
        k = smoother(clamp(u / 0.22))
        return k * (v0 * tu - 0.5 * dec * tu * tu)

    def draw(self, c, t):
        nl.floor_line(c, GY)
        s = self.slide(t)
        nl.skateboard(c, 862 - s, GY, roll=-s)
        nl.skateboard(c, 1058 + s, GY, roll=s)
        if t > self.t_push - 0.05:
            k = window(t, self.t_push - 0.05, self.t_push + 1.6, 0.15, 0.4)
            nl.arrow(c, 900 - s, GY - 250, 900 - s - 150, GY - 250, FORCE, k, 6, 20)
            nl.arrow(c, 1020 + s, GY - 250, 1020 + s + 150, GY - 250, FORCE, k, 6, 20)
        self.p.draw(c, t); self.n.draw(c, t)


class SetLift:
    title, dur = "elevator: heavier speeding up, lighter slowing down", 6.6
    FL = 800.0

    def __init__(self):
        a = self.a = Actor("pip", PIP, H=HH, gy=self.FL, x=960)
        a.key(0.0, R.STAND, x=960)
        a.key(1.25, R.SQUASH, ease=R.SOFT, tremble=0.25, hold=1.0)      # floor pushes harder: knees give
        a.emote(1.3, 2.3, "strain")
        a.key(2.85, R.STAND, ease=R.SOFT, hold=0.9)
        light = P(hp=0.488, lean=-0.04, curve=-0.06, head=-0.22, hNx=0.12, hNy=0.16, hFx=0.08, hFy=0.17, idle=0.4,
                  fNx=0.04, fFx=-0.04)
        a.key(4.15, light, ease=R.SOFT, hold=1.0)
        a.key(5.9, R.STAND)

    def vel(self, t):
        if t < 0.8: return 0.0
        if t < 2.4: return 900 * smooth((t - 0.8) / 1.6)
        if t < 3.7: return 900.0
        if t < 5.3: return 900 * (1 - smooth((t - 3.7) / 1.6))
        return 0.0

    def draw(self, c, t):
        # shaft rails scroll down as the cab rises
        y = 0.0; dt = 1 / 60.0; tt = 0.0
        while tt < t:
            y += self.vel(tt) * dt; tt += dt
        for i in range(-1, 6):
            yy = (i * 260 + y) % 1560 - 240
            c.drawLine(560, yy, 1360, yy, paint(nl.DIMG, 0.55, 3.0))
        c.drawRect(skia.Rect.MakeLTRB(700, 300, 1220, self.FL), paint(nl.PROP_FILL, 0.9))
        c.drawRect(skia.Rect.MakeLTRB(700, 300, 1220, self.FL), paint(CHALK, 0.7, 4.0))
        c.drawLine(690, self.FL, 1230, self.FL, paint(CHALK, 0.9, 6.0))
        v = self.vel(t)
        nl.arrow(c, 1290, 640, 1290, 640 - v * 0.2, VEL, 1.0 if v > 5 else 0.0, 6, 20)
        text(c, "speed", 1310, 640, "sans_sb", 24, VEL, 1.0 if v > 5 else 0.0)
        self.a.draw(c, t)


SETS = [SetWalk, SetThrow, SetPush, SetSit, SetJump, SetFloat, SetSkate, SetLift]
XF = 0.35


class Film:
    fps = 30

    def __init__(self, scale=1.0):
        self.sets = [S() for S in SETS]
        self.starts = []
        t = 0.0
        for s in self.sets:
            self.starts.append(t); t += s.dur
        self.duration = t

    def blur_samples(self, t):
        return [(-1 / 120, 0.25), (0.0, 0.5), (1 / 120, 0.25)]

    def bloom(self, t):
        return (0.35, 0.25)

    def post_params(self, t):
        return dict(grain=0.012, chroma=0.4, vignette=0.8)

    def draw(self, ctx, t):
        c = ctx.c
        nl.draw_bg(ctx)
        nl.dot_grid(c)
        for i, (s, t0) in enumerate(zip(self.sets, self.starts)):
            lt = t - t0
            if lt < -XF or lt > s.dur + XF:
                continue
            a = window(lt, -XF, s.dur + XF, XF, XF) if 0 < i < len(self.sets) else 1.0
            if i == 0:
                a = 1.0 if lt <= s.dur else 1 - smooth(clamp((lt - s.dur) / XF))
            if i == len(self.sets) - 1:
                a = smooth(clamp((lt + XF) / XF))
            if a <= 0.003:
                continue
            c.saveLayerAlpha(None, int(255 * a))
            s.draw(c, clamp(lt, 0.0, s.dur))
            eyebrow(c, f"rig test {i + 1} / {len(self.sets)}", 80, 88, 1.0)
            text(c, s.title, 80, 130, "sans_sb", 34, CHALK, 0.92)
            c.restore()
