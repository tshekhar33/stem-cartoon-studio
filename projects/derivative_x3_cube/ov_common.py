"""Shared drawing helpers (mixin)."""
import math
import numpy as np
import skia
from mograph.ease import *
from mograph import typo
from mograph.typo import draw_text
from film_base import *

class Common:
    def number_row(self, ctx, chars, times, x, y, key, size, color_fn, t, dur=0.34, rid=None):
        """Odometer-style row with fixed-width digit cells; every char rolls up through a text-animator mask."""
        f = typo.font(key, size)
        dig = f.measureText("0")
        advs = [dig if ch.isdigit() else f.measureText(ch) * 1.05 for ch in chars]
        total = sum(advs)
        ctx.c.save()
        ctx.c.clipRect(skia.Rect.MakeLTRB(x - 14, y - size * 0.95, x + total + 14, y + size * 0.30), doAntiAlias=True)
        cx = x; vis = False
        for i, ch in enumerate(chars):
            p = out_expo(clamp((t - times[i]) / dur))
            if p > 0:
                rgb, al, gl = color_fn(i)
                gw = f.measureText(ch)
                draw_text(ctx, ch, cx + (advs[i] - gw) / 2, y + (1 - p) * size * 0.80, key, size, rgb,
                          alpha=al * min(1.0, p * 1.8), blur=(1 - p) * size * 0.045, glow=gl, reg=False)
                vis = vis or (p > 0.6 and al > 0.35)
            cx += advs[i]
        ctx.c.restore()
        if rid and vis: ctx.reg(rid, x, y - size * 0.80, x + total, y + size * 0.22, "text")
        return total

    def label(self, ctx, s, x, y, t, t0, t1=None, alpha=0.62, rgb=BONE, size=24, align="l", rid=None, fo=0.3):
        a = window(t, t0, t1 if t1 is not None else 1e9, 0.3, fo if t1 is not None else 0.0) * alpha
        if a > 0.01:
            dy = (1 - prog(t, t0, 0.4, out_cubic)) * 10
            draw_text(ctx, s, x, y + dy, "mono_m", size, rgb, alpha=a, align=align, tracking=7, rid=rid)

    def dim_line(self, ctx, cam, A, B, text, t, t0, t1=None, off=46.0, dur=0.55, rgb=BONE, size=30, rid=None, a_mul=1.0,
                 fo_t=None, flip=False, fo=0.4, lab_off=30.0):
        """Dimension bracket on a real world edge: A,B world points; drawn on in screen space beside the edge.
        Returns the screen-space centre of its label (for fly-in copies) or None while hidden."""
        P, _ = cam.project(np.array([A, B]))
        d = P[1] - P[0]; L = float(np.linalg.norm(d))
        if L < 4: return None
        u = d / L; n = np.array([-u[1], u[0]])
        if n[1] < 0: n = -n
        if flip: n = -n
        a0, b0 = P[0] + n * off, P[1] + n * off
        p = prog(t, t0, dur, out_cubic)
        env = 1.0
        if fo_t is not None: env = window(t, t0, fo_t[1], 0.01, fo_t[0])
        if t1 is not None: env = min(env, window(t, t0, t1, 0.01, fo))
        m = (a0 + b0) / 2 + n * lab_off
        if p <= 0 or env <= 0.01: return None
        end = a0 + (b0 - a0) * p
        al = min(1.0, p * 3) * env * a_mul
        lp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.2, StrokeCap=skia.Paint.kRound_Cap,
                        Color=sk(rgb))
        lp.setAlphaf(0.9 * al)
        path = skia.Path(); path.moveTo(*a0); path.lineTo(*end); ctx.c.drawPath(path, lp)
        for q in ([a0] + ([b0] if p > 0.98 else [])):
            tk = skia.Path(); tk.moveTo(*(q - n * 9)); tk.lineTo(*(q + n * 9)); ctx.c.drawPath(tk, lp)
        for q, e in ((P[0], a0), (P[1], b0)):                      # extension lines from the edge
            ep = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.2, Color=sk(rgb))
            ep.setAlphaf(0.45 * al * (1.0 if e is a0 else p)); xl = skia.Path(); xl.moveTo(*(q + n * 6)); xl.lineTo(*(e + n * 4)); ctx.c.drawPath(xl, ep)
        lab_p = out_back(clamp((p - 0.55) / 0.45))
        if lab_p > 0.01:
            ctx.c.save(); ctx.c.translate(float(m[0]), float(m[1])); ctx.c.scale(lab_p, lab_p)
            draw_text(ctx, text, 0, 11, "mono_sb", size, rgb, alpha=min(1.0, lab_p) * env * a_mul, align="c", reg=False)
            ctx.c.restore()
            if rid and lab_p > 0.9 and env * a_mul > 0.35:
                wd = typo.width(text, "mono_sb", size)
                ctx.reg(rid, float(m[0]) - wd / 2, float(m[1]) + 11 - size * 0.8, float(m[0]) + wd / 2, float(m[1]) + 11 + size * 0.22, "text")
        return (float(m[0]), float(m[1]))

    def pow10(self, ctx, e, x, y, size, rgb, alpha, align="c", rid=None):
        """10^e with a drawn minus (STIX General lacks superscript minus)."""
        base = typo.width("10", "math_r", size); es = "\u2212%d" % abs(e) if e < 0 else str(e)
        sup = int(size * 0.62); ew = typo.width(es, "math_r", sup)
        tot = base + 2 + ew; x0 = x if align == "l" else x - tot / 2
        draw_text(ctx, "10", x0, y, "math_r", size, rgb, alpha=alpha, reg=False)
        draw_text(ctx, es, x0 + base + 2, y - size * 0.40, "math_r", sup, rgb, alpha=alpha, reg=False)
        if rid and alpha > 0.35: ctx.reg(rid, x0, y - size * 0.8, x0 + tot, y + size * 0.22, "text")

    def scrim(self, ctx, x0, x1, a, y0=0.0, y1=1080.0, soft=330.0):
        """Soft dark adjustment layer behind a text zone (keeps text legible over bright geometry)."""
        if a <= 0.01: return
        sh = skia.GradientShader.MakeLinear([(x0, 0), (x0 + soft, 0)], [sk(BG0, 0.0), sk(BG0, 0.74 * a)], [0, 1])
        ctx.c.drawRect(skia.Rect.MakeLTRB(x0, y0, x0 + soft, y1), skia.Paint(Shader=sh))
        ctx.c.drawRect(skia.Rect.MakeLTRB(x0 + soft, y0, x1, y1), skia.Paint(Color4f=skia.Color4f(BG0[0], BG0[1], BG0[2], 0.74 * a)))

    def tokrow(self, ctx, specs, x, y, t, gap=16.0, align="l", rid=None, a_mul=1.0):
        """A row of independently animated tokens. spec: text,key,size,rgb,t0 [dy,glow,src,dur,alpha].
        src=(x,y) makes the token fly in from a label elsewhere (copy-fly) instead of rising in place."""
        ws = [typo.width(s["text"], s["key"], s["size"]) for s in specs]
        gaps = [0.0] + [s.get("gb", gap) for s in specs[1:]]
        total = sum(ws) + sum(gaps[1:])
        x0 = x if align == "l" else x - total / 2 if align == "c" else x - total
        cx = x0; out = []; vis = False
        for s, w, gp_ in zip(specs, ws, gaps):
            cx += gp_
            dur = s.get("dur", 0.42)
            p = out_expo(clamp((t - s["t0"]) / dur)); a = s.get("alpha", 1.0) * a_mul
            rgb = s.get("rgb", BONE); dy = s.get("dy", 0.0); gl = s.get("glow", 0.0)
            out.append({"cx": cx + w / 2, "y": y + dy, "w": w, "p": p})
            if p > 0 and a > 0.003:
                if s.get("src") is not None:
                    q = in_out_cubic(clamp((t - s["t0"]) / max(dur, 0.6)))
                    px = lerp(s["src"][0], cx + w / 2, q); py = lerp(s["src"][1], y + dy, q); sc = lerp(0.55, 1.0, q)
                    ctx.c.save(); ctx.c.translate(px, py); ctx.c.scale(sc, sc)
                    draw_text(ctx, s["text"], 0, 0, s["key"], s["size"], rgb, alpha=a * clamp(q * 3.0), align="c", glow=gl, reg=False)
                    ctx.c.restore()
                    vis = vis or q > 0.7
                else:
                    draw_text(ctx, s["text"], cx, y + dy + (1 - p) * 30, s["key"], s["size"], rgb, alpha=a * min(1.0, p * 1.7),
                              blur=(1 - p) * 5, glow=gl, reg=False)
                    vis = vis or p > 0.6
            cx += w
        if rid and vis:
            sz = max(s["size"] for s in specs)
            ctx.reg(rid, x0, y - sz * 0.80, x0 + total, y + sz * 0.22, "text")
        return out

    def lens(self, ctx, center, radius, p, inner, anchor=None, rid="lens", ring=ACC):
        """Magnifier: iris-open circle, ring, leader to the magnified spot. inner(ctx) draws the macro content (clipped)."""
        if p <= 0.01: return
        r = radius * out_back(clamp(p)) if p < 1 else radius
        cx, cy = center
        path = skia.Path(); path.addCircle(cx, cy, r)
        if anchor is not None:
            v = np.array(anchor) - np.array(center); L = float(np.linalg.norm(v))
            if L > r + 4:
                e = np.array(center) + v / L * r
                lp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.8, Color=sk(ring)); lp.setAlphaf(0.75 * min(1, p * 2))
                pth = skia.Path(); pth.moveTo(*e); pth.lineTo(*anchor); ctx.c.drawPath(pth, lp)
                rp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.2, Color=sk(ring)); rp.setAlphaf(0.9 * min(1, p * 2))
                ctx.c.drawCircle(anchor[0], anchor[1], 17, rp)
        ctx.c.save(); ctx.c.clipPath(path, doAntiAlias=True)
        bg = skia.GradientShader.MakeRadial((cx - r * 0.2, cy - r * 0.3), r * 1.6, [sk(BG1), sk(BG0)], [0, 1])
        ctx.c.drawPaint(skia.Paint(Shader=bg))
        inner(ctx)
        ctx.c.restore()
        rp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3.2, Color=sk(ring)); rp.setAlphaf(0.95 * min(1, p * 2))
        ctx.c.drawPath(path, rp)
        gp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4.0, Color=sk(ring)); gp.setAlphaf(0.9 * min(1, p * 2))
        ctx.g.drawPath(path, gp)
        ctx.reg(rid, cx - r, cy - r, cx + r, cy + r, "lens")
