"""Thumbnails for film 1 of the map-of-maths series: "Walk a Circle in This City and π Comes Out as 4".

Every competitor for "pi = 4" (vidIQ search, 5 Dec 2026: Sabine Hossenfelder's "π=4", "I Proved Pi = 4", "This
drawing proves pi equals 4… so where's the trick?", bprp's "The famous pi=4 'proof'") frames it as a trick: a round
circle inside a staircase, red, with a question mark. This film says the opposite, and every variant shows it: no
staircase, no round circle; a diamond on a street grid, which is the true circle of a city where distance is counted in
blocks. Three variants for Test & Compare, none repeating the title's words:

  A  diamond city   the city of the hub film (blocks, flags, fountain, Pip) with its diamond, "π = 4" and a green tick:
                    the one thumbnail in the search that says "true" where the others say "?"
  B  three circles  three rules, three circles, three counters: the diamond (4.00000), the round one (3.14159) and
                    the hexagon of a triangle-street city (3.00000). The film's payoff as a question: why do they differ?
  C  Pip + counter  Pip, big and surprised, points at the series counter reading 4.00000 above the diamond city

Each picture is in the first seconds of the film (its cold open reuses the hub's city), so the click is confirmed at
once. Series mark: the small map top right, geometry lit, one sixth of a turn on from the hub's.

Run:  .venv/bin/python projects/pi_city/covers_city.py
Writes renders/pi_city_v1/covers/: 4K PNG and JPEG, 1280x720 JPEG, dark and light feed mock-ups with the title, a
160 px legibility strip, and a search-results mock-up beside the top titles for "pi = 4" (competitors' thumbnails
drawn as grey boxes; no third-party images are stored).
"""
import math
import sys
from pathlib import Path

import skia

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
KIT = ROOT / "projects" / "half_is_three"            # the cover helpers and Pip
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(KIT))
import covers as K                                     # noqa: E402
from covers import col, text, dot                      # noqa: E402

K.FONTS["pib"] = "/usr/share/fonts/opentype/stix/STIXGeneral-Bold.otf"   # Latin Modern has no Greek
OUT = ROOT / "renders" / "pi_city_v1" / "covers"
TITLE = "In This City, Pi Equals 4 (And It's Not a Trick)"     # recommended 6 Dec 2026 (vidIQ 93); was "Walk a Circle in This City and π Comes Out as 4" (88)
DURATION = "3:30"                                      # planned; update once the film is cut
W, H = 1280, 720

NAVY0, NAVY1, TILE = (0x0B, 0x13, 0x2B), (0x16, 0x24, 0x48), (0x14, 0x20, 0x40)
WHITE, DIM, INK, CREAM = (0xF4, 0xF6, 0xFA), (0x8A, 0x9B, 0xBF), (0x06, 0x0A, 0x16), (0xFF, 0xF4, 0xDC)
YEL, ODD, GOOD, HEXC = (0xFF, 0xE0, 0x1B), (0xFF, 0x6B, 0x4A), (0x3D, 0xFF, 0x6E), (0x8F, 0xA8, 0xFF)
FOUNT, LCD_BG = (0x5F, 0xD3, 0xE0), (0x0A, 0x12, 0x10)
BLOCK_TOP, BLOCK_SIDE, BLOCK_EDGE = (0x1E, 0x31, 0x58), (0x0D, 0x18, 0x33), (0x36, 0x50, 0x7F)
RCOL = [(0x2E, 0xC8, 0xE6), (0xF0, 0x8A, 0x3C), (0xA8, 0x86, 0xF0), (0x2C, 0xC4, 0x9A), (0x9C, 0xD8, 0x4A),
        (0xF0, 0x6A, 0x86)]                            # the map's six regions (atlas.REGIONS); geometry first


def paint(rgb, a=1.0, w=None, blur=0.0):
    p = skia.Paint(AntiAlias=True, Color4f=col(rgb, a))
    if w is not None:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w)
        p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return p


def background(c, fx=0.62, fy=0.45):
    sh = skia.GradientShader.MakeRadial((W * fx, H * fy), W * 0.8, [col(NAVY1), col(NAVY0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))


def pi_glyph(c, x, base, size, align="l", rgb=YEL):
    f = K.font("pib", size)
    w = f.measureText("π")
    x0 = x - (w / 2 if align == "c" else w if align == "r" else 0)
    c.drawString("π", x0, base, f, paint(rgb, 0.55, blur=size * 0.12))
    text(c, "π", x0, base, "pib", size, rgb, "l")
    return x0, x0 + w


def tick(c, cx, cy, r, rgb=GOOD):
    """a green disc with a dark tick: "true", where the competitors' thumbnails say "?" """
    c.drawCircle(cx, cy, r * 1.15, paint(rgb, 0.45, blur=r * 0.35))
    c.drawCircle(cx, cy, r, paint(rgb))
    pth = skia.Path()
    pth.moveTo(cx - r * 0.48, cy + r * 0.02)
    pth.lineTo(cx - r * 0.12, cy + r * 0.38)
    pth.lineTo(cx + r * 0.52, cy - r * 0.36)
    c.drawPath(pth, paint(INK, 1.0, r * 0.24))


def series_mark(c, cx, cy, r, rot=-60.0, lit=0):
    """the series map, small: six wedges round pi, the film's region lit and the rest dimmed"""
    v = [(cx + r * math.cos(math.radians(-90 + rot + 60 * k)), cy + r * math.sin(math.radians(-90 + rot + 60 * k)))
         for k in range(6)]
    c.drawPath(skia.Path.Polygon(v, True), paint(INK, 0.6, blur=r * 0.15))
    for k in range(6):
        pth = skia.Path(); pth.moveTo(cx, cy); pth.lineTo(*v[k]); pth.lineTo(*v[(k + 1) % 6]); pth.close()
        c.drawPath(pth, paint(TILE))
        c.drawPath(pth, paint(RCOL[k], 0.85 if k == lit else 0.22))
        c.drawPath(pth, paint(RCOL[k], 1.0 if k == lit else 0.5, max(1.5, r * 0.05)))
    c.drawCircle(cx, cy, r * 0.3, paint(NAVY0))
    c.drawCircle(cx, cy, r * 0.3, paint(YEL, 1.0, max(1.2, r * 0.045)))
    pi_glyph(c, cx, cy + r * 0.15, r * 0.46, "c")


# ---- the city of the hub film (sh_geo.py), seen from above at a slant

class City:
    def __init__(self, cx, cy, sx, sy, n=5):
        self.cx, self.cy, self.sx, self.sy, self.n = cx, cy, sx, sy, n

    def pt(self, i, j):
        return (self.cx + i * self.sx, self.cy + j * self.sy)

    def blocks(self, c, fade=0.0):
        n, k = self.n, self.sx / 86.0
        for j in range(-n, n):
            for i in range(-n, n):
                d = math.hypot(i + 0.5, (j + 0.5) * 1.3) / n
                a = 1.0 - fade * max(0.0, d - 0.55) / 0.6        # the outer blocks fade into the night
                if a <= 0.02:
                    continue
                x0, y0 = self.pt(i, j)
                x1, y1 = self.pt(i + 1, j + 1)
                ins, hgt = 9.0 * k, (10.0 + 6.0 * ((i * 7 + j * 3) % 3)) * k
                top = skia.Rect.MakeLTRB(x0 + ins, y0 + ins * 0.6 - hgt, x1 - ins, y1 - ins * 0.6 - hgt)
                side = skia.Rect.MakeLTRB(x0 + ins, y1 - ins * 0.6 - hgt, x1 - ins, y1 - ins * 0.6)
                c.drawRect(side, paint(BLOCK_SIDE, a))
                c.drawRoundRect(top, 5 * k, 5 * k, paint(BLOCK_TOP, a))
                c.drawRoundRect(top, 5 * k, 5 * k, paint(BLOCK_EDGE, 0.8 * a, 1.5 * k))

    def corners(self, r=4):
        q = [(i, j) for i in range(-r, r + 1) for j in range(-r, r + 1) if abs(i) + abs(j) == r]
        return sorted(q, key=lambda p: math.atan2(p[1], p[0]))

    def diamond(self, c, r=4, w=6.0):
        pth = skia.Path.Polygon([self.pt(0, -r), self.pt(r, 0), self.pt(0, r), self.pt(-r, 0)], True)
        c.drawPath(pth, paint(WHITE, 0.55, w * 2.4, blur=w * 1.6))
        c.drawPath(pth, paint(WHITE, 1.0, w))

    def flags(self, c, r=4, size=1.0, skip=()):
        for i, j in self.corners(r):
            if (i, j) in skip:
                continue
            x, y = self.pt(i, j)
            s = size
            c.drawLine(x, y, x, y - 46 * s, paint(CREAM, 1.0, 3 * s))
            pth = skia.Path(); pth.moveTo(x, y - 46 * s); pth.lineTo(x + 26 * s, y - 38 * s); pth.lineTo(x, y - 30 * s)
            pth.close()
            c.drawPath(pth, paint(YEL))
            c.drawCircle(x, y, 5 * s, paint(YEL))

    def fountain(self, c, s=1.0):
        x, y = self.cx, self.cy
        for k, ph in enumerate((0.35, 0.7)):
            rr = (34 + 50 * ph) * s
            c.drawOval(skia.Rect.MakeXYWH(x - rr, y - rr / 2, 2 * rr, rr), paint(FOUNT, 0.5 * (1 - ph), 2 * s))
        c.drawOval(skia.Rect.MakeXYWH(x - 34 * s, y - 17 * s, 68 * s, 34 * s), paint(FOUNT, 0.85))
        c.drawOval(skia.Rect.MakeXYWH(x - 34 * s, y - 17 * s, 68 * s, 34 * s), paint(WHITE, 1.0, 3 * s))


def pip(c, x, ground, height, pose, face_expr, target, face=1.0):
    from pip2 import Pip, POSES
    p = Pip(height, x, ground, face, seed=2.7)
    p.key(0.0, POSES[pose]); p.expr(0.0, face_expr)
    p.look_w(0.0, 5.0, target)
    p.bake(t_end=3.0)
    p.draw(c, 1.25)


def pip_walking(c, x, ground, height, face_expr="grin", t=1.4):
    """Pip mid-stride (the walk from stickrig3, drawn at a frame with the legs apart), feet at (x, ground)"""
    from pip2 import Pip, POSES
    p = Pip(height, 0.0, ground, 1.0, seed=2.7)
    p.key(0.0, POSES["stand"]); p.expr(0.0, face_expr)
    p.walk(0.3, 600.0)
    p.bake(t_end=5.0)
    c.save(); c.translate(x - p.root(t)[0], 0.0)
    p.draw(c, t)
    c.restore()


def lcd(c, x, y, w, h, s, rgb, size, label=None, pi_prefix=False):
    """the series counter: a dark readout box (the hub film's counter, atlas.counter)"""
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), 14, 14)
    c.drawRRect(rr, paint(LCD_BG))
    c.drawRRect(rr, paint(DIM, 0.6, 3))
    f = K.font("mono", size)
    sw = f.measureText(s)
    pw = K.font("pib", size * 1.1).measureText("π ") if pi_prefix else 0.0
    bx = x + w / 2 - (sw + pw) / 2
    base = y + h / 2 + size * 0.36
    if pi_prefix:
        pi_glyph(c, bx, base, size * 1.1)
    c.drawString(s, bx + pw, base, f, paint(rgb, 0.5, blur=size * 0.12))
    c.drawString(s, bx + pw, base, f, paint(rgb))
    if label:
        text(c, label, x + w / 2, y - 14, "bold", 30, DIM, "c")


# ---- A: the diamond city, "π = 4" and a tick

def cover_a(c):
    background(c)
    city = City(872, 420, 78, 41)
    city.blocks(c, fade=0.7)
    city.diamond(c, w=7.0)
    city.fountain(c, 0.95)
    city.flags(c, size=1.0)
    # Pip walks the streets: on a flagged corner (two blocks west, two south), heading for the next one
    x, y = city.pt(-2, 2)
    pip_walking(c, x, y, 290)
    x0, x1 = pi_glyph(c, 44, 352, 250)
    text(c, "= 4", x1 + 26, 352, "black", 196, WHITE, "l", outline=12, shadow=True)
    tick(c, 200, 520, 82)
    series_mark(c, 1224, 56, 38)


# ---- B: three rules, three circles, three counters

def flat_grid(c, cx, cy, step, n, kind):
    p = paint(DIM, 0.28, 2.0)
    span = n * step
    if kind == "square":
        for k in range(-n, n + 1):
            c.drawLine(cx + k * step, cy - span, cx + k * step, cy + span, p)
            c.drawLine(cx - span, cy + k * step, cx + span, cy + k * step, p)
    elif kind == "tri":                                   # streets in three directions, 60 degrees apart
        h = step * math.sqrt(3) / 2
        for k in range(-n - 1, n + 2):
            y = cy + k * h
            if abs(y - cy) <= span:
                c.drawLine(cx - span, y, cx + span, y, p)
        for ang in (60, 120):
            dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            for k in range(-2 * n, 2 * n + 1):
                ox = cx + k * step
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(cx - span, cy - span, cx + span, cy + span))
                c.drawLine(ox - dx * span * 2, cy - dy * span * 2, ox + dx * span * 2, cy + dy * span * 2, p)
                c.restore()


def shape_b(c, cx, cy, R, kind):
    if kind == "diamond":
        pts = [(cx, cy - R), (cx + R, cy), (cx, cy + R), (cx - R, cy)]
        pth = skia.Path.Polygon(pts, True)
        dots = [(cx + R * (i / 4), cy + R * (j / 4)) for i in range(-4, 5) for j in range(-4, 5) if abs(i) + abs(j) == 4]
    elif kind == "hex":
        pts = [(cx + R * math.cos(math.radians(60 * k)), cy + R * math.sin(math.radians(60 * k))) for k in range(6)]
        pth = skia.Path.Polygon(pts, True)
        dots = pts + [((pts[k][0] + pts[(k + 1) % 6][0]) / 2, (pts[k][1] + pts[(k + 1) % 6][1]) / 2) for k in range(6)]
    else:
        pth = skia.Path(); pth.addCircle(cx, cy, R)
        dots = [(cx + R * math.cos(2 * math.pi * k / 16), cy + R * math.sin(2 * math.pi * k / 16)) for k in range(16)]
    c.drawPath(pth, paint(WHITE, 0.5, 15, blur=10))
    c.drawPath(pth, paint(WHITE, 1.0, 6.5))
    for x, y in dots:
        c.drawCircle(x, y, 6.5, paint(YEL))
    c.drawOval(skia.Rect.MakeXYWH(cx - 15, cy - 15, 30, 30), paint(FOUNT, 0.9))
    c.drawOval(skia.Rect.MakeXYWH(cx - 15, cy - 15, 30, 30), paint(WHITE, 1.0, 2.5))


def cover_b(c):
    background(c, 0.5, 0.4)
    cols = [(218, "diamond", "square", "4.00000", ODD), (640, "circle", None, "3.14159", YEL),
            (1062, "hex", "tri", "3.00000", HEXC)]
    cy, R = 262, 168
    for cx, kind, grid, s, rgb in cols:
        if grid:
            c.save()
            c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(cx - 200, cy - 200, 400, 400), 30, 30),
                        skia.ClipOp.kIntersect, True)
            flat_grid(c, cx, cy, R / (4 if grid == "square" else 2), 6, grid)
            c.restore()
        shape_b(c, cx, cy, R, kind)
        lcd(c, cx - 196, 488, 392, 118, s, rgb, 66, pi_prefix=True)
    series_mark(c, 1236, 44, 30)


# ---- C: Pip and the counter

def cover_c(c):
    background(c, 0.7, 0.5)
    city = City(905, 588, 54, 28)
    city.blocks(c, fade=0.8)
    city.diamond(c, w=5.5)
    city.fountain(c, 0.7)
    city.flags(c, size=0.7)
    lcd(c, 612, 250, 586, 160, "4.00000", ODD, 104, pi_prefix=True)       # level with Pip's pointing hand
    pip(c, 300, 790, 640, "point", "surprised", (905, 330))
    series_mark(c, 1236, 44, 30)


COVERS = [("cover_A_diamond_city", cover_a, "π = 4"),
          ("cover_B_three_circles", cover_b, "π 4.00000 π 3.14159 π 3.00000"),
          ("cover_C_pip_counter", cover_c, "π 4.00000")]

# the top results for "pi = 4" (vidIQ, 5 Dec 2026): titles only
COMPETITORS = [("π=4", "Sabine Hossenfelder · 1.6M views · 2 years ago"),
               ("This drawing proves pi equals 4… so where's the trick? #pi", "Behind The Numbers · 250K views · 11 days ago"),
               ("I Proved Pi = 4", "Red The Math · 160K views · 3 weeks ago"),
               ("The famous pi=4 \"proof\"! Reddit r/theydidthemath", "bprp calculus basics · 46K views · 1 year ago")]


def main():
    sys.path.insert(0, str(ROOT / "courses" / "calculus_visual_intuition" / "tools"))
    import title_lint
    OUT.mkdir(parents=True, exist_ok=True)
    K.TITLE, K.DURATION, K.COMPETITORS = TITLE, DURATION, COMPETITORS
    imgs = []
    for stem, fn, thumb in COVERS:
        img = K.render(fn)
        img.save(str(OUT / f"{stem}_3840x2160.png"), skia.kPNG)
        q4, n4 = K.save_jpeg(img, OUT / f"{stem}_3840x2160.jpg")
        small = K.resized(img, 1280, 720)
        q1, n1 = K.save_jpeg(small, OUT / f"{stem}_1280x720.jpg")
        lvl, _, msg = title_lint.lint(TITLE, thumb)
        print(f"{stem}: 4K q{q4} {n4 / 1e6:.2f} MB, 720p q{q1} {n1 / 1e6:.2f} MB; title_lint {lvl} {msg}")
        imgs.append(small)
    labels = ["A  diamond city", "B  three circles", "C  Pip + counter"]
    K.feed(imgs, True, OUT / "feed_check_dark.png", labels)
    K.feed(imgs, False, OUT / "feed_check_light.png", labels)
    K.search_page(imgs[0], OUT / "search_check_A.png")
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
