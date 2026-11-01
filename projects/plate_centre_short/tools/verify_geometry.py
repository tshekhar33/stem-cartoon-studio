"""Layer 4-5 checks (05_MATH_VERIFICATION_PROTOCOL.md) for the claims, moves and layout in scene.py.

The shard is a piece of rim: points at arc length s from the bottom point B0, on a circle of curvature k (radius 1/k)
whose centre is straight above B0. The plate itself has k = 1/R. Pins sit on the rim; a "fair line" is the
perpendicular bisector of two pins. Lengths on screen are scene units x 12 / R (the plate has radius 12).
Run: python3 tools/verify_geometry.py   (prints PASS/FAIL per check; exit 1 on any FAIL)
"""
import sys
import numpy as np

fails = 0
def check(name, ok, detail=''):
    global fails; fails += not ok
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if len(str(detail)) else ''))

B0, R = np.array([-.4, -1.45]), 2.6
C0 = B0 + [0, R]; SC = 12 / R; SH = 2.72; BAND = .42; T0 = 1.2
BOX = (-3.95, 3.15, -1.75, 4.05)
def pos(s, k):
    th = s * k
    return B0 + (np.array([np.sin(th) / k, (1 - np.cos(th)) / k]) if k > 1e-12 else np.array([s, 0.]))
def inward(s, k): th = s * k; return np.array([-np.sin(th), np.cos(th)])
def fair(P, Q):
    """Perpendicular bisector of P-Q: (point, unit direction)."""
    d = Q - P; n = np.array([-d[1], d[0]]) / np.linalg.norm(d)
    return (P + Q) / 2, (n if n[1] >= 0 else -n)
def cross(l1, l2):
    (p, d), (q, e) = l1, l2; M = np.array([d, -e]).T
    if abs(np.linalg.det(M)) < 1e-12: return None
    t, _ = np.linalg.solve(M, q - p); return p + t * d
def inbox(p, hw=0., hh=0.): return BOX[0] < p[0] - hw and p[0] + hw < BOX[1] and BOX[2] < p[1] - hh and p[1] + hh < BOX[3]

rng = np.random.default_rng(5)
# 1. every fair line of two rim points passes through the centre
worst = 0
for _ in range(2000):
    a, b = rng.uniform(0, 2 * np.pi, 2)
    if abs(a - b) < 1e-3: continue
    P, Q = C0 + R * np.array([np.cos(a), np.sin(a)]), C0 + R * np.array([np.cos(b), np.sin(b)])
    m, d = fair(P, Q); v = C0 - m; worst = max(worst, abs(v[0] * d[1] - v[1] * d[0]))
check('2,000 random chords: the fair line (perpendicular bisector) passes through the centre', worst < 1e-12, f'max miss {worst:.1e}')
# 2. the fair line is exactly the set of points equally far from both pins
P, Q = pos(-2., 1 / R), pos(0., 1 / R); m, d = fair(P, Q); u = (Q - P) / np.linalg.norm(Q - P)
on = max(abs(np.linalg.norm(m + t * d - P) - np.linalg.norm(m + t * d - Q)) for t in np.linspace(-3, 6, 500))
off = min(abs(np.linalg.norm(m + t * d + e * u - P) - np.linalg.norm(m + t * d + e * u - Q)) for t in np.linspace(-3, 6, 100) for e in (-.5, -.05, .05, .5))
check('on the fair line both strings are equal; a step of 0.05 off it makes them unequal', on < 1e-12 and off > .01, f'on {on:.1e}, off min {off:.3f}')
# 3. three pins: the two fair lines cross exactly at the centre (random triples and the drawn ones)
worst = 0
for _ in range(2000):
    s = np.sort(rng.uniform(-SH, SH, 3))
    if np.min(np.diff(s)) < .2: continue
    A, B, C = (pos(x, 1 / R) for x in s); X = cross(fair(A, B), fair(B, C)); worst = max(worst, np.linalg.norm(X - C0))
check('2,000 random pin triples on the shard: the two fair lines cross at the centre', worst < 1e-9, f'max miss {worst:.1e}')
HOOK = [(-2.2, -.3, 1.9), (-1.2, .5, 2.5), (-2.5, .4, 1.5), (-2., 0., 2.)]
PINS = HOOK[-1]
A, B, C = (pos(x, 1 / R) for x in PINS)
lens = [np.linalg.norm(C0 - p) * SC for p in (A, B, C)]
check('drawn pins: the crossing is the centre and all three strings read 12 (radius 12)', np.allclose(lens, 12, atol=1e-9)
      and np.linalg.norm(cross(fair(A, B), fair(B, C)) - C0) < 1e-9, np.round(lens, 9))
# 4. the honest limit: flatten the edge
hs = []
for k in (1 / R, 1 / 5, 1 / 20, 1 / 80):
    A, B, C = (pos(x, k) for x in PINS); X = cross(fair(A, B), fair(B, C)); hs.append(X[1] - B0[1])
check('flattening: the crossing rises to 1/k above the edge (2.6, 5, 20, 80) and leaves the box', np.allclose(hs, [R, 5, 20, 80], atol=1e-6)
      and B0[1] + 5.6 > BOX[3], np.round(hs, 6))
A, B, C = (pos(x, 0.) for x in PINS)
check('a straight edge (three points in a line): the two fair lines are parallel, so there is no crossing', cross(fair(A, B), fair(B, C)) is None)
# 5. layout
bad = []
for k in np.r_[np.linspace(1 / R, 1 / 80, 60), 0.]:
    for s in np.linspace(-SH, SH, 60):
        for p in (pos(s, k), pos(s, k) + BAND * inward(s, k)):
            if not inbox(p): bad.append(('band', round(k, 3), round(s, 2)))
for i in range(len(HOOK) - 1):
    for t in np.linspace(0, 1, 40):
        for x in (1 - t) * np.array(HOOK[i]) + t * np.array(HOOK[i + 1]):
            if not inbox(pos(x, 1 / R), .2, .2): bad.append(('hook pin', np.round(x, 2)))
        xs = (1 - t) * np.array(HOOK[i]) + t * np.array(HOOK[i + 1])
        if np.min(np.diff(xs)) < .9: bad.append(('hook gap', np.round(xs, 2)))
check('the shard (at every flatness) and the moving hook pins stay inside the box; pins keep 0.9 apart', not bad, bad[:3])
# probe paths: b2 on the A-B fair line, b3 on the B-C fair line; strings' length labels
A, B, C = (pos(x, 1 / R) for x in PINS)
def label_spots(X, P, Q):
    out = []
    for T, other in ((P, Q), (Q, P)):
        mid = (X + T) / 2; d = T - X; n = np.array([-d[1], d[0]]) / np.linalg.norm(d)
        out.append(mid + .32 * (n if n @ (mid - other) > 0 else -n))
    return out
OFF = 1.0
probe_bad = []
for (P, Q), path in (((A, B), [(-OFF, T0), (0, T0), (0, 4.6)]), ((B, C), [(0, T0), (0, 4.6)])):
    m, d = fair(P, Q); u = (Q - P) / np.linalg.norm(Q - P)
    for (e0, t0), (e1, t1) in zip(path[:-1], path[1:]):
        for s_ in np.linspace(0, 1, 50):
            X = m + ((1 - s_) * t0 + s_ * t1) * d + ((1 - s_) * e0 + s_ * e1) * u
            for p, hw, hh in [(X, .15, .15), *[(q, .4, .2) for q in label_spots(X, P, Q)]]:
                if not inbox(p, hw, hh): probe_bad.append((np.round(X, 2), np.round(p, 2)))
check('the probe and its two string-length labels stay inside the box on both probe paths', not probe_bad, probe_bad[:3])
m, d = fair(A, B); u = (B - A) / np.linalg.norm(B - A); X = m + T0 * d - OFF * u
dA, dB = np.linalg.norm(X - A) * SC, np.linalg.norm(X - B) * SC
check('the probe starts off the line with clearly unequal strings', abs(round(dA, 1) - round(dB, 1)) >= 2, f'{dA:.1f} vs {dB:.1f}')
circ = np.array([C0 + R * np.array([np.cos(a), np.sin(a)]) for a in np.linspace(0, 2 * np.pi, 180)])
check('the whole plate (radius 2.6 scene units) is inside the box', all(inbox(p) for p in circ))
print('ALL PASS' if not fails else f'{fails} FAIL'); sys.exit(1 if fails else 0)
