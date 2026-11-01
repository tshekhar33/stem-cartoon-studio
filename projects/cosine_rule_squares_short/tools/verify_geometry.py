"""Layer 4-5 checks (05_MATH_VERIFICATION_PROTOCOL.md) for the numbers, moves and layout in scene.py.

Run: python3 tools/verify_geometry.py   (prints PASS/FAIL per check; exit 1 on any FAIL)
"""
import sys
import numpy as np

fails = 0
def check(name, ok, detail=''):
    global fails; fails += not ok
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if len(str(detail)) else ''))

A_, B_ = 5., 4.                                   # side along the bottom (a) and the hinged side (b)
def tri(th, C=np.zeros(2), k=1.):
    Bv = C + k * A_ * np.array([1., 0]); Av = C + k * B_ * np.array([np.cos(np.radians(th)), np.sin(np.radians(th))])
    return C, Bv, Av
def c2(th): C, Bv, Av = tri(th); return float(np.sum((Av - Bv) ** 2))
def shadow(th): C, Bv, Av = tri(th); return float((Av - C) @ np.array([1., 0]))     # signed: along the bottom side

check('right angle: 25 + 16 = 41', abs(c2(90) - 41) < 1e-12)
check('120 degrees: big square 61 = 41 + 20', abs(c2(120) - 61) < 1e-12, round(c2(120), 9))
check('60 degrees: big square 21 = 41 - 20', abs(c2(60) - 21) < 1e-12, round(c2(60), 9))
check('shadow at 120 is 2, behind the corner (signed -2)', abs(shadow(120) + 2) < 1e-12)
check('shadow at 60 is 2, inside the bottom side (0 < 2 < 5)', abs(shadow(60) - 2) < 1e-12 and 0 < shadow(60) < 5)
check('shadow at 90 is 0', abs(shadow(90)) < 1e-12)
check('missing piece = 2 x 5 x shadow = 20 (two 5-by-2 rectangles)', abs(2 * 5 * 2 - (c2(120) - 41)) < 1e-12)
check('shadow = 4 cos(angle) for every angle 1..179', max(abs(shadow(t) - 4 * np.cos(np.radians(t))) for t in range(1, 180)) < 1e-12)
check('big square = 25 + 16 - 2*5*shadow for every angle 1..179', max(abs(c2(t) - (41 - 2 * 5 * shadow(t))) for t in range(1, 180)) < 1e-9)
# why (the reason named in the description): Pythagoras twice through the foot of the drop
for th in (60, 120):
    C, Bv, Av = tri(th); F = np.array([Av[0], 0.]); h2 = Av[1] ** 2
    check(f'{th}: big right triangle (top, foot, far corner) gives c^2 = h^2 + (5 - s)^2; small one gives 16 = h^2 + s^2',
          abs(c2(th) - (h2 + (5 - shadow(th)) ** 2)) < 1e-9 and abs(16 - (h2 + shadow(th) ** 2)) < 1e-9)
rng = np.random.default_rng(7); worst = 0
for _ in range(1000):
    P = rng.uniform(-5, 5, (3, 2)); a, b, c = np.linalg.norm(P[1] - P[2]), np.linalg.norm(P[0] - P[2]), np.linalg.norm(P[0] - P[1])
    if min(a, b, c) < .1: continue
    u, v = (P[0] - P[2]) / b, (P[1] - P[2]) / a; cosC = u @ v
    worst = max(worst, abs(c * c - (a * a + b * b - 2 * a * b * cosC)))
check('1,000 random triangles: c^2 = a^2 + b^2 - 2ab cos C', worst < 1e-9, f'max error {worst:.1e}')

# ---- layout: every square inside the Shorts safe box and clear of Delta for 60..120 degrees ----
K, C0 = .4, np.array([-1.0, -.32])
def squares(th):
    C, Bv, Av = tri(th, C0, K); out = []
    for P, Q, R in ((C, Bv, Av), (C, Av, Bv), (Av, Bv, C)):
        d = Q - P; n = np.array([-d[1], d[0]]); n = n if n @ (R - P) < 0 else -n
        out.append([P, Q, Q + n, P + n])
    return out
pts = np.array([p for th in np.linspace(60, 120, 241) for sq in squares(th) for p in sq])
check('all squares inside x -3.95..3.10 and y -2.45..3.95 (safe box, under the headline band)',
      pts[:, 0].min() > -3.95 and pts[:, 0].max() < 3.10 and pts[:, 1].min() > -2.45 and pts[:, 1].max() < 3.95,
      f'x {pts[:,0].min():.2f}..{pts[:,0].max():.2f}, y {pts[:,1].min():.2f}..{pts[:,1].max():.2f}')
delta_box = (-3.95, -2.7, -3.75, -1.85)
inside = [(x, y) for x, y in pts if delta_box[0] < x < delta_box[1] and delta_box[2] < y < delta_box[3]]
check('no square corner inside the Delta box', not inside)
print('ALL PASS' if not fails else f'{fails} FAIL'); sys.exit(1 if fails else 0)
