"""4K thumbnails for 42 Folds, packaging v2 (14 Oct 2026).

Built from MEDIAN_TEARDOWN.md and the CHANNEL_GROWTH_PLAYBOOK.md section 4 gate:
  - one recognisable hero object, faint construction behind it;
  - a light kicker over a heavy payload, bottom left, naming the object;
  - one yellow accent, on the surprising number;
  - the series mark in the same corner;
  - colour scheme C (black night sky + one yellow accent), which also matches the film's night-sky ending.
    If the series colour test picks another scheme, change PALETTE below and re-run.

Three concepts, one per Test & Compare slot (titles in PACKAGING.md, "Packaging v2"):
  A  WHY ONLY / 42 FOLDS?          the familiar claim plus the surprise (lead)
  B  log2( Moon ) ~ 42 / HOW MANY TIMES?   the equation as the hero object (what the film proves)
  C  FOLDS TO THE MOON / 1,000,000 -> 42   the bet from the hook, wrong guess struck out

Every number on the covers is in FACT-CHECK.md: fold 42 = 439,805 km >= 384,400 km; log2(384,400 km / 0.1 mm) = 41.8,
so 42 whole folds, hence "~ 42" (not "= 42") on cover B.

Run:  .venv/bin/python projects/logarithms_42_folds/covers_v2.py
Writes renders/logarithms_42_folds_v1/covers_v2/:
  cover_{A,B,C}_*_3840x2160.png   4K masters (lossless)
  cover_{A,B,C}_*_3840x2160.jpg   4K upload copies, kept under 2 MB
  cover_{A,B,C}_*_1280x720.jpg    YouTube's recommended size, under 2 MB
  feed_check_dark.png, legibility_160px.png
"""
import math
import random
from pathlib import Path

import skia

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "renders" / "logarithms_42_folds_v1" / "covers_v2"
W, H = 1280, 720          # layout units
SCALE = 3                 # 3840 x 2160 output
MAX_BYTES = 2_000_000     # keep every JPEG under YouTube's long-standing 2 MB thumbnail limit

PALETTE = dict(
    bg=[(0x24, 0x28, 0x33), (0x0E, 0x10, 0x16), (0x03, 0x04, 0x06)],
    text=(0xF4, 0xF2, 0xEC),
    paper=(0xF7, 0xF3, 0xE8),
    accent=(0xF4, 0xC5, 0x42),
    dim=(0x8A, 0x8D, 0x96),
)
FONT = "/usr/share/fonts/opentype/inter/"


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


def font(name, size):
    return skia.Font(skia.Typeface.MakeFromFile(FONT + name), size)


def text(c, s, x, y, f, rgb, a=1.0, align="l", track=0.0, glow=0.0):
    w = sum(f.measureText(ch) for ch in s) + track * (len(s) - 1) if track else f.measureText(s)
    x0 = x - (w if align == "r" else w / 2 if align == "c" else 0)
    passes = ((glow, 0.38 * a), (0, a)) if glow else ((0, a),)
    for blur, alpha in passes:
        p = paint(rgb, alpha, blur=blur)
        if track:
            xx = x0
            for ch in s:
                c.drawString(ch, xx, y, f, p)
                xx += f.measureText(ch) + track
        else:
            c.drawString(s, x0, y, f, p)
    return x0 + w


def background(c, seed):
    sh = skia.GradientShader.MakeRadial((W * 0.72, H * 0.30), W * 0.9, [col(v) for v in PALETTE["bg"]], [0, 0.5, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=sh))
    rnd = random.Random(seed)
    for _ in range(140):  # sparse stars, brighter toward the top
        x, y = rnd.random() * W, rnd.random() * H * 0.75
        r = 0.6 + rnd.random() * 1.3
        c.drawCircle(x, y, r, paint(PALETTE["text"], 0.15 + 0.55 * rnd.random() * (1 - y / H)))


def grain_and_vignette(c, seed):
    """Drawn in device pixels so the grain stays fine at 4K."""
    c.save()
    c.resetMatrix()
    dw, dh = W * SCALE, H * SCALE
    rnd = random.Random(seed + 99)
    for _ in range(26000):
        c.drawRect(skia.Rect.MakeXYWH(rnd.random() * dw, rnd.random() * dh, 2, 2), paint(PALETTE["text"], 0.025 * rnd.random()))
    v = skia.GradientShader.MakeRadial((dw / 2, dh / 2), dw * 0.75, [col((0, 0, 0), 0), col((0, 0, 0), 0.5)], [0.55, 1])
    c.drawRect(skia.Rect(0, 0, dw, dh), skia.Paint(Shader=v))
    c.restore()


def moon(c, cx, cy, r):
    c.drawCircle(cx, cy, r * 1.9, paint(PALETTE["text"], 0.10, blur=r * 0.9))
    c.drawCircle(cx, cy, r * 1.25, paint(PALETTE["text"], 0.16, blur=r * 0.35))
    sh = skia.GradientShader.MakeRadial((cx - r * 0.35, cy - r * 0.35), r * 1.5,
                                        [col((0xFB, 0xF8, 0xF0)), col((0xD9, 0xD5, 0xCB))], [0, 1])
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Shader=sh))
    for dx, dy, rr in ((-0.32, -0.18, 0.22), (0.25, 0.20, 0.16), (0.05, -0.42, 0.11), (-0.10, 0.38, 0.13), (0.42, -0.15, 0.09)):
        c.drawCircle(cx + dx * r, cy + dy * r, rr * r, paint((0xBF, 0xBA, 0xAF), 0.55))


def series_mark(c):
    text(c, "NEUTRON & NUMBERS", W - 48, 64, font("InterDisplay-Medium.otf", 24), PALETTE["text"], 0.72, "r", track=3.0)


def text_block(c, kicker, payload, kicker_y=548, payload_y=658, size=108):
    text(c, kicker, 64, kicker_y, font("InterDisplay-Light.otf", 50), PALETTE["text"], 0.92, track=2.0)
    x = 60
    f = font("InterDisplay-Black.otf", size)
    for s, rgb, a in payload:
        x = text(c, s, x, payload_y, f, rgb, a, glow=10)
    return x


def paper_column(c, x0, y0, x1, y1, w0, w1):
    """A stack of paper rising from (x0, y0) to (x1, y1), w0 wide at the base and w1 at the top, with layer lines."""
    ux, uy = x1 - x0, y1 - y0
    L = math.hypot(ux, uy)
    nx, ny = -uy / L, ux / L
    quad = skia.Path()
    quad.moveTo(x0 + nx * w0 / 2, y0 + ny * w0 / 2)
    quad.lineTo(x1 + nx * w1 / 2, y1 + ny * w1 / 2)
    quad.lineTo(x1 - nx * w1 / 2, y1 - ny * w1 / 2)
    quad.lineTo(x0 - nx * w0 / 2, y0 - ny * w0 / 2)
    quad.close()
    c.drawPath(quad, paint(PALETTE["paper"], 0.30, blur=16))
    sh = skia.GradientShader.MakeLinear([(x0, y0), (x1, y1)], [col(PALETTE["paper"]), col((0xE3, 0xDE, 0xD2))])
    c.drawPath(quad, skia.Paint(AntiAlias=True, Shader=sh))
    for k in range(1, 60):  # layer lines, packed tighter toward the top as the stack recedes
        u = 1 - (1 - k / 60) ** 1.6
        px, py = x0 + ux * u, y0 + uy * u
        w = w0 + (w1 - w0) * u
        c.drawLine(px + nx * w / 2, py + ny * w / 2, px - nx * w / 2, py - ny * w / 2, paint((0xA9, 0xA3, 0x96), 0.55, 1.2))
    c.drawPath(quad, paint((0x6E, 0x69, 0x60), 0.8, 1.6))


# ------------------------------------------------------------------ concepts

def cover_a(c):
    """WHY ONLY / 42 FOLDS?  The paper column reaching the Moon."""
    background(c, 1)
    mx, my, mr = 1030, 230, 100
    moon(c, mx, my, mr)
    paper_column(c, 760, 760, mx - mr * 0.62, my + mr * 0.78, 54, 22)
    series_mark(c)
    text_block(c, "WHY ONLY", [("42", PALETTE["accent"], 1.0), (" FOLDS?", PALETTE["text"], 1.0)])


def cover_b(c):
    """log2( Moon ) ~ 42, the equation as the hero object; HOW MANY TIMES? below."""
    background(c, 2)
    f = font("InterDisplay-Black.otf", 150)
    fs = font("InterDisplay-Black.otf", 72)
    y = 345
    x = 150
    x = text(c, "log", x, y, f, PALETTE["text"], glow=10)
    x = text(c, "2", x + 4, y + 40, fs, PALETTE["text"], glow=8)
    x = text(c, "(", x + 10, y, f, PALETTE["text"], glow=10)
    mr = 72
    moon(c, x + mr + 14, y - 52, mr)
    x = text(c, ")", x + 2 * mr + 28, y, f, PALETTE["text"], glow=10)
    x = text(c, " ≈ ", x, y, f, PALETTE["text"], 0.9, glow=10)
    text(c, "42", x, y, f, PALETTE["accent"], glow=14)
    series_mark(c)
    text_block(c, "HOW MANY", [("TIMES?", PALETTE["text"], 1.0)])


def cover_c(c):
    """FOLDS TO THE MOON / 1,000,000 struck out, then 42.  The bet from the hook."""
    background(c, 3)
    mx, my, mr = 1060, 215, 92
    moon(c, mx, my, mr)
    # the distance, dashed, from a single sheet on the ground up to the Moon
    gx, gy = 1060, 640
    dash = paint(PALETTE["text"], 0.55, 3)
    dash.setPathEffect(skia.DashPathEffect.Make([14, 12], 0))
    c.drawLine(gx, gy - 10, mx, my + mr + 18, dash)
    sheet = skia.Path()
    sheet.moveTo(gx - 90, gy)
    sheet.lineTo(gx + 90, gy - 6)
    sheet.lineTo(gx + 90, gy - 1)
    sheet.lineTo(gx - 90, gy + 5)
    sheet.close()
    c.drawPath(sheet, paint(PALETTE["paper"], 0.35, blur=10))
    c.drawPath(sheet, paint(PALETTE["paper"], 1.0))
    text(c, "0.1 mm", gx, gy + 48, font("InterDisplay-Medium.otf", 30), PALETTE["dim"], 1.0, "c")
    series_mark(c)
    x_end = text_block(c, "FOLDS TO THE MOON", [("1,000,000", PALETTE["dim"], 0.75)])
    c.drawLine(56, 620, x_end + 6, 620, paint(PALETTE["text"], 0.9, 9))   # the strike-through
    text(c, "42", x_end + 34, 658, font("InterDisplay-Black.otf", 108), PALETTE["accent"], 1.0, glow=14)


COVERS = [
    ("cover_A_why_only_42_folds", cover_a, "Why Only 42 Folds of Paper Would Reach the Moon"),
    ("cover_B_log2_moon_42", cover_b, "What a Logarithm Actually Counts: 42 Folds to the Moon"),
    ("cover_C_million_vs_42", cover_c, "How Many Times Must You Fold Paper to Reach the Moon?"),
]


def save_jpeg(img, path):
    for q in (92, 88, 84, 80, 76, 72):
        data = img.encodeToData(skia.kJPEG, q)
        if len(bytes(data)) < MAX_BYTES:
            path.write_bytes(bytes(data))
            return q, len(bytes(data))
    raise SystemExit(f"{path}: cannot get under {MAX_BYTES} bytes")


def render(fn):
    surf = skia.Surface(W * SCALE, H * SCALE)
    c = surf.getCanvas()
    c.scale(SCALE, SCALE)
    fn(c)
    grain_and_vignette(c, hash(fn.__name__) % 1000)
    return surf.makeImageSnapshot()


def resized(img, w, h):
    s = skia.Surface(w, h)
    s.getCanvas().drawImageRect(img, skia.Rect.MakeWH(w, h), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    return s.makeImageSnapshot()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    imgs = []
    for stem, fn, _ in COVERS:
        img = render(fn)
        img.save(str(OUT / f"{stem}_3840x2160.png"), skia.kPNG)
        q4, n4 = save_jpeg(img, OUT / f"{stem}_3840x2160.jpg")
        small = resized(img, 1280, 720)
        q1, n1 = save_jpeg(small, OUT / f"{stem}_1280x720.jpg")
        print(f"{stem}: 4K jpg q{q4} {n4 / 1e6:.2f} MB, 720p jpg q{q1} {n1 / 1e6:.2f} MB")
        imgs.append(small)
    # phone feed check (dark theme) with the paired titles, and the 160-px legibility strip
    tw, th, gx, top = 400, 225, 28, 28
    feed = skia.Surface(gx + len(imgs) * (tw + gx), top + th + 110)
    fc = feed.getCanvas()
    fc.clear(col((0x0F, 0x0F, 0x0F)))
    tf, cf = font("Inter-Medium.otf", 19), font("Inter-Regular.otf", 16)
    for i, (img, (_, _, title)) in enumerate(zip(imgs, COVERS)):
        x = gx + i * (tw + gx)
        fc.save()
        fc.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, top, tw, th), 12, 12), skia.ClipOp.kIntersect, True)
        fc.drawImageRect(img, skia.Rect.MakeXYWH(x, top, tw, th), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        fc.restore()
        lines, cur = [], ""
        for word in title.split():
            trial = (cur + " " + word).strip()
            if tf.measureText(trial) > tw and cur:
                lines.append(cur)
                cur = word
            else:
                cur = trial
        lines.append(cur)
        for k, line in enumerate(lines[:2]):
            text(fc, line, x, top + th + 30 + 24 * k, tf, (0xF1, 0xF1, 0xF1))
        text(fc, "Neutron & Numbers", x, top + th + 32 + 24 * min(len(lines), 2), cf, (0xAA, 0xAA, 0xAA))
    feed.makeImageSnapshot().save(str(OUT / "feed_check_dark.png"), skia.kPNG)
    strip = skia.Surface(16 + len(imgs) * 176, 122)
    sc = strip.getCanvas()
    sc.clear(col((0x0F, 0x0F, 0x0F)))
    for i, img in enumerate(imgs):
        sc.drawImageRect(img, skia.Rect.MakeXYWH(16 + i * 176, 16, 160, 90), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    strip.makeImageSnapshot().save(str(OUT / "legibility_160px.png"), skia.kPNG)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
