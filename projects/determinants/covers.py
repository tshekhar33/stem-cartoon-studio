"""Thumbnails for the inverse trigonometric functions film: three Test & Compare variants under one title
(PACKAGING.md). Series template (CHANNEL_GROWTH_PLAYBOOK.md section 4): hero object on the right, text bottom left,
series mark top right; navy with one yellow accent on the surprising thing.

  A  "WHY NOT 150°?"  the contradiction: a calculator says sin⁻¹(0.5) = 30, and the unit circle shows 150° at the same
     height (sin 150° = ½, checked in research/compute_inverse_trig.py)
  B  "∞ ANSWERS"      the same object, the bigger claim: 30°, 390°, 750° … and 150°, 510°, 870° … all have sine ½
  C  no headline      the answer, teased: the right half of the circle lit (where sin⁻¹ answers, −90° to 90°), 150°
     left in the dark half

Run:  .venv/bin/python projects/inverse_trig/covers.py
Writes renders/inverse_trig_v1/covers/: 4K PNG and JPEG, 1280×720 JPEG, dark and light feed mock-ups with the title,
a 160 px legibility strip, and a search-results mock-up beside the top competitors' titles.
"""
import math
import sys
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "renders" / "inverse_trig_v1" / "covers"
sys.path.insert(0, str(ROOT / "courses" / "calculus_visual_intuition" / "tools"))

TITLE = "Inverse Trig: Your Calculator Hides Infinitely Many Angles"
DURATION = "5:00"
W, H, SCALE = 1280, 720, 3
MAX_BYTES = 2_000_000
NAVY0, NAVY1 = (0x0B, 0x13, 0x2B), (0x16, 0x24, 0x48)
YELLOW, WHITE, CYAN, LIME = (0xFF, 0xE0, 0x1B), (0xF4, 0xF6, 0xFA), (0x2E, 0xE6, 0xFF), (0x7C, 0xFF, 0x4F)
ORANGE, RING, GRID, TEAL, DIM = (0xFF, 0x8A, 0x1F), (0x9A, 0xF3, 0xFF), (0x8A, 0x9B, 0xBF), (0x22, 0xC9, 0xBD), (0x5A, 0x67, 0x85)
LCD_BG, LCD_FG = (0x0E, 0x1A, 0x14), (0xB8, 0xFF, 0xC4)
LM = "/usr/share/texmf/fonts/opentype/public/lm/"
FONTS = {"black": "/usr/share/fonts/opentype/inter/Inter-Black.otf",
         "bold": "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
         "mono": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
         "rm": LM + "lmroman10-regular.otf", "it": LM + "lmroman10-italic.otf"}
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


def text(c, s, x, y, key, size, rgb, align="l", a=1.0, sx=1.0, outline=0.0, shadow=False):
    f = font(key, size, sx)
    w = f.measureText(s)
    x0 = x - (w if align == "r" else w / 2 if align == "c" else 0)
    if shadow:
        sp = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, 0.75 * a),
                        MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * 0.06))
        c.drawString(s, x0 + size * 0.03, y + size * 0.05, f, sp)
    if outline > 0:
        op = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0.02, 0.03, 0.08, a), Style=skia.Paint.kStroke_Style,
                        StrokeWidth=outline, StrokeJoin=skia.Paint.kRound_Join)
        c.drawString(s, x0, y, f, op)
    c.drawString(s, x0, y, f, skia.Paint(AntiAlias=True, Color4f=col(rgb, a)))
    return x0, x0 + w


def line(c, x0, y0, x1, y1, rgb, w, a=1.0, glow=0.0, dash=None):
    if glow:
        g = skia.Paint(AntiAlias=True, Color4f=col(rgb, 0.55 * a), StrokeWidth=w * 2.6, Style=skia.Paint.kStroke_Style,
                       StrokeCap=skia.Paint.kRound_Cap, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, glow))
        c.drawLine(x0, y0, x1, y1, g)
    p = skia.Paint(AntiAlias=True, Color4f=col(rgb, a), StrokeWidth=w, Style=skia.Paint.kStroke_Style,
                   StrokeCap=skia.Paint.kRound_Cap)
    if dash:
        p.setPathEffect(skia.DashPathEffect.Make(dash, 0))
    c.drawLine(x0, y0, x1, y1, p)


def arc(c, cx, cy, r, a0, a1, rgb, w, a=1.0, glow=0.0):
    """an arc of the circle from angle a0 to a1 (degrees, counter-clockwise on screen)"""
    pth = skia.Path()
    pth.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), -a0, -(a1 - a0))
    if glow:
        c.drawPath(pth, skia.Paint(AntiAlias=True, Color4f=col(rgb, 0.6 * a), Style=skia.Paint.kStroke_Style,
                                   StrokeWidth=w * 2.4, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, glow)))
    c.drawPath(pth, skia.Paint(AntiAlias=True, Color4f=col(rgb, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w,
                               StrokeCap=skia.Paint.kRound_Cap))


def dot(c, x, y, r, rgb, a=1.0, glow=0.0):
    if glow:
        c.drawCircle(x, y, r * 2.2, skia.Paint(AntiAlias=True, Color4f=col(rgb, 0.5 * a),
                                               MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, glow)))
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color4f=col(rgb, a)))


def background(c):
    sh = skia.GradientShader.MakeRadial((W * 0.66, H * 0.42), W * 0.8, [col(NAVY1), col(NAVY0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    vg = skia.GradientShader.MakeRadial((W / 2, H / 2), W * 0.75, [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0.45)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=vg))


def mark(c):
    text(c, "N&N", W - 28, 58, "black", 40, TEAL, "r", sx=0.9)


def P(cx, cy, r, deg):
    t = math.radians(deg)
    return cx + r * math.cos(t), cy - r * math.sin(t)


def circle_base(c, cx, cy, r, ring_a=1.0, axes_a=0.55):
    line(c, cx - r - 40, cy, cx + r + 40, cy, WHITE, 2.4, a=axes_a)
    line(c, cx, cy + r + 34, cx, cy - r - 34, WHITE, 2.4, a=axes_a)
    if ring_a > 0:
        c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Color4f=col(CYAN, 0.45 * ring_a), Style=skia.Paint.kStroke_Style,
                                           StrokeWidth=12, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9)))
        c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Color4f=col(RING, ring_a), Style=skia.Paint.kStroke_Style,
                                           StrokeWidth=4))


def half_line(c, cx, cy, r, x0, x1):
    """the horizontal line at height ½, where sine is ½"""
    y = cy - r / 2
    line(c, x0, y, x1, y, WHITE, 3.5, a=0.85, dash=[16, 10])
    return y


def sin_inv(c, x, y, size, rgb, arg="(0.5)", key="mono", a=1.0):
    """sin⁻¹(arg) with a raised −1, left-aligned at x"""
    _, xe = text(c, "sin", x, y, key, size, rgb, a=a)
    _, xe = text(c, "−1", xe + size * 0.04, y - size * 0.42, key, size * 0.6, rgb, a=a)
    _, xe = text(c, arg, xe + size * 0.04, y, key, size, rgb, a=a)
    return xe


def calculator(c, x, y, w, h, answer="30"):
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), 22, 22)
    c.drawRRect(rr, skia.Paint(AntiAlias=True, Color4f=col((0x1B, 0x22, 0x33))))
    c.drawRRect(rr, skia.Paint(AntiAlias=True, Color4f=col(GRID, 0.7), Style=skia.Paint.kStroke_Style, StrokeWidth=3))
    lcd = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 18, y + 18, w - 36, h - 36), 12, 12)
    c.drawRRect(lcd, skia.Paint(AntiAlias=True, Color4f=col(LCD_BG)))
    sin_inv(c, x + 40, y + 84, 50, LCD_FG)
    text(c, "= " + answer, x + w - 40, y + h - 42, "mono", 104, LCD_FG, "r")


def headline(c, parts, x, y, size):
    for s, rgb in parts:
        _, x = text(c, s, x, y, "black", size, rgb, sx=0.84, outline=size * 0.12, shadow=True)
        x += size * 0.2


# ------------------------------------------------------------------------------------------------- the three covers
CX, CY, R = 905.0, 400.0, 245.0


def two_points(c, cx=CX, cy=CY, r=R):
    """the circle, the line at height ½ and the two angles with sine ½"""
    circle_base(c, cx, cy, r)
    y = half_line(c, cx, cy, r, cx - r - 70, cx + r + 50)
    p30, p150 = P(cx, cy, r, 30), P(cx, cy, r, 150)
    line(c, cx, cy, *p30, WHITE, 6, a=0.95)
    arc(c, cx, cy, 70, 0, 30, WHITE, 4)
    line(c, cx, cy, *p150, YELLOW, 7, glow=6)
    arc(c, cx, cy, 52, 0, 150, YELLOW, 4.5)
    dot(c, *p30, 12, WHITE)
    dot(c, *p150, 15, YELLOW, glow=10)
    return p30, p150, y


def cover_a(c):
    background(c)
    p30, p150, y = two_points(c)
    text(c, "30°", p30[0] + 22, p30[1] - 26, "black", 64, WHITE, outline=8)
    text(c, "150°", p150[0] - 20, p150[1] + 74, "black", 64, YELLOW, "r", outline=8, shadow=True)
    text(c, "½", CX + R + 66, y + 18, "rm", 54, WHITE, a=0.9)
    calculator(c, 36, 44, 500, 236)
    headline(c, [("WHY NOT", WHITE)], 40, 470, 100)
    headline(c, [("150°?", YELLOW)], 34, 668, 214)
    mark(c)


def cover_b(c):
    background(c)
    p30, p150, y = two_points(c, 935.0, 410.0, 228.0)
    for k, (deg_r, deg_l) in enumerate(((30, 150), (390, 510), (750, 870))):
        a = (1.0, 0.7, 0.42)[k]
        yy = p30[1] - 24 - 54 * k
        text(c, f"{deg_r}°", p30[0] + 18, yy, "black", 50, WHITE if k == 0 else YELLOW, a=a, outline=7)
        text(c, f"{deg_l}°", p150[0] - 18, yy, "black", 50, YELLOW, "r", a=a, outline=7)
    calculator(c, 36, 44, 470, 236)
    headline(c, [("∞", YELLOW), ("ANSWERS", YELLOW)], 34, 640, 168)
    text(c, "SAME SINE:", 44, 470, "black", 70, WHITE, sx=0.86, outline=8, shadow=True)
    mark(c)


def cover_c(c):
    background(c)
    cx, cy, r = 700.0, 385.0, 285.0
    circle_base(c, cx, cy, r, ring_a=0.0, axes_a=0.45)
    arc(c, cx, cy, r, 90, 270, DIM, 6, a=0.6)                              # the dark half
    arc(c, cx, cy, r, -90, 90, YELLOW, 13, glow=12)                        # the half where sin⁻¹ answers
    y = half_line(c, cx, cy, r, cx - r - 80, cx + r + 80)
    p30, p150 = P(cx, cy, r, 30), P(cx, cy, r, 150)
    line(c, cx, cy, *p30, YELLOW, 7, glow=6)
    arc(c, cx, cy, 64, 0, 30, YELLOW, 4.5)
    dot(c, *p30, 16, YELLOW, glow=12)
    dot(c, *p150, 12, DIM)
    text(c, "30°", p30[0] + 24, p30[1] - 24, "black", 78, YELLOW, outline=9, shadow=True)
    text(c, "150°", p150[0] - 22, p150[1] - 24, "black", 64, DIM, "r", outline=7)
    text(c, "90°", cx - 22, cy - r + 16, "black", 46, WHITE, "r", a=0.9, outline=6)
    text(c, "−90°", cx - 22, cy + r + 16, "black", 46, WHITE, "r", a=0.9, outline=6)
    sin_inv(c, cx + r + 34, cy + 92, 64, YELLOW, arg="", key="rm")
    mark(c)


COVERS = [("cover_A_why_not_150", cover_a, "WHY NOT 150°?"), ("cover_B_infinite_answers", cover_b, "SAME SINE: ∞ ANSWERS"),
          ("cover_C_half_circle_no_text", cover_c, "")]


# ------------------------------------------------------------------------------------------------- output and checks
def render(fn):
    surf = skia.Surface(W * SCALE, H * SCALE)
    cv = surf.getCanvas()
    cv.scale(SCALE, SCALE)
    fn(cv)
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


def wrap(s, f, width):
    out, cur = [], ""
    for w_ in s.split():
        t = (cur + " " + w_).strip()
        if f.measureText(t) > width and cur:
            out.append(cur); cur = w_
        else:
            cur = t
    return out + [cur]


def feed(imgs, dark, path, labels):
    """the phone feed: thumbnail, a two-line title and the channel name"""
    tw, th, gx, top = 520, 292, 30, 56
    bg, fg, sub = ((0x0F, 0x0F, 0x0F), (0xF1, 0xF1, 0xF1), (0xAA, 0xAA, 0xAA)) if dark else \
        ((0xFF, 0xFF, 0xFF), (0x0F, 0x0F, 0x0F), (0x60, 0x60, 0x60))
    surf = skia.Surface(gx + len(imgs) * (tw + gx), top + th + 130)
    c = surf.getCanvas()
    c.clear(col(bg))
    tf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"), 21)
    cf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Regular.otf"), 17)
    for i, (img, lab) in enumerate(zip(imgs, labels)):
        x, y = gx + i * (tw + gx), top
        c.drawString(lab, x, 34, cf, skia.Paint(AntiAlias=True, Color4f=col(sub)))
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, tw, th), 12, 12)
        c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
        c.drawImageRect(img, skia.Rect.MakeXYWH(x, y, tw, th), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        c.restore()
        bx = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + tw - 58, y + th - 32, 50, 24), 5, 5)
        c.drawRRect(bx, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, 0.8)))
        c.drawString(DURATION, x + tw - 50, y + th - 14, cf, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))
        for k, ln in enumerate(wrap(TITLE, tf, tw - 10)[:2]):
            c.drawString(ln, x, y + th + 32 + 26 * k, tf, skia.Paint(AntiAlias=True, Color4f=col(fg)))
        c.drawString("Neutron & Numbers", x, y + th + 90, cf, skia.Paint(AntiAlias=True, Color4f=col(sub)))
    surf.makeImageSnapshot().save(str(path), skia.kPNG)


# the top results for "inverse trigonometric functions" (vidIQ, 23 Nov 2026): titles only, no third-party images
COMPETITORS = [("Evaluating Inverse Trigonometric Functions", "The Organic Chemistry Tutor · 2M views"),
               ("Inverse Trigonometric Functions | Class 12th | Full Chapter/Questions/Solutions", "Dear Sir · 2.6M views"),
               ("Inverse trig functions: arcsin | Trigonometry | Khan Academy", "Khan Academy · 1.8M views"),
               ("Inverse Trigonometric Functions", "Professor Dave Explains · 587K views")]


def search_page(img, path):
    """a dark search-results list: our cover among the competitors' titles (their thumbnails as grey boxes)"""
    tw, th, rowh, x0 = 360, 202, 232, 24
    surf = skia.Surface(1100, 24 + rowh * 5)
    c = surf.getCanvas()
    c.clear(col((0x0F, 0x0F, 0x0F)))
    tf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"), 22)
    cf = skia.Font(skia.Typeface.MakeFromFile("/usr/share/fonts/opentype/inter/Inter-Regular.otf"), 17)
    rows = [(TITLE, "Neutron & Numbers", img)] + [(t, s, None) for t, s in COMPETITORS]
    rows = [rows[1], rows[2], rows[0], rows[3], rows[4]]
    for i, (t, s, im) in enumerate(rows):
        y = 24 + i * rowh
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y, tw, th), 10, 10)
        if im is None:
            c.drawRRect(rr, skia.Paint(AntiAlias=True, Color4f=col((0x30, 0x30, 0x30))))
            c.drawString("competitor thumbnail", x0 + 90, y + th / 2 + 6, cf,
                         skia.Paint(AntiAlias=True, Color4f=col((0x70, 0x70, 0x70))))
        else:
            c.save(); c.clipRRect(rr, skia.ClipOp.kIntersect, True)
            c.drawImageRect(im, skia.Rect.MakeXYWH(x0, y, tw, th), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
            c.restore()
        for k, ln in enumerate(wrap(t, tf, 680)[:2]):
            c.drawString(ln, x0 + tw + 20, y + 34 + 28 * k, tf, skia.Paint(AntiAlias=True, Color4f=col((0xF1, 0xF1, 0xF1))))
        c.drawString(s, x0 + tw + 20, y + 100, cf, skia.Paint(AntiAlias=True, Color4f=col((0xAA, 0xAA, 0xAA))))
    surf.makeImageSnapshot().save(str(path), skia.kPNG)


def main():
    import title_lint
    OUT.mkdir(parents=True, exist_ok=True)
    imgs = []
    for stem, fn, thumb_text in COVERS:
        img = render(fn)
        img.save(str(OUT / f"{stem}_3840x2160.png"), skia.kPNG)
        q4, n4 = save_jpeg(img, OUT / f"{stem}_3840x2160.jpg")
        small = resized(img, 1280, 720)
        q1, n1 = save_jpeg(small, OUT / f"{stem}_1280x720.jpg")
        level, _, msgs = title_lint.lint(TITLE, thumb_text)
        print(f"{stem}: 4K jpg q{q4} {n4 / 1e6:.2f} MB, 720p jpg q{q1} {n1 / 1e6:.2f} MB; title_lint {level} {msgs}")
        imgs.append(small)
    labels = ["A  the contradiction", "B  the bigger claim", "C  the answer, no headline"]
    feed(imgs, True, OUT / "feed_check_dark.png", labels)
    feed(imgs, False, OUT / "feed_check_light.png", labels)
    search_page(imgs[0], OUT / "search_results_mock.png")
    strip = skia.Surface(16 + len(imgs) * 176, 122)
    sc = strip.getCanvas()
    sc.clear(col((0x0F, 0x0F, 0x0F)))
    for i, img in enumerate(imgs):
        sc.drawImageRect(img, skia.Rect.MakeXYWH(16 + i * 176, 16, 160, 90), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    strip.makeImageSnapshot().save(str(OUT / "legibility_160px.png"), skia.kPNG)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
