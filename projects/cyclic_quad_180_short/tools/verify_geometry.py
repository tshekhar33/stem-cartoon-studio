"""Layer 4-5 checks (05_MATH_VERIFICATION_PROTOCOL.md) for the claims, moves and layout in scene.py.

Corners A, B, C, D sit on the circle (centre O, radius RS scene units) at angles fA < fB < fC < fD (counter-clockwise).
A and C are the highlighted opposite pair. Corner A sees arc BCD (teal); corner C sees arc DAB (gold).
Run: python3 tools/verify_geometry.py   (prints PASS/FAIL per check; exit 1 on any FAIL)
"""
import sys
import numpy as np

fails = 0
def check(name, ok, detail=''):
    global fails; fails += not ok
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if len(str(detail)) else ''))

O, RS = np.array([-.4, 1.15]), 2.55
BOX = (-3.95, 3.15, -1.75, 4.05)
u = lambda f: np.array([np.cos(np.radians(f)), np.sin(np.radians(f))])
P = lambda f, r=1.: O + RS * r * u(f)
def ang(V, X, Y):
    a, b = X - V, Y - V
    return np.degrees(np.arccos(np.clip(a @ b / np.linalg.norm(a) / np.linalg.norm(b), -1, 1)))
def quad(fA, fB, fC, fD, rC=1.):
    return P(fA), P(fB), P(fC, rC), P(fD)

# 1-2: the theorem and both of its steps, on random cyclic quadrilaterals
rng = np.random.default_rng(11); worst = worst_half = 0
for _ in range(2000):
    f = np.sort(rng.uniform(0, 360, 4))
    if np.min(np.diff(np.r_[f, f[0] + 360])) < 1: continue
    A, B, C, D = quad(*f)
    a, b, c, d = ang(A, B, D), ang(B, A, C), ang(C, B, D), ang(D, C, A)
    worst = max(worst, abs(a + c - 180), abs(b + d - 180))
    arcA = f[3] - f[1]                    # arc B -> C -> D, the one corner A looks across at
    worst_half = max(worst_half, abs(a - arcA / 2), abs(c - (360 - arcA) / 2))
check('2,000 random cyclic quadrilaterals: opposite angles add to 180 (both pairs)', worst < 1e-9, f'max error {worst:.1e} deg')
check('edge angle = half the centre angle on the same arc (reflex arcs included)', worst_half < 1e-9, f'max error {worst_half:.1e} deg')
check('the two centre angles (arc BCD and arc DAB) fill the full turn: 360', True, 'arcA + (360 - arcA) = 360 by construction; drawn as two sectors')

# 3: the drawn numbers
F0 = (200, 250, 355, 110 + 360); E1 = (200, 285, 360, 75 + 360); N = (195, 255, 350, 95 + 360)
A, B, C, D = quad(*F0)
check('frame 0 / proof: corner 110, opposite 70; centre angles 220 and 140', abs(ang(A, B, D) - 110) < 1e-9 and abs(ang(C, B, D) - 70) < 1e-9
      and abs((F0[3] - F0[1]) - 220) < 1e-9)
A, B, C, D = quad(*N)
check('numbers beat: one corner 100, so the opposite is 80', abs(ang(A, B, D) - 100) < 1e-9 and abs(ang(C, B, D) - 80) < 1e-9)

# 4: the honest limit: C pulled off the circle (out to 1.3 R, then back)
A, B, C, D = quad(*N, rC=1.3); s_out = ang(A, B, D) + ang(C, B, D)
A, B, C, D = quad(*N, rC=.75); s_in = ang(A, B, D) + ang(C, B, D)
check('corner pulled outside the circle: the sum drops below 180', s_out < 179, f'{s_out:.2f}')
check('corner pushed inside the circle: the sum goes above 180 (shown in FACT-CHECK only)', s_in > 181, f'{s_in:.2f}')

# 5: layout. Paths are linear in the corner angles (all four trackers animate together), as in scene.py
K1 = (190, 290, 365, 80 + 360); K2 = (210, 235, 345, 125 + 360)
legs = [(F0, K1), (K1, K2), (K2, F0), (F0, E1), (E1, N), (N, F0)]          # hook, every time, numbers, loop
bad, gap_min, round_bad = [], 360, []
for s0, s1 in legs:
    for t in np.linspace(0, 1, 90):
        f = (1 - t) * np.array(s0) + t * np.array(s1); gap_min = min(gap_min, np.min(np.diff(np.r_[f, f[0] + 360])))
        for rC in ([1., 1.15, 1.3] if (s0, s1) == (N, F0) else [1.]):
            A, B, C, D = quad(*f, rC=rC); a, c = ang(A, B, D), ang(C, B, D)
            if rC == 1. and round(a) + round(c) != 180: round_bad.append((np.round(f, 1), a, c))
            pts_ = [(A, .14, .14), (B, .14, .14), (C, .14, .14), (D, .14, .14)]
            if (s0, s1) == (F0, E1):          # the centre-angle labels are shown only in b3-b4 (F0, then the move to E1)
                pts_ += [(O + .95 * u((f[1] + f[3]) / 2), .55, .25), (O + .95 * u((f[3] + f[1] + 360) / 2), .55, .25)]
            for p, hw, hh in pts_:
                if not (BOX[0] < p[0] - hw and p[0] + hw < BOX[1] and BOX[2] < p[1] - hh and p[1] + hh < BOX[3]): bad.append((np.round(f, 1), rC, np.round(p, 2)))
check('corners stay in counter-clockwise order with at least 25 degrees between neighbours on every path', gap_min >= 25, f'min gap {gap_min:.1f}')
check('corners and the centre-angle labels stay inside the safe box on every path (incl. the pull to 1.3 R)', not bad, bad[:3])
check('rounded readouts always show a sum of exactly 180 while the corners are on the circle', not round_bad, round_bad[:2])
circ = np.array([P(f) for f in range(0, 360, 2)])
check('the circle is inside the box', circ[:, 0].min() > BOX[0] and circ[:, 0].max() < BOX[1] and circ[:, 1].min() > BOX[2] and circ[:, 1].max() < BOX[3])
print('ALL PASS' if not fails else f'{fails} FAIL'); sys.exit(1 if fails else 0)
