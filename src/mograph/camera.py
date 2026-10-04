"""Perspective camera (orbit parameters in degrees; world: X right, Y up, Z toward viewer)."""
import math
import numpy as np

def _norm(v):
    n = np.linalg.norm(v); return v / n if n > 1e-12 else v

class Camera:
    def __init__(self, target=(1, 1, 1), az=34.0, el=22.0, dist=10.0, focal=1950.0, roll=0.0,
                 center=(960.0, 540.0)):
        self.target = np.asarray(target, float)
        self.az, self.el, self.dist, self.focal, self.roll = az, el, dist, focal, roll
        self.center = center
        a, e = math.radians(az), math.radians(el)
        self.pos = self.target + dist * np.array([math.cos(e) * math.sin(a), math.sin(e), math.cos(e) * math.cos(a)])
        self.fwd = _norm(self.target - self.pos)
        right = _norm(np.cross(self.fwd, np.array([0.0, 1.0, 0.0])))
        up = np.cross(right, self.fwd)
        if roll:
            r = math.radians(roll); c, s = math.cos(r), math.sin(r)
            right, up = c * right + s * up, -s * right + c * up
        self.right, self.up = right, up

    @property
    def px_per_unit(self):
        return self.focal / self.dist

    def project(self, P):
        P = np.atleast_2d(np.asarray(P, float))
        d = P - self.pos
        xc, yc, zc = d @ self.right, d @ self.up, d @ self.fwd
        zc = np.maximum(zc, 1e-3)
        sx = self.center[0] + self.focal * xc / zc
        sy = self.center[1] - self.focal * yc / zc
        return np.stack([sx, sy], 1), zc

    def facing(self, normal, point):
        """True if a surface with outward `normal` at `point` faces the camera."""
        return float(np.dot(normal, self.pos - point)) > 0.0
