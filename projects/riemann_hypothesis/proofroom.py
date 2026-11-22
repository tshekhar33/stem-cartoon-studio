"""The Proof Room kit for "The $1M Riemann Trap: Solved at Last?" (design/STORYBOARD.md).

The cover's look: an ink-navy board with a faint grid, Lean text drifting at the edges, white for counts, yellow for
what the voice names, green for proved, dashed yellow for claimed, red only for the hypothetical off-line zero.
Adds: the 1914-2026 progress bar, the three-lamp status board, a scrolling Lean column with a checker, chapter cards,
the complex plane with the strip, the line at 1/2 and the real zeros, the |zeta| landscape (precomputed), and the
prime staircase rebuilt from the zeros (precomputed, data/rh_film.json).
"""
import json
import math
from pathlib import Path

import numpy as np
import skia

from film_base import *
import kit
import hk
from kit import paint, text, hx
from hk import Row, Frac, Sp, Sup, v, r, op, mdraw, mwidth

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "data" / "rh_film.json").read_text())
ZEROS = DATA["zeros"]

INK0, INK1 = hx("#06090F"), hx("#121B30")
YEL, WHITE, CYAN, ORANGE = hx("#FFE01B"), hx("#F4F6FA"), hx("#2EE6FF"), hx("#FF7A1A")
GREEN, AMBER, RED, DIM = hx("#3DFF6E"), hx("#FFB330"), hx("#FF2E4D"), hx("#8A9BBF")
TEAL, CODE, LILAC = hx("#22C9BD"), hx("#5FD8C8"), hx("#B39DFF")
kit_fonts = __import__("mograph.typo", fromlist=["FONT_FILES"])
kit_fonts.FONT_FILES.update({"mono": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
                             "black": "/usr/share/fonts/opentype/inter/Inter-Black.otf"})

LEAN = [
    "import Mathlib.NumberTheory.LSeries.RiemannZeta",
    "/-- A formal statement of the Riemann hypothesis. -/",
    "def RiemannHypothesis : Prop :=",
    "  ∀ (s : ℂ) (_ : riemannZeta s = 0)",
    "    (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1),",
    "    s.re = 1 / 2",
    "theorem riemannHypothesis : RiemannHypothesis := by",
]
FILLER = ["  intro s hs htriv hne", "  have h₁ : 0 < s.re := by", "    positivity", "  simp only [mul_comm] at h₁",
          "  refine ⟨_, _⟩", "  · norm_num", "  · linarith", "  rw [← sub_eq_zero]", "  field_simp", "  ring_nf",
          "  exact le_of_lt h₁", "  constructor", "  obtain ⟨n, hn⟩ := htriv", "  calc _ = _ := by ring",
          "  omega", "  gcongr", "  nlinarith [sq_nonneg s.im]", "  apply mul_pos", "  exact h₂.trans h₃"]


# ================================================================================================ background
def bg(c, t):
    sh = skia.GradientShader.MakeRadial((W * 0.55, H * 0.45), W * 0.85,
                                        [skia.Color4f(*INK1, 1.0), skia.Color4f(*INK0, 1.0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    p = paint(DIM, 0.045, 1.2)
    off = (t * 3.0) % 64
    for i in range(-1, 32):
        c.drawLine(i * 64 + off, 0, i * 64 + off, H, p)
    for j in range(-1, 18):
        c.drawLine(0, j * 64 + off * 0.5, W, j * 64 + off * 0.5, p)


def lean_column(ctx, x, y0, y1, t, speed, a=1.0, size=22, start_line=1, ticks=0.0, width=640):
    """a scrolling column of Lean with line numbers; ticks (0-1) adds a green checkmark beside each line"""
    if a <= 0.003:
        return
    c = ctx.c
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 120, y0, x + width, y1))
    lh = size * 1.5
    scroll = speed * t
    first = int(scroll // lh)
    for k in range(first, first + int((y1 - y0) / lh) + 3):
        yy = y0 + k * lh - scroll + lh
        n = k + start_line
        src = LEAN[n - 1] if 1 <= n <= len(LEAN) else FILLER[(n * 7) % len(FILLER)]
        text(ctx, f"{n:,}".rjust(8), x - 16, yy, size * 0.8, DIM, 0.6 * a, "r", "mono")
        text(ctx, src, x, yy, size, CODE, 0.75 * a, "l", "mono")
        if ticks > 0:
            ok = ((n * 2654435761) % 100) / 100.0 < ticks
            if ok:
                text(ctx, "✓", x + width - 30, yy, size, GREEN, a, "c", "disp_sb")
    c.restore()
    fade = skia.GradientShader.MakeLinear([(0, y0), (0, y0 + 80)], [skia.Color4f(*INK0, a), skia.Color4f(*INK0, 0)])
    c.drawRect(skia.Rect.MakeLTRB(x - 120, y0, x + width, y0 + 80), skia.Paint(Shader=fade))
    fade2 = skia.GradientShader.MakeLinear([(0, y1 - 80), (0, y1)], [skia.Color4f(*INK0, 0), skia.Color4f(*INK0, a)])
    c.drawRect(skia.Rect.MakeLTRB(x - 120, y1 - 80, x + width, y1), skia.Paint(Shader=fade2))


# ================================================================================================ labels
def chip(ctx, s, x, y, size, rgb=WHITE, border=CYAN, a=1.0, key="disp_sb", fill=INK0):
    if a <= 0.003:
        return
    w = kit.width(s, size, key) + size * 0.7
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - size * 0.92, w, size * 1.28), size * 0.3, size * 0.3)
    ctx.c.drawRRect(rr, paint(fill, 0.92 * a))
    ctx.c.drawRRect(rr, paint(border, a, 3.5))
    text(ctx, s, x, y, size, rgb, a, "c", key)


def pop_chip(ctx, s, x, y, size, t, t0, rgb=WHITE, border=CYAN, a=1.0, key="disp_sb"):
    if t < t0:
        return
    sc, al = kit.pop(t, t0)
    chip(ctx, s, x, y, size * sc, rgb, border, a * al, key)


def word(ctx, s, x, y, size, rgb, t, t0, a=1.0, align="c", key="disp_sb", glow=0.0):
    if t < t0:
        return
    sc, al = kit.pop(t, t0)
    text(ctx, s, x, y, size * sc, rgb, a * al, align, key, glow)


def mlabel(ctx, node, x, y, size, rgb, t, t0, a=1.0, align="c"):
    if t < t0:
        return
    sc, al = kit.pop(t, t0)
    mdraw(ctx, node, x, y, size * sc, rgb, a * al, align)


def red_cross(ctx, x, y, s, u, a=1.0, w=10.0):
    if u <= 0 or a <= 0.003:
        return
    c = ctx.c
    k1, k2 = clamp(u * 2), clamp(u * 2 - 1)
    if k1 > 0:
        c.drawLine(x - s, y - s, lerp(x - s, x + s, k1), lerp(y - s, y + s, k1), paint(RED, a, w))
    if k2 > 0:
        c.drawLine(x + s, y - s, lerp(x + s, x - s, k2), lerp(y - s, y + s, k2), paint(RED, a, w))


def question(ctx, x, y, size, t, t0, a=1.0, rgb=ORANGE):
    if t < t0 or a <= 0.003:
        return
    sc, al = kit.pop(t, t0, 0.4)
    pulse = 1.0 + 0.06 * math.sin(2 * math.pi * 1.1 * (t - t0))
    text(ctx, "?", x, y, size * sc * pulse, rgb, a * al, "c", "disp_sb", glow=0.6)


def stamp(ctx, s, x, y, size, t, t0, rgb=YEL, a=1.0, rot=-5.0):
    if t < t0 or a <= 0.003:
        return
    u = clamp((t - t0) / 0.28)
    sc = lerp(1.9, 1.0, out_cubic(u))
    c = ctx.c
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    w = kit.width(s, size, "disp_sb") + size * 0.8
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -size * 1.0, w, size * 1.4), 12, 12)
    c.drawRRect(rr, paint(rgb, a * u, 6))
    text(ctx, s, 0, 0, size, rgb, a * u, "c", "disp_sb")
    c.restore()
    kit.ring(ctx, x, y - size * 0.3, t, t0 + 0.2, rgb, 30, 240, 0.7)


def big(ctx, s, x, y, size, rgb, a=1.0, align="l", glow=0.0):
    text(ctx, s, x, y, size, rgb, a, align, "black", glow)


def chapter_card(ctx, t, t0, t1, num, title, a=1.0):
    """the music interlude: a chapter number and title sweep in and out"""
    ca = vis(t, t0, t1, 0.5, 0.5) * a
    if ca <= 0.003:
        return
    u = clamp((t - t0) / (t1 - t0))
    c = ctx.c
    c.drawRect(skia.Rect.MakeWH(W, H), paint(INK0, 0.55 * ca))
    x = lerp(860, 1060, u)
    text(ctx, num, x - 40, 470, 220, YEL, 0.25 * ca, "r", "black")
    text(ctx, title, x, 560, 76, WHITE, ca, "l", "disp_sb")
    c.drawLine(x, 600, x + 420 * smooth(clamp(u * 3)), 600, paint(YEL, ca, 5))


# ================================================================================================ the progress bar
def progress_bar(ctx, x0, x1, y, green, a=1.0, dashed=1.0, t=0.0, labels=("1914", "2026"), end_dot=True, h=18.0,
                 pulse=0.0):
    """green: fraction filled (proved); dashed: how far the claimed dashed part reaches"""
    if a <= 0.003:
        return
    c = ctx.c
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 - h, y - h, x1 + h, y + h), h, h)
    c.drawRRect(rr, paint(INK0, 0.7 * a)); c.drawRRect(rr, paint(GREEN, 0.8 * a, 3))
    xg = x0 + (x1 - x0) * clamp(green)
    if green > 0.001:
        c.drawLine(x0, y, xg, y, paint(GREEN, a, h * 1.1))
        ctx.g.drawLine(x0, y, xg, y, paint(GREEN, 0.7 * a, h * 1.6))
    if dashed > green + 0.01:
        xd = x0 + (x1 - x0) * dashed
        p = paint(YEL, a * (0.7 + 0.3 * pulse), 5)
        p.setPathEffect(skia.DashPathEffect.Make([16, 10], (t * 40) % 26))
        c.drawLine(xg + 14, y, xd - 10, y, p)
    if end_dot:
        g_ = 0.6 + 0.4 * math.sin(2 * math.pi * 1.2 * t)
        c.drawCircle(x1, y, 22, paint(YEL, a, 5))
        c.drawCircle(x1, y, 10, paint(YEL, a))
        ctx.g.drawCircle(x1, y, 26, paint(YEL, 0.6 * a * g_))
    if labels:
        text(ctx, labels[0], x0 - 10, y + 80, 52, WHITE, a, "l", "black")
        text(ctx, labels[1], x1 + 10, y + 80, 52, YEL, a, "r", "black")


# ================================================================================================ the status board
def status_board(ctx, x, y, t, lamps, a=1.0, flick=None, note="as of 22 Nov 2026"):
    """lamps: three values 0-1 for checked by computer, understood by people, accepted (Clay)"""
    if a <= 0.003:
        return
    c = ctx.c
    w, hh = 760.0, 330.0
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - hh / 2, w, hh), 22, 22)
    c.drawRRect(rr, paint(INK0, 0.94 * a)); c.drawRRect(rr, paint(DIM, 0.8 * a, 3))
    names = ["checked by computer", "understood by people", "accepted by Clay"]
    for k, (nm, on) in enumerate(zip(names, lamps)):
        yy = y - hh / 2 + 80 + 90 * k
        col = GREEN if k == 0 else AMBER
        fl = 1.0
        if flick is not None and k == flick:
            fl = 0.35 + 0.65 * (math.sin(2 * math.pi * 7 * t) > 0.6)
        c.drawCircle(x - w / 2 + 70, yy - 12, 24, paint(hx("#20283A"), a))
        if on > 0.01:
            c.drawCircle(x - w / 2 + 70, yy - 12, 22, paint(col, a * on * fl))
            ctx.g.drawCircle(x - w / 2 + 70, yy - 12, 34, paint(col, 0.7 * a * on * fl))
        c.drawCircle(x - w / 2 + 70, yy - 12, 24, paint(WHITE, 0.6 * a, 2.5))
        text(ctx, nm, x - w / 2 + 120, yy, 46, WHITE if on > 0.5 else DIM, a, "l", "disp_sb")
    text(ctx, note, x + w / 2 - 20, y + hh / 2 - 18, 26, DIM, a, "r", "disp_m")


# ================================================================================================ the complex plane
class Plane:
    """the s-plane: sigma across, t up; (cx, cy) is where sigma = 0, t = 0"""

    def __init__(self, cx, cy, sx, st):
        self.cx, self.cy, self.sx, self.st = cx, cy, sx, st

    def P(self, sig, tt):
        return (self.cx + sig * self.sx, self.cy - tt * self.st)


def plane_axes(ctx, PL, a, t0=-1.5, t1=3.0, tmax=60.0, labels=True):
    if a <= 0.003:
        return
    c = ctx.c
    x0, _ = PL.P(t0, 0); x1, _ = PL.P(t1, 0)
    c.drawLine(x0, PL.cy, x1, PL.cy, paint(WHITE, 0.7 * a, 3))
    c.drawLine(PL.cx, PL.cy + 40, PL.cx, PL.P(0, tmax)[1], paint(WHITE, 0.7 * a, 3))
    if labels:
        text(ctx, "real part", x1 - 10, PL.cy + 46, 30, DIM, a, "r", "disp_m")
        text(ctx, "imaginary part", PL.cx + 14, PL.P(0, tmax)[1] + 10, 30, DIM, a, "l", "disp_m")
        for sv, lab in ((0, "0"), (1, "1")):
            text(ctx, lab, PL.P(sv, 0)[0], PL.cy + 44, 30, WHITE, 0.8 * a, "c", "disp_m")


def strip(ctx, PL, a, tmax=60.0, line=1.0, t=0.0):
    if a <= 0.003:
        return
    c = ctx.c
    xa, ya = PL.P(0, tmax); xb, yb = PL.P(1, 0)
    c.drawRect(skia.Rect.MakeLTRB(xa, ya, xb, PL.cy), paint(CYAN, 0.08 * a))
    for xx in (xa, xb):
        p = paint(CYAN, 0.5 * a, 2.5); p.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
        c.drawLine(xx, ya, xx, PL.cy, p)
    if line > 0:
        xh, _ = PL.P(0.5, 0)
        c.drawLine(xh, PL.cy, xh, lerp(PL.cy, ya, line), paint(YEL, a, 4))
        ctx.g.drawLine(xh, PL.cy, xh, lerp(PL.cy, ya, line), paint(YEL, 0.6 * a, 10))


def zero_dots(ctx, PL, a, n=30, tmax=60.0, t=0.0, t0=-1e9, every=0.06, rad=9.0):
    if a <= 0.003:
        return
    for k, g in enumerate(ZEROS[:n]):
        if g > tmax:
            break
        if t < t0 + every * k:
            continue
        sc, al = kit.pop(t, t0 + every * k)
        q = PL.P(0.5, g)
        ctx.c.drawCircle(*q, rad * sc, paint(WHITE, a * al))
        ctx.g.drawCircle(*q, rad * 2.0, paint(WHITE, 0.6 * a * al))


_LAND = None


def landscape_image(tmax=52.0):
    """|zeta| on the strip as an image (dark valleys at the zeros), from the precomputed grid"""
    global _LAND
    if _LAND is None:
        L = DATA["land"]
        A = np.array(L["abs"], dtype=np.float32)              # [sigma][t]
        v = np.log10(A + 1e-3)
        v = np.clip((v + 1.5) / 2.5, 0, 1)                    # dark at zeros, bright where |zeta| is big
        img = np.zeros((A.shape[1], A.shape[0], 4), np.uint8)
        vv = v.T[::-1]                                       # rows: t from top (max) to bottom (0)
        stops = np.array([0.0, 0.55, 0.8, 1.0])
        ramp = np.array([[0.02, 0.04, 0.09], [0.04, 0.27, 0.38], [0.10, 0.60, 0.68], [0.72, 0.93, 0.96]])
        cols = np.stack([np.interp(vv, stops, ramp[:, k]) for k in range(3)], -1)
        img[..., :3] = (np.clip(cols, 0, 1) * 255).astype(np.uint8)
        img[..., 3] = 255
        _LAND = skia.Image.fromarray(np.ascontiguousarray(img), colorType=skia.kRGBA_8888_ColorType)
    return _LAND


def landscape(ctx, PL, a, tmax=52.0):
    if a <= 0.003:
        return
    img = landscape_image()
    sig0, sig1 = DATA["land"]["sigma"][0], DATA["land"]["sigma"][-1]
    x0, y0 = PL.P(sig0, tmax); x1, y1 = PL.P(sig1, 0)
    p = skia.Paint(AntiAlias=True); p.setAlphaf(a)
    ctx.c.drawImageRect(img, skia.Rect.MakeLTRB(x0, y0, x1, y1), skia.SamplingOptions(skia.FilterMode.kLinear), p)


# ================================================================================================ the staircase
STAIR = DATA["stair"]
SX = np.array(STAIR["x"]); SMOOTH = np.array(STAIR["smooth"]); WAVES = np.array(STAIR["waves"])
PRIMES = DATA["primes_100"]


def pi_count(x):
    return sum(1 for p in PRIMES if p <= x)


def rebuilt(n):
    """the staircase rebuilt from the first n zeros (n may be fractional: the next wave fades in)"""
    k = int(n)
    y = SMOOTH + (WAVES[:k].sum(0) if k else 0.0)
    if k < len(WAVES) and n > k:
        y = y + (n - k) * WAVES[k]
    return y


def stair_path(PLT, x1=60.0):
    p = skia.Path()
    cnt = 0
    p.moveTo(*PLT.P(1.6, 0))
    for q in PRIMES:
        if q > x1:
            break
        p.lineTo(*PLT.P(q, cnt)); cnt += 1; p.lineTo(*PLT.P(q, cnt))
    p.lineTo(*PLT.P(x1, cnt))
    return p


def series_path(PLT, ys, x1=60.0):
    p = skia.Path()
    for i, (x, y) in enumerate(zip(SX, ys)):
        if x > x1:
            break
        (p.lineTo if i else p.moveTo)(*PLT.P(x, y))
    return p


# ================================================================================================ Pip's poses
from mograph.stickrig3 import POSES, P

POSES["push"] = P(sN=78, eN=22, sF=66, eF=30, lean=14, head=-4)
POSES["ears"] = P(sN=28, eN=150, sF=28, eF=150, head=8, curve=0.05)
POSES["listen"] = P(sN=30, eN=150, head=10, lean=3)
POSES["conduct_a"] = P(sN=128, eN=28, sF=58, eF=44, head=-10)
POSES["conduct_b"] = P(sN=70, eN=62, sF=110, eF=18, head=-6)
POSES["hold_up"] = P(sN=160, eN=8, sF=150, eF=12, head=-18, lean=-2)
POSES["carry"] = P(sN=110, eN=40, head=-8)


def pip_on(H_, x, ground, face=1.0):
    return hk.pip_at(H_, x, ground, face)


def flicker(t, rate=1.0, seed=0.0):
    """a soft irregular blink, 0.35-1"""
    return 0.35 + 0.65 * (0.5 + 0.5 * math.sin(2 * math.pi * rate * t + seed) * math.sin(2 * math.pi * 0.37 * rate * t
                                                                                        + 2 * seed))


def fmt_int(v):
    return f"{int(round(v)):,}"


def pow_chip(ctx, base, power, x, y, size, rgb, a=1.0):
    """a chip reading base^power with a raised power (e.g. "grows like x" + "0.75")"""
    if a <= 0.003:
        return
    w1 = kit.width(base, size, "disp_sb")
    w2 = kit.width(power, size * 0.62, "disp_sb")
    w = w1 + w2 + size * 0.75
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - size * 0.95, w, size * 1.34), size * 0.3, size * 0.3)
    ctx.c.drawRRect(rr, paint(INK0, 0.92 * a))
    ctx.c.drawRRect(rr, paint(rgb, a, 3.5))
    x0 = x - (w1 + w2) / 2
    text(ctx, base, x0, y, size, rgb, a, "l", "disp_sb")
    text(ctx, power, x0 + w1 + 2, y - size * 0.42, size * 0.62, rgb, a, "l", "disp_sb")
