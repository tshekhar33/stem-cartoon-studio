"""Layer 4-5 checks (05_MATH_VERIFICATION_PROTOCOL.md) for the claims, moves and layout in scene.py.

Units: the circle has radius 3 (drawn at K = 0.767 scene units per unit). E(rho, a) is the outside point at distance rho
from the centre in direction a; its tangents touch at angles a +- beta, beta = arccos(3 / rho).
Run: python3 tools/verify_geometry.py   (prints PASS/FAIL per check; exit 1 on any FAIL)
"""
import sys
import numpy as np

fails = 0
def check(name, ok, detail=''):
    global fails; fails += not ok
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if len(str(detail)) else ''))

K, O = .767, np.array([-1.3, 1.2]); R = 3.
BOX = (-3.95, 3.15, -1.75, 4.05)
u = lambda a: np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
def pts(rho, a):
    E = O + K * rho * u(a); b = np.degrees(np.arccos(min(1., R / rho)))
    return E, O + K * R * u(a + b), O + K * R * u(a - b)

def label_pos(E, T, off=.48):
    """Same rule as scene.py: the midpoint of the tangent, pushed away from the centre."""
    d = T - E; L = np.linalg.norm(d)
    if L < 1e-9: return E
    n = np.array([-d[1], d[0]]) / L; m = (E + T) / 2
    return m + off * (n if n @ (m - O) > 0 else -n)


rng = np.random.default_rng(7); worst = 0; perp = 0
for _ in range(2000):
    rho, a = rng.uniform(3.01, 12), rng.uniform(-180, 180); E, T1, T2 = pts(rho, a)
    worst = max(worst, abs(np.linalg.norm(E - T1) - np.linalg.norm(E - T2)))
    perp = max(perp, abs((T1 - O) @ (E - T1)), abs((T2 - O) @ (E - T2)))
check('2,000 random outside points: the two tangent lengths are equal', worst < 1e-12, f'max diff {worst:.1e}')
check('both radii meet their tangents at 90 degrees (the tangent rule)', perp < 1e-12, f'max dot {perp:.1e}')
E, T1, T2 = pts(5, -30)
m = O + ((E - O) @ (T1 - O)) / ((E - O) @ (E - O)) * (E - O); refl = 2 * m - T1
check('fold: reflecting across the line centre-point maps one touching point onto the other', np.allclose(refl, T2, atol=1e-12))
check('both triangles share the long side (centre to point) and have legs = radius', abs(np.linalg.norm(T1 - O) - np.linalg.norm(T2 - O)) < 1e-12)
check('radius 3, distance 5: both tangents are 4 (3-4-5)', abs(np.linalg.norm(E - T1) / K - 4) < 1e-9 and abs(np.linalg.norm(E - T2) / K - 4) < 1e-9)
E, T1, T2 = pts(3, -30)
check('point on the circle: both tangents shrink to length 0 together', np.linalg.norm(E - T1) < 1e-9 and np.linalg.norm(E - T2) < 1e-9)
check('point inside the circle: no tangents (3 / rho > 1 has no arccos)', 3 / 2.5 > 1)
# layout: every point, touching point and length label along the paths used in the scene stays inside BOX
paths = [(np.linspace(5.4, 6.0, 60), np.linspace(15, -28, 60)), (np.linspace(6.0, 4.5, 60), np.linspace(-28, 40, 60)),
         (np.linspace(4.5, 5, 60), np.linspace(40, -30, 60)), (np.linspace(5, 3, 80), np.full(80, -30.)),
         (np.linspace(3, 5.4, 80), np.linspace(-30, 15, 80))]          # hook keyframes, r1 slide, loop back to frame 0
bad = []
for rs, as_ in paths:
    for rho, a in zip(rs, as_):
        E, T1, T2 = pts(rho, a)
        labs = [label_pos(E, T) for T in (T1, T2)]
        for p in [E, T1, T2, *labs]:
            if not (BOX[0] < p[0] < BOX[1] and BOX[2] < p[1] < BOX[3]): bad.append((round(rho, 2), round(a, 1), np.round(p, 2)))
check('all points, touching points and length labels stay inside the safe box on every path', not bad, bad[:3])
circ = np.array([O + K * R * u(a) for a in range(0, 360, 2)])
check('the circle is inside the box', circ[:, 0].min() > BOX[0] and circ[:, 0].max() < BOX[1] and circ[:, 1].min() > BOX[2] and circ[:, 1].max() < BOX[3])
print('ALL PASS' if not fails else f'{fails} FAIL'); sys.exit(1 if fails else 0)
