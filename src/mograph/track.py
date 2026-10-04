"""Keyframe tracks: Track(v0).to(t1, v1, ease).to(t2, v2, ease) ... evaluated as a pure function of time."""
import bisect
import numpy as np
from .ease import smooth, linear

class Track:
    def __init__(self, v0):
        self.ts = [-1e9]; self.vs = [self._v(v0)]; self.es = [linear]
    @staticmethod
    def _v(v):
        return np.asarray(v, dtype=float) if isinstance(v, (list, tuple, np.ndarray)) else float(v)
    def to(self, t, v, ease=smooth):
        assert t >= self.ts[-1] - 1e-9, f"keyframes must be ordered ({t} < {self.ts[-1]})"
        self.ts.append(float(t)); self.vs.append(self._v(v)); self.es.append(ease)
        return self
    def hold(self, t):
        return self.to(t, self.vs[-1], linear)
    def go(self, t0, t1, v, ease=smooth):
        """Hold the current value until t0, then ease to v, arriving at t1."""
        if t0 > self.ts[-1] + 1e-9:
            self.to(t0, self.vs[-1], linear)
        return self.to(t1, v, ease)
    def __call__(self, t):
        i = bisect.bisect_right(self.ts, t)
        if i >= len(self.ts): return self.vs[-1]
        if i == 0: return self.vs[0]
        t0, t1 = self.ts[i - 1], self.ts[i]
        a, b, e = self.vs[i - 1], self.vs[i], self.es[i]
        if t1 - t0 <= 1e-9: return b
        return a + (b - a) * e((t - t0) / (t1 - t0))
