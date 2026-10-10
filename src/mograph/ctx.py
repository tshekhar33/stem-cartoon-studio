"""Drawing context: main surface + quarter-res glow surface (additive bloom) + bounds registry."""
import numpy as np
import skia

W0, H0 = 1920, 1080

class Ctx:
    def __init__(self, scale=1.0, w0=W0, h0=H0):
        self.scale = scale
        self.w, self.h = int(round(w0 * scale)), int(round(h0 * scale))
        self.surf = skia.Surface(self.w, self.h); self.c = self.surf.getCanvas()
        self.gw, self.gh = max(8, self.w // 4), max(8, self.h // 4)
        self.gsurf = skia.Surface(self.gw, self.gh); self.g = self.gsurf.getCanvas()
        self.bsurf = skia.Surface(self.gw, self.gh); self.b = self.bsurf.getCanvas()
        self.t = 0.0; self.bounds = []; self.bloom = (1.0, 1.0)
        self.samp = skia.SamplingOptions(skia.FilterMode.kLinear)
    def begin(self, t):
        self.t = t; self.bounds = []
        self.c.resetMatrix(); self.c.clear(skia.ColorBLACK); self.c.scale(self.scale, self.scale)
        self.g.resetMatrix(); self.g.clear(skia.ColorTRANSPARENT); self.g.scale(self.scale / 4.0, self.scale / 4.0)
    def reg(self, rid, x0, y0, x1, y1, kind="text"):
        self.bounds.append((rid, float(x0), float(y0), float(x1), float(y1), kind))
    def finish(self):
        """Composite bloom (two blur radii) additively; return RGBA uint8 array."""
        gimg = self.gsurf.makeImageSnapshot()
        src = skia.Rect.MakeWH(self.gw, self.gh); dst = skia.Rect.MakeWH(self.w, self.h)
        self.c.resetMatrix()
        for sigma, gain in ((2.2, 0.85 * self.bloom[0]), (7.0, 0.80 * self.bloom[1]), (16.0, 0.45 * self.bloom[1])):
            self.b.clear(skia.ColorTRANSPARENT)
            bp = skia.Paint(ImageFilter=skia.ImageFilters.Blur(sigma * self.scale + 0.01, sigma * self.scale + 0.01))
            self.b.resetMatrix(); self.b.drawImage(gimg, 0, 0, self.samp, bp)
            bimg = self.bsurf.makeImageSnapshot()
            pp = skia.Paint(BlendMode=skia.BlendMode.kPlus); pp.setAlphaf(min(1.0, gain))
            self.c.drawImageRect(bimg, src, dst, self.samp, pp)
        return self.surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
