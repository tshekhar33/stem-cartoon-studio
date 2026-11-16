"""Covers for "The Trig Shortcut That Feels Like Cheating".

  A  the owner's chosen design (Studio's package 1), rebuilt with correct values: "NEVER MEMORIZE TRIG", the trig
     table crossed out in red, the neon unit circle with cos and sin.  The AI image had wrong cells (sin 45° = 1/2,
     tan 45° = √2, tan 60° = √3/2, "tat 20°"); research/STUDIO-AI-REVIEW.md lists them.
  B  a Test & Compare partner that shows the shortcut itself: "ONE LINE." over the crossed table, and the line
     √0/2 … √4/2 under 0° … 90°, labelled "= sin θ".

One title for both (Test & Compare tests thumbnails under one title). Every value is checked in tools/verify_math.py.

Run:  PYTHONPATH=src .venv/bin/python projects/trig_shortcut/covers.py
Writes renders/trig_shortcut_v1/covers/.
"""
import math
import re
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "renders" / "trig_shortcut_v1" / "covers"

TITLE = "The Trig Shortcut That Feels Like Cheating"
W, H, SCALE = 1280, 720, 3
MAX_BYTES = 2_000_000
NAVY0, NAVY1 = (0x0B, 0x13, 0x2B), (0x16, 0x24, 0x48)
YELLOW, WHITE, CYAN, LIME = (0xFF, 0xE0, 0x1B), (0xF4, 0xF6, 0xFA), (0x2E, 0xE6, 0xFF), (0x7C, 0xFF, 0x4F)
RED, RING, GRID, TEAL = (0xFF, 0x2E, 0x55), (0x9A, 0xF3, 0xFF), (0x8A, 0x9B, 0xBF), (0x22, 0xC9, 0xBD)
LM = "/usr/share/texmf/fonts/opentype/public/lm/"
FONTS = {"black": "/usr/share/fonts/opentype/inter/Inter-Black.otf", "rm": LM + "lmroman10-regular.otf",
         "it": LM + "lmroman10-italic.otf", "bf": LM + "lmroman10-bold.otf",
         "math": "/usr/share/texmf/fonts/opentype/public/lm-math/latinmodern-math.otf"}
_TF = {}

# (angle, sin, cos, tan) as (numerator, has_root, denominator) tokens; checked in tools/verify_math.py
ROWS = [("0°", ("0",), ("1",), ("0",)),
        ("30°", ("1", "2"), ("√3", "2"), ("√3", "3")),
        ("45°", ("√2", "2"), ("√2", "2"), ("1",)),
        ("60°", ("√3", "2"), ("1", "2"), ("√3",)),
        ("90°", ("1",), ("0",), ("undefined",))]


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


def value(c, tok, x, y, size, rgb):
    """a cell value centred at x: a stacked fraction if tok has two parts, with √ drawn as a radical sign"""
    if len(tok) == 1:
        if tok[0] == "undefined":
            text(c, "undefined", x, y, "it", size * 0.5, rgb, "c")
        else:
            num(c, tok[0], x, y, size, rgb)
        return
    n, d = tok
    num(c, n, x, y - size * 0.40, size * 0.78, rgb)
    line(c, x - size * 0.48, y - size * 0.28, x + size * 0.48, y - size * 0.28, rgb, max(1.2, size * 0.045), cap=False)
    num(c, d, x, y + size * 0.42, size * 0.78, rgb)


def num(c, s, x, y, size, rgb):
    if s.startswith("√"):
        k = s[1:]
        f = font("rm", size)
        wk = f.measureText(k)
        x0 = x - (wk + size * 0.55) / 2
        top = y - size * 0.78
        pth = skia.Path()
        pth.moveTo(x0, y - size * 0.32); pth.lineTo(x0 + size * 0.12, y - size * 0.40)
        pth.lineTo(x0 + size * 0.28, y + size * 0.04); pth.lineTo(x0 + size * 0.48, top)
        pth.lineTo(x0 + size * 0.55 + wk + size * 0.04, top)
        c.drawPath(pth, skia.Paint(AntiAlias=True, Color4f=col(rgb), Style=skia.Paint.kStroke_Style,
                                   StrokeWidth=max(1.2, size * 0.055), StrokeJoin=skia.Paint.kRound_Join))
        c.drawString(k, x0 + size * 0.55, y, f, skia.Paint(AntiAlias=True, Color4f=col(rgb)))
    else:
        text(c, s, x, y, "rm", size, rgb, "c")


def table(c, x0, y0, w, h, size, a=0.9):
    """the trig table: header row plus the five special angles"""
    cols = [0.20, 0.27, 0.27, 0.26]
    rh = h / 6
    frame = skia.Paint(AntiAlias=True, Color4f=col(GRID, 0.55), Style=skia.Paint.kStroke_Style, StrokeWidth=1.6)
    c.drawRect(skia.Rect.MakeXYWH(x0, y0, w, h), skia.Paint(Color4f=skia.Color4f(0.04, 0.07, 0.16, 0.55)))
    c.drawRect(skia.Rect.MakeXYWH(x0, y0, w, h), frame)
    xs = [x0]
    for f in cols:
        xs.append(xs[-1] + f * w)
    for xv in xs[1:-1]:
        c.drawLine(xv, y0, xv, y0 + h, frame)
    for i in range(1, 6):
        c.drawLine(x0, y0 + i * rh, x0 + w, y0 + i * rh, frame)
    heads = [("θ", "it"), ("sin θ", "it"), ("cos θ", "it"), ("tan θ", "it")]
    for j, (s, k) in enumerate(heads):
        text(c, s, (xs[j] + xs[j + 1]) / 2, y0 + rh * 0.66, k, size * 0.82, WHITE, "c", a=a)
    for i, (ang, sn, cs, tn) in enumerate(ROWS):
        cy = y0 + (i + 1) * rh + rh * 0.66
        text(c, ang, (xs[0] + xs[1]) / 2, cy, "rm", size * 0.82, WHITE, "c", a=a)
        for j, tok in enumerate((sn, cs, tn)):
            value(c, tok, (xs[j + 1] + xs[j + 2]) / 2, cy if len(tok) == 1 else cy - rh * 0.08, size * 0.82,
                  (WHITE[0], WHITE[1], WHITE[2]))


def red_x(c, x0, y0, x1, y1, w):
    for (a, b, cc, d) in ((x0, y0, x1, y1), (x0, y1, x1, y0)):
        line(c, a, b, cc, d, (0x05, 0x07, 0x10), w + 10, cap=False)
        line(c, a, b, cc, d, RED, w, cap=False)


def unit_circle(c, cx, cy, r, theta=50, labels=True):
    t = math.radians(theta)
    px, py = cx + r * math.cos(t), cy - r * math.sin(t)
    line(c, cx - r - 46, cy, cx + r + 50, cy, WHITE, 2.4, a=0.9)
    line(c, cx, cy + r + 40, cx, cy - r - 56, WHITE, 2.4, a=0.9)
    arrow(c, cx + r + 30, cy, cx + r + 62, cy, WHITE, 2.4, head=18)
    arrow(c, cx, cy - r - 30, cx, cy - r - 66, WHITE, 2.4, head=18)
    glow = skia.Paint(AntiAlias=True, Color4f=col(CYAN, 0.6), Style=skia.Paint.kStroke_Style, StrokeWidth=12,
                      MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9))
    c.drawCircle(cx, cy, r, glow)
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Color4f=col(RING), Style=skia.Paint.kStroke_Style, StrokeWidth=4))
    for (dx, dy) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        c.drawCircle(cx + dx * r, cy - dy * r, 7.5, skia.Paint(AntiAlias=True, Color4f=col(WHITE)))
    # legs: cos on the floor, sin upright
    line(c, cx, cy, px, cy, CYAN, 9, glow=6, cap=False)
    line(c, px, cy, px, py, LIME, 9, glow=6, cap=False)
    arrow(c, cx, cy, px, py, YELLOW, 7, head=26, glow=5)
    c.drawCircle(px, py, 10, skia.Paint(AntiAlias=True, Color4f=col(YELLOW)))
    arc = skia.Path(); arc.addArc(skia.Rect.MakeXYWH(cx - 58, cy - 58, 116, 116), 0, -theta)
    c.drawPath(arc, skia.Paint(AntiAlias=True, Color4f=col(YELLOW), Style=skia.Paint.kStroke_Style, StrokeWidth=3.5))
    if labels:
        text(c, "θ", cx + 74 * math.cos(t / 2), cy - 74 * math.sin(t / 2) + 14, "it", 42, YELLOW, "c")
        text(c, "r = 1", (cx + px) / 2 - 62, (cy + py) / 2 - 10, "it", 44, YELLOW, "c", shadow=True)
        text(c, "cos θ", (cx + px) / 2, cy + 52, "it", 46, CYAN, "c", shadow=True)
        text(c, "sin θ", px + 18, (cy + py) / 2 + 14, "it", 46, LIME, "l", shadow=True)
        text(c, "x", cx + r + 82, cy + 13, "it", 42, WHITE, "c")
        text(c, "y", cx + 26, cy - r - 52, "it", 42, WHITE, "c")
        text(c, "(1, 0)", cx + r + 6, cy + 44, "rm", 30, WHITE, "l", a=0.9)
        text(c, "(−1, 0)", cx - r - 6, cy + 44, "rm", 30, WHITE, "r", a=0.9)
        text(c, "(0, 1)", cx - 14, cy - r - 14, "rm", 30, WHITE, "r", a=0.9)
        text(c, "(0, −1)", cx - 14, cy + r + 36, "rm", 30, WHITE, "r", a=0.9)


def mark(c):
    """our channel mark, left of the spot where YouTube draws the duration badge"""
    text(c, "N&N", W - 150, H - 22, "black", 40, TEAL, "r", sx=0.9)


def headline(c, parts, x, y, size):
    for s, rgb in parts:
        _, x = text(c, s, x, y, "black", size, rgb, sx=0.82, outline=size * 0.12, shadow=True)
        x += size * 0.22


def cover_a(c):
    background(c)
    table(c, 34, 168, 560, 520, 46, a=0.85)
    red_x(c, 74, 210, 556, 650, 64)
    unit_circle(c, 955, 445, 218)
    headline(c, [("NEVER", YELLOW), ("MEMORIZE", WHITE), ("TRIG", WHITE)], 34, 128, 118)
    mark(c)


def cover_b(c):
    background(c)
    # the crossed table, small, top left
    table(c, 40, 40, 330, 300, 27, a=0.7)
    red_x(c, 58, 64, 352, 318, 34)
    text(c, "ONE LINE.", 410, 205, "black", 170, YELLOW, sx=0.82, outline=20, shadow=True)
    # the line: angles over roots, all over two
    xs = [120 + i * 200 for i in range(5)]
    for i, (ang, x) in enumerate(zip(("0°", "30°", "45°", "60°", "90°"), xs)):
        text(c, ang, x, 440, "rm", 64, WHITE, "c", a=0.85)
        num(c, f"√{i}", x, 560, 92, LIME)
    line(c, xs[0] - 75, 600, xs[-1] + 75, 600, LIME, 6, glow=6)
    num(c, "2", (xs[0] + xs[-1]) / 2, 684, 80, LIME)
    text(c, "= sin θ", xs[-1] + 100, 622, "it", 68, LIME, "l", shadow=True)
    mark(c)


COVERS = [("cover_A_never_memorize", cover_a), ("cover_B_one_line", cover_b)]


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
        fc.drawString("4:41", x + tw - 54, y + th - 15, cf, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))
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
