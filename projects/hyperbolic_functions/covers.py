"""Thumbnails for "Hyperbolic functions" in the white-board equation style that worked for the calculus film (v2 rules).

The rules, learned from the owner's reference channel and from the calculus covers (v1 was "not impressive", v2 was
built around famous formulas):
  - a white background, nothing else;
  - one famous formula, set huge in Computer Modern (Latin Modern), recognised in a fraction of a second;
  - one red, heavy serif italic line that provokes or questions it;
  - one short answer or tease (a red line, or an asterisk footnote in black);
  - at most one inset, a real still from our film; a teal channel mark bottom right.

Four concepts, for Test & Compare:
  A  "Why is this called cosine?" / cosh x = (e^x + e^-x)/2 / "*the answer is an area"        (lead; the film's hook)
  B  "This should not work..." / cos x = cosh(ix) / "...but it does"
  C  "Change one sign..." / x^2 + y^2 = 1 beside x^2 - y^2 = 1, the minus circled / "...and cos becomes cosh"
  D  "Not a typo." / cosh^2 x - sinh^2 x = 1 / "*it's a hyperbola" + film still (the lantern's sector)

Every claim is in the film and in tools/verify_math.py: cosh is the even part of e^x; cos x = cosh(ix); y -> iy turns
x^2 - y^2 = 1 into x^2 + y^2 = 1; cosh^2 - sinh^2 = 1 puts (cosh a, sinh a) on the hyperbola; area a/2 gives the point.

Run:  PYTHONPATH=src .venv/bin/python projects/hyperbolic_functions/covers.py
Needs the film stills in renders/hyperbolic_functions_v1/cover_stills/ (render command in the README).
Writes renders/hyperbolic_functions_v1/covers/.
"""
import math
import sys
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "renders" / "hyperbolic_functions_v1" / "covers"
STILLS = ROOT / "renders" / "hyperbolic_functions_v1" / "cover_stills"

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
    ("cover_A_why_cosine", "Hyperbolic Functions: Where the Name Comes From",
     "Why is this called cosine? cosh x = (e^x + e^-x)/2 *the answer is an area"),
    ("cover_B_cos_is_cosh", "Trig and Hyperbolic Trig Are Secretly One Idea",
     "This should not work... cos x = cosh(ix) ...but it does"),
    ("cover_C_one_sign", "From the Circle to the Hyperbola: cosh and sinh",
     "Change one sign... x^2 + y^2 = 1 | x^2 - y^2 = 1 ...and cos becomes cosh"),
    ("cover_D_not_a_typo", "cosh² − sinh² = 1, Explained with One Picture",
     "Not a typo. cosh^2 x - sinh^2 x = 1 *it's a hyperbola + film still"),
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


# ---------------------------------------------------------------------------------------------------- A
def cover_a(c):
    head(c, "Why is this called cosine?", W / 2, 118, 92)
    S = 170
    axis = 380
    lhs = [("cosh", "rm"), (" ", "rm"), ("x", "it"), EQ]
    num = [("e", "it"), sup("x"), (" + ", "rm"), ("e", "it"), sup("−", "math"), sup("x")]
    den = [("2", "rm")]
    S = fit(lhs + num, S, 1080)
    wn, wd = run_w(num, S), run_w(den, S)
    fw = max(wn, wd) + 0.3 * S
    total = run_w(lhs, S) + fw
    x = W / 2 - total / 2
    x = run(c, lhs, x, axis + 0.25 * S, S, BLUE)
    run(c, num, x + fw / 2 - wn / 2, axis - 0.24 * S, S, BLUE)
    run(c, den, x + fw / 2 - wd / 2, axis + 0.22 * S + 0.69 * S, S, BLUE)
    bar(c, x, x + fw, axis, S, BLUE)
    # the red circle around "cosh": the word that makes no sense yet
    c.drawOval(skia.Rect.MakeLTRB(W / 2 - total / 2 - 26, axis - 0.62 * S, W / 2 - total / 2 + width("cosh", "rm", S) + 26,
                                  axis + 0.52 * S), stroke(RED, 9))
    text(c, "*the answer is an area", 70, 668, "head", 72, BLACK, "l", heavy=0.05)
    mark(c)


# ---------------------------------------------------------------------------------------------------- B
def cover_b(c):
    head(c, "This should not work...", W / 2, 140, 112)
    toks = [("cos", "rm"), (" ", "rm"), ("x", "it"), EQ, ("cosh", "rm", 1.0, 0.0, RED), ("(", "rm"),
            ("i", "it", 1.0, 0.0, RED), ("x", "it"), (")", "rm")]
    S = fit(toks, 210, 1140)
    w = run_w(toks, S)
    run(c, toks, W / 2 - w / 2, 440, S, BLACK)
    head(c, "...but it does", W / 2, 662, 104)
    mark(c)


# ---------------------------------------------------------------------------------------------------- C
def cover_c(c):
    head(c, "Change one sign...", W / 2, 120, 104)
    base = 320
    for cx, sign, rgb in ((W * 0.26, "+", BLUE), (W * 0.74, "−", BLACK)):
        toks = [("x", "it"), sup("2", "rm"), (" ", "rm"), (sign, "math"), (" ", "rm"), ("y", "it"), sup("2", "rm"), EQ,
                ("1", "rm")]
        S = fit(toks, 120, 520)
        w = run_w(toks, S)
        x0 = cx - w / 2
        run(c, toks, x0, base, S, rgb)
        if sign == "−":   # circle the sign that changed
            sx = x0 + run_w(toks[:3], S)
            sw = width(sign, "math", S)
            c.drawOval(skia.Rect.MakeLTRB(sx - 22, base - 0.66 * S, sx + sw + 22, base + 0.14 * S), stroke(RED, 8))
    # the two curves under their equations
    cy = 486
    r = 84
    c.drawCircle(W * 0.26, cy, r, stroke(BLUE, 9))
    for sg in (1, -1):
        p = skia.Path()
        for i in range(81):
            u = -1.2 + 2.4 * i / 80
            px, py = W * 0.74 + sg * 60 * math.cosh(u), cy - 60 * math.sinh(u)
            (p.moveTo if i == 0 else p.lineTo)(px, py)
        c.drawPath(p, stroke(GOLD, 9))
    for cx in (W * 0.26, W * 0.74):
        c.drawLine(cx - 150, cy, cx + 150, cy, stroke(BLACK, 2.5, 0.35))
    head(c, "...and cos becomes cosh", 70, 672, 74, align="l")
    mark(c)


# ---------------------------------------------------------------------------------------------------- D
def cover_d(c):
    head(c, "Not a typo.", 70, 132, 118, align="l")
    toks = [("cosh", "rm"), sup("2", "rm"), (" ", "rm"), ("x", "it"), (" ", "rm"), ("−", "math", 1.0, 0.0, RED),
            (" ", "rm"), ("sinh", "rm"), sup("2", "rm"), (" ", "rm"), ("x", "it"), EQ, ("1", "rm")]
    S = fit(toks, 150, 1140)
    w = run_w(toks, S)
    x0 = W / 2 - w / 2
    run(c, toks, x0, 330, S, BLACK)
    mx = x0 + run_w(toks[:5], S)       # the minus, drawn heavy in red: the sign that makes it a hyperbola
    bar(c, mx + 0.08 * S, mx + width("−", "math", S) - 0.08 * S, 330 - 0.25 * S, S * 1.7, RED)
    text(c, "*it's a", 70, 520, "head", 70, BLACK, "l", heavy=0.05)
    text(c, " hyperbola", 70, 600, "head", 70, BLACK, "l", heavy=0.05)
    inset(c, "t0413.500.png", (520, 120, 800, 450), 680, 388, 420, 236)
    mark(c)


FNS = {"cover_A_why_cosine": cover_a, "cover_B_cos_is_cosh": cover_b, "cover_C_one_sign": cover_c,
       "cover_D_not_a_typo": cover_d}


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
        fc.drawString("8:33", x + tw - 54, y + th - 15, cf, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))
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
