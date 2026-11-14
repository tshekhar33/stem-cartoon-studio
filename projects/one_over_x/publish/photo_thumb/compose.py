"""Photo-style thumbnail for the 1/x film (2026-11-05), built on the owner's vidIQ image (person at a desk holding two
grid-paper diaries in front of a chalkboard, big gradient headline). The person, hands, desk and board are kept; what
is written is replaced with this film's own, exact content:

- headline "POWER RULE... FAILS!" in the reference's style (white-to-gold fill, black outline, shadow);
- left diary "THE POWER RULE (ALMOST ALWAYS)": int x^n dx = x^(n+1)/(n+1), the denominator circled, and a box
  "n = -1 / DIVIDE BY 0!" (the film's first 15 s);
- right diary "BUT THIS AREA (EXISTS!)": y = 1/x with the area from 1 to 2 hatched, a red "?", the dashed edges
  of the 1-by-1 box it fits in, and a box "AREA < 1" (the film's 15-30 s);
- board: the garbled formulas are removed and chalk.py's exact ones drawn instead.

The hands stay in front of the pages: a skin mask from the original keeps every skin pixel. The paper's lighting
comes from the original page (a max filter removes its old grid and ink, a blur keeps the light).

    ~/.venv-manim/bin/manim -s -t -r 1280,720 --disable_caching --media_dir MEDIA chalk.py ChalkLayer
    ~/.venv-manim/bin/python -I compose.py REF.jpg MEDIA/images/chalk/ChalkLayer_ManimCE_v0.21.0.png OUT.png
"""
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HAND = "/root/.fonts/Patrick_Hand.ttf"
HEAD = "/root/.fonts/Montserrat-800.ttf"
INK = (34, 34, 38)
RED = (206, 38, 32)
PAPER = (247, 247, 243)
GRIDC = (163, 184, 204)
W, H = 900, 1230                       # page canvas, same aspect as the diaries (278 x 383 px in the photo)
QUAD_L = [(357, 222), (635, 222), (636, 606), (360, 606)]
QUAD_R = [(658, 223), (931, 223), (931, 604), (660, 604)]


def font(size, path=HAND):
    return ImageFont.truetype(path, size)


def paper():
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    for x in range(0, W + 1, 36):
        d.line([(x, 0), (x, H)], fill=GRIDC, width=2)
    for y in range(0, H + 1, 36):
        d.line([(0, y), (W, y)], fill=GRIDC, width=2)
    return im, d


def text(d, xy, s, size, fill=INK, anchor="mm", stroke=0):
    d.text(xy, s, font=font(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=PAPER if stroke else None)
    return font(size).getlength(s)


def title(d, s, sub):
    w = text(d, (W / 2, 118), s, 100)
    d.line([(W / 2 - w / 2, 182), (W / 2 + w / 2, 182)], fill=INK, width=7)
    text(d, (W / 2, 262), sub, 82)


def arrow(d, p, q, fill=INK, width=6, head=26):
    d.line([p, q], fill=fill, width=width)
    v = np.array(q, float) - np.array(p, float)
    v /= np.linalg.norm(v)
    n = np.array([-v[1], v[0]])
    a = np.array(q) - head * v + 0.55 * head * n
    b = np.array(q) - head * v - 0.55 * head * n
    d.line([tuple(a), q, tuple(b)], fill=fill, width=width, joint="curve")


def left_page():
    im, d = paper()
    title(d, "THE POWER RULE", "(ALMOST ALWAYS)")
    big, sup, y = 150, 92, 520
    f, fs = font(big), font(sup)
    # int x^n dx  =  x^(n+1) / (n+1)
    parts_w = f.getlength("∫") + 12 + f.getlength("x") + fs.getlength("n") + 14 + f.getlength("dx") + 30 + f.getlength("=") + 30
    num_w = f.getlength("x") + fs.getlength("n+1")
    den_w = f.getlength("n + 1")
    frac_w = max(num_w, den_w) + 20
    x = (W - parts_w - frac_w) / 2
    d.text((x, y), "∫", font=font(int(big * 1.25)), fill=INK, anchor="lm")
    x += f.getlength("∫") + 12
    d.text((x, y), "x", font=f, fill=INK, anchor="lm")
    x += f.getlength("x")
    d.text((x, y - 48), "n", font=fs, fill=INK, anchor="lm")
    x += fs.getlength("n") + 14
    d.text((x, y), "dx", font=f, fill=INK, anchor="lm")
    x += f.getlength("dx") + 30
    d.text((x, y), "=", font=f, fill=INK, anchor="lm")
    x += f.getlength("=") + 30
    cx = x + frac_w / 2
    nx = cx - num_w / 2
    d.text((nx, y - 78), "x", font=f, fill=INK, anchor="lm")
    d.text((nx + f.getlength("x"), y - 128), "n+1", font=fs, fill=INK, anchor="lm")
    d.line([(x, y + 4), (x + frac_w, y + 4)], fill=INK, width=8)
    d.text((cx, y + 84), "n + 1", font=f, fill=INK, anchor="mm")
    d.ellipse([cx - den_w / 2 - 26, y + 30, cx + den_w / 2 + 26, y + 150], outline=RED, width=8)
    # the box: n = -1 / DIVIDE BY 0!
    bx0, by0, bx1, by1 = 175, 870, 800, 1110
    d.rectangle([bx0, by0, bx1, by1], outline=RED, width=8)
    text(d, ((bx0 + bx1) / 2, by0 + 68), "n = −1", 96, fill=RED)
    text(d, ((bx0 + bx1) / 2, by0 + 170), "DIVIDE BY 0!", 96, fill=RED)
    arrow(d, (cx - 20, by0 - 8), (cx - 20, y + 160), fill=RED, width=8, head=34)
    return im


def right_page():
    im, d = paper()
    d.line([(31, 0), (31, H)], fill=(205, 205, 205), width=3)       # the crease the reference page has
    title(d, "BUT THIS AREA", "(EXISTS!)")
    O, ux, uy = np.array([170.0, 1010.0]), 175.0, 290.0
    G = lambda x, y: (O[0] + ux * x, O[1] - uy * y)
    # hatched area 1..2 under the curve
    xs = np.linspace(1, 2, 300)
    poly = [G(1, 0)] + [G(x, 1 / x) for x in xs] + [G(2, 0)]
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(poly, fill=255)
    hatch = Image.new("L", (W, H), 0)
    hd = ImageDraw.Draw(hatch)
    for c in range(-H, W + H, 30):
        hd.line([(c, H), (c + H, 0)], fill=255, width=4)
    hatch = Image.fromarray((np.array(hatch) * (np.array(mask) > 0)).astype(np.uint8))
    im.paste(Image.new("RGB", (W, H), INK), (0, 0), hatch)
    d = ImageDraw.Draw(im)
    # dashed edges of the 1-by-1 box the area fits in
    def dashed(p, q, fill=RED, width=6, dash=20):
        p, q = np.array(p), np.array(q)
        n = int(np.linalg.norm(q - p) // dash)
        for i in range(0, n, 2):
            a = p + (q - p) * i / n
            b = p + (q - p) * min(i + 1, n) / n
            d.line([tuple(a), tuple(b)], fill=fill, width=width)
    dashed(G(1, 1), G(2, 1))
    dashed(G(2, 1), G(2, 0.5))
    # axes, curve, edges
    arrow(d, (120, O[1]), (772, O[1]), width=6, head=26)
    arrow(d, (O[0], 1110), (O[0], 360), width=6, head=26)
    pts = [G(x, 1 / x) for x in np.linspace(0.5, 3.4, 200)]
    d.line(pts, fill=INK, width=8, joint="curve")
    d.line([G(1, 0), G(1, 1)], fill=INK, width=6)
    d.line([G(2, 0), G(2, 0.5)], fill=INK, width=6)
    for x, s in ((1, "1"), (2, "2")):
        d.line([G(x, 0), (G(x, 0)[0], O[1] + 14)], fill=INK, width=5)
        text(d, (G(x, 0)[0], O[1] + 52), s, 72)
    d.line([(O[0] - 14, G(0, 1)[1]), (O[0], G(0, 1)[1])], fill=INK, width=5)
    text(d, (O[0] - 42, G(0, 1)[1]), "1", 72)
    text(d, (O[0] - 34, 368), "y", 76)
    text(d, (770, O[1] + 50), "x", 76)
    # y = 1/x
    yx, yy = 585, 600
    text(d, (yx, yy), "y =", 78, anchor="rm")
    text(d, (yx + 34, yy - 38), "1", 66)
    d.line([(yx + 14, yy), (yx + 56, yy)], fill=INK, width=5)
    text(d, (yx + 34, yy + 36), "x", 66)
    # red ? on the area
    text(d, (437, 905), "?", 150, fill=RED, stroke=10)
    # box AREA < 1 with an arrow to the area
    bx0, by0, bx1, by1 = 250, 1075, 640, 1185
    d.rectangle([bx0, by0, bx1, by1], outline=INK, width=6)
    text(d, ((bx0 + bx1) / 2, (by0 + by1) / 2), "AREA < 1", 86)
    return im


def masks(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
    h, s, v = [hsv[..., i].astype(np.int32) for i in range(3)]
    skin = (((h <= 17) | (h >= 170)) & (s >= 42) & (v >= 55)).astype(np.uint8)
    skin = cv2.dilate(skin, np.ones((3, 3), np.uint8))
    paper_px = ((v > 150) & (s < 60)).astype(np.uint8)
    return skin, paper_px


def place_page(base, page, quad, skin, paper_px):
    h, w = base.shape[:2]
    src = np.float32([[0, 0], [W, 0], [W, H], [0, H]])
    dst = np.float32(quad)
    M = cv2.getPerspectiveTransform(src, dst)
    warped = cv2.warpPerspective(np.array(page), M, (w, h), flags=cv2.INTER_AREA)
    quad_m = np.zeros((h, w), np.uint8)
    cv2.fillConvexPoly(quad_m, np.int32(quad), 1)
    quad_m = cv2.erode(quad_m, np.ones((5, 5), np.uint8))
    closed = cv2.morphologyEx(paper_px * quad_m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21)))
    inside = quad_m.copy()
    for cx, cy in quad:                      # rounded corners: trust the original paper there
        x0, y0 = int(cx) - 16, int(cy) - 16
        inside[y0:y0 + 32, x0:x0 + 32] &= closed[y0:y0 + 32, x0:x0 + 32]
    inside = (inside & (1 - skin)).astype(np.float32)
    alpha = cv2.GaussianBlur(inside, (0, 0), 0.9)[..., None]
    gray = cv2.cvtColor(base, cv2.COLOR_RGB2GRAY)
    light = cv2.GaussianBlur(cv2.dilate(gray, np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 9)
    shade = np.clip(light / 246.0, 0.55, 1.04)[..., None]
    new = np.clip(cv2.GaussianBlur(warped.astype(np.float32), (0, 0), 0.55) * shade, 0, 255)
    return (base * (1 - alpha) + new * alpha).astype(np.uint8)


def clean_board(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
    h, s, v = [hsv[..., i].astype(np.int32) for i in range(3)]
    skin = (((h <= 17) | (h >= 170)) & (s >= 42) & (v >= 55))
    chalk = ((v > 105) & (s < 110)) | ((h >= 18) & (h <= 36) & (s > 60) & (v > 120))
    m = np.zeros(img.shape[:2], np.uint8)
    m[170:448, 0:300] = 1          # left board formulas and graph
    m[180:272, 1005:1280] = 1      # right board garbage line above the boxed d/dx(ln x) = 1/x
    m = (m & chalk & ~skin).astype(np.uint8)
    m = cv2.dilate(m, np.ones((5, 5), np.uint8))
    m[np.where(skin)] = 0
    return cv2.inpaint(img, m * 255, 7, cv2.INPAINT_TELEA)


def clean_headline(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
    v = hsv[..., 2]
    m = np.zeros(img.shape[:2], np.uint8)
    m[:212][v[:212] > 120] = 1
    m = cv2.dilate(m, np.ones((25, 25), np.uint8))
    m[222:] = 0
    out = cv2.inpaint(img, m * 255, 9, cv2.INPAINT_TELEA).astype(np.float32)
    blur = cv2.GaussianBlur(out, (0, 0), 14)
    y = np.arange(out.shape[0])[:, None, None].astype(np.float32)
    w = np.clip((235 - y) / 60.0, 0, 1)                 # full blur above y = 175, none below 235
    out = out * (1 - w) + blur * w
    dark = np.clip(0.66 * (1 - y / 260.0), 0, 1)
    return (out * (1 - dark)).astype(np.uint8)


def chalk_on(img, layer_png, allowed):
    layer = Image.open(layer_png).convert("RGBA").resize((img.shape[1], img.shape[0]), Image.LANCZOS)
    layer = layer.filter(ImageFilter.GaussianBlur(0.9))
    arr = np.array(layer).astype(np.float32)
    rng = np.random.default_rng(3)
    grain = cv2.GaussianBlur(rng.uniform(0.78, 1.0, arr.shape[:2]).astype(np.float32), (0, 0), 0.7)
    a = (arr[..., 3] / 255.0 * 0.95 * grain * allowed)[..., None]
    return (img * (1 - a) + arr[..., :3] * a).astype(np.uint8)


def headline(img, s="POWER RULE... FAILS!", width=1240, top=8, stretch=1.3):
    """The reference's headline look: white-to-gold fill, dark outline, soft shadow. Montserrat ExtraBold is
    wider than the reference's face, so the finished layer is stretched 1.3x vertically to match its height."""
    size = 240
    f = ImageFont.truetype(HEAD, size)
    pad = 60
    lw, lh = int(f.getlength(s)) + 2 * pad, size + 2 * pad
    layer = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    x, y = pad, pad // 2
    shadow = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).text((x, y + 12), s, font=f, fill=(0, 0, 0, 235), stroke_width=22, stroke_fill=(0, 0, 0, 235))
    layer.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(14)))
    outline = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    ImageDraw.Draw(outline).text((x, y), s, font=f, fill=(20, 14, 8, 255), stroke_width=14, stroke_fill=(20, 14, 8, 255))
    layer.alpha_composite(outline)
    glyphs = Image.new("L", layer.size, 0)
    ImageDraw.Draw(glyphs).text((x, y), s, font=f, fill=255)
    box = glyphs.getbbox()
    t = np.clip((np.arange(lh) - box[1]) / max(1, box[3] - box[1]), 0, 1)[:, None]
    top_c, mid_c, bot_c = np.array([255, 255, 250]), np.array([255, 236, 178]), np.array([246, 182, 58])
    col = np.where(t < 0.5, top_c + (mid_c - top_c) * (t / 0.5), mid_c + (bot_c - mid_c) * ((t - 0.5) / 0.5))
    grad = np.zeros((lh, lw, 4), np.uint8)
    grad[..., :3] = np.repeat(col[:, None, :], lw, axis=1).reshape(lh, lw, 3)
    grad[..., 3] = np.array(glyphs)
    layer.alpha_composite(Image.fromarray(grad))
    layer = layer.crop(layer.getbbox())
    scale = width / layer.width
    layer = layer.resize((width, int(layer.height * scale * stretch)), Image.LANCZOS)
    base = Image.fromarray(img).convert("RGBA")
    base.alpha_composite(layer, ((base.width - layer.width) // 2, top))
    return np.array(base.convert("RGB"))


def main(ref, chalk_png, out):
    img = np.array(Image.open(ref).convert("RGB").resize((1280, 720), Image.LANCZOS))
    skin, paper_px = masks(img)
    allowed = (1 - skin).astype(np.float32)
    allowed[:, 262:1012] = 0                                   # the person's torso: chalk only on the board either side
    allowed = cv2.GaussianBlur(allowed, (0, 0), 1.2)
    img = clean_board(img)
    img = clean_headline(img)
    img = chalk_on(img, chalk_png, allowed)
    img = place_page(img, left_page(), QUAD_L, skin, paper_px)
    img = place_page(img, right_page(), QUAD_R, skin, paper_px)
    img = headline(img)
    Image.fromarray(img).save(out, optimize=True)
    left_page().save(out.replace(".png", "_page_left.png"))
    right_page().save(out.replace(".png", "_page_right.png"))


if __name__ == "__main__":
    main(*sys.argv[1:4])
