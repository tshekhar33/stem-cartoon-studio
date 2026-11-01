"""Layer 4-5 checks (05_MATH_VERIFICATION_PROTOCOL.md) for the claims, moves and layout in scene.py.

Run: python3 tools/verify_geometry.py   (prints PASS/FAIL per check; exit 1 on any FAIL)
"""
import sys
import numpy as np

fails = 0
def check(name, ok, detail=''):
    global fails; fails += not ok
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if len(str(detail)) else ''))

O, R = np.array([-.405, .95]), 2.55
BOX = (-3.95, 3.15, -1.75, 4.05)                         # x0, x1, y0, y1: safe box minus Delta's band and the headline band
u = lambda f: np.array([np.cos(np.radians(f)), np.sin(np.radians(f))])
t = lambda f: np.array([-np.sin(np.radians(f)), np.cos(np.radians(f))])
def clip(P, d):
    """Segment of the line P + s d inside BOX (Liang-Barsky)."""
    lo, hi = -1e9, 1e9
    for p, q in ((-d[0], P[0] - BOX[0]), (d[0], BOX[1] - P[0]), (-d[1], P[1] - BOX[2]), (d[1], BOX[3] - P[1])):
        if abs(p) < 1e-12:
            if q < 0: return None
        else:
            r = q / p
            if p < 0: lo = max(lo, r)
            else: hi = min(hi, r)
    return (P + lo * d, P + hi * d) if lo < hi else None

phis = np.linspace(-180, 180, 721)
check('the tangent direction is perpendicular to the radius at every touching point', max(abs(u(f) @ t(f)) for f in phis) < 1e-12)
worst = min(min(np.linalg.norm(O + R * u(f) + s * t(f) - O) - R for s in np.linspace(-6, 6, 241) if abs(s) > 1e-9) for f in phis)
check('every other point of the tangent line is outside the circle (distance > radius)', worst > 0, f'min excess {worst:.2e}')
check('distance to the centre along the tangent is sqrt(R^2 + s^2): smallest at the touching point',
      max(abs(np.linalg.norm(O + R * u(f) + s * t(f) - O) - np.hypot(R, s)) for f in phis[::20] for s in np.linspace(-5, 5, 41)) < 1e-12)
# the right triangle in beat b3 (tangent at 90 degrees, walker at s = 2.2)
P = O + R * u(90); W = P + 2.2 * t(90)
check('b3: centre-touch-walker is a right triangle, the slant is its long side', abs((W - P) @ (O - P)) < 1e-12 and np.linalg.norm(W - O) > np.linalg.norm(P - O))
# a line through a point of the circle that is NOT perpendicular to the radius cuts the circle twice (contrast)
f, tilt = 90, 15; d = np.array([np.cos(np.radians(180 + tilt)), np.sin(np.radians(180 + tilt))]); P = O + R * u(f)
w_ = P - O; b = w_ @ d; c = w_ @ w_ - R * R; disc = b * b - c
check('contrast: a line through the touching point tilted by 15 degrees cuts the circle again (not a tangent)', disc > 1e-9)
# converse (beat r1): the line perpendicular to the radius at its end meets the circle once
Q = O + R * u(-35); d = t(-35); w_ = Q - O; b = w_ @ d; c = w_ @ w_ - R * R
check('converse: the perpendicular at the end of a radius meets the circle exactly once (tangent)', abs(b * b - c) < 1e-12)
# layout: every tangent drawn (hook roll, b4 roll, converse) is clipped inside BOX and stays clear of the headline band
used = list(np.linspace(125, -40, 166)) + list(np.linspace(90, 210, 121)) + list(np.linspace(210, 150, 61)) + [-35.]
ok = True
for f in used:
    seg = clip(O + R * u(f), t(f)); ok &= seg is not None and all(BOX[0] - 1e-9 <= p[0] <= BOX[1] + 1e-9 and BOX[2] - 1e-9 <= p[1] <= BOX[3] + 1e-9 for p in seg)
check('all drawn tangents clip to a visible segment inside the safe box', ok)
pts = np.array([O + R * u(f) for f in phis])
check('the circle is inside the box', pts[:, 0].min() > BOX[0] and pts[:, 0].max() < BOX[1] and pts[:, 1].min() > BOX[2] and pts[:, 1].max() < BOX[3],
      f'x {pts[:,0].min():.2f}..{pts[:,0].max():.2f}, y {pts[:,1].min():.2f}..{pts[:,1].max():.2f}')
print('ALL PASS' if not fails else f'{fails} FAIL'); sys.exit(1 if fails else 0)
