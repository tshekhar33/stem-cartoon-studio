"""Layer 4-5 checks (05_MATH_VERIFICATION_PROTOCOL.md) for the exact numbers and moves shown in scene.py.

Run: python3 tools/verify_geometry.py   (prints PASS/FAIL per check; exit 1 on any FAIL)
"""
import sys
import numpy as np

O, R = np.array([-.405, .75]), 3.15
P = lambda t: O + R * np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
def ang(V, X, Y):
    u, v = (X - V) / np.linalg.norm(X - V), (Y - V) / np.linalg.norm(Y - V)
    return np.degrees(np.arccos(np.clip(u @ v, -1, 1)))
fails = 0
def check(name, ok, detail=''):
    global fails; fails += not ok; print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if len(str(detail)) else ''))

A, B, C = P(112), P(216), P(324)
angles = ang(A, B, C), ang(B, C, A), ang(C, A, B)
check('corner angles are 54, 74, 52 degrees (integers shown on screen)', np.allclose(angles, (54, 74, 52), atol=1e-9), np.round(angles, 6))
a, b, c = np.linalg.norm(B - C), np.linalg.norm(C - A), np.linalg.norm(A - B)
ratios = a / np.sin(np.radians(angles[0])), b / np.sin(np.radians(angles[1])), c / np.sin(np.radians(angles[2]))
check('side / sin(angle across) = 2R for all three sides (hook: three diameters)', np.allclose(ratios, 2 * R, atol=1e-9), np.round(ratios, 9))
# the slide: A moves on its own arc (36..216 going through 90, i.e. not between B=216 and C=324): angle stays 54
ts = np.concatenate([np.linspace(150, 78, 200), np.linspace(78, 132, 200), np.linspace(132, 36, 200)])
sl = [ang(P(t), B, C) for t in ts]
check('sliding A over 36..150 degrees keeps the angle at 54 (inscribed angle theorem)', max(abs(np.array(sl) - 54)) < 1e-9, f'max dev {max(abs(np.array(sl) - 54)):.1e}')
check('the slide never passes through B or C (no degenerate triangle)', min(min(abs(ts - 216)), min(abs(ts - 324)), min(abs(ts + 36))) > 30)
Ap = P(36)
check("end of slide: A' = P(36) is opposite B (BA' passes through the centre)", np.allclose((B + Ap) / 2, O, atol=1e-12))
check("Thales: angle at C in triangle A'BC is 90 degrees", abs(ang(C, B, Ap) - 90) < 1e-9)
check("sin(angle at A') = BC / diameter", abs(np.sin(np.radians(ang(Ap, B, C))) - a / (2 * R)) < 1e-12)
# every corner: B slides 216 -> 144 (opposite C); C slides 324 -> 292 (opposite A)
check('B -> 144: opposite C, right angle at A', np.allclose((P(144) + C) / 2, O) and abs(ang(A, P(144), C) - 90) < 1e-9)
check('B slide 144..216 keeps angle B = 74 and never reaches A (112)', max(abs(ang(P(t), C, A) - 74) for t in np.linspace(144, 216, 100)) < 1e-9)
check('C -> 292: opposite A, right angle at B', np.allclose((P(292) + A) / 2, O) and abs(ang(B, P(292), A) - 90) < 1e-9)
check('C slide 292..324 keeps angle C = 52 and never reaches B (216)', max(abs(ang(P(t), A, B) - 52) for t in np.linspace(292, 324, 100)) < 1e-9)
# wide corner: A on the short arc at 270 gives 126 = 180 - 54, with the same sine
w = ang(P(270), B, C)
check('wide corner at 270 degrees: angle 126 = 180 - 54', abs(w - 126) < 1e-9, f'{w:.6f}')
check('sin 126 = sin 54, so side / sin = diameter still', abs(np.sin(np.radians(126)) - np.sin(np.radians(54))) < 1e-15 and abs(a / np.sin(np.radians(w)) - 2 * R) < 1e-9)
# the triangle is acute, so every corner's opposite point lies on that corner's own arc (needed for the every-corner move)
check('triangle is acute (all three right-angle constructions are reachable by sliding)', max(angles) < 90)
# random triangles: the claim in the narration holds generally
rng = np.random.default_rng(7); worst = 0
for _ in range(1000):
    t = np.sort(rng.uniform(0, 360, 3))
    if min(np.diff(np.r_[t, t[0] + 360])) < 2: continue
    X, Y, Z = P(t[0]), P(t[1]), P(t[2]); Rr = R
    for V, U, W_ in ((X, Y, Z), (Y, Z, X), (Z, X, Y)):
        worst = max(worst, abs(np.linalg.norm(U - W_) / np.sin(np.radians(ang(V, U, W_))) - 2 * Rr))
check('1,000 random triangles in the circle: side / sin(opposite angle) = diameter', worst < 1e-6, f'max error {worst:.1e}')
print('ALL PASS' if not fails else f'{fails} FAIL'); sys.exit(1 if fails else 0)
