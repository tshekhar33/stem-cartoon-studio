"""Covers for "The $1M Riemann Trap: Solved at Last?", rebuilt from verified data (tools/verify_math.py).

  A  The owner's chosen design: "17M" and "LINES OF PROOF" over Lean code, a 1914-2026 bar. The AI image's code was
     gibberish ("Troof", "Stantizating nail cooling"); here the background is Mathlib's statement of the Riemann
     Hypothesis (as recalled; it is decorative, check the wording against the Mathlib docs before reuse), the theorem's
     name, and the axiom check the release reports; the proof itself is not shown. The bar now says something true: green to two thirds (the share of zeros
     proved on the line by August 2026), then a dashed line to the 2026 dot (all of them: claimed, not yet accepted).
     "17M" rounds the reported 17.4 million lines down.
  B  "ALL ON ½?": the critical line with the first 14 nontrivial zeros at their true heights, and one hollow red dot
     off the line: the counterexample that would break it.

One title for both (Test & Compare tests thumbnails under one title).
Run:  PYTHONPATH=src .venv/bin/python projects/riemann_hypothesis/covers.py   ->  renders/riemann_v1/covers/
"""
import math
import random
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "renders" / "riemann_v1" / "covers"

TITLE = "The $1M Riemann Trap: Solved at Last?"
W, H, SCALE = 1280, 720, 3
MAX_BYTES = 2_000_000
INK0, INK1 = (0x06, 0x09, 0x12), (0x12, 0x1B, 0x30)
YELLOW, WHITE, CYAN, ORANGE = (0xFF, 0xE0, 0x1B), (0xF4, 0xF6, 0xFA), (0x2E, 0xE6, 0xFF), (0xFF, 0x7A, 0x1A)
GREEN, AMBER, TEAL, RED = (0x3D, 0xFF, 0x6E), (0xFF, 0xB3, 0x30), (0x22, 0xC9, 0xBD), (0xFF, 0x2E, 0x4D)
CODE = (0x5F, 0xD8, 0xC8)
FONTS = {"black": "/usr/share/fonts/opentype/inter/Inter-Black.otf",
         "mono": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
         "lm": "/usr/share/texmf/fonts/opentype/public/lm/lmroman10-regular.otf"}
_TF = {}

LEAN = [
    "import Mathlib.NumberTheory.LSeries.RiemannZeta",
    "",
    "/-- A formal statement of the Riemann hypothesis. -/",
    "def RiemannHypothesis : Prop :=",
    "  ∀ (s : ℂ) (_ : riemannZeta s = 0)",
    "    (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1),",
    "    s.re = 1 / 2",
    "",
    "theorem riemannHypothesis : RiemannHypothesis := by",
    "  -- the claimed proof: about 17,400,000 lines of Lean",
    "  -- across 175,187 files",
    "",
    "#print axioms riemannHypothesis",
    "-- propext, Classical.choice, Quot.sound",
]


def col(rgb, a=1.0):
    return skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)


def font(key, size, sx=1.0):
    if key not in _TF:
        _TF[key] = skia.Typeface.MakeFromFile(FONTS[key])
        assert _TF[key] is not None, FONTS[key]
    f = skia.Font(_TF[key], size)
    f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); f.setHinting(skia.FontHinting.kNone)
    f.setScaleX(sx)
    return f


def text(c, s, x, y, key, size, rgb, align="l", a=1.0, sx=1.0, outline=0.0, shadow=False):
    f = font(key, size, sx)
    w = f.measureText(s)
    x0 = x - (w if align == "r" else w / 2 if align == "c" else 0)
    if shadow:
        sp = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, 0.8),
                        MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * 0.06))
        c.drawString(s, x0 + size * 0.03, y + size * 0.05, f, sp)
    if outline > 0:
        op = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0.01, 0.01, 0.02, 1), Style=skia.Paint.kStroke_Style,
                        StrokeWidth=outline, StrokeJoin=skia.Paint.kRound_Join)
        c.drawString(s, x0, y, f, op)
    c.drawString(s, x0, y, f, skia.Paint(AntiAlias=True, Color4f=col(rgb, a)))
    return x0, x0 + w


def mark(c):
    """our channel mark, left of the spot where YouTube draws the duration badge"""
    text(c, "N&N", W - 150, H - 22, "black", 40, TEAL, "r", sx=0.9)


def headline(c, parts, y, size):
    gap = size * 0.22
    tot = sum(font("black", size, 0.82).measureText(t) for t, _ in parts) + gap * (len(parts) - 1)
    x = (W - tot) / 2
    for t, rgb in parts:
        _, x = text(c, t, x, y, "black", size, rgb, sx=0.82, outline=size * 0.12, shadow=True)
        x += gap




def background(c, cx=0.62, cy=0.4):
    sh = skia.GradientShader.MakeRadial((W * cx, H * cy), W * 0.85, [col(INK1), col(INK0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))


def code(c, x, y, size, a, lines=LEAN):
    f = font("mono", size)
    for k, ln in enumerate(lines):
        if ln:
            c.drawString(ln, x, y + k * size * 1.45, f, skia.Paint(AntiAlias=True, Color4f=col(CODE, a)))


def particles(c, n, seed, a=0.7):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y, r = rnd.uniform(380, 1000), rnd.uniform(240, 700), rnd.uniform(1.2, 3.2)
        c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color4f=col(TEAL, a * rnd.uniform(0.3, 1.0))))


def big(c, s, x, y, size, rgb, sx=0.86, align="l"):
    return text(c, s, x, y, "black", size, rgb, align, sx=sx, outline=size * 0.08, shadow=True)


def cover_a(c):
    background(c)
    code(c, 640, 64, 21, 0.42)
    particles(c, 70, 7)
    vg = skia.GradientShader.MakeLinear([(0, 0), (720, 0)], [col(INK0, 0.92), col(INK0, 0.0)])
    c.drawRect(skia.Rect.MakeWH(720, H), skia.Paint(Shader=vg))
    big(c, "17M", 52, 330, 330, WHITE, 0.9)
    big(c, "LINES OF PROOF", W / 2, 520, 150, YELLOW, 0.8, "c")
    # the bar: green to two thirds (proved on the line by Aug 2026), dashed to the 2026 dot (claimed)
    x0, x1, y = 120.0, 1150.0, 585.0
    xg = x0 + (x1 - x0) * 2 / 3
    track = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 - 14, y - 16, x1 + 14, y + 16), 16, 16)
    c.drawRRect(track, skia.Paint(AntiAlias=True, Color4f=col(GREEN, 0.9), Style=skia.Paint.kStroke_Style, StrokeWidth=3))
    glow = skia.Paint(AntiAlias=True, Color4f=col(GREEN, 0.8), StrokeWidth=26, StrokeCap=skia.Paint.kRound_Cap,
                      MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
    c.drawLine(x0, y, xg, y, glow)
    c.drawLine(x0, y, xg, y, skia.Paint(AntiAlias=True, Color4f=col(GREEN), StrokeWidth=18, StrokeCap=skia.Paint.kRound_Cap))
    dash = skia.Paint(AntiAlias=True, Color4f=col(YELLOW), StrokeWidth=5, PathEffect=skia.DashPathEffect.Make([16, 10], 0))
    c.drawLine(xg + 18, y, x1 - 24, y, dash)
    c.drawCircle(x1, y, 26, skia.Paint(AntiAlias=True, Color4f=col(YELLOW, 0.5),
                                       MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12)))
    c.drawCircle(x1, y, 24, skia.Paint(AntiAlias=True, Color4f=col(YELLOW), Style=skia.Paint.kStroke_Style, StrokeWidth=5))
    c.drawCircle(x1, y, 12, skia.Paint(AntiAlias=True, Color4f=col(YELLOW)))
    big(c, "1914", x0 - 10, 668, 64, WHITE, 0.9)
    big(c, "2026", x1 + 10, 668, 64, YELLOW, 0.9, "r")
    text(c, "N&N", W - 26, 48, "black", 34, TEAL, "r", sx=0.9)


ZEROS = [14.1347, 21.0220, 25.0109, 30.4249, 32.9351, 37.5862, 40.9187, 43.3271, 48.0052, 49.7738, 52.9703, 56.4462,
         59.3470, 60.8318]


def cover_b(c):
    background(c, 0.7, 0.5)
    lx, top, bot = 860.0, 40.0, 690.0
    sy = (bot - top - 40) / 62.0
    # axes of the complex plane: the strip 0 < Re s < 1 shaded, the line at 1/2 glowing
    sx0, sx1 = lx - 190, lx + 190
    c.drawRect(skia.Rect.MakeLTRB(sx0, top, sx1, bot), skia.Paint(AntiAlias=True, Color4f=col(CYAN, 0.07)))
    for xx in (sx0, sx1):
        c.drawLine(xx, top, xx, bot, skia.Paint(AntiAlias=True, Color4f=col(CYAN, 0.35), StrokeWidth=2,
                                               PathEffect=skia.DashPathEffect.Make([10, 8], 0)))
    c.drawLine(lx, top, lx, bot, skia.Paint(AntiAlias=True, Color4f=col(YELLOW, 0.6), StrokeWidth=16,
                                           MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12)))
    c.drawLine(lx, top, lx, bot, skia.Paint(AntiAlias=True, Color4f=col(YELLOW), StrokeWidth=5))
    for g in ZEROS:
        y = bot - 20 - g * sy
        c.drawCircle(lx, y, 13, skia.Paint(AntiAlias=True, Color4f=col(WHITE, 0.6),
                                           MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7)))
        c.drawCircle(lx, y, 9, skia.Paint(AntiAlias=True, Color4f=col(WHITE)))
    # the one that would break it
    ox, oy = lx + 120, bot - 20 - 45.0 * sy
    c.drawCircle(ox, oy, 26, skia.Paint(AntiAlias=True, Color4f=col(RED, 0.5),
                                        MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12)))
    c.drawCircle(ox, oy, 20, skia.Paint(AntiAlias=True, Color4f=col(RED), Style=skia.Paint.kStroke_Style, StrokeWidth=6))
    text(c, "?", ox + 70, oy + 36, "black", 110, RED, "c", outline=8)
    text(c, "1/2", lx, bot + 4, "lm", 36, YELLOW, "c")
    big(c, "ALL", 70, 300, 230, WHITE, 0.9)
    big(c, "ON ½?", 70, 540, 230, YELLOW, 0.9)
    text(c, "N&N", W - 26, 48, "black", 34, TEAL, "r", sx=0.9)


COVERS = [("cover_A_17m_lines_of_proof", cover_a), ("cover_B_all_on_half", cover_b)]


def render(fn):
    surf = skia.Surface(W * SCALE, H * SCALE)
    c = surf.getCanvas()
    c.scale(SCALE, SCALE)
    fn(c)
    return surf.makeImageSnapshot()


def save_jpeg(img, path):
    for q in (92, 88, 84, 80, 76, 72):
        data = bytes(img.encodeToData(skia.kJPEG, q))
        if len(data) < MAX_BYTES:
            path.write_bytes(data)
            return q, len(data)
    raise SystemExit(f"{path}: cannot get under {MAX_BYTES} bytes")


def resized(img, w, h):
    s = skia.Surface(w, h)
    s.getCanvas().drawImageRect(img, skia.Rect.MakeWH(w, h), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    return s.makeImageSnapshot()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    imgs = []
    for stem, fn in COVERS:
        img = render(fn)
        img.save(str(OUT / f"{stem}_3840x2160.png"), skia.kPNG)
        q4, n4 = save_jpeg(img, OUT / f"{stem}_3840x2160.jpg")
        small = resized(img, 1280, 720)
        q1, n1 = save_jpeg(small, OUT / f"{stem}_1280x720.jpg")
        print(f"{stem}: 4K jpg q{q4} {n4 / 1e6:.2f} MB, 720p jpg q{q1} {n1 / 1e6:.2f} MB")
        imgs.append(small)
    # light-theme feed check with the title, and a 160 px legibility strip
    tw, th, gx, top = 560, 315, 32, 28
    feed = skia.Surface(gx + len(imgs) * (tw + gx), top + th + 110)
    fc = feed.getCanvas()
    fc.clear(skia.ColorWHITE)
    tf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Medium.otf"), 22)
    cf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Regular.otf"), 18)
    for i, img in enumerate(imgs):
        x, y = gx + i * (tw + gx), top
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, tw, th), 14, 14)
        fc.save(); fc.clipRRect(rr, skia.ClipOp.kIntersect, True)
        fc.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw, th), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        fc.restore()
        bx = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + tw - 62, y + th - 34, 54, 26), 5, 5)
        fc.drawRRect(bx, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, 0.8)))
        fc.drawString("3:15", x + tw - 54, y + th - 15, cf, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))
        fc.drawString(TITLE, x, y + th + 34, tf, skia.Paint(AntiAlias=True, Color4f=col((0x0F, 0x0F, 0x0F))))
        fc.drawString("Neutron & Numbers", x, y + th + 62, cf, skia.Paint(AntiAlias=True, Color4f=col((0x60, 0x60, 0x60))))
    feed.makeImageSnapshot().save(str(OUT / "feed_check_light.png"), skia.kPNG)
    strip = skia.Surface(16 + len(imgs) * 176, 122)
    sc = strip.getCanvas()
    sc.clear(skia.ColorWHITE)
    for i, img in enumerate(imgs):
        sc.drawImageRect(img, skia.Rect.MakeXYWH(16 + i * 176, 16, 160, 90), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    strip.makeImageSnapshot().save(str(OUT / "legibility_160px.png"), skia.kPNG)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
