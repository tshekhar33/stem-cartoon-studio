"""Packaging mock-ups for three published long videos that hold viewers but get few clicks
(COURSE-PLAN-v1.md section 3, item 2). They use the thumbnail grammar from MEDIAN_TEARDOWN.md, drawn in
our own palette (AGENTS.md section 6), not Median's:
  - one recognisable hero object on the right, faint construction lines behind it;
  - a two-line text block bottom-left: a light kicker ("WHY") over a heavy payload that names the object;
  - one yellow accent, on the surprising part of the payload;
  - the same series mark in the same corner on every cover.

Run:  .venv/bin/python courses/calculus_visual_intuition/packaging/mock_covers.py
Writes renders/packaging_mocks_v1/ (1280x720 PNGs plus a 160-px-wide legibility strip).
"""
import math
import random
from pathlib import Path

import skia

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "renders" / "packaging_mocks_v1"
W, H = 1280, 720

CREAM = (0xF7, 0xF3, 0xE8)
NAVY = (0x16, 0x24, 0x3A)
TEAL = (0x18, 0xA6, 0xA6)
YELLOW = (0xF4, 0xC5, 0x42)
FONT = "/usr/share/fonts/opentype/inter/"
SERIF = "/usr/share/fonts/truetype/ibm-plex/"


def col(rgb, a=1.0):
    return skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)


def paint(rgb, a=1.0, stroke=None, blur=0.0):
    p = skia.Paint(AntiAlias=True, Color4f=col(rgb, a))
    if stroke:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(stroke)
        p.setStrokeCap(skia.Paint.kRound_Cap)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def font(file, size):
    return skia.Font(skia.Typeface.MakeFromFile(file), size)


def text(c, s, x, y, f, rgb, a=1.0, align="l", track=0.0, glow=0.0):
    if track:
        w = sum(f.measureText(ch) for ch in s) + track * (len(s) - 1)
    else:
        w = f.measureText(s)
    x0 = x - (w if align == "r" else w / 2 if align == "c" else 0)
    for blur, alpha in ((glow, 0.35 * a), (0, a)) if glow else ((0, a),):
        p = paint(rgb, alpha, blur=blur)
        if track:
            xx = x0
            for ch in s:
                c.drawString(ch, xx, y, f, p)
                xx += f.measureText(ch) + track
        else:
            c.drawString(s, x0, y, f, p)
    return x0 + w


def runs(c, parts, x, y, f, glow=0.0):
    """Draw [(string, rgb)] side by side."""
    for s, rgb in parts:
        x = text(c, s, x, y, f, rgb, glow=glow)
    return x


def background(c, seed):
    shader = skia.GradientShader.MakeRadial((W * 0.68, H * 0.38), W * 0.85,
                                            [col((0x22, 0x37, 0x5A)), col(NAVY), col((0x0B, 0x13, 0x22))], [0, 0.55, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=shader))
    rnd = random.Random(seed)
    for _ in range(9000):  # film grain
        g = rnd.random()
        c.drawRect(skia.Rect.MakeXYWH(rnd.random() * W, rnd.random() * H, 1.4, 1.4), paint(CREAM, 0.035 * g))
    vign = skia.GradientShader.MakeRadial((W / 2, H / 2), W * 0.75, [col((0, 0, 0), 0), col((0, 0, 0), 0.45)], [0.55, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=vign))


def series_mark(c):
    text(c, "NEUTRON & NUMBERS", W - 48, 64, font(FONT + "InterDisplay-Medium.otf", 24), CREAM, 0.72, "r", track=3.0)


def text_block(c, kicker, payload):
    text(c, kicker, 64, 548, font(FONT + "InterDisplay-Light.otf", 50), CREAM, 0.92, track=2.0)
    runs(c, payload, 60, 658, font(FONT + "InterDisplay-Black.otf", 108), glow=10)


# ------------------------------------------------------------------ covers

def cover_ftc(c):
    """'This One Theorem Connects All of Calculus' -> Why does integration undo differentiation?"""
    background(c, 1)
    ox, oy, sx, sy = 640, 470, 560, 380
    c.drawLine(ox, oy, ox + sx + 20, oy, paint(CREAM, 0.35, 2.5))
    c.drawLine(ox, oy + 10, ox, oy - sy - 20, paint(CREAM, 0.35, 2.5))
    f = lambda u: 0.30 + 0.42 * u + 0.20 * math.sin(7.0 * u)
    xs = [k / 200 for k in range(201)]
    xe = 0.72
    area = skia.Path()
    area.moveTo(ox, oy)
    for u in xs:
        if u <= xe:
            area.lineTo(ox + u * sx, oy - f(u) * sy * 0.62)
    area.lineTo(ox + xe * sx, oy)
    area.close()
    c.drawPath(area, paint(TEAL, 0.45))
    curve = skia.Path()
    curve.moveTo(ox, oy - f(0) * sy * 0.62)
    for u in xs[1:]:
        curve.lineTo(ox + u * sx, oy - f(u) * sy * 0.62)
    c.drawPath(curve, paint(CREAM, 0.95, 6))
    # the moving edge: the one sliver that carries the whole theorem
    x0, dx = ox + xe * sx, 16
    c.drawRect(skia.Rect(x0, oy - f(xe) * sy * 0.62, x0 + dx, oy), paint(YELLOW, 0.95))
    c.drawRect(skia.Rect(x0 - 6, oy - f(xe) * sy * 0.62 - 6, x0 + dx + 6, oy + 6), paint(YELLOW, 0.35, blur=18))
    series_mark(c)
    text_block(c, "WHY DOES", [("∫ UNDO ", CREAM), ("d/dx", YELLOW), ("?", CREAM)])


def cover_speed(c):
    """'How Can You Measure Speed at One Exact Instant' -> the 0/0 speed paradox."""
    background(c, 2)
    cx, cy, r = 940, 330, 210
    c.drawCircle(cx, cy, r + 70, paint(CREAM, 0.05, 2))
    c.drawCircle(cx, cy, r + 130, paint(CREAM, 0.035, 2))
    a0, a1 = math.radians(150), math.radians(390)
    arc = skia.Path()
    arc.addArc(skia.Rect(cx - r, cy - r, cx + r, cy + r), math.degrees(a0), math.degrees(a1 - a0))
    c.drawPath(arc, paint(CREAM, 0.9, 7))
    for k in range(13):
        a = a0 + (a1 - a0) * k / 12
        r_in = r - (34 if k % 3 == 0 else 20)
        c.drawLine(cx + r_in * math.cos(a), cy + r_in * math.sin(a), cx + (r - 6) * math.cos(a), cy + (r - 6) * math.sin(a),
                   paint(CREAM, 0.85, 5 if k % 3 == 0 else 3))
    a = a0 + (a1 - a0) * 0.62
    c.drawLine(cx, cy, cx + (r - 40) * math.cos(a), cy + (r - 40) * math.sin(a), paint(YELLOW, 0.45, 18, blur=10))
    c.drawLine(cx, cy, cx + (r - 40) * math.cos(a), cy + (r - 40) * math.sin(a), paint(YELLOW, 1.0, 9))
    c.drawCircle(cx, cy, 16, paint(CREAM, 1.0))
    text(c, "?", cx, cy + 120, font(FONT + "InterDisplay-Black.otf", 96), YELLOW, 1.0, "c", glow=12)
    series_mark(c)
    text_block(c, "SPEED AT ONE INSTANT", [("0 m ÷ 0 s ", CREAM), ("= ?", YELLOW)])


def cover_0999(c):
    """'0.999 Is Not Less Than 1' -> why 0.999... is exactly 1."""
    background(c, 3)
    y = 320
    x_l, x_r = 560, 1230
    c.drawLine(x_l, y, x_r, y, paint(CREAM, 0.9, 7))
    one = x_r - 90
    lab = font(FONT + "InterDisplay-Bold.otf", 40)
    for val, d in (("0.9", 400), ("0.99", 180), ("0.999", 70)):
        x = one - d
        c.drawLine(x, y - 30, x, y + 30, paint(CREAM, 0.95, 6))
        if val != "0.999":
            text(c, val, x, y - 50, lab, CREAM, 0.9, "c")
    # zoom rings closing in on the last gap
    gx = one - 35
    for k, rr in enumerate((190, 125, 78, 44)):
        c.drawCircle(gx, y, rr, paint(CREAM, 0.16 + 0.10 * k, 4))
    c.drawCircle(gx, y, 44, paint(YELLOW, 0.30, blur=16))
    c.drawLine(one, y - 44, one, y + 44, paint(YELLOW, 1.0, 9))
    text(c, "1", one + 8, y - 64, font(FONT + "InterDisplay-Black.otf", 72), YELLOW, 1.0, "l", glow=8)
    series_mark(c)
    text_block(c, "WHY", [("0.999… ", CREAM), ("= 1", YELLOW)])


COVERS = [
    ("cover_ftc_why_integral_undoes_derivative", cover_ftc),
    ("cover_speed_zero_over_zero", cover_speed),
    ("cover_0999_equals_1", cover_0999),
]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    images = []
    for name, fn in COVERS:
        surf = skia.Surface(W, H)
        fn(surf.getCanvas())
        img = surf.makeImageSnapshot()
        img.save(str(OUT / f"{name}_1280x720.png"), skia.kPNG)
        images.append(img)
    # Legibility check: what a phone feed shows (about 160 px wide), side by side.
    tw, th, gap = 160, 90, 16
    strip = skia.Surface(len(images) * (tw + gap) + gap, th + 2 * gap)
    sc = strip.getCanvas()
    sc.clear(skia.Color4f(1, 1, 1, 1))
    for i, img in enumerate(images):
        sc.drawImageRect(img, skia.Rect.MakeXYWH(gap + i * (tw + gap), gap, tw, th),
                         skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    strip.makeImageSnapshot().save(str(OUT / "legibility_strip_160px.png"), skia.kPNG)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
