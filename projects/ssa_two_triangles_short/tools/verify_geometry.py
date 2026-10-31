"""Layer 4-5 checks (05_MATH_VERIFICATION_PROTOCOL.md) for the exact numbers and moves shown in scene.py.

Run: python3 tools/verify_geometry.py   (prints PASS/FAIL per check; exit 1 on any FAIL)
"""
import sys
import numpy as np

fails = 0
def check(name, ok, detail=''):
    global fails; fails += not ok
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if len(str(detail)) else ''))
def ang(V, X, Y):
    u, v = (X - V) / np.linalg.norm(X - V), (Y - V) / np.linalg.norm(Y - V)
    return np.degrees(np.arccos(np.clip(u @ v, -1, 1)))
def hits(T, r, V, d):
    """Points V + s d (s real) at distance r from T: solve |V + s d - T| = r."""
    w = V - T; b = w @ d; c = w @ w - r * r; disc = b * b - c
    if disc < 0: return []
    return sorted([-b - np.sqrt(disc), -b + np.sqrt(disc)])

# ---- SSA: angle 30 at V, side 10 up one arm (to T), side 6 hinged at T, swung onto the other arm ----
V = np.zeros(2); up = np.array([np.cos(np.radians(30)), np.sin(np.radians(30))]); base = np.array([1., 0.])
T = V + 10 * up
s = hits(T, 6, V, base)
check('the swing (radius 6 about the top) meets the bottom line twice', len(s) == 2, np.round(s, 4))
check('both meeting points are on the arm (positive side of the corner)', all(x > 0 for x in s))
check('third sides are 10 cos 30 -+ sqrt(36 - 25) = 5.344 and 11.977', np.allclose(s, [10 * np.cos(np.radians(30)) - np.sqrt(11), 10 * np.cos(np.radians(30)) + np.sqrt(11)]), np.round(s, 3))
X1, X2 = V + s[0] * base, V + s[1] * base
for nm, X in (('small', X1), ('large', X2)):
    check(f'{nm} triangle: side 10, side 6, angle 30 at the corner', abs(np.linalg.norm(T - V) - 10) < 1e-12 and abs(np.linalg.norm(T - X) - 6) < 1e-12 and abs(ang(V, T, X) - 30) < 1e-9)
check('the two triangles are not congruent (different third sides and areas)', abs(s[1] - s[0]) > 1)
check('their angles at the swing point are supplementary (one obtuse, one acute)', abs(ang(X1, V, T) + ang(X2, V, T) - 180) < 1e-9, f'{ang(X1, V, T):.2f} + {ang(X2, V, T):.2f}')
check('the condition for two triangles holds: 10 sin 30 = 5 < 6 < 10', 10 * np.sin(np.radians(30)) < 6 < 10)
# ---- SAS: the angle between the two sides fixes the triangle ----
Xs = V + 6 * base
check('side, angle, side (10, 30, 6 with the angle between): exactly one third side', abs(np.linalg.norm(T - Xs) - np.sqrt(100 + 36 - 120 * np.cos(np.radians(30)))) < 1e-12)
# ---- RHS: right angle at the corner, side 10 up, hypotenuse 12 swung from the top ----
up2 = np.array([0., 1.]); T2 = V + 10 * up2
s2 = hits(T2, 12, V, base)
check('right angle, hypotenuse 12: the swing meets the full line twice, symmetric about the corner', np.allclose(s2, [-np.sqrt(44), np.sqrt(44)]), np.round(s2, 4))
check('only one meeting point is on the arm (the other is behind the corner)', sum(x > 0 for x in s2) == 1)
check('RHS triangle: angle at the corner is exactly 90', abs(ang(V, T2, V + s2[1] * base) - 90) < 1e-9)
# ---- general: SSA with an acute angle gives two triangles exactly when b sin A < a < b ----
rng = np.random.default_rng(7); bad = 0
for _ in range(1000):
    A = np.radians(rng.uniform(5, 85)); b = rng.uniform(1, 10); a = rng.uniform(.1, 2 * b)
    T_ = b * np.array([np.cos(A), np.sin(A)]); n = sum(x > 1e-9 for x in hits(T_, a, V, base))
    expect = 2 if b * np.sin(A) < a < b else (1 if a >= b or abs(a - b * np.sin(A)) < 1e-12 else 0)
    bad += n != expect
check('1,000 random acute SSA cases: two triangles exactly when b sin A < a < b; one when a >= b', bad == 0, f'{bad} mismatches')
print('ALL PASS' if not fails else f'{fails} FAIL'); sys.exit(1 if fails else 0)
