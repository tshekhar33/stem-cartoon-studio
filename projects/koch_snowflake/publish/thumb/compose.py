"""Koch snowflake thumbnail, laid out on the owner's template (pinch + label on the left, chalkboard on the right).

Only the pinching hand is taken from the template (hand_matte.py). The presenter's face and torso, the sponsor logos
and the app's Save button are NOT used; background, board, frame, easel and all chalk work are drawn here.

    python3 hand_matte.py TEMPLATE.png hand.png
    python3 compose.py hand.png OUT_2560.png
"""
import sys
import math

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HAND, OUT = sys.argv[1], sys.argv[2]
W, H = 2560, 1440
SKETCH = "/root/.fonts/CabinSketch.ttf"
rng = np.random.default_rng(1904)

WHITE = np.array([244, 243, 236], np.float32)
YELLOW = np.array([246, 196, 52], np.float32)


# ------------------------------------------------------------------ helpers
def smooth_noise(h, w, cell, seed):
    r = np.random.default_rng(seed)
    small = r.random((h // cell + 3, w // cell + 3)).astype(np.float32)
    big = cv2.resize(small, ((w // cell + 3) * cell, (h // cell + 3) * cell), interpolation=cv2.INTER_CUBIC)
    return big[:h, :w]


def over(base, color, alpha):
    """Composite a flat colour (or colour image) with an alpha map onto base (float32 HxWx3)."""
    a = np.clip(alpha, 0, 1)[..., None]
    return base * (1 - a) + np.asarray(color, np.float32) * a


def chalkify(mask, seed, grain=0.22, holes=0.10, glow=0.22, blur=0.7):
    """Turn a clean 0..1 mask into a chalk stroke alpha: grainy, with small dropouts and a faint dust halo."""
    h, w = mask.shape
    r = np.random.default_rng(seed)
    fine = cv2.GaussianBlur(r.random((h, w)).astype(np.float32), (0, 0), 0.9)
    fine = (fine - fine.min()) / (fine.max() - fine.min() + 1e-6)
    streak = cv2.GaussianBlur(r.random((h, w)).astype(np.float32), (0, 0), sigmaX=1.6, sigmaY=0.6)
    streak = (streak - streak.min()) / (streak.max() - streak.min() + 1e-6)
    a = mask * (1 - grain + grain * fine)
    a = np.where(streak < holes, a * 0.55, a)
    a = cv2.GaussianBlur(a, (0, 0), blur)
    halo = cv2.GaussianBlur(mask, (0, 0), 9) * glow
    return np.clip(np.maximum(a, halo), 0, 1)


def text_mask(txt, size, solid=0.85):
    """Cabin Sketch lettering, each glyph's hatching closed into a near-solid fill so it reads at feed size."""
    f = ImageFont.truetype(SKETCH, size)
    x0, y0, x1, y1 = f.getbbox(txt)
    im_w, im_h = x1 - x0 + 40, y1 - y0 + 40
    out = np.zeros((im_h, im_w), np.float32)
    k = (size // 8) | 1
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
    for i, ch in enumerate(txt):
        if ch == " ":
            continue
        gx = f.getlength(txt[:i])
        g = Image.new("L", (im_w, im_h), 0)
        ImageDraw.Draw(g).text((20 - x0 + gx, 20 - y0), ch, font=f, fill=255)
        m = np.asarray(g).astype(np.float32) / 255
        closed = cv2.morphologyEx(m, cv2.MORPH_CLOSE, ker)
        out = np.maximum(out, np.maximum(m, solid * closed))
    return out


def stamp(canvas_alpha, m, x, y):
    """Max-paste mask m into a full-size alpha at top-left (x, y)."""
    h, w = m.shape
    xa, ya = max(0, x), max(0, y)
    xb, yb = min(W, x + w), min(H, y + h)
    if xb <= xa or yb <= ya:
        return
    canvas_alpha[ya:yb, xa:xb] = np.maximum(canvas_alpha[ya:yb, xa:xb], m[ya - y:yb - y, xa - x:xb - x])


def stroke_mask(polys, width, closed=False, ss=2):
    """Anti-aliased mask of polylines (list of Nx2 arrays in canvas px), drawn at ss x and downsampled."""
    im = Image.new("L", (W * ss, H * ss), 0)
    d = ImageDraw.Draw(im)
    for p in polys:
        pts = [(float(x) * ss, float(y) * ss) for x, y in p]
        if closed:
            pts = pts + pts[:1]
        d.line(pts, fill=255, width=int(width * ss), joint="curve")
        r = width * ss / 2
        for x, y in (pts[0], pts[-1]):
            d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    return np.asarray(im.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255


def fill_mask(poly, ss=2):
    im = Image.new("L", (W * ss, H * ss), 0)
    ImageDraw.Draw(im).polygon([(float(x) * ss, float(y) * ss) for x, y in poly], fill=255)
    return np.asarray(im.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255


def koch(n, center, radius, rot=-math.pi / 2):
    """Koch snowflake after n rounds, starting triangle inscribed in a circle of `radius` (screen coords, y down)."""
    tri = [np.array([center[0] + radius * math.cos(rot + k * 2 * math.pi / 3),
                     center[1] + radius * math.sin(rot + k * 2 * math.pi / 3)]) for k in range(3)]
    pts = tri
    for _ in range(n):
        out = []
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            d = (b - a) / 3
            p, q = a + d, a + 2 * d
            ang = -math.pi / 3  # clockwise on screen = outward for this winding
            rotm = np.array([[math.cos(ang), -math.sin(ang)], [math.sin(ang), math.cos(ang)]])
            out += [a, p, p + rotm @ d, q]
        pts = out
    return np.array(pts)


def bezier(p0, p1, p2, n=80):
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * np.array(p0) + 2 * (1 - t) * t * np.array(p1) + t ** 2 * np.array(p2)


# ------------------------------------------------------------------ studio background (template's blue)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
img = np.zeros((H, W, 3), np.float32)
img[:] = np.array([20, 52, 88], np.float32)
glow = np.exp(-(((xx - 640) / 560) ** 2 + ((yy - 900) / 620) ** 2))
img = over(img, [96, 178, 214], glow * 0.95)
img = over(img, [160, 220, 240], np.exp(-(((xx - 600) / 230) ** 2 + ((yy - 880) / 300) ** 2)) * 0.35)
img = over(img, [10, 26, 48], np.clip((1 - yy / 500), 0, 1) ** 2 * 0.55)          # darker top
img += (smooth_noise(H, W, 90, 3)[..., None] - 0.5) * 10

# ------------------------------------------------------------------ chalkboard on an easel
BX0, BY0, BX1, BY1, FR = 820, 92, 2640, 1318, 54   # outer frame box (bleeds off the right edge), frame width
IX0, IY0, IX1, IY1 = BX0 + FR, BY0 + FR, BX1 - FR, BY1 - FR

# easel legs (behind the board)
for lx, tilt in ((2215, -26), (2420, 30)):
    leg = fill_mask([(lx, BY1 - 40), (lx + 46, BY1 - 40), (lx + 46 + tilt, H + 10), (lx + tilt, H + 10)])
    shade = 0.75 + 0.25 * np.clip((xx - lx) / 46, 0, 1)
    img = over(img, np.stack([shade * 132, shade * 92, shade * 64], -1), leg)

# soft drop shadow
sh = fill_mask([(BX0 + 18, BY0 + 26), (BX1, BY0 + 26), (BX1, BY1 + 30), (BX0 + 18, BY1 + 30)], ss=1)
img = over(img, [4, 12, 22], cv2.GaussianBlur(sh, (0, 0), 22) * 0.65)

# frame: light wood with grain, bevel highlight on top edges
frame = fill_mask([(BX0, BY0), (BX1, BY0), (BX1, BY1), (BX0, BY1)], ss=1)
inner = fill_mask([(IX0, IY0), (IX1, IY0), (IX1, IY1), (IX0, IY1)], ss=1)
grain_h = smooth_noise(H, W, 6, 11)
grain_h = cv2.GaussianBlur(grain_h, (0, 0), sigmaX=40, sigmaY=1.2)
grain_v = cv2.GaussianBlur(smooth_noise(H, W, 6, 12), (0, 0), sigmaX=1.2, sigmaY=40)
vertical_bar = (xx < IX0).astype(np.float32)
grain = grain_h * (1 - vertical_bar) + grain_v * vertical_bar
grain = (grain - grain.min()) / (grain.max() - grain.min() + 1e-6)
wood = np.stack([196 + 30 * (grain - .5), 148 + 26 * (grain - .5), 118 + 22 * (grain - .5)], -1)
# bevel: lighter outer top/left, darker bottom
bev = np.clip(1 - np.minimum.reduce([np.abs(yy - BY0), np.abs(xx - BX0)]) / 14, 0, 1) * 0.18
wood = wood * (1 + bev[..., None]) - 22 * np.clip((yy - (BY1 - 18)) / 18, 0, 1)[..., None]
img = over(img, wood, frame * (1 - inner))

# board surface: green slate with smudges, erased chalk dust and a darker rim
board = np.zeros((H, W, 3), np.float32)
board[:] = np.array([36, 58, 48], np.float32)
board += (smooth_noise(H, W, 220, 21)[..., None] - 0.5) * np.array([16, 22, 18], np.float32)
board += (smooth_noise(H, W, 26, 22)[..., None] - 0.5) * 7
board += (rng.random((H, W, 1)).astype(np.float32) - 0.5) * 7
dust = np.zeros((H, W), np.float32)
for k in range(9):  # wide, faint eraser sweeps
    cx, cy = rng.uniform(IX0 + 150, W - 100), rng.uniform(IY0 + 100, IY1 - 100)
    rad, a0 = rng.uniform(180, 420), rng.uniform(0, 2 * math.pi)
    arc = np.array([[cx + rad * math.cos(a0 + t), cy + 0.55 * rad * math.sin(a0 + t)] for t in np.linspace(0, 1.6, 60)])
    dust = np.maximum(dust, stroke_mask([arc], rng.uniform(50, 110), ss=1) * rng.uniform(0.05, 0.11))
dust = cv2.GaussianBlur(dust, (0, 0), 14) * (0.6 + 0.8 * smooth_noise(H, W, 40, 23))
board = over(board, [200, 210, 200], dust)
rim = np.minimum.reduce([xx - IX0, yy - IY0, IY1 - yy]).clip(0, None)
board *= (0.78 + 0.22 * np.clip(rim / 70, 0, 1))[..., None]
img = over(img, board, inner)
# frame casts a little shadow onto the slate
fs = cv2.GaussianBlur((1 - inner) * frame, (0, 0), 7) * inner
img = over(img, [8, 16, 12], fs * 0.7)

# ------------------------------------------------------------------ chalk on the board
chalk_w = np.zeros((H, W), np.float32)
chalk_y = np.zeros((H, W), np.float32)
BC = (IX0 + W) // 2                                   # centre of the visible slate
m1, m2 = text_mask("INFINITE", 318), text_mask("EDGE?", 318)
stamp(chalk_y, m1, BC - m1.shape[1] // 2, 150)
stamp(chalk_w, m2, BC - m2.shape[1] // 2, 408)

# the snowflake: faint starting triangle, then the 4th round in bright chalk with a soft inside
SC, SR = (1215, 1000), 270
flake = koch(4, SC, SR)
inside = fill_mask(flake)
img = over(img, [205, 215, 205], chalkify(inside, 31, grain=0.6, holes=0.35, glow=0, blur=1.2) * 0.13)
tri0 = koch(0, SC, SR)
dash = []
for i in range(3):
    a, b = tri0[i], tri0[(i + 1) % 3]
    for t0 in np.arange(0, 1, 0.08):
        dash.append(np.array([a + (b - a) * t0, a + (b - a) * min(1, t0 + 0.045)]))
chalk_w = np.maximum(chalk_w, stroke_mask(dash, 5) * 0.45)
chalk_w = np.maximum(chalk_w, stroke_mask([flake], 7.5, closed=True))

# brace and the infinite length
bx, by0, by1 = 1545, 735, 1268
mid = (by0 + by1) / 2
brace = [bezier((bx, by0), (bx + 46, by0), (bx + 46, by0 + 70)),
         bezier((bx + 46, by0 + 70), (bx + 46, mid - 18), (bx + 90, mid)),
         bezier((bx + 90, mid), (bx + 46, mid + 18), (bx + 46, by1 - 70)),
         bezier((bx + 46, by1 - 70), (bx + 46, by1), (bx, by1))]
chalk_w = np.maximum(chalk_w, stroke_mask(brace, 13))
t = np.linspace(0, 2 * math.pi, 400)
LA, LC = 205, (1850, mid + 8)
lem = np.stack([LC[0] + LA * np.cos(t) / (1 + np.sin(t) ** 2),
                LC[1] + 1.25 * LA * np.sin(t) * np.cos(t) / (1 + np.sin(t) ** 2)], -1)
chalk_y = np.maximum(chalk_y, stroke_mask([lem], 44, closed=True))
stamp(chalk_w, text_mask("cm", 250), 2095, int(mid - 62))

img = over(img, YELLOW, chalkify(chalk_y, 41))
img = over(img, WHITE, chalkify(chalk_w, 42))

# ------------------------------------------------------------------ left side: hand, tiny snowflake, label, arrow
hand = cv2.imread(HAND, cv2.IMREAD_UNCHANGED)
s = 1.34
hand = cv2.resize(hand, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
hx, hy = -40, -232                       # template (0,0) lands here after scaling
hh, hw = hand.shape[:2]
layer = np.zeros((H, W, 4), np.float32)
ys, xs = slice(max(0, hy), min(H, hy + hh)), slice(max(0, hx), min(W, hx + hw))
layer[ys, xs] = hand[ys.start - hy:ys.stop - hy, xs.start - hx:xs.stop - hx].astype(np.float32)
ha = layer[..., 3] / 255
# the template's sleeve ends in a hard vertical cut where the torso was: fade it out toward the bottom and right
ty, tx = (yy - hy) / s, (xx - hx) / s
ha *= 1 - np.clip((ty + 0.35 * tx - 1030) / 150, 0, 1)   # arm fades into the dark corner before the sleeve
# shadow of the hand on the backdrop, then the hand (BGR -> RGB)
img = over(img, [6, 18, 36], cv2.GaussianBlur(np.roll(np.roll(ha, 24, 0), 30, 1), (0, 0), 26) * 0.45)
img = over(img, layer[..., 2::-1], ha)


def tpl(x, y):  # template pixel -> canvas pixel
    return np.array([hx + s * x, hy + s * y])


gap = (tpl(452, 700) + tpl(452, 788)) / 2     # between index fingertip and thumb tip
tiny = koch(3, gap, 60, rot=-math.pi / 2)
tm = fill_mask(tiny)
img = over(img, [255, 236, 170], cv2.GaussianBlur(tm, (0, 0), 26) * 0.9)
img = over(img, [255, 252, 240], tm * 0.95)
img = over(img, [255, 214, 90], stroke_mask([tiny], 2.4, closed=True) * 0.9)

lab = text_mask("1 cm", 270, solid=0.85)
stamp(lab_a := np.zeros((H, W), np.float32), lab, 95, 150)
img = over(img, WHITE, chalkify(lab_a, 51, glow=0.18))

arrow = bezier((585, 400), (800, 470), gap + np.array([150, -20]), 90)
tip = arrow[-1]
dirv = (arrow[-1] - arrow[-6]) / np.linalg.norm(arrow[-1] - arrow[-6])
nrm = np.array([-dirv[1], dirv[0]])
head = [np.array([tip - 52 * dirv + 34 * nrm, tip, tip - 52 * dirv - 34 * nrm])]
am = stroke_mask([arrow] + head, 15)
img = over(img, [10, 30, 50], cv2.GaussianBlur(am, (0, 0), 8) * 0.45)
img = over(img, YELLOW, chalkify(am, 61, grain=0.12, holes=0.08, glow=0.15))

# ------------------------------------------------------------------ finish: vignette, gentle contrast
vig = 1 - 0.28 * np.clip(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.7)) ** 2, 0, 1)
img *= vig[..., None]
img *= (1 - 0.45 * np.exp(-(((xx - 0) / 560) ** 2 + ((yy - H) / 300) ** 2)))[..., None]
img = np.clip(img, 0, 255)
lin = img / 255
img = 255 * np.clip(lin + 0.06 * (lin - cv2.GaussianBlur(lin, (0, 0), 3)), 0, 1)   # light sharpen
Image.fromarray(img.astype(np.uint8)).save(OUT)
print("wrote", OUT)
