"""Paper World kit: palette, fonts, paper stage, shadows, cards, hanging tags, pencil marks, stamps, ink-written
text and maths rows, the crease ruler, and the side-view paper stack with its fold. Original designs."""
import math
import numpy as np
import skia
from mograph import typo
from mograph.ease import clamp, lerp, smooth, out_back, out_cubic, in_out_cubic, out_quart, prog, window

typo.FONT_FILES.update({
    "ch_b": "/usr/share/fonts/X11/Type1/c0632bt_.pfb",          # Bitstream Charter Bold
    "ch_r": "/usr/share/fonts/X11/Type1/c0648bt_.pfb",
    "ch_i": "/usr/share/fonts/X11/Type1/c0649bt_.pfb",
    "pc_sb": "/usr/share/fonts/truetype/ibm-plex/IBMPlexSansCondensed-SemiBold.ttf",
    "pc_m": "/usr/share/fonts/truetype/ibm-plex/IBMPlexSansCondensed-Medium.ttf",
    "stx_i": "/usr/share/fonts/opentype/stix/STIXGeneral-Italic.otf",
    "stx_r": "/usr/share/fonts/opentype/stix/STIXGeneral-Regular.otf",
})

def hx(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
PAPER, PAPER_SHADE, PAPER_EDGE = hx("#F3EEE4"), hx("#E3DBCC"), hx("#CBC1B0")
INK, TEAL, VERM = hx("#1D2433"), hx("#1F8A85"), hx("#E4572E")
SKY_TOP, SKY_LOW = hx("#0E1424"), hx("#26304F")
WHITE = (1.0, 1.0, 1.0)
SHEET = hx("#FFFCF5")                       # the hero sheet: a touch whiter than the stage

def sk(rgb, a=1.0): return skia.Color4f(rgb[0], rgb[1], rgb[2], max(0.0, min(1.0, a)))
def mix(a, b, t): return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))
def paint(rgb, a=1.0, stroke=None, cap=skia.Paint.kRound_Cap, join=skia.Paint.kRound_Join):
    p = skia.Paint(AntiAlias=True, Color=sk(rgb, a))
    if stroke is not None:
        p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(cap); p.setStrokeJoin(join)
    return p
def dim(rgb, f):
    """fade a colour toward paper (f = visibility 0..1)."""
    return mix(PAPER, rgb, f)

# ------------------------------------------------------------------ paper stage
_stage = {}
def stage_image(w, h):
    k = (w, h)
    if k in _stage: return _stage[k]
    rng = np.random.default_rng(42)
    base = np.array(PAPER, np.float32)[None, None, :] * np.ones((h, w, 1), np.float32)
    # low-frequency mottling
    lo = rng.standard_normal((h // 40 + 2, w // 40 + 2)).astype(np.float32)
    from PIL import Image
    lo_img = Image.fromarray(((lo - lo.min()) / (lo.max() - lo.min()) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    mot = (np.asarray(lo_img, np.float32) / 255 - 0.5) * 0.022
    fine = rng.standard_normal((h, w)).astype(np.float32) * 0.006
    img = base * (1 + mot[..., None] + fine[..., None])
    # fibres
    for _ in range(int(w * h / 5000)):
        x0, y0 = rng.uniform(0, w), rng.uniform(0, h); ang = rng.uniform(0, math.pi); ln = rng.uniform(4, 18) * w / 1920
        xs = np.clip((x0 + np.cos(ang) * np.linspace(0, ln, 12)).astype(int), 0, w - 1)
        ys = np.clip((y0 + np.sin(ang) * np.linspace(0, ln, 12)).astype(int), 0, h - 1)
        img[ys, xs] *= rng.uniform(0.975, 0.99)
    # gentle top-left light falloff
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    fall = 1.0 - 0.045 * np.clip(((xx / w) * 0.6 + (yy / h) * 0.8), 0, 1.4)
    img *= fall[..., None]
    rgba = np.concatenate([np.clip(img, 0, 1), np.ones((h, w, 1), np.float32)], -1)
    im = skia.Image.fromarray((rgba * 255).astype(np.uint8), colorType=skia.kRGBA_8888_ColorType)
    _stage[k] = im
    return im

def drift(t):
    """slow camera float (rostrum-style): (dx, dy, scale) in 1920x1080 units; keeps every hold alive."""
    return (5.0 * math.sin(2 * math.pi * t / 9.3), 3.5 * math.sin(2 * math.pi * t / 7.1 + 1.0),
            1.008 + 0.004 * math.sin(2 * math.pi * t / 11.7))

def draw_stage(ctx, t, sweep=True, float_=False):
    c = ctx.c
    c.save(); c.resetMatrix()
    if float_:
        dx, dy, s = drift(t); k = getattr(ctx, "scale", ctx.w / 1920.0)
        c.translate(ctx.w / 2 + dx * k, ctx.h / 2 + dy * k); c.scale(s * 1.006, s * 1.006); c.translate(-ctx.w / 2, -ctx.h / 2)
    c.drawImage(stage_image(ctx.w, ctx.h), 0, 0)
    if sweep:                                           # slow light sweep: a living surface on holds
        ph = (t % 11.0) / 11.0
        x = lerp(-0.4, 1.4, ph) * ctx.w
        sh = skia.GradientShader.MakeLinear([(x - 0.25 * ctx.w, 0), (x + 0.25 * ctx.w, ctx.h)],
                                            [sk(WHITE, 0.0), sk(WHITE, 0.07), sk(WHITE, 0.0)], [0, 0.5, 1])
        c.drawRect(skia.Rect.MakeWH(ctx.w, ctx.h), skia.Paint(Shader=sh))
    c.restore()

# ------------------------------------------------------------------ shadows and paper shapes
def shadow(c, path, a=0.16, dx=3.0, dy=5.0, blur=6.0):
    if a <= 0.004: return
    p = skia.Paint(AntiAlias=True, Color=sk(INK, a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    c.save(); c.translate(dx, dy); c.drawPath(path, p); c.restore()

def paper_shape(c, path, fill=PAPER, alpha=1.0, lift=0.0, edge=True, shade=None):
    """lift 0..1 deepens the shadow (paper raised off the page)."""
    shadow(c, path, (0.13 + 0.10 * lift) * alpha, 2.5 + 5 * lift, 4.0 + 8 * lift, 5 + 7 * lift)
    c.drawPath(path, paint(fill, alpha))
    if shade is not None: c.drawPath(path, skia.Paint(AntiAlias=True, Shader=shade))
    if edge: c.drawPath(path, paint(PAPER_EDGE, alpha, stroke=1.2))

def rrect(x, y, w, h, r=10):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)); return p

def card(c, x, y, w, h, alpha=1.0, lift=0.0, r=12, fill=PAPER):
    paper_shape(c, rrect(x, y, w, h, r), fill, alpha, lift)

# ------------------------------------------------------------------ text helpers
_FALLBACK = set("→←≈")
REG = {"list": None, "mute": 0}                 # bounds registry for the layout audit (set per frame by the film)

def _reg(c, s, x0, y, w, size, a):
    if REG["list"] is None or REG["mute"] or a < 0.35 or not s.strip(): return
    m = c.getTotalMatrix()
    r = m.mapRect(skia.Rect.MakeLTRB(x0, y - size * 0.74, x0 + w, y + size * 0.22))
    REG["list"].append((s[:28], r.left(), r.top(), r.right(), r.bottom(), "text"))

def text(c, s, x, y, key, size, rgb, a=1.0, align="l", tracking=0.0):
    if a <= 0.004 or not s: return 0.0
    if key.startswith("ch") and tracking == 0 and any(ch in _FALLBACK for ch in s):
        runs, cur, fb = [], "", None                    # Charter lacks arrows and approx: borrow STIX for them
        for ch in s:
            f_ = ch in _FALLBACK
            if fb is None or f_ == fb: cur += ch
            else: runs.append((cur, fb)); cur = ch
            fb = f_
        runs.append((cur, fb))
        parts = [(r, "stx_r" if f_ else key, size * (1.08 if f_ else 1.0), rgb) for r, f_ in runs]
        return rich(c, parts, x, y, a, align)
    f = typo.font(key, size)
    w = typo.width(s, key, size, tracking)
    x0 = x if align == "l" else x - w / 2 if align == "c" else x - w
    _reg(c, s, x0, y, w, size, a)
    if tracking == 0:
        c.drawString(s, x0, y, f, paint(rgb, a))
    else:
        cx = x0
        for ch in s:
            c.drawString(ch, cx, y, f, paint(rgb, a)); cx += f.measureText(ch) + tracking
    return w

def eyebrow(c, s, x, y, a=1.0, align="c", size=22, rgb=INK):
    return text(c, s.upper(), x, y, "pc_sb", size, rgb, a * 0.72, align, tracking=size * 0.14)

_gp = {}
def glyph_paths(s, key, size):
    k = (s, key, size)
    if k in _gp: return _gp[k]
    f = typo.font(key, size)
    glyphs = f.textToGlyphs(s)
    widths = f.getWidths(glyphs)
    out, x = [], 0.0
    for g, wd in zip(glyphs, widths):
        p = f.getPath(g)
        if p is not None and not p.isEmpty():
            p = skia.Path(p); p.offset(x, 0); out.append(p)
        x += wd
    _gp[k] = (out, x)
    return _gp[k]

def ink_text(c, s, x, y, key, size, rgb, p, a=1.0, align="l", stroke=None):
    """Ink-writing reveal: each glyph's outline is traced (trim path) then flooded. p: 0..1 progress."""
    if a <= 0.004 or p <= 0: return 0.0
    paths, wtot = glyph_paths(s, key, size)
    x0 = x if align == "l" else x - wtot / 2 if align == "c" else x - wtot
    _reg(c, s, x0, y, wtot, size, a * min(1.0, p * 2))
    if p >= 1.0:
        c.drawString(s, x0, y, typo.font(key, size), paint(rgb, a)); return wtot
    n = max(1, len(paths)); sw = stroke or max(1.2, size * 0.035)
    c.save(); c.translate(x0, y)
    for i, gp in enumerate(paths):
        u = clamp((p - i / n * 0.65) / 0.35)                  # glyphs start in sequence and overlap
        if u <= 0: continue
        trace = clamp(u / 0.7); fill = clamp((u - 0.45) / 0.55)
        if trace < 1:
            pm = skia.PathMeasure(gp, False)
            while True:
                seg = skia.Path()
                if pm.getSegment(0, pm.getLength() * trace, seg, True): c.drawPath(seg, paint(rgb, a, stroke=sw))
                if not pm.nextContour(): break
        if fill > 0: c.drawPath(gp, paint(rgb, a * fill))
        if trace >= 1 and fill < 1: c.drawPath(gp, paint(rgb, a * (1 - fill) * 0.8, stroke=sw))
    c.restore()
    return wtot

def stamp_text(c, s, x, y, key, size, rgb, t, t0, a=1.0, align="c", dur=0.24, shadow_a=0.0):
    """Stamped number: drops from 1.35x with overshoot; brief ink spread. Returns visibility."""
    u = clamp((t - t0) / dur)
    if u <= 0 or a <= 0.004: return 0.0
    sc = lerp(1.38, 1.0, out_back(u, 2.2))
    al = a * min(1.0, u * 3.0)
    w = typo.width(s, key, size)
    x0 = x if align == "l" else x - w / 2 if align == "c" else x - w
    _reg(c, s, x0, y, w, size, al)
    c.save(); c.translate(x0 + w / 2, y - size * 0.35); c.scale(sc, sc); c.translate(-w / 2, size * 0.35)
    f = typo.font(key, size)
    if shadow_a > 0:
        sp = skia.Paint(AntiAlias=True, Color=sk(INK, shadow_a * al), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4))
        c.drawString(s, 2, 4, f, sp)
    c.drawString(s, 0, 0, f, paint(rgb, al))
    spread = clamp(1 - abs(u - 0.75) / 0.25) * 0.5                    # ink spreads at impact
    if spread > 0: c.drawString(s, 0, 0, f, paint(rgb, al * spread, stroke=size * 0.04))
    c.restore()
    return al

class MathRow:
    """Role-coloured maths tokens with individual reveal times.
    tok: dict(text, key='stx_i'|'stx_r'|'ch_b', size, rgb, t0, style='ink'|'stamp'|'pop', dy=0, gb=0, focus=None)"""
    def __init__(self, toks, gap=10.0):
        self.toks = toks; self.gap = gap
        self.w = []
        for tk in toks:
            self.w.append(typo.width(tk["text"], tk.get("key", "stx_r"), tk["size"]))
        x = 0.0; self.x = []
        for i, tk in enumerate(toks):
            x += tk.get("gb", 0.0 if i == 0 else gap)
            self.x.append(x); x += self.w[i]
        self.width = x

    def draw(self, c, x, y, t, a=1.0, align="c", dimf=1.0, lifted=None):
        x0 = x if align == "l" else x - self.width / 2 if align == "c" else x - self.width
        pos = []
        for i, tk in enumerate(self.toks):
            st = tk.get("style", "ink"); t0 = tk["t0"]
            if t < t0: pos.append(None); continue
            key = tk.get("key", "stx_r"); rgb = tk["rgb"]
            fade = dimf if not (lifted and i in lifted) else 1.0
            col = dim(rgb, fade)
            yy = y + tk.get("dy", 0.0)
            lift = 1.0 if (lifted and i in lifted) else 0.0
            if lift > 0:
                c.save(); c.translate(x0 + self.x[i] + self.w[i] / 2, yy - tk["size"] * 0.3); c.scale(1.07, 1.07)
                c.translate(-(x0 + self.x[i] + self.w[i] / 2), -(yy - tk["size"] * 0.3))
                sp = skia.Paint(AntiAlias=True, Color=sk(INK, 0.16), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))
                c.drawString(tk["text"], x0 + self.x[i] + 3, yy + 6, typo.font(key, tk["size"]), sp)
            if st == "ink":
                ink_text(c, tk["text"], x0 + self.x[i], yy, key, tk["size"], col, clamp((t - t0) / tk.get("dur", 0.35)), a)
            elif st == "stamp":
                stamp_text(c, tk["text"], x0 + self.x[i], yy, key, tk["size"], col, t, t0, a, align="l")
            else:
                u = clamp((t - t0) / 0.18)
                c.save(); s = lerp(0.6, 1.0, out_back(u))
                cx, cy = x0 + self.x[i] + self.w[i] / 2, yy - tk["size"] * 0.3
                c.translate(cx, cy); c.scale(s, s); c.translate(-cx, -cy)
                text(c, tk["text"], x0 + self.x[i], yy, key, tk["size"], col, a * u)
                c.restore()
            if lift > 0: c.restore()
            pos.append((x0 + self.x[i], yy, self.w[i], tk["size"]))
        return pos

# ------------------------------------------------------------------ pencil marks (vermilion)
def _wobble(n, seed, amp):
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, 2 * np.pi, 3); fr = rng.uniform(1.5, 3.5, 3)
    s = np.linspace(0, 1, n)
    return amp * (np.sin(2 * np.pi * fr[0] * s + ph[0]) * 0.6 + np.sin(2 * np.pi * fr[1] * s + ph[1]) * 0.3
                  + np.sin(2 * np.pi * fr[2] * s + ph[2]) * 0.1)

def pencil_ellipse(c, cx, cy, rx, ry, p, erase=0.0, seed=1, rgb=VERM, w=3.4, a=1.0):
    """Hand-drawn ellipse: draws on with p (0..1, overshoots 1.12 turns), erases with erase (0..1)."""
    if p <= 0 or erase >= 1 or a <= 0: return
    n = 90; turn = 1.12
    wob = _wobble(n, seed, 0.06)
    th0 = -2.1 + seed * 0.37
    pts = []
    for i in range(n):
        th = th0 + 2 * np.pi * turn * i / (n - 1)
        r = 1 + wob[i] + 0.04 * i / n
        pts.append((cx + rx * r * math.cos(th), cy + ry * r * math.sin(th)))
    path = skia.Path(); path.moveTo(*pts[0])
    for q in pts[1:]: path.lineTo(*q)
    pm = skia.PathMeasure(path, False); L = pm.getLength(); seg = skia.Path()
    if pm.getSegment(L * clamp(erase), L * clamp(p), seg, True): c.drawPath(seg, paint(rgb, a, stroke=w))

def pencil_path(c, pts, p, rgb=VERM, w=3.0, a=1.0, arrow=False, erase=0.0):
    if p <= 0 or a <= 0: return
    path = skia.Path(); path.moveTo(*pts[0])
    if len(pts) == 3: path.quadTo(*pts[1], *pts[2])
    else:
        for q in pts[1:]: path.lineTo(*q)
    pm = skia.PathMeasure(path, False); L = pm.getLength(); e = L * clamp(p); seg = skia.Path()
    if pm.getSegment(L * clamp(erase), e, seg, True): c.drawPath(seg, paint(rgb, a, stroke=w))
    if arrow and p > 0.85:
        pos, tan = pm.getPosTan(max(0.0, e - 0.01))
        if True:
            ang = math.atan2(tan.y(), tan.x()); s = 12
            hd = skia.Path(); hd.moveTo(pos.x() - s * math.cos(ang - 0.45), pos.y() - s * math.sin(ang - 0.45))
            hd.lineTo(pos.x(), pos.y()); hd.lineTo(pos.x() - s * math.cos(ang + 0.45), pos.y() - s * math.sin(ang + 0.45))
            c.drawPath(hd, paint(rgb, a * clamp((p - 0.85) / 0.15), stroke=w))

# ------------------------------------------------------------------ hanging tag (chapter labels, bet options)
def tag(c, label, x, y_top, t, t0, length=120, w=None, h=58, size=26, a=1.0, swing_amp=9.0, rgb=INK, key="pc_sb",
        tracking=None, hole=True, fill=PAPER):
    """A paper tag dropping on a string from y_top and swinging to rest (damped spring)."""
    u = t - t0
    if u <= 0 or a <= 0.004: return
    drop = out_back(clamp(u / 0.45), 1.6)
    ang = swing_amp * math.exp(-u * 2.6) * math.sin(u * 7.5) + 1.2 * math.sin(t * 1.1)   # settles to a slow sway
    tr = tracking if tracking is not None else size * 0.12
    tw = w or typo.width(label, key, size, tr) + 44
    c.save(); c.translate(x, y_top); c.rotate(ang)
    L = length * drop
    c.drawLine(0, -2000, 0, L, paint(INK, a * 0.55, stroke=1.4))
    card(c, -tw / 2, L, tw, h, a, lift=0.25, r=8, fill=fill)
    if hole: c.drawCircle(0, L + 11, 4.5, paint(PAPER_EDGE, a)); c.drawCircle(0, L + 11, 4.5, paint(INK, a * 0.5, stroke=1.2))
    text(c, label, 0, L + h / 2 + size * 0.36 + (4 if hole else 0), key, size, rgb, a, "c", tracking=tr)
    c.restore()

# ------------------------------------------------------------------ crease ruler (the recurring motif)
def crease_ruler(c, x, y, length, ticks, unroll=1.0, a=1.0, h=64, label_top=None, label_bot=None, hi=None, hi_rgb=VERM,
                 top_size=34, bot_size=30, inside=False):
    """Paper tape with fold creases at the tick x-offsets. ticks: list of (dx, top_label, bottom_label).
    unroll 0..1 reveals from the left. hi: set of tick indices drawn in accent."""
    if unroll <= 0 or a <= 0.004: return
    vis = length * unroll
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 30, y - 120, x + vis + 2, y + h + 120))
    card(c, x - 8, y, length + 16, h, a, lift=0.1, r=4)
    for i, tk in enumerate(ticks):
        dx, top, bot = tk[0], tk[1], tk[2]
        xx = x + dx
        col = hi_rgb if (hi and i in hi) else INK
        segs = [(y + 3, y + h - 3)] if not inside else [(y + 3, y + 16), (y + h - 16, y + h - 3)]
        for y0, y1 in segs:
            c.drawLine(xx, y0, xx, y1, paint(PAPER_SHADE, a, stroke=4.0))      # valley
            c.drawLine(xx - 1.2, y0, xx - 1.2, y1, paint(INK, a * 0.35, stroke=1.0))
            c.drawLine(xx + 1.6, y0, xx + 1.6, y1, paint(WHITE, a * 0.8, stroke=1.0))
        if top:
            if inside: text(c, top, xx, y + h / 2 + top_size * 0.36, "ch_b", top_size, col, a, "c")
            else: text(c, top, xx, y - 16, "ch_b", top_size, col, a, "c")
        if bot: text(c, bot, xx, y + h + bot_size * 1.25, "stx_r", bot_size, VERM if (hi and i in hi) else dim(INK, 0.7), a, "c")
    c.restore()

# ------------------------------------------------------------------ side-view paper stack and fold
def stack_side(c, x, y_base, length, layers, th, fold=0.0, a=1.0, fold_axis=0.5):
    """Side view: a stack of `layers` sheets (each th px thick), resting on y_base, from x to x+length.
    fold 0..1 flips the right part (from fold_axis) up and over onto the left part."""
    if a <= 0.004: return
    H = layers * th
    def body(c0, x0, w):
        r = rrect(x0, -H, w, H, min(3.0, H / 2))
        shadow(c0, r, 0.16 * a, 2.0, 3.0, 3.5)
        c0.drawPath(r, paint(SHEET, a))
        if th >= 1.6 and layers > 1:
            for k in range(1, layers):
                yy = -H + k * th
                c0.drawLine(x0 + 1, yy, x0 + w - 1, yy, paint(INK, a * (0.5 if th >= 6 else 0.35 if th >= 2.6 else 0.22), stroke=1.6 if th >= 6 else 0.9))
        c0.drawPath(r, paint(INK, a * 0.85, stroke=1.5))
    fx = x + length * fold_axis
    c.save(); c.translate(0, y_base)
    if fold <= 0:
        body(c, x, length)
        c.restore(); return
    body(c, x, length * fold_axis)
    # moving flap: rotates about the top of the fold line by -180 deg * ease
    ang = -180.0 * in_out_cubic(fold)
    lift = math.sin(math.pi * clamp(fold)) * 0.6
    c.save(); c.translate(fx, -H); c.rotate(ang)
    # in the flap frame the flap occupies x 0..L2, y 0..H (below the pivot line)
    L2 = length * (1 - fold_axis)
    r = rrect(0, 0, L2, H, min(3.0, H / 2))
    shadow(c, r, (0.10 + 0.12 * lift) * a, 2 + 6 * lift, 3 + 6 * lift, 3 + 6 * lift)
    c.drawPath(r, paint(mix(SHEET, PAPER_SHADE, 0.5 - 0.5 * math.cos(math.pi * fold)), a))
    c.drawPath(r, paint(INK, a * 0.85, stroke=1.5))
    c.restore()
    c.restore()


# ------------------------------------------------------------------ logarithm expressions and counting tokens
def _ans_at(ans, t):
    if isinstance(ans, str): return ans, None
    cur, ts = None, None
    for tsw, s in ans:
        if t >= tsw: cur, ts = s, tsw
    return cur, ts

def log_layout(size, base, arg, ans):
    """geometry of  log_base(arg) = ans  with its left edge at 0: {role: (x, w, size, key)} plus 'width'."""
    sb = size * 0.58; sa = size * 0.92
    finals = [ans] if isinstance(ans, str) else [s for _, s in ans]
    aw = max(typo.width(s, "ch_b", sa) for s in finals) if finals else 0.0
    x = 0.0; L = {}
    L["log"] = (x, typo.width("log", "stx_r", size), size, "stx_r"); x += L["log"][1] + size * 0.03
    if base:
        L["base"] = (x, typo.width(base, "stx_r", sb), sb, "stx_r"); x += L["base"][1] + size * 0.06
    L["(" ] = (x, typo.width("(", "stx_r", size), size, "stx_r"); x += L["("][1] + size * 0.02
    L["arg"] = (x, typo.width(arg, "ch_b", sa), sa, "ch_b"); x += L["arg"][1] + size * 0.02
    L[")"] = (x, typo.width(")", "stx_r", size), size, "stx_r"); x += L[")"][1] + size * 0.22
    L["eq"] = (x, typo.width("=", "stx_r", size), size, "stx_r"); x += L["eq"][1] + size * 0.22
    L["ans"] = (x, aw, sa, "ch_b"); x += aw
    L["width"] = x
    return L

def log_expr(c, t, x, y, size, base, arg, ans, times=None, a=1.0, align="l", focus=None, arg_rgb=INK, dimf=0.28):
    """log_base(arg) = ans in role colours (teal base, ink target, vermilion count).
    times: dict log/base/arg/eq -> reveal time (missing = shown). ans: str, or [(t_switch, str), ...] where the
    latest value wins and each new value stamps in. focus: 'base'|'arg'|'ans' dims the rest.
    Returns {role: (x0, y, w, size)} in canvas space (always, even before reveal)."""
    L = log_layout(size, base, arg, ans)
    x0 = x if align == "l" else x - L["width"] / 2 if align == "c" else x - L["width"]
    tm = times or {}
    out = {k: (x0 + v[0], y, v[1], v[2]) for k, v in L.items() if k != "width"}
    out["width"] = L["width"]
    if a <= 0.004: return out
    _reg(c, f"log{base}({arg})", x0, y, L["width"], size, a)
    REG["mute"] += 1
    try:
        _log_expr_draw(c, t, x0, y, size, base, arg, ans, L, tm, a, focus, arg_rgb, dimf)
    finally:
        REG["mute"] -= 1
    return out

def _log_expr_draw(c, t, x0, y, size, base, arg, ans, L, tm, a, focus, arg_rgb, dimf):
    def col(role, rgb):
        if focus is None or role == focus: return rgb
        return dim(rgb, dimf)
    def tt(k): return tm.get(k, -1e9)
    # log (ink-written)
    px, w, s, key = L["log"]
    ink_text(c, "log", x0 + px, y, key, s, col("log", INK), clamp((t - tt("log")) / 0.4), a)
    if base:
        px, w, s, key = L["base"]
        u = clamp((t - tt("base")) / 0.2)
        text(c, base, x0 + px, y + size * 0.26, key, s, col("base", TEAL), a * u)
    for k, role in (("(", "arg"), (")", "arg")):
        px, w, s, key = L[k]
        text(c, k, x0 + px, y, key, s, col(role, INK), a * clamp((t - tt("arg")) / 0.2))
    px, w, s, key = L["arg"]
    ink_text(c, arg, x0 + px, y, key, s, col("arg", arg_rgb), clamp((t - tt("arg")) / 0.35), a)
    px, w, s, key = L["eq"]
    text(c, "=", x0 + px, y, key, s, col("eq", INK), a * clamp((t - tt("eq")) / 0.2))
    cur, tsw = _ans_at(ans, t)
    if cur:
        px, w, s, key = L["ans"]
        rgb = col("ans", VERM)
        if tsw is None: text(c, cur, x0 + px + w / 2, y, key, s, rgb, a, "c")
        else:
            wob = 0.0
            if cur == "?": wob = 0.12 * math.sin(t * 7)
            c.save(); c.translate(x0 + px + w / 2, y - s * 0.35); c.rotate(math.degrees(wob) * 0.4); c.translate(-(x0 + px + w / 2), -(y - s * 0.35))
            stamp_text(c, cur, x0 + px + w / 2, y, key, s, rgb, t, tsw, a)
            c.restore()

def count_token(c, n, x, y, t, t0, a=1.0, r=22, rgb=VERM):
    """the count: a vermilion disc with a white number that pops in."""
    u = clamp((t - t0) / 0.28)
    if u <= 0 or a <= 0.004: return
    s = out_back(u, 2.4)
    c.save(); c.translate(x, y); c.scale(s, s)
    disc = skia.Path(); disc.addCircle(0, 0, r)
    shadow(c, disc, 0.16 * a, 1.5, 2.5, 3)
    c.drawPath(disc, paint(rgb, a))
    text(c, str(n), 0, r * 0.42, "ch_b", r * 1.15, WHITE, a, "c")
    c.restore()

def fly(t, t0, t1, p0, p1, arc=-120.0):
    """position along an arced flight from p0 (at t0) to p1 (at t1); returns ((x, y), u)."""
    u = in_out_cubic(clamp((t - t0) / max(1e-3, t1 - t0)))
    return (lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u) + arc * math.sin(math.pi * u)), u

def rich(c, parts, x, y, a=1.0, align="l", gap=0.0):
    """a run of differently styled pieces on one baseline: parts = [(text, key, size, rgb), ...]. Returns width."""
    ws = [typo.width(p[0], p[1], p[2]) for p in parts]
    tot = sum(ws) + gap * (len(parts) - 1)
    x0 = x if align == "l" else x - tot / 2 if align == "c" else x - tot
    _reg(c, "".join(p[0] for p in parts), x0, y, tot, max(p[2] for p in parts), a)
    REG["mute"] += 1
    for (s, key, size, rgb), wd in zip(parts, ws):
        text(c, s, x0, y, key, size, rgb, a); x0 += wd + gap
    REG["mute"] -= 1
    return tot
