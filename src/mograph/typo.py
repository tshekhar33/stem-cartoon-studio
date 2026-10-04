"""Typography: font cache, text and per-glyph kinetic drawing, measurement, bounds registration."""
import skia

FONT_FILES = {
    "disp_xb": "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf",
    "disp_b": "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf",
    "ui_m": "/usr/share/fonts/opentype/inter/Inter-Medium.otf",
    "ui_sb": "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
    "mono_m": "/usr/share/fonts/truetype/ibm-plex/IBMPlexMono-Medium.ttf",
    "mono_sb": "/usr/share/fonts/truetype/ibm-plex/IBMPlexMono-SemiBold.ttf",
    "math_i": "/usr/share/fonts/opentype/stix/STIXGeneral-Italic.otf",
    "math_r": "/usr/share/fonts/opentype/stix/STIXGeneral-Regular.otf",
    "math_b": "/usr/share/fonts/opentype/stix/STIXGeneral-Bold.otf",
}
_tf, _fonts = {}, {}

def font(key, size):
    k = (key, round(size * 4) / 4)
    if k not in _fonts:
        if key not in _tf:
            tf = skia.Typeface.MakeFromFile(FONT_FILES[key]); assert tf is not None, FONT_FILES[key]; _tf[key] = tf
        f = skia.Font(_tf[key], size); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kSubpixelAntiAlias)
        f.setHinting(skia.FontHinting.kNone); f.setLinearMetrics(True)
        _fonts[k] = f
    return _fonts[k]

def width(s, key, size, tracking=0.0):
    f = font(key, size)
    return f.measureText(s) + tracking * max(0, len(s) - 1)

def _paint(rgb, alpha, blur=0.0, blend=None):
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f(rgb[0], rgb[1], rgb[2], 1.0)); p.setAlphaf(max(0.0, min(1.0, alpha)))
    if blur > 0.05: p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
    if blend is not None: p.setBlendMode(blend)
    return p

def draw_text(ctx, s, x, y, key, size, rgb, alpha=1.0, align="l", tracking=0.0, blur=0.0, glow=0.0, rid=None, reg=True):
    """Baseline-anchored text. align: l / c / r. Returns (x0, x1) of the drawn run."""
    if alpha <= 0.003 or not s: return (x, x)
    w = width(s, key, size, tracking)
    x0 = x if align == "l" else x - w / 2 if align == "c" else x - w
    f = font(key, size)
    if tracking == 0.0:
        ctx.c.drawString(s, x0, y, f, _paint(rgb, alpha, blur))
        if glow > 0: ctx.g.drawString(s, x0, y, f, _paint(rgb, alpha * glow, 0))
    else:
        cx = x0
        for ch in s:
            ctx.c.drawString(ch, cx, y, f, _paint(rgb, alpha, blur))
            if glow > 0: ctx.g.drawString(ch, cx, y, f, _paint(rgb, alpha * glow, 0))
            cx += f.measureText(ch) + tracking
    if reg and rid and alpha > 0.35:
        ctx.reg(rid, x0, y - size * 0.80, x0 + w, y + size * 0.22, "text")
    return (x0, x0 + w)

def draw_glyphs(ctx, s, x, y, key, size, rgb, fn, align="l", tracking=0.0, glow=0.0, rid=None, clip=None):
    """Per-glyph kinetic text. fn(i, ch) -> dict(alpha, dx, dy, scale, blur, rot) (all optional).
    clip: optional (x0,y0,x1,y1) mask rect (classic text-animator mask rise)."""
    f = font(key, size)
    adv = [f.measureText(ch) + tracking for ch in s]
    total = sum(adv) - tracking
    x0 = x if align == "l" else x - total / 2 if align == "c" else x - total
    ctx.c.save()
    if clip: ctx.c.clipRect(skia.Rect.MakeLTRB(*clip), doAntiAlias=True)
    cx = x0; vis = False
    for i, ch in enumerate(s):
        st = fn(i, ch) or {}
        a = st.get("alpha", 1.0)
        if a > 0.003 and ch != " ":
            vis = vis or a > 0.35
            sc = st.get("scale", 1.0); rot = st.get("rot", 0.0)
            gx = cx + st.get("dx", 0.0); gy = y + st.get("dy", 0.0)
            ctx.c.save()
            ctx.c.translate(gx + adv[i] / 2 - tracking / 2, gy - size * 0.3); ctx.c.rotate(rot); ctx.c.scale(sc, sc)
            ctx.c.drawString(ch, -(adv[i] - tracking) / 2, size * 0.3, f, _paint(rgb, a, st.get("blur", 0.0)))
            ctx.c.restore()
            if glow > 0:
                ctx.g.save(); ctx.g.translate(gx + adv[i] / 2 - tracking / 2, gy - size * 0.3); ctx.g.rotate(rot); ctx.g.scale(sc, sc)
                ctx.g.drawString(ch, -(adv[i] - tracking) / 2, size * 0.3, f, _paint(rgb, a * glow, 0)); ctx.g.restore()
        cx += adv[i]
    ctx.c.restore()
    if rid and vis: ctx.reg(rid, x0, y - size * 0.80, x0 + total, y + size * 0.22, "text")
    return (x0, x0 + total)

class Tok:
    """One independently animated token of an equation / label (UNIVERSAL_LAYERING: smallest meaningful unit)."""
    def __init__(self, text, key, size, rgb, dy=0.0):
        self.text, self.key, self.size, self.rgb, self.dy = text, key, size, rgb, dy
        self.w = width(text, key, size)

def row_layout(toks, gap=0.0):
    """Left-to-right advance positions for a token row; returns (xs, total_width)."""
    xs, x = [], 0.0
    for t in toks:
        xs.append(x); x += t.w + gap
    return xs, x - gap if toks else 0.0

def draw_tok(ctx, tok, x, y, alpha=1.0, scale=1.0, blur=0.0, rgb=None, glow=0.0, rid=None, dy=0.0):
    if alpha <= 0.003: return
    rgb = rgb or tok.rgb; f = font(tok.key, tok.size)
    ctx.c.save(); ctx.c.translate(x + tok.w / 2, y + tok.dy + dy); ctx.c.scale(scale, scale)
    ctx.c.drawString(tok.text, -tok.w / 2, 0, f, _paint(rgb, alpha, blur))
    ctx.c.restore()
    if glow > 0:
        ctx.g.save(); ctx.g.translate(x + tok.w / 2, y + tok.dy + dy); ctx.g.scale(scale, scale)
        ctx.g.drawString(tok.text, -tok.w / 2, 0, f, _paint(rgb, alpha * glow, 0)); ctx.g.restore()
    if rid and alpha > 0.35:
        ctx.reg(rid, x - 2, y + tok.dy + dy - tok.size * 0.8, x + tok.w + 2, y + tok.dy + dy + tok.size * 0.22, "text")
