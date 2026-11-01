"""Layer 4-5 checks (05_MATH_VERIFICATION_PROTOCOL.md) for the claims, moves and layout in scene.py.

Circle: centre O, radius RS (scene units). Touching point T at 270 deg (bottom), so the tangent is horizontal.
Chord T-A with A at 10 deg (minor arc 100 deg). The far arc (alternate segment) is 10 < phi < 270; the near arc is
270 < phi < 370. T' (90 deg) is the far end of the diameter from T.
Run: python3 tools/verify_geometry.py   (prints PASS/FAIL per check; exit 1 on any FAIL)
"""
import sys
import numpy as np

fails = 0
def check(name, ok, detail=''):
    global fails; fails += not ok
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if len(str(detail)) else ''))

O, RS = np.array([-.4, 1.25]), 2.45
FT, FA, FT2 = 270., 370., 90.
BOX = (-3.95, 3.15, -1.75, 4.05)
u = lambda f: np.array([np.cos(np.radians(f)), np.sin(np.radians(f))])
P = lambda f: O + RS * u(f)
T, A, T2 = P(FT), P(FA), P(FT2)
TAN = np.array([1., 0.])                      # the tangent ray at T on A's side
def angd(a, b): return np.degrees(np.arccos(np.clip(a @ b / np.linalg.norm(a) / np.linalg.norm(b), -1, 1)))
def at_p(f):
    """Angle at the moving point between its rays to T and to A; at T itself the ray to T is the tangent (the limit)."""
    Pp = P(f); d1 = T - Pp
    if np.linalg.norm(d1) < 1e-9: d1 = TAN
    return angd(d1, A - Pp)
def label(V, d1, d2, k=.486, lo=.8, hi=1.4):
    th = np.radians(angd(d1, d2)); bis = d1 / np.linalg.norm(d1) + d2 / np.linalg.norm(d2); bis /= np.linalg.norm(bis)
    return V + np.clip(k / np.sin(th / 2), lo, hi) * bis

# 1. the hook: every point on the far arc sees chord TA at 50, right up to T, where the angle is tangent-chord
far = np.linspace(10.5, 269.999, 4000)
dev = max(abs(at_p(f) - 50) for f in far)
check('every point on the far arc sees the chord at 50 degrees (4,000 positions, up to 0.001 deg from T)', dev < 1e-6, f'max dev {dev:.1e}')
check('at T the angle is between the tangent and the chord: 50 (the limit of the slide)', abs(angd(TAN, A - T) - 50) < 1e-9)
lim = [angd((T - P(270 - e)) / np.linalg.norm(T - P(270 - e)), TAN) for e in (1, .1, .01)]
check('as the point reaches T along the far arc, its ray to T turns into the tangent ray on A\'s side', lim[-1] < .01 and lim[0] > lim[1] > lim[2], np.round(lim, 4))
# 2. the theorem in general: random chords, random far points
rng = np.random.default_rng(3); worst = 0
for _ in range(2000):
    th = rng.uniform(5, 175); fa = 270 + th; Ar = P(fa); Pf = P(rng.uniform(fa - 360 + .5, 269.5))
    worst = max(worst, abs(angd(T - Pf, Ar - Pf) - angd(TAN, Ar - T)), abs(angd(TAN, Ar - T) - th / 2))
check('2,000 random chords: tangent-chord angle = angle from any point on the far arc = half the arc', worst < 1e-9, f'max error {worst:.1e}')
# 3. the proof
check('Thales: the corner at A in triangle T-A-T\' is 90', abs(angd(T - A, T2 - A) - 90) < 1e-9)
check('tangent rule: the tangent meets the diameter T-T\' at 90', abs(angd(TAN, T2 - T) - 90) < 1e-9)
gap = angd(A - T, T2 - T)
check('the chord splits that 90 into 50 (tangent side) + 40 (diameter side)', abs(gap - 40) < 1e-9 and abs(angd(TAN, A - T) + gap - 90) < 1e-9)
check('triangle T-A-T\': 90 + 40 + 50 = 180, so the far corner is 90 - 40 = 50', abs(angd(T - T2, A - T2) - 50) < 1e-9)
# 4. the honest limit: the near arc
near = np.linspace(270.5, 369.5, 1000); dn = max(abs(angd(T - P(f), A - P(f)) - 130) for f in near)
check('every point on the near arc sees the chord at 130 = 180 - 50', dn < 1e-9, f'max dev {dn:.1e}')
# 5. layout: the moving point and its label on every path; the fixed labels; the tangent; the circle
paths = [(150, 270), (270, 205), (205, 90), (90, 200), (200, 150)]   # hook, climb back (name), far end, opposite segment, loop
bad = []
for f0, f1 in paths:
    for f in np.linspace(f0, f1, 200):
        Pp = P(f); d1 = T - Pp
        if np.linalg.norm(d1) < 1e-9: d1 = TAN
        for p, hw, hh in [(Pp, .15, .15), (label(Pp, d1, A - Pp), .45, .22)]:
            if not (BOX[0] < p[0] - hw and p[0] + hw < BOX[1] and BOX[2] < p[1] - hh and p[1] + hh < BOX[3]): bad.append((round(f, 1), np.round(p, 2)))
fixed = {'50 at T': label(T, TAN, A - T), '40 at T': T + 1.3 * u(68)}
for k, p in fixed.items():
    if not (BOX[0] < p[0] - .45 and p[0] + .45 < BOX[1] and BOX[2] < p[1] - .22 and p[1] + .22 < BOX[3]): bad.append((k, np.round(p, 2)))
check('the moving point, its readout and every fixed label stay inside the safe box', not bad, bad[:3])
d = np.abs(fixed['50 at T'] - fixed['40 at T']) / [.8, .45]; sep = np.linalg.norm(d)
check('the two labels at T (50 and 40) do not overlap (box-normalised separation > 1)', sep > 1, f'{sep:.2f}')
l40 = fixed['40 at T']
chord_y = lambda x: T[1] + (A[1] - T[1]) / (A[0] - T[0]) * (x - T[0])
check('the 40 label clears the diameter (x = O.x) and sits above the chord', l40[0] - .4 > O[0] and l40[1] - .2 > chord_y(l40[0]), np.round(l40, 2))
check('the yellow right-angle square at T (0.3) fits inside the ring segments (inner radius 0.45)', .3 * np.sqrt(2) < .45)
circ = np.array([P(f) for f in range(0, 360, 2)])
check('the circle and the tangent (x -3.9 to 3.1 at the bottom of the circle) are inside the box',
      circ[:, 0].min() > BOX[0] and circ[:, 0].max() < BOX[1] and circ[:, 1].min() > BOX[2] and circ[:, 1].max() < BOX[3] and BOX[2] < T[1])
print('ALL PASS' if not fails else f'{fails} FAIL'); sys.exit(1 if fails else 0)
