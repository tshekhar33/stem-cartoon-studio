"""Revival thumbnails for the hub film, "All of Math Explained in 8 Minutes with One Number" (REVIVAL-PLAN.md).

The live thumbnail (variant C, six tiles of 3.14159) scored 32 on vidIQ against the title's 93, and the film's
feed CTR stalled at 2.85 %. The channel's two breakouts (247K and 33K views) share one look: a single luminous
object, centred on black, no text. These two variants use that look; the third in the test is variant B (the map
with Pip, renders/all_of_math_v1/covers/).

  T1  glass pi     one large glowing glass π, with six thin beams out to six small neon objects, one per branch the
                   film visits (the grid city's diamond, 355/113, the five-hour clock, the roller, the tower of
                   squares, two dice): one number behind everything, read in a glance
  T2  dice + pi    two lit dice on a black floor and a burning π between them: why is π in dice? (the film's
                   probability stop: two random whole numbers share no factor with chance 6/π²)

Run:  .venv/bin/python projects/all_of_math/covers_revival.py
Writes renders/all_of_math_v1/covers_revival/: 4K PNG and JPEG, 1280x720 JPEG, dark and light feed mock-ups (with
the live C and variant B for comparison) and a 160 px strip.
"""
import math
import sys
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import covers_all as CA                                  # noqa: E402  (the six objects, the fonts, the kit)
from covers_all import K, col, paint, W, H, BR, WHITE, INK, YEL   # noqa: E402

OUT = ROOT / "renders" / "all_of_math_v1" / "covers_revival"
TITLE = "All of Math Explained in 8 Minutes with One Number"
DURATION = "7:43"
BLACK0, BLACK1 = (0x02, 0x03, 0x08), (0x10, 0x16, 0x26)


def background(c, fx=0.5, fy=0.48, grid=True):
    sh = skia.GradientShader.MakeRadial((W * fx, H * fy), W * 0.75, [col(BLACK1), col(BLACK0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    if grid:                                             # a faint blueprint grid, fading out from the centre
        c.save()
        mask = skia.GradientShader.MakeRadial((W * fx, H * fy), W * 0.55,
                                              [skia.Color4f(0.45, 0.55, 0.75, 0.16), skia.Color4f(0.45, 0.55, 0.75, 0.0)])
        p = skia.Paint(AntiAlias=True, Shader=mask, Style=skia.Paint.kStroke_Style, StrokeWidth=1.2)
        for x in range(0, W + 1, 48):
            c.drawLine(x, 0, x, H, p)
        for y in range(0, H + 1, 48):
            c.drawLine(0, y, W, y, p)
        c.restore()


def glyph_path(ch, size, key="pib"):
    f = K.font(key, size)
    gid = f.textToGlyphs(ch)[0]
    return f.getPath(gid)


def centred(path, cx, cy):
    b = path.computeTightBounds()
    m = skia.Matrix.Translate(cx - (b.left() + b.right()) / 2, cy - (b.top() + b.bottom()) / 2)
    out = skia.Path(path); out.transform(m)
    return out


def blurred(c, draw, sigma):
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(sigma, sigma)))
    draw()
    c.restore()


def glass_pi(c, cx, cy, size, hot=((0xFF, 0xFB, 0xE6), (0xFF, 0xD8, 0x1F), (0xE8, 0x8A, 0x00)), reflect_y=None):
    """a luminous glass π: wide warm glow, a gradient body, a bright rim and a highlight streak"""
    pth = centred(glyph_path("π", size), cx, cy)
    b = pth.computeTightBounds()
    # glows, widest first
    c.drawPath(pth, paint(hot[2], 0.45, blur=size * 0.16))
    c.drawPath(pth, paint(hot[1], 0.55, blur=size * 0.06))
    # the reflection on the floor
    if reflect_y is not None:
        c.save()
        c.translate(0, 2 * reflect_y); c.scale(1, -1)
        sh = skia.GradientShader.MakeLinear([(0, reflect_y), (0, reflect_y - b.height() * 0.8)],
                                            [col(hot[1], 0.28), col(hot[1], 0.0)])
        c.drawPath(pth, skia.Paint(AntiAlias=True, Shader=sh))
        c.restore()
    # the body
    sh = skia.GradientShader.MakeLinear([(0, b.top()), (0, b.bottom())], [col(hot[0]), col(hot[1]), col(hot[2])],
                                        [0.0, 0.45, 1.0])
    c.drawPath(pth, skia.Paint(AntiAlias=True, Shader=sh))
    # glassy inside: a darker core, so the rim reads as thickness
    c.save(); c.clipPath(pth, skia.ClipOp.kIntersect, True)
    c.drawPath(pth, paint(hot[2], 0.55, w=size * 0.05, blur=size * 0.02))
    streak = skia.Path()
    streak.addRect(skia.Rect.MakeXYWH(b.left() - 40, b.top() + b.height() * 0.12, b.width() + 80, b.height() * 0.08))
    streak.transform(skia.Matrix.RotateDeg(-14, (cx, cy)))
    c.drawPath(streak, paint(WHITE, 0.45, blur=size * 0.012))
    c.restore()
    c.drawPath(pth, paint(hot[0], 0.95, w=max(1.5, size * 0.006)))
    return b


def neon(c, fn, cx, cy, s, rgb):
    """a branch object drawn as lit neon: its own coloured glow behind it"""
    c.drawCircle(cx, cy, s * 0.62, paint(rgb, 0.22, blur=s * 0.25))
    blurred(c, lambda: fn(c, cx, cy, s), s * 0.06)
    fn(c, cx, cy, s)


def beam(c, x0, y0, x1, y1, rgb):
    sh = skia.GradientShader.MakeLinear([(x0, y0), (x1, y1)], [col(rgb, 0.0), col(rgb, 0.85)], [0.15, 1.0])
    p = skia.Paint(AntiAlias=True, Shader=sh, Style=skia.Paint.kStroke_Style, StrokeWidth=3.0,
                   StrokeCap=skia.Paint.kRound_Cap)
    c.drawLine(x0, y0, x1, y1, p)
    p2 = skia.Paint(p); p2.setStrokeWidth(9.0); p2.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6))
    c.drawLine(x0, y0, x1, y1, p2)


# ---- T1: the glass pi and six beams

SPOTS = [(150, 150), (1130, 150), (128, 370), (1152, 370), (205, 590), (1075, 590)]
ORDER = [0, 2, 1, 3, 4, 5]          # city, clock top; fraction, roller middle; tower, dice bottom (badge stays clear)


def cover_t1(c):
    background(c)
    cx, cy = 640, 345
    for (x, y), k in zip(SPOTS, ORDER):
        beam(c, cx, cy, x, y, BR[k][1])
    glass_pi(c, cx, cy, 700)
    for (x, y), k in zip(SPOTS, ORDER):
        neon(c, CA.OBJECTS[k], x, y, 128, BR[k][1])


# ---- T2: two dice and a burning pi

def die3d(c, cx, cy, s, yaw, pitch, faces, glow=(0x9F, 0xD8, 0xFF)):
    """a cube die seen from above and in front: faces = {'top': n, 'front': n, 'side': n}"""
    cy_, sy_ = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    cp, sp = math.cos(math.radians(pitch)), math.sin(math.radians(pitch))

    def proj(p):
        x, y, z = p
        x1, z1 = x * cy_ + z * sy_, -x * sy_ + z * cy_
        y2, z2 = y * cp - z1 * sp, y * sp + z1 * cp
        return (cx + s * x1, cy - s * y2), z2

    def rot(v):
        return proj(v)[1] - proj((0, 0, 0))[1]

    light = (-0.45, 0.85, 0.6)
    ln = math.sqrt(sum(v * v for v in light)); light = tuple(v / ln for v in light)
    defs = {"top": ((0, 1, 0), (1, 0, 0), (0, 0, 1)), "front": ((0, 0, 1), (1, 0, 0), (0, -1, 0)),
            "left": ((-1, 0, 0), (0, 0, 1), (0, -1, 0)), "right": ((1, 0, 0), (0, 0, -1), (0, -1, 0))}
    pips = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)],
            5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}
    # a soft cool glow behind the die
    c.drawCircle(cx, cy, s * 0.95, paint(glow, 0.10, blur=s * 0.35))
    for name, n in faces.items():
        nrm, e1, e2 = defs[name]
        if rot(nrm) <= 0:
            continue
        ctr = nrm
        corners = []
        for a_, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            p = tuple(ctr[i] * 0.5 + (a_ * e1[i] + b_ * e2[i]) * 0.5 for i in range(3))
            corners.append(proj(p)[0])
        shade = 0.38 + 0.62 * max(0.0, sum(nrm[i] * light[i] for i in range(3)))
        rgb = tuple(int(v * shade) for v in (0xF4, 0xF6, 0xFA))
        face = skia.Path.Polygon(corners, True)
        c.drawPath(face, paint(rgb))
        c.drawPath(face, paint(WHITE, 0.9, w=s * 0.018))
        # pips: circles in face space, mapped by the face's affine
        o = proj(tuple(ctr[i] * 0.5 for i in range(3)))[0]
        u = proj(tuple(ctr[i] * 0.5 + e1[i] * 0.5 for i in range(3)))[0]
        v = proj(tuple(ctr[i] * 0.5 + e2[i] * 0.5 for i in range(3)))[0]
        m = skia.Matrix.MakeAll(u[0] - o[0], v[0] - o[0], o[0], u[1] - o[1], v[1] - o[1], o[1], 0, 0, 1)
        c.save(); c.concat(m)
        for pu, pv in pips[n]:
            pr = (0xD8, 0x1F, 0x3A) if n == 1 else INK
            c.drawCircle(pu * 0.5, pv * 0.5, 0.2 if n == 1 else 0.13, paint(pr))
        c.restore()


def burning_pi(c, cx, cy, size):
    fire = ((0xFF, 0xFF, 0xF2), (0xFF, 0xC4, 0x1A), (0xF0, 0x4A, 0x10))
    pth = centred(glyph_path("π", size), cx, cy)
    c.drawPath(pth, paint((0xFF, 0x50, 0x10), 0.35, blur=size * 0.28))
    b = glass_pi(c, cx, cy, size, hot=fire)
    for k in range(14):                                  # sparks rising from it
        a = (k * 137.5) % 360
        r = 0.55 + 0.45 * ((k * 0.61) % 1.0)
        x = cx + math.cos(math.radians(a)) * b.width() * 0.62 * r
        y = b.top() - 10 - ((k * 37) % 90)
        c.drawCircle(x, y, 2.2 + (k % 3), paint(fire[1], 0.85, blur=1.2))


def cover_t2(c):
    background(c, 0.5, 0.42)
    floor = 612
    # the floor: a faint sheen line
    sh = skia.GradientShader.MakeLinear([(0, floor), (W, floor)], [col(WHITE, 0.0), col(WHITE, 0.18), col(WHITE, 0.0)])
    c.drawRect(skia.Rect.MakeXYWH(0, floor, W, 2), skia.Paint(AntiAlias=True, Shader=sh))
    for x in (360, 920):
        c.drawOval(skia.Rect.MakeXYWH(x - 170, floor - 22, 340, 44), paint((0, 0, 0), 0.7, blur=16))
    die3d(c, 330, 480, 220, 28, 26, {"top": 1, "front": 2, "left": 3})
    die3d(c, 950, 488, 220, -24, 26, {"top": 6, "front": 5, "right": 4})
    # the fire's warm light falls on the dice and the floor
    sh = skia.GradientShader.MakeRadial((640, 330), 560, [col((0xFF, 0x8A, 0x20), 0.42), col((0xFF, 0x8A, 0x20), 0.0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kScreen))
    burning_pi(c, 640, 300, 560)


COVERS = [("cover_T1_glass_pi", cover_t1), ("cover_T2_dice_pi", cover_t2)]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    K.TITLE, K.DURATION, K.COMPETITORS = TITLE, DURATION, CA.COMPETITORS
    imgs = []
    for stem, fn in COVERS:
        img = K.render(fn)
        img.save(str(OUT / f"{stem}_3840x2160.png"), skia.kPNG)
        q4, n4 = K.save_jpeg(img, OUT / f"{stem}_3840x2160.jpg")
        small = K.resized(img, 1280, 720)
        q1, n1 = K.save_jpeg(small, OUT / f"{stem}_1280x720.jpg")
        print(f"{stem}: 4K q{q4} {n4 / 1e6:.2f} MB, 720p q{q1} {n1 / 1e6:.2f} MB")
        imgs.append(small)
    old = ROOT / "renders" / "all_of_math_v1" / "covers"
    for stem in ("cover_B_map_pip", "cover_C_six_counters"):
        imgs.append(skia.Image.open(str(old / f"{stem}_1280x720.jpg")))
    labels = ["T1  glass π", "T2  dice + π", "B  map + Pip", "C  live (six counters)"]
    K.feed(imgs, True, OUT / "feed_check_dark.png", labels)
    K.feed(imgs, False, OUT / "feed_check_light.png", labels)
    strip = skia.Surface(16 + len(imgs) * 176, 122)
    sc = strip.getCanvas()
    sc.clear(col((0x0F, 0x0F, 0x0F)))
    for i, img in enumerate(imgs):
        sc.drawImageRect(img, skia.Rect.MakeXYWH(16 + i * 176, 16, 160, 90),
                         skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    strip.makeImageSnapshot().save(str(OUT / "legibility_160px.png"), skia.kPNG)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
