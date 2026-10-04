"""Final-pass post: chromatic fringe, vignette, grain, filmic curve (numpy, deterministic per frame)."""
import numpy as np

class Post:
    def __init__(self, w, h, scale=1.0):
        self.w, self.h, self.scale = w, h, scale
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        rx = (xx - w / 2) / (w / 2); ry = (yy - h / 2) / (h / 2)
        r = np.sqrt(rx * rx * 0.85 + ry * ry * 1.15)
        self.vig = (1.0 - 0.27 * np.clip((r - 0.35) / 0.95, 0, 1) ** 1.6).astype(np.float32)[..., None]
        self.cw = (np.clip((r - 0.30) / 0.9, 0, 1) ** 2).astype(np.float32)[..., None]
        self.lut = self._lut()
    @staticmethod
    def _lut():
        x = np.linspace(0, 1, 256, dtype=np.float32)
        s = x * x * (3 - 2 * x)
        y = x + 0.16 * (s - x)                      # gentle S-curve
        y = np.clip(y * 1.015 + 0.002, 0, 1)
        return y
    def apply(self, rgba, fidx, grain=0.020, chroma=0.9, vignette=1.0):
        a = rgba[..., :3].astype(np.float32) / 255.0
        if chroma > 0:
            k = max(1, int(round(self.scale)))
            r = np.roll(a[..., 0:1], k, axis=1); b = np.roll(a[..., 2:3], -k, axis=1)
            wgt = self.cw * chroma * (0.55 + 0.45 * self.scale)
            a = np.concatenate([a[..., 0:1] * (1 - wgt) + r * wgt, a[..., 1:2], a[..., 2:3] * (1 - wgt) + b * wgt], axis=-1)
        if vignette:
            a = a * (1.0 - vignette * (1.0 - self.vig))
        a = np.interp(a, np.linspace(0, 1, 256, dtype=np.float32), self.lut).astype(np.float32)
        if grain > 0:
            rng = np.random.default_rng(1000003 * (fidx % 997) + 17)
            n = rng.standard_normal((self.h, self.w), dtype=np.float32)[..., None]
            lum = a.mean(-1, keepdims=True)
            a = a + n * grain * (0.35 + 1.1 * lum * (1.0 - 0.45 * lum))
        return (np.clip(a, 0, 1) * 255.0 + 0.5).astype(np.uint8)
