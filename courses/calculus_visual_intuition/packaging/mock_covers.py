"""Packaging mock-ups for three published long videos that hold viewers but get few clicks
(COURSE-PLAN-v1.md section 3, item 2). They use the thumbnail grammar from MEDIAN_TEARDOWN.md, drawn in
our own palette (AGENTS.md section 6), not Median's:
  - one recognisable hero object on the right, faint construction lines behind it;
  - a two-line text block bottom-left: a light kicker ("WHY") over a heavy payload that names the object;
  - one yellow accent, on the surprising part of the payload;
  - the same series mark in the same corner on every cover.

v2 (14 Oct 2026) renders every cover in three colour schemes, one per YouTube Test & Compare slot:
  A  navy + yellow accent (our palette)        B  black monochrome (the Median look)
  C  black + one yellow accent (hybrid)
and a feed mock-up (thumbnail + title + channel line) on YouTube's dark-mode background, so the title pairing can be
judged together with the cover. v1 renders in renders/packaging_mocks_v1/ are kept as they were.

Run:  .venv/bin/python courses/calculus_visual_intuition/packaging/mock_covers.py
Writes renders/packaging_mocks_v2/.
"""
import math
import random
from pathlib import Path

import skia

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "renders" / "packaging_mocks_v2"
W, H = 1280, 720

CREAM = (0xF7, 0xF3, 0xE8)
NAVY = (0x16, 0x24, 0x3A)
TEAL = (0x18, 0xA6, 0xA6)
YELLOW = (0xF4, 0xC5, 0x42)
WHITE = (0xF2, 0xF2, 0xF2)
INK = [(0x2A, 0x2A, 0x2A), (0x10, 0x10, 0x10), (0x03, 0x03, 0x03)]
# Three colour schemes, one per Test & Compare slot, so that colour is the only variable in the test.
STYLES = {
    "A_navy_yellow": dict(bg=[(0x22, 0x37, 0x5A), NAVY, (0x0B, 0x13, 0x22)], text=CREAM, fill=TEAL, accent=YELLOW),
    "B_black_mono": dict(bg=INK, text=WHITE, fill=(0x9A, 0x9A, 0x9A), accent=(0xFF, 0xFF, 0xFF)),
    "C_black_yellow": dict(bg=INK, text=WHITE, fill=(0x8A, 0x8A, 0x8A), accent=YELLOW),
}
S = STYLES["A_navy_yellow"]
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
                                            [col(rgb) for rgb in S["bg"]], [0, 0.55, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=shader))
    rnd = random.Random(seed)
    for _ in range(9000):  # film grain
        g = rnd.random()
        c.drawRect(skia.Rect.MakeXYWH(rnd.random() * W, rnd.random() * H, 1.4, 1.4), paint(S["text"], 0.035 * g))
    vign = skia.GradientShader.MakeRadial((W / 2, H / 2), W * 0.75, [col((0, 0, 0), 0), col((0, 0, 0), 0.45)], [0.55, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=vign))


def series_mark(c):
    text(c, "NEUTRON & NUMBERS", W - 48, 64, font(FONT + "InterDisplay-Medium.otf", 24), S["text"], 0.72, "r", track=3.0)


def text_block(c, kicker, payload):
    text(c, kicker, 64, 548, font(FONT + "InterDisplay-Light.otf", 50), S["text"], 0.92, track=2.0)
    runs(c, payload, 60, 658, font(FONT + "InterDisplay-Black.otf", 108), glow=10)


# ------------------------------------------------------------------ covers

def cover_ftc(c):
    """'This One Theorem Connects All of Calculus' -> Why does integration undo differentiation?"""
    background(c, 1)
    ox, oy, sx, sy = 640, 470, 560, 380
    c.drawLine(ox, oy, ox + sx + 20, oy, paint(S["text"], 0.35, 2.5))
    c.drawLine(ox, oy + 10, ox, oy - sy - 20, paint(S["text"], 0.35, 2.5))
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
    c.drawPath(area, paint(S["fill"], 0.45))
    curve = skia.Path()
    curve.moveTo(ox, oy - f(0) * sy * 0.62)
    for u in xs[1:]:
        curve.lineTo(ox + u * sx, oy - f(u) * sy * 0.62)
    c.drawPath(curve, paint(S["text"], 0.95, 6))
    # the moving edge: the one sliver that carries the whole theorem
    x0, dx = ox + xe * sx, 16
    c.drawRect(skia.Rect(x0, oy - f(xe) * sy * 0.62, x0 + dx, oy), paint(S["accent"], 0.95))
    c.drawRect(skia.Rect(x0 - 6, oy - f(xe) * sy * 0.62 - 6, x0 + dx + 6, oy + 6), paint(S["accent"], 0.35, blur=18))
    series_mark(c)
    text_block(c, "WHY DOES", [("∫ UNDO ", S["text"]), ("d/dx", S["accent"]), ("?", S["text"])])


def cover_speed(c):
    """'How Can You Measure Speed at One Exact Instant' -> the 0/0 speed paradox."""
    background(c, 2)
    cx, cy, r = 940, 330, 210
    c.drawCircle(cx, cy, r + 70, paint(S["text"], 0.05, 2))
    c.drawCircle(cx, cy, r + 130, paint(S["text"], 0.035, 2))
    a0, a1 = math.radians(150), math.radians(390)
    arc = skia.Path()
    arc.addArc(skia.Rect(cx - r, cy - r, cx + r, cy + r), math.degrees(a0), math.degrees(a1 - a0))
    c.drawPath(arc, paint(S["text"], 0.9, 7))
    for k in range(13):
        a = a0 + (a1 - a0) * k / 12
        r_in = r - (34 if k % 3 == 0 else 20)
        c.drawLine(cx + r_in * math.cos(a), cy + r_in * math.sin(a), cx + (r - 6) * math.cos(a), cy + (r - 6) * math.sin(a),
                   paint(S["text"], 0.85, 5 if k % 3 == 0 else 3))
    a = a0 + (a1 - a0) * 0.62
    c.drawLine(cx, cy, cx + (r - 40) * math.cos(a), cy + (r - 40) * math.sin(a), paint(S["accent"], 0.45, 18, blur=10))
    c.drawLine(cx, cy, cx + (r - 40) * math.cos(a), cy + (r - 40) * math.sin(a), paint(S["accent"], 1.0, 9))
    c.drawCircle(cx, cy, 16, paint(S["text"], 1.0))
    text(c, "?", cx, cy + 120, font(FONT + "InterDisplay-Black.otf", 96), S["accent"], 1.0, "c", glow=12)
    series_mark(c)
    text_block(c, "SPEED AT ONE INSTANT", [("0 m ÷ 0 s ", S["text"]), ("= ?", S["accent"])])


def cover_0999(c):
    """'0.999 Is Not Less Than 1' -> why 0.999... is exactly 1."""
    background(c, 3)
    y = 320
    x_l, x_r = 560, 1230
    c.drawLine(x_l, y, x_r, y, paint(S["text"], 0.9, 7))
    one = x_r - 90
    lab = font(FONT + "InterDisplay-Bold.otf", 40)
    for val, d in (("0.9", 400), ("0.99", 180), ("0.999", 70)):
        x = one - d
        c.drawLine(x, y - 30, x, y + 30, paint(S["text"], 0.95, 6))
        if val != "0.999":
            text(c, val, x, y - 50, lab, S["text"], 0.9, "c")
    # zoom rings closing in on the last gap
    gx = one - 35
    for k, rr in enumerate((190, 125, 78, 44)):
        c.drawCircle(gx, y, rr, paint(S["text"], 0.16 + 0.10 * k, 4))
    c.drawCircle(gx, y, 44, paint(S["accent"], 0.30, blur=16))
    c.drawLine(one, y - 44, one, y + 44, paint(S["accent"], 1.0, 9))
    text(c, "1", one + 8, y - 64, font(FONT + "InterDisplay-Black.otf", 72), S["accent"], 1.0, "l", glow=8)
    series_mark(c)
    text_block(c, "WHY", [("0.999… ", S["text"]), ("= 1", S["accent"])])


COVERS = [  # (file stem, draw function, proposed title)
    ("cover_ftc_why_integral_undoes_derivative", cover_ftc, "Why Does Integration Undo Differentiation?"),
    ("cover_speed_zero_over_zero", cover_speed, "How Is Speed at One Instant Not Just 0 ÷ 0?"),
    ("cover_0999_equals_1", cover_0999, "Why 0.999… Is Exactly 1 (and Why It Feels Wrong)"),
]


def feed_sheet(images, path, bg=(0x0F, 0x0F, 0x0F), fg=(0xF1, 0xF1, 0xF1), sub=(0xAA, 0xAA, 0xAA)):
    """Rows = videos, columns = colour schemes, each drawn as a phone feed card: thumbnail, title, channel line."""
    tw, th, gx, gy, top, cap = 400, 225, 28, 36, 70, 96
    cols, rows = len(STYLES), len(COVERS)
    surf = skia.Surface(gx + cols * (tw + gx), top + rows * (th + cap + gy))
    c = surf.getCanvas()
    c.clear(col(bg))
    head_f = font(FONT + "InterDisplay-Medium.otf", 22)
    for j, style in enumerate(STYLES):
        text(c, style.replace("_", " "), gx + j * (tw + gx), 44, head_f, sub)
    title_f = font(FONT + "Inter-Medium.otf", 19)
    chan_f = font(FONT + "Inter-Regular.otf", 16)
    for i, (stem, _, title) in enumerate(COVERS):
        for j, style in enumerate(STYLES):
            x, y = gx + j * (tw + gx), top + i * (th + cap + gy)
            rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, tw, th), 12, 12)
            c.save()
            c.clipRRect(rr, skia.ClipOp.kIntersect, True)
            c.drawImageRect(images[(stem, style)], skia.Rect.MakeXYWH(x, y, tw, th),
                            skia.SamplingOptions(skia.CubicResampler.Mitchell()))
            c.restore()
            lines, cur = [], ""
            for word in title.split():  # wrap to two lines like the app does
                trial = (cur + " " + word).strip()
                if title_f.measureText(trial) > tw and cur:
                    lines.append(cur)
                    cur = word
                else:
                    cur = trial
            lines.append(cur)
            for k, line in enumerate(lines[:2]):
                text(c, line, x, y + th + 28 + 24 * k, title_f, fg)
            text(c, "Neutron & Numbers", x, y + th + 30 + 24 * min(len(lines), 2), chan_f, sub)
    surf.makeImageSnapshot().save(str(path), skia.kPNG)


def main():
    global S
    OUT.mkdir(parents=True, exist_ok=True)
    images = {}
    for style, palette in STYLES.items():
        S = palette
        for stem, fn, _ in COVERS:
            surf = skia.Surface(W, H)
            fn(surf.getCanvas())
            img = surf.makeImageSnapshot()
            img.save(str(OUT / f"{stem}__{style}_1280x720.png"), skia.kPNG)
            images[(stem, style)] = img
    feed_sheet(images, OUT / "feed_compare_dark_mode.png")
    feed_sheet(images, OUT / "feed_compare_light_mode.png", bg=(0xFF, 0xFF, 0xFF), fg=(0x0F, 0x0F, 0x0F), sub=(0x60, 0x60, 0x60))
    # Legibility check: what a phone feed shows (about 160 px wide).
    tw, th, gap = 160, 90, 16
    strip = skia.Surface(len(STYLES) * (tw + gap) + gap, len(COVERS) * (th + gap) + gap)
    sc = strip.getCanvas()
    sc.clear(col((0x0F, 0x0F, 0x0F)))
    for i, (stem, _, _) in enumerate(COVERS):
        for j, style in enumerate(STYLES):
            sc.drawImageRect(images[(stem, style)], skia.Rect.MakeXYWH(gap + j * (tw + gap), gap + i * (th + gap), tw, th),
                             skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    strip.makeImageSnapshot().save(str(OUT / "legibility_160px_dark.png"), skia.kPNG)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
