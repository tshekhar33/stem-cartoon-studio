"""Covers for "The Calculus Secret That Drains Your Area": the owner's two chosen Studio designs, rebuilt on the
film's exact curve (curve.py: a hump of area 5 above the axis, a dip of area 8 below), so every number is true.

  A  "AREA CAN DECREASE": thin strips under the hump in green and in the dip in red, the dip circled in red.
     (The AI image stacked loose cubes of different sizes; real integral strips are upright and share one width.)
  B  "CURVE DIPS BELOW": the hump filled cyan and labelled +5, the dip filled red and labelled -8, an arrow down.

One title for both (Test & Compare tests thumbnails under one title). Values checked in tools/verify_math.py.
Run:  PYTHONPATH=src .venv/bin/python projects/signed_area/covers.py   ->  renders/signed_area_v1/covers/
"""
import math
import re
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "renders" / "signed_area_v1" / "covers"
import sys
sys.path.insert(0, str(HERE))
from curve import f, W1, W2, X_END

TITLE = "The Calculus Secret That Drains Your Area"
W, H, SCALE = 1280, 720, 3
MAX_BYTES = 2_000_000
NAVY0, NAVY1 = (0x0D, 0x11, 0x16), (0x1B, 0x22, 0x2C)
YELLOW, WHITE, CYAN, LIME = (0xFF, 0xE0, 0x1B), (0xF4, 0xF6, 0xFA), (0x2E, 0xE6, 0xFF), (0x7C, 0xFF, 0x4F)
RED, RING, GRID, TEAL = (0xFF, 0x2E, 0x55), (0x9A, 0xF3, 0xFF), (0x8A, 0x9B, 0xBF), (0x22, 0xC9, 0xBD)
LM = "/usr/share/texmf/fonts/opentype/public/lm/"
FONTS = {"black": "/usr/share/fonts/opentype/inter/Inter-Black.otf", "rm": LM + "lmroman10-regular.otf",
         "it": LM + "lmroman10-italic.otf", "bf": LM + "lmroman10-bold.otf",
         "math": "/usr/share/texmf/fonts/opentype/public/lm-math/latinmodern-math.otf"}
_TF = {}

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


def segments(s, key):
    """Latin Modern Roman has no Greek: set θ as the math-italic theta from Latin Modern Math, and "sin"/"cos"/"tan"
    upright, as maths is typeset."""
    out = []
    for i, part in enumerate(s.split("θ")):
        if i:
            out.append(("\U0001D703", "math"))
        if part:
            if key == "it":
                for j, w in enumerate(re.split(r"(sin|cos|tan)", part)):
                    if w:
                        out.append((w, "rm" if w in ("sin", "cos", "tan") else "it"))
            else:
                out.append((part, key))
    return out


def text(c, s, x, y, key, size, rgb, align="l", a=1.0, sx=1.0, outline=0.0, shadow=False):
    segs = segments(s, key)
    w = sum(font(k, size, sx).measureText(t) for t, k in segs)
    x0 = x - (w if align == "r" else w / 2 if align == "c" else 0)
    xc = x0
    for t, k in segs:
        f = font(k, size, sx)
        if shadow:
            sp = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, 0.75),
                            MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * 0.06))
            c.drawString(t, xc + size * 0.03, y + size * 0.05, f, sp)
        if outline > 0:
            op = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0.02, 0.03, 0.08, 1), Style=skia.Paint.kStroke_Style,
                            StrokeWidth=outline, StrokeJoin=skia.Paint.kRound_Join)
            c.drawString(t, xc, y, f, op)
        c.drawString(t, xc, y, f, skia.Paint(AntiAlias=True, Color4f=col(rgb, a)))
        xc += f.measureText(t)
    return x0, x0 + w


def line(c, x0, y0, x1, y1, rgb, w, a=1.0, cap=True, glow=0.0):
    if glow:
        g = skia.Paint(AntiAlias=True, Color4f=col(rgb, 0.55 * a), StrokeWidth=w * 2.6, Style=skia.Paint.kStroke_Style,
                       StrokeCap=skia.Paint.kRound_Cap, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, glow))
        c.drawLine(x0, y0, x1, y1, g)
    p = skia.Paint(AntiAlias=True, Color4f=col(rgb, a), StrokeWidth=w, Style=skia.Paint.kStroke_Style,
                   StrokeCap=skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap)
    c.drawLine(x0, y0, x1, y1, p)


def arrow(c, x0, y0, x1, y1, rgb, w, head=16, glow=0.0):
    ang = math.atan2(y1 - y0, x1 - x0)
    bx, by = x1 - head * 0.8 * math.cos(ang), y1 - head * 0.8 * math.sin(ang)
    line(c, x0, y0, bx, by, rgb, w, glow=glow)
    pth = skia.Path()
    pth.moveTo(x1, y1)
    for s in (+1, -1):
        pth.lineTo(x1 - head * math.cos(ang + s * 0.42), y1 - head * math.sin(ang + s * 0.42))
    pth.close()
    c.drawPath(pth, skia.Paint(AntiAlias=True, Color4f=col(rgb)))


def background(c):
    sh = skia.GradientShader.MakeRadial((W * 0.62, H * 0.45), W * 0.8, [col(NAVY1), col(NAVY0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    vg = skia.GradientShader.MakeRadial((W / 2, H / 2), W * 0.75, [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0.45)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=vg))


def mark(c):
    """our channel mark, left of the spot where YouTube draws the duration badge"""
    text(c, "N&N", W - 150, H - 22, "black", 40, TEAL, "r", sx=0.9)


def headline(c, parts, x, y, size):
    """the heavy condensed headline, centred on the cover (x is ignored; kept for the trig signature)"""
    gap = size * 0.22
    tot = sum(font("black", size, 0.82).measureText(t) for t, _ in parts) + gap * (len(parts) - 1)
    x = (W - tot) / 2
    for t, rgb in parts:
        _, x = text(c, t, x, y, "black", size, rgb, sx=0.82, outline=size * 0.12, shadow=True)
        x += gap


GREEN, CRIM = (0x2B, 0xF5, 0x7A), (0xFF, 0x2E, 0x4D)
X0, X1 = -1.25, X_END + 1.35                       # data range across the cover


def X(x):
    return (x - X0) / (X1 - X0) * W


def tail(x):
    """gentle tails outside the film's curve, for the look of the AI designs (not part of any number)"""
    if x < 0:
        return -0.9 * math.sin(math.pi * x / -1.25) * math.exp(0.6 * x)
    return 0.8 * math.sin(math.pi * (x - X_END) / 1.35) * math.exp(-0.4 * (x - X_END))


def g(x):
    return f(x) if 0 <= x <= X_END else tail(x)


def curve_path(axis_y, u, x0=X0, x1=X1, n=500):
    p = skia.Path()
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        q = (X(x), axis_y - u * g(x))
        (p.lineTo if i else p.moveTo)(*q)
    return p


def glow_stroke(c, path, rgb, w, glow=14):
    c.drawPath(path, skia.Paint(AntiAlias=True, Color4f=col(rgb, 0.55), Style=skia.Paint.kStroke_Style, StrokeWidth=w * 3,
                                MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, glow)))
    c.drawPath(path, skia.Paint(AntiAlias=True, Color4f=col(rgb), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                                StrokeJoin=skia.Paint.kRound_Join))


def axis(c, y):
    c.drawLine(0, y, W, y, skia.Paint(AntiAlias=True, Color4f=col(WHITE, 0.8), StrokeWidth=3))


def strips(c, axis_y, u, a, b, n, rgb):
    h = (b - a) / n
    for i in range(n):
        xm = a + (i + 0.5) * h
        y = axis_y - u * f(xm)
        r = skia.Rect.MakeLTRB(X(a + i * h) + 2.5, min(axis_y, y), X(a + (i + 1) * h) - 2.5, max(axis_y, y))
        c.drawRect(r, skia.Paint(AntiAlias=True, Color4f=col(rgb, 0.55),
                                 MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7)))
        c.drawRect(r, skia.Paint(AntiAlias=True, Color4f=col(rgb, 0.78)))
        c.drawRect(r, skia.Paint(AntiAlias=True, Color4f=col(WHITE, 0.55), Style=skia.Paint.kStroke_Style, StrokeWidth=1.6))


def fill_region(c, axis_y, u, a, b, rgb, alpha=0.55):
    p = skia.Path()
    p.moveTo(X(a), axis_y)
    for i in range(201):
        x = a + (b - a) * i / 200
        p.lineTo(X(x), axis_y - u * f(x))
    p.lineTo(X(b), axis_y); p.close()
    c.drawPath(p, skia.Paint(AntiAlias=True, Color4f=col(rgb, alpha)))


def scribble_ellipse(c, cx, cy, rx, ry, rgb, w):
    """a hand-drawn loop: one and a bit turns with a little wobble"""
    p = skia.Path()
    n = 220
    for i in range(n + 1):
        t = 2 * math.pi * 1.08 * i / n - 0.6
        k = 1 + 0.035 * math.sin(3 * t) + 0.05 * i / n
        q = (cx + rx * k * math.cos(t), cy + ry * k * math.sin(t))
        (p.lineTo if i else p.moveTo)(*q)
    c.drawPath(p, skia.Paint(AntiAlias=True, Color4f=col(rgb), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                             StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))


def grid(c):
    p = skia.Paint(AntiAlias=True, Color4f=col((0x8A, 0x9B, 0xBF), 0.06), StrokeWidth=1)
    for i in range(0, int(W) + 1, 48):
        c.drawLine(i, 0, i, H, p)
    for j in range(0, int(H) + 1, 48):
        c.drawLine(0, j, W, j, p)


def cover_a(c):
    background(c); grid(c)
    ay, u = 462.0, 48.0
    c.drawLine(X(0), 240, X(0), 712, skia.Paint(AntiAlias=True, Color4f=col(WHITE, 0.35), StrokeWidth=2))
    strips(c, ay, u, 0, W1, 10, GREEN)
    strips(c, ay, u, W1, X_END, 12, CRIM)
    axis(c, ay)
    p = curve_path(ay, u)
    glow_stroke(c, p, (0x5F, 0xE8, 0xFF), 5)
    cx = X(W1 + W2 / 2)
    scribble_ellipse(c, cx, ay + 104, X(W1 + W2) - X(W1) - 190, 132, RED, 10)
    headline(c, [("AREA", WHITE), ("CAN DECREASE", YELLOW)], 0, 160, 128)
    mark(c)


def cover_b(c):
    background(c)
    ay, u = 450.0, 50.0
    fill_region(c, ay, u, 0, W1, CYAN, 0.42)
    fill_region(c, ay, u, W1, X_END, CRIM, 0.45)
    axis(c, ay)
    p = curve_path(ay, u)
    glow_stroke(c, p, (0x9A, 0xF3, 0xFF), 5)
    text(c, "+5", X(W1 / 2), ay - 62, "black", 64, (0x0A, 0x14, 0x20), "c")
    text(c, "−8", X(W1 + W2 / 2), ay + 132, "black", 74, (0x0A, 0x0A, 0x10), "c")
    arrow(c, X(W1 + W2 / 2) - 80, 300, X(W1 + W2 / 2) - 80, ay + 40, WHITE, 8, head=34, glow=6)
    headline(c, [("CURVE DIPS", WHITE), ("BELOW", YELLOW)], 0, 160, 136)
    mark(c)


COVERS = [("cover_A_area_can_decrease", cover_a), ("cover_B_curve_dips_below", cover_b)]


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
        fc.drawString("3:24", x + tw - 54, y + th - 15, cf, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))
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
