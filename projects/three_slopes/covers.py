"""Thumbnails for "Three slopes at the same height" in the white-board formula style the owner liked (calculus v2 rules,
kept for the hyperbolic film): one famous formula set huge in Latin Modern, one red provocation, one short tease, at
most one film still, a white background, our teal mark left of YouTube's duration badge.

  A  "Why doesn't this change?" / d/dx eˣ = eˣ / "*but sin x does"                       (lead; the film's own hook)
  B  "Where does this come from?" / d/dx ln x = 1/x / "*read eˣ backward"
  C  "Same height." / film still: the three planks / "0 · 1 · 1/e"
  D  "The Simplest Proof*" / d/dθ sin θ = cos θ / film still: Pip on the wheel / "*turn one arrow 90°"

Every claim is in the film and in tools/verify_math.py.

Run:  PYTHONPATH=src .venv/bin/python projects/three_slopes/covers.py
Needs the film stills in renders/three_slopes_v1/cover_stills/ (command in PACKAGING.md).
Writes renders/three_slopes_v1/covers/.
"""
import math
import sys
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "renders" / "three_slopes_v1" / "covers"
STILLS = ROOT / "renders" / "three_slopes_v1" / "cover_stills"

W, H, SCALE = 1280, 720, 3
MAX_BYTES = 2_000_000
RED, BLACK, BLUE, TEAL = (0xE5, 0x2B, 0x26), (0x12, 0x12, 0x12), (0x24, 0x3A, 0xC8), (0x22, 0xC9, 0xBD)
GOLD = (0xD9, 0x8A, 0x10)
LM = "/usr/share/texmf/fonts/opentype/public/lm/"
FONTS = {
    "head": "/usr/share/fonts/truetype/ibm-plex/IBMPlexSerif-BoldItalic.ttf",
    "rm": LM + "lmroman10-regular.otf",
    "it": LM + "lmroman10-italic.otf",
    "math": "/usr/share/texmf/fonts/opentype/public/lm-math/latinmodern-math.otf",
}
_TF = {}

# paired titles: short and calm; they do not repeat the cover's hook
COVERS = [
    ("cover_A_unchanged", "Why eˣ Is Its Own Derivative (and Sine Isn't)",
     "Why doesn't this change? d/dx e^x = e^x *but sin x does"),
    ("cover_B_one_over_x", "Why the Natural Log's Slope Is One Over x",
     "Where does this come from? d/dx ln x = 1/x *read e^x backward"),
    ("cover_C_same_height", "Three Functions, One Height, Three Different Slopes",
     "Same height. film still 0 1 1/e"),
    ("cover_D_sine", "The Derivative of Sine, from a Turning Wheel",
     "The Simplest Proof* d/dtheta sin = cos *turn one arrow 90 degrees + film still"),
]


def col(rgb, a=1.0):
    return skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)


def font(key, size):
    if key not in _TF:
        _TF[key] = skia.Typeface.MakeFromFile(FONTS[key])
        assert _TF[key] is not None, FONTS[key]
    f = skia.Font(_TF[key], size)
    f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); f.setHinting(skia.FontHinting.kNone)
    return f


def width(s, key, size):
    return font(key, size).measureText(s)


def text(c, s, x, y, key, size, rgb, align="l", heavy=0.0):
    """heavy > 0 thickens the glyphs with a same-colour stroke (fraction of the size)"""
    f = font(key, size)
    w = f.measureText(s)
    x0 = x - (w if align == "r" else w / 2 if align == "c" else 0)
    p = skia.Paint(AntiAlias=True, Color4f=col(rgb))
    if heavy > 0:
        p.setStyle(skia.Paint.kStrokeAndFill_Style); p.setStrokeWidth(heavy * size); p.setStrokeJoin(skia.Paint.kRound_Join)
    c.drawString(s, x0, y, f, p)
    return x0, x0 + w


def head(c, s, x, y, size, rgb=RED, align="c", heavy=0.06):
    return text(c, s, x, y, "head", size, rgb, align, heavy=heavy)


def mark(c):
    """our channel mark, kept left of the spot where YouTube draws the duration badge"""
    head(c, "N&N", W - 175, H - 26, 60, TEAL, "r", heavy=0.05)


# ---- a tiny formula setter: tokens (text, font, scale, dy) in em units of the run size ---------------------------------
def run(c, toks, x, base, size, rgb, draw=True):
    for t in toks:
        s, key = t[0], t[1]
        k = t[2] if len(t) > 2 else 1.0
        dy = t[3] if len(t) > 3 else 0.0
        rgb_ = t[4] if len(t) > 4 else rgb
        if draw and s.strip():
            text(c, s, x, base + dy * size, key, size * k, rgb_)
        x += width(s, key, size * k)
    return x


def run_w(toks, size):
    return run(None, toks, 0.0, 0.0, size, BLACK, draw=False)


def fit(toks, S, maxw):
    """the largest size up to S at which the run fits in maxw"""
    return min(S, S * maxw / run_w(toks, S))


EQ = (" = ", "rm")


def sup(s, key="it", rgb=None):
    """a superscript token"""
    return (s, key, 0.62, -0.42) if rgb is None else (s, key, 0.62, -0.42, rgb)


def bar(c, x0, x1, axis, size, rgb):
    c.drawRect(skia.Rect.MakeLTRB(x0, axis - 0.032 * size, x1, axis + 0.032 * size),
               skia.Paint(AntiAlias=True, Color4f=col(rgb)))


def stroke(rgb, w, a=1.0):
    return skia.Paint(AntiAlias=True, Color4f=col(rgb, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                      StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)


def inset(c, still, crop, x, y, w, h):
    img = skia.Image.open(str(STILLS / still))
    c.save()
    c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), 14, 14), skia.ClipOp.kIntersect, True)
    c.drawImageRect(img, skia.Rect.MakeXYWH(*crop), skia.Rect.MakeXYWH(x, y, w, h),
                    skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    c.restore()



def ddx(c, x, axis, S, rgb, var="x", var_key="it"):
    """d/dx as a fraction with its bar on `axis`; returns its width"""
    wd = width("d", "it", S) + width(var, var_key, S)
    fw = wd + 0.3 * S
    text(c, "d", x + fw / 2, axis - 0.22 * S, "it", S, rgb, "c")
    run(c, [("d", "it"), (var, var_key)], x + fw / 2 - wd / 2, axis + 0.22 * S + 0.69 * S, S, rgb)
    bar(c, x, x + fw, axis, S, rgb)
    return fw


# ---------------------------------------------------------------------------------------------------- A
def cover_a(c):
    head(c, "Why doesn't this change?", W / 2, 120, 96)
    S = 170
    axis = 360
    rest = [(" ", "rm"), ("e", "it"), sup("x"), ("  =  ", "rm"), ("e", "it"), sup("x")]
    wd = width("d", "it", S) + width("x", "it", S) + 0.3 * S
    total = wd + run_w(rest, S)
    sc = min(1.0, 1100 / total)
    S *= sc; total *= sc
    x = W / 2 - total / 2
    fw = ddx(c, x, axis, S, BLUE)
    run(c, rest, x + fw, axis + 0.25 * S, S, BLUE)
    head(c, "*but sin x does", 70, 660, 74, BLACK, "l", heavy=0.05)
    mark(c)


# ---------------------------------------------------------------------------------------------------- B
def cover_b(c):
    head(c, "Where does this come from?", W / 2, 116, 92)
    S = 150
    axis = 360
    mid = [(" ", "rm"), ("ln", "rm"), (" ", "rm"), ("x", "it"), ("  =  ", "rm")]
    wd = width("d", "it", S) + width("x", "it", S) + 0.3 * S
    w1 = width("1", "rm", S); wx = width("x", "it", S)
    fr = max(w1, wx) + 0.3 * S
    total = wd + run_w(mid, S) + fr
    sc = min(1.0, 1100 / total)
    S *= sc; total *= sc; fr *= sc
    x = W / 2 - total / 2
    fw = ddx(c, x, axis, S, BLACK)
    x2 = run(c, mid, x + fw, axis + 0.25 * S, S, BLACK)
    text(c, "1", x2 + fr / 2, axis - 0.22 * S, "rm", S, RED, "c")
    text(c, "x", x2 + fr / 2, axis + 0.22 * S + 0.69 * S, "it", S, RED, "c")
    bar(c, x2, x2 + fr, axis, S, RED)
    x0, x1 = text(c, "*read e", 70, 660, "head", 74, BLACK, "l", heavy=0.05)
    x2, _ = text(c, "x", x1 + 2, 660 - 0.42 * 74, "head", 0.62 * 74, BLACK, "l", heavy=0.05)
    text(c, " backward", x2 + width("x", "head", 0.62 * 74) + 2, 660, "head", 74, BLACK, "l", heavy=0.05)
    mark(c)


# ---------------------------------------------------------------------------------------------------- C
def cover_c(c):
    _, xe = head(c, "Same height.", 60, 112, 92, align="l")
    head(c, " Three slopes?", xe, 112, 92, BLACK, align="l", heavy=0.05)
    inset(c, "t0250.600.png", (60, 120, 1800, 600), 60, 262, 1160, 387)
    for k, (s_, rgb) in enumerate((("0", BLUE), ("1", GOLD), ("1/e", (0x12, 0x9C, 0x96)))):
        x = 60 + (360 + 600 * k - 60) / 1800 * 1160
        text(c, s_, x, 236, "head", 92, rgb, "c", heavy=0.05)
    mark(c)


# ---------------------------------------------------------------------------------------------------- D
def cover_d(c):
    head(c, "The Simplest Proof*", W / 2, 118, 100)
    S = 120
    axis = 290
    th = ("𝜃", "math")
    rest = [(" ", "rm"), ("sin", "rm"), (" ", "rm"), th, ("  =  ", "rm"), ("cos", "rm", 1.0, 0.0, RED), (" ", "rm"),
            ("𝜃", "math", 1.0, 0.0, RED)]
    wd = width("d", "it", S) + width("𝜃", "math", S) + 0.3 * S
    total = wd + run_w(rest, S)
    x = W / 2 - total / 2
    fw = ddx(c, x, axis, S, BLACK, "𝜃", "math")
    run(c, rest, x + fw, axis + 0.25 * S, S, BLACK)
    inset(c, "t0024.800.png", (120, 120, 1180, 664), 560, 368, 500, 281)
    text(c, "*turn one", 70, 540, "head", 70, BLACK, "l", heavy=0.05)
    text(c, " arrow 90°", 70, 620, "head", 70, BLACK, "l", heavy=0.05)
    mark(c)


FNS = {"cover_A_unchanged": cover_a, "cover_B_one_over_x": cover_b, "cover_C_same_height": cover_c, "cover_D_sine": cover_d}


def render(fn):
    surf = skia.Surface(W * SCALE, H * SCALE)
    c = surf.getCanvas()
    c.clear(skia.ColorWHITE)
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
    for stem, title, _ in COVERS:
        img = render(FNS[stem])
        img.save(str(OUT / f"{stem}_3840x2160.png"), skia.kPNG)
        q4, n4 = save_jpeg(img, OUT / f"{stem}_3840x2160.jpg")
        small = resized(img, 1280, 720)
        q1, n1 = save_jpeg(small, OUT / f"{stem}_1280x720.jpg")
        print(f"{stem}: 4K jpg q{q4} {n4 / 1e6:.2f} MB, 720p jpg q{q1} {n1 / 1e6:.2f} MB | {title}")
        imgs.append(small)
    # light-theme feed check, two rows of two, with the paired titles
    tw, th, gx, gy, top = 560, 315, 32, 124, 28
    feed = skia.Surface(gx + 2 * (tw + gx), top + 2 * (th + gy))
    fc = feed.getCanvas()
    fc.clear(skia.ColorWHITE)
    tf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Medium.otf"), 22)
    cf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Regular.otf"), 18)
    for i, (img, (_, title, _)) in enumerate(zip(imgs, COVERS)):
        x = gx + (i % 2) * (tw + gx)
        y = top + (i // 2) * (th + gy)
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, tw, th), 14, 14)
        fc.save(); fc.clipRRect(rr, skia.ClipOp.kIntersect, True)
        fc.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw, th), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        fc.restore()
        fc.drawRRect(rr, skia.Paint(AntiAlias=True, Color4f=col((0xDD, 0xDD, 0xDD)), Style=skia.Paint.kStroke_Style,
                                    StrokeWidth=1))
        bx = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + tw - 62, y + th - 34, 54, 26), 5, 5)
        fc.drawRRect(bx, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, 0.8)))
        fc.drawString("4:34", x + tw - 54, y + th - 15, cf, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))
        lines, cur = [], ""
        for word in title.split():
            trial = (cur + " " + word).strip()
            if tf.measureText(trial) > tw - 10 and cur:
                lines.append(cur); cur = word
            else:
                cur = trial
        lines.append(cur)
        for k, line in enumerate(lines[:2]):
            fc.drawString(line, x, y + th + 34 + 27 * k, tf, skia.Paint(AntiAlias=True, Color4f=col((0x0F, 0x0F, 0x0F))))
        fc.drawString("Neutron & Numbers", x, y + th + 36 + 27 * min(2, len(lines)), cf,
                      skia.Paint(AntiAlias=True, Color4f=col((0x60, 0x60, 0x60))))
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
