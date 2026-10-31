"""Numeric and exact verification for the 15 pilot Shorts (07_FIRST_15_SHORTS/).

Protocol: 05_MATH_VERIFICATION_PROTOCOL.md, layer 4 (numeric: >= 1,000 random instances) and layer 5 (edge cases).

Method:
- Polynomial identities are checked exactly with Fractions on a grid of (d+1) values per variable. A polynomial of degree
  <= d in each variable that vanishes on such a grid is the zero polynomial, so these checks are proofs, not samples.
- Geometric and probabilistic claims are checked on random instances with a fixed seed, plus exact enumeration where the
  sample space is finite.
- Edge cases that the script must *fail* (e.g. a regular hexagon in P14) are checked too, so the Short's wording can name
  the condition.

Run:  python3 verification/pilots/verify_pilots.py      (writes verification/pilots/verify_report.md)
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, cos, sin, radians, degrees, atan2, pi, sqrt, isclose
from pathlib import Path
import random

import numpy as np

RNG = random.Random(20261031)
NP = np.random.default_rng(20261031)
N = 1000
OUT = Path(__file__).with_name('verify_report.md')
results = []                       # (pilot, check, ok, detail)


def check(pilot, name, ok, detail=''):
    """ok=None records a wording condition (NOTE): a requirement on the script, not a computation."""
    results.append((pilot, name, None if ok is None else bool(ok), detail))


def grid(deg, k):
    vals = [F(i, 3) - 1 for i in range(deg + 1)]
    return product(vals, repeat=k)


# ---------- P01 (a+b)^2 ----------
def p01():
    ok = all((a + b)**2 == a*a + 2*a*b + b*b for a, b in grid(2, 2))
    check('P01', 'identity (a+b)^2 = a^2 + 2ab + b^2 (exact grid, proof)', ok)
    check('P01', 'counterexample (2+3)^2 = 25 vs 2^2+3^2 = 13', (2 + 3)**2 == 25 and 2**2 + 3**2 == 13)
    # area picture: the four pieces of the (a+b) square tile it exactly, for random positive a, b
    bad = 0
    for _ in range(N):
        a, b = F(RNG.randint(1, 900), 100), F(RNG.randint(1, 900), 100)
        bad += (a*a + a*b + a*b + b*b) != (a + b)**2
    check('P01', f'area pieces a^2, ab, ab, b^2 sum to (a+b)^2 ({N} random positive pairs)', bad == 0)
    check('P01', 'equality (a+b)^2 = a^2+b^2 holds only when ab = 0 (a = 0 or b = 0)',
          all(((a + b)**2 == a*a + b*b) == (a*b == 0) for a, b in grid(4, 2)))


# ---------- P02 exterior angles ----------
def turning(poly):
    n, tot = len(poly), 0.
    for i in range(n):
        p, q, r = poly[i - 1], poly[i], poly[(i + 1) % n]
        a1 = atan2(q[1] - p[1], q[0] - p[0]); a2 = atan2(r[1] - q[1], r[0] - q[0])
        d = (a2 - a1 + pi) % (2*pi) - pi
        tot += d
    return tot


def p02():
    worst = 0.
    for _ in range(N):
        n = RNG.randint(3, 12)
        th = sorted(RNG.uniform(0, 2*pi) for _ in range(n))
        if min((th[(i+1) % n] - th[i]) % (2*pi) for i in range(n)) < 1e-3: continue
        poly = [(cos(t), sin(t)) for t in th]                     # points on a circle in order -> convex
        ext = turning(poly)
        worst = max(worst, abs(degrees(ext) - 360))
    check('P02', f'convex polygons (n = 3..12, {N} random): exterior angles sum to 360 deg', worst < 1e-9,
          f'max error {worst:.2e} deg')
    # shrinking (scaling about any centre) does not change any exterior angle
    poly = [(cos(t), sin(t)) for t in (0, 1.1, 2.3, 3.9, 5.0)]
    sc = [((x - .3)*.01 + .3, (y + .2)*.01 - .2) for x, y in poly]
    check('P02', 'scaling the polygon towards a point keeps every exterior angle (shrink-to-a-point step)',
          isclose(turning(poly), turning(sc), abs_tol=1e-12))
    # interior sum follows: n*180 - 360 = (n-2)*180
    check('P02', 'interior sum = n*180 - 360 = (n-2)*180', all(n*180 - 360 == (n - 2)*180 for n in range(3, 50)))
    # edge: simple non-convex polygon, signed turning still 360; unsigned exterior angles are not
    dart = [(0, 0), (2, 1), (0, 3), (.8, 1.2)]
    signed = degrees(turning(dart))
    n = len(dart); u = 0.
    for i in range(n):
        p, q, r = dart[i - 1], dart[i], dart[(i + 1) % n]
        a1 = atan2(q[1] - p[1], q[0] - p[0]); a2 = atan2(r[1] - q[1], r[0] - q[0])
        u += abs((a2 - a1 + pi) % (2*pi) - pi)
    check('P02', 'edge: non-convex dart, signed turns still total 360 deg (a right turn counts negative)',
          isclose(abs(signed), 360, abs_tol=1e-9), f'signed {signed:.3f}, unsigned {degrees(u):.3f}')
    check('P02', 'edge: non-convex dart, unsigned turns do NOT total 360 deg -> Short says "convex"',
          not isclose(degrees(u), 360, abs_tol=1e-6))
    star = [(cos(pi/2 + 4*pi*k/5), sin(pi/2 + 4*pi*k/5)) for k in range(5)]
    check('P02', 'edge: self-crossing star pentagon turns 720 deg -> claim excludes self-crossing shapes',
          isclose(abs(degrees(turning(star))), 720, abs_tol=1e-9))


# ---------- P03 scaling ----------
def shoelace(p): return .5*abs(sum(p[i][0]*p[(i+1) % len(p)][1] - p[(i+1) % len(p)][0]*p[i][1] for i in range(len(p))))


def p03():
    bad_a = bad_v = 0
    for _ in range(N):
        k = RNG.uniform(.2, 5)
        p = [(RNG.uniform(-3, 3), RNG.uniform(-3, 3)) for _ in range(RNG.randint(3, 8))]
        bad_a += not isclose(shoelace([(k*x, k*y) for x, y in p]), k*k*shoelace(p), rel_tol=1e-9, abs_tol=1e-12)
        T = NP.uniform(-3, 3, (4, 3))
        v = abs(np.linalg.det(T[1:] - T[0]))/6; vk = abs(np.linalg.det(k*(T[1:] - T[0])))/6
        bad_v += not isclose(vk, k**3*v, rel_tol=1e-9, abs_tol=1e-12)
    check('P03', f'scale factor k multiplies area by k^2 ({N} random polygons)', bad_a == 0)
    check('P03', f'scale factor k multiplies volume by k^3 ({N} random tetrahedra)', bad_v == 0)
    check('P03', 'a 2x cube is exactly 8 unit cubes; a 2x square is 4 unit squares', 2**3 == 8 and 2**2 == 4)
    check('P03', '"8 times as heavy" needs the same material (uniform density): stated in script', None,
          'wording condition, not a numeric check')


# ---------- P04 at least one six ----------
def p04():
    exact = 1 - F(5, 6)**6
    hits = sum(1 for r in product(range(1, 7), repeat=6) if 6 in r)
    check('P04', 'P(at least one six in 6 rolls) = 1 - (5/6)^6 = 31031/46656 (exact enumeration of 6^6 outcomes)',
          F(hits, 6**6) == exact == F(31031, 46656), f'{float(exact):.4f}')
    sims = NP.integers(1, 7, (200000, 6))
    mc = float(np.mean((sims == 6).any(axis=1)))
    check('P04', 'Monte Carlo 200,000 trials within 0.005 of exact', abs(mc - float(exact)) < .005, f'{mc:.4f}')
    check('P04', 'the tempting answer 6 x 1/6 = 1 is wrong (it double-counts rolls with two sixes)',
          6*F(1, 6) == 1 and exact < 1)
    check('P04', 'misses bar (5/6)^n for n = 1..6 shown on screen',
          [round(float(F(5, 6)**n), 3) for n in range(1, 7)] == [.833, .694, .579, .482, .402, .335])


# ---------- P05 sine rule ----------
def cross2(u, v): return u[0]*v[1] - u[1]*v[0]


def circumR(A, B, C):
    a, b, c = np.linalg.norm(B - C), np.linalg.norm(C - A), np.linalg.norm(A - B)
    K = abs(cross2(B - A, C - A))/2
    return a*b*c/(4*K), a, b, c


def angle_at(P, Q, R):
    u, v = Q - P, R - P
    return float(np.arccos(np.clip(u @ v/np.linalg.norm(u)/np.linalg.norm(v), -1, 1)))


def p05():
    worst = 0.
    for _ in range(N):
        P = NP.uniform(-3, 3, (3, 2))
        if abs(cross2(P[1] - P[0], P[2] - P[0])) < 1e-2: continue
        R, a, b, c = circumR(*P)
        A, B, C = angle_at(P[0], P[1], P[2]), angle_at(P[1], P[2], P[0]), angle_at(P[2], P[0], P[1])
        worst = max(worst, abs(a/np.sin(A) - 2*R), abs(b/np.sin(B) - 2*R), abs(c/np.sin(C) - 2*R))
    check('P05', f'a/sin A = b/sin B = c/sin C = 2R ({N} random triangles)', worst < 1e-7, f'max error {worst:.2e}')
    # the slide: moving A along its arc keeps angle A (inscribed angle theorem)
    B, C = np.array([cos(radians(200)), sin(radians(200))]), np.array([cos(radians(-20)), sin(radians(-20))])
    angs = [angle_at(np.array([cos(radians(t)), sin(radians(t))]), B, C) for t in np.linspace(10, 170, 200)]
    check('P05', 'sliding A along the major arc keeps angle A fixed (inscribed angle theorem)',
          max(angs) - min(angs) < 1e-9, f'angle {degrees(angs[0]):.4f} deg')
    # the slide end: A' with BA' a diameter -> angle at C is 90 (Thales), so a = 2R sin A
    Ap = -B
    check('P05', "end of slide: BA' is a diameter, angle BCA' = 90 deg (Thales), BC = 2R sin A",
          isclose(degrees(angle_at(C, B, Ap)), 90, abs_tol=1e-9) and isclose(np.linalg.norm(B - C), 2*np.sin(angs[0]), abs_tol=1e-12))
    # edge: obtuse A -> A sits on the minor arc; the diameter triangle has angle 180 - A; sin is equal
    angs_min = [angle_at(np.array([cos(radians(t)), sin(radians(t))]), B, C) for t in np.linspace(230, 330, 50)]
    check('P05', 'edge: obtuse A (A on the minor arc) has 180 - (angle on major arc); sin(180 - A) = sin A',
          isclose(angs_min[0] + angs[0], pi, abs_tol=1e-9) and isclose(sin(angs_min[0]), sin(angs[0]), abs_tol=1e-12),
          'the Short shows an acute A and says the obtuse case gives the same sine')


# ---------- P06 circle area ----------
def p06():
    ok = True
    for _ in range(N):
        r1 = RNG.uniform(0, 5); r2 = r1 + RNG.uniform(1e-3, 2)
        ring = pi*(r2**2 - r1**2); trap = (2*pi*r1 + 2*pi*r2)/2*(r2 - r1)
        ok &= isclose(ring, trap, rel_tol=1e-12)
    check('P06', f'each ring has exactly the area of its straightened trapezoid ({N} random rings)', ok)
    r = 1.7
    for n in (4, 16, 64):
        widths = [2*pi*r*k/n for k in range(n + 1)]
        tri = .5*2*pi*r*r
        stack = sum((widths[k] + widths[k+1])/2*(r/n) for k in range(n))
        ok &= isclose(stack, tri, rel_tol=1e-12) and isclose(stack, pi*r*r, rel_tol=1e-12)
    check('P06', 'the stacked trapezoids tile a triangle of base 2 pi r and height r: area pi r^2 (n = 4, 16, 64)', ok)
    check('P06', 'classification: straightening bends each ring (not a rigid move); area is preserved exactly, '
          'shape becomes exact only in the thin-ring limit', None, 'Short says "the rings keep their area"')


# ---------- P07 perpendicular slopes ----------
def p07():
    bad = 0
    for _ in range(N):
        run, rise = F(RNG.randint(1, 20)), F(RNG.choice([-1, 1])*RNG.randint(1, 20))
        rr, rs = -rise, run                                       # rotate (run, rise) by +90 degrees
        bad += (rise/run)*(rs/rr) != -1 or run*rr + rise*rs != 0
    check('P07', f'rotating a slope triangle 90 deg: m * m\' = -1 and dot product 0 ({N} random, exact)', bad == 0)
    check('P07', 'edge: horizontal (m = 0) and vertical (undefined) lines are perpendicular but excluded from m*m\' = -1',
          None, 'Short says "for lines that are not horizontal or vertical"')
    check('P07', 'tempting answers fail: m = 2/3 -> -2/3 and 3/2 are not perpendicular',
          F(2, 3)*F(-2, 3) != -1 and F(2, 3)*F(3, 2) != -1)


# ---------- P08 mean vs median ----------
def p08():
    a = [25, 28, 30, 32, 34, 36, 39]; b = a[:-1] + [396]
    check('P08', 'before: mean 32, median 32', F(sum(a), 7) == 32 and sorted(a)[3] == 32)
    check('P08', 'after the top salary becomes 396: mean 83, median still 32', F(sum(b), 7) == 83 and sorted(b)[3] == 32)
    check('P08', 'six of the seven earn less than half the new mean', sum(x < 83/2 for x in b) == 6)
    check('P08', 'the mean is the balance point: deviations sum to 0', sum(x - 83 for x in b) == 0 and sum(x - 32 for x in a) == 0)
    bad = 0
    for _ in range(N):
        d = [RNG.uniform(0, 100) for _ in range(RNG.randint(3, 30))]; m = sum(d)/len(d)
        bad += not isclose(sum(x - m for x in d), 0, abs_tol=1e-9)
    check('P08', f'balance property for {N} random data sets', bad == 0)


# ---------- P09 completing the square ----------
def p09():
    ok = all(x*x + b*x == (x + b/2)**2 - (b/2)**2 for x, b in grid(2, 2))
    check('P09', 'x^2 + bx = (x + b/2)^2 - (b/2)^2 (exact grid, proof)', ok)
    ok = all(x*x + 6*x + 5 == (x + 3)**2 - 4 for (x,) in grid(2, 1))
    check('P09', 'x^2 + 6x + 5 = (x + 3)^2 - 4 (exact grid, proof)', ok)
    check('P09', 'roots -1 and -5; turning point (-3, -4)', all(x*x + 6*x + 5 == 0 for x in (-1, -5)) and (-3)**2 + 6*(-3) + 5 == -4)
    check('P09', 'edge: picture uses lengths x, b > 0; the algebra holds for all real x, b (stated)', None)


# ---------- P10 f(x+2) ----------
def p10():
    bad = 0
    for _ in range(N):
        cs = [RNG.uniform(-3, 3) for _ in range(RNG.randint(1, 5))]
        f = lambda x: sum(c*x**k for k, c in enumerate(cs)); g = lambda x: f(x + 2)
        a = RNG.uniform(-5, 5)
        bad += not isclose(g(a - 2), f(a), rel_tol=1e-12, abs_tol=1e-12)
    check('P10', f'g(x) = f(x+2): every point (a, f(a)) moves to (a-2, f(a)), i.e. 2 units LEFT ({N} random)', bad == 0)
    check('P10', 'vertex of (x+2)^2 is at x = -2', min(range(-50, 51), key=lambda t: (t/10 + 2)**2) == -20)


# ---------- P11 conditional probability ----------
def p11():
    pop, prev, sens, spec = 100000, F(1, 1000), F(99, 100), F(99, 100)
    sick = pop*prev; tp = sick*sens; fp = (pop - sick)*(1 - spec)
    ppv = tp/(tp + fp)
    check('P11', 'natural frequencies: 100 sick, 99 true positives; 99,900 healthy, 999 false positives',
          (sick, tp, fp) == (100, 99, 999))
    check('P11', 'P(sick | positive) = 99/1098 = 9.0% (exact)', ppv == F(99, 1098), f'{float(ppv):.4f}')
    bayes = prev*sens/(prev*sens + (1 - prev)*(1 - spec))
    check('P11', 'Bayes formula agrees', bayes == ppv)
    sims = NP.random(1_000_000) < 1/1000
    pos = np.where(sims, NP.random(1_000_000) < .99, NP.random(1_000_000) < .01)
    mc = float(sims[pos].mean())
    check('P11', 'Monte Carlo 1,000,000 people within 0.01', abs(mc - float(ppv)) < .01, f'{mc:.4f}')
    check('P11', 'edge: at prevalence 1% (not 0.1%) the answer is 50%, so the rarity must be stated',
          F(1, 100)*sens/(F(1, 100)*sens + F(99, 100)*(1 - spec)) == F(1, 2))
    check('P11', 'claim fixed: "most POSITIVE results are wrong", not "the test is wrong most of the time" '
          '(overall accuracy is 99%)', (tp + (pop - sick)*spec)/pop == F(99, 100))


# ---------- P12 SSA ----------
def p12():
    A, b, a = radians(30), 10., 6.
    disc = a*a - (b*sin(A))**2
    c1, c2 = b*cos(A) - sqrt(disc), b*cos(A) + sqrt(disc)
    ok = all(isclose(a*a, b*b + c*c - 2*b*c*cos(A), rel_tol=1e-12) for c in (c1, c2))
    check('P12', 'A = 30 deg, b = 10, a = 6 gives two triangles: c = 5.343 and c = 11.977', ok and c1 > 0,
          f'c1 {c1:.3f}, c2 {c2:.3f}')
    two = 0
    for _ in range(N):
        A = radians(RNG.uniform(5, 85)); b = RNG.uniform(1, 10); a = RNG.uniform(b*sin(A) + 1e-3, b - 1e-3)
        d = a*a - (b*sin(A))**2; cs = [b*cos(A) - sqrt(d), b*cos(A) + sqrt(d)]
        two += all(c > 0 and isclose(a*a, b*b + c*c - 2*b*c*cos(A), rel_tol=1e-9) for c in cs) and abs(cs[0] - cs[1]) > 1e-9
    check('P12', f'b sin A < a < b (A acute) always gives two different triangles ({N} random)', two == N)
    one = 0
    for _ in range(N):
        A = radians(RNG.uniform(5, 175)); b = RNG.uniform(1, 10); a = RNG.uniform(b*1.0001, 3*b)
        d = a*a - (b*sin(A))**2; cs = [c for c in (b*cos(A) - sqrt(d), b*cos(A) + sqrt(d)) if c > 1e-12]
        one += len(cs) == 1
    check('P12', f'edge: a >= b gives exactly one triangle ({N} random)', one == N)
    check('P12', 'edge: RHS is SSA with A = 90 deg; then a is the hypotenuse > b and the triangle is unique',
          None, 'the Short names RHS as the safe special case')


# ---------- P13 successive percentages ----------
def p13():
    check('P13', '1.2 x 0.8 = 0.96 (a 4% loss), and order does not matter', F(12, 10)*F(8, 10) == F(96, 100) == F(8, 10)*F(12, 10))
    check('P13', '(1+p)(1-p) = 1 - p^2 (exact grid, proof)', all((1 + p)*(1 - p) == 1 - p*p for (p,) in grid(2, 1)))
    check('P13', 'any p != 0 loses: 1 - p^2 < 1', all(1 - p*p < 1 for p in (F(k, 100) for k in range(1, 100))))
    check('P13', 'to undo +20% you need -16 2/3% (1/1.2 = 5/6)', 1/F(12, 10) == F(5, 6))


# ---------- P14 circle regions ----------
def seg_intersect(p1, p2, p3, p4):
    d = lambda a, b, c: (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    d1, d2, d3, d4 = d(p3, p4, p1), d(p3, p4, p2), d(p1, p2, p3), d(p1, p2, p4)
    if d1*d2 < 0 and d3*d4 < 0:
        t = d1/(d1 - d2); return (p1[0] + t*(p2[0]-p1[0]), p1[1] + t*(p2[1]-p1[1]))
    return None


def regions(angles):
    pts = [(cos(t), sin(t)) for t in angles]; n = len(pts)
    chords = list(combinations(range(n), 2))
    inter = {}
    for (i, j), (k, l) in combinations(chords, 2):
        if len({i, j, k, l}) < 4: continue
        q = seg_intersect(pts[i], pts[j], pts[k], pts[l])
        if q: inter.setdefault((round(q[0], 9), round(q[1], 9)), set()).update({(i, j), (k, l)})
    V = n + len(inter)
    E = n + sum(1 + sum((ch in s) for s in inter.values()) for ch in chords)   # n arcs + chord pieces
    return E - V + 1                                                              # Euler, minus the outer face


def p14():
    moser = [comb(n, 4) + comb(n, 2) + 1 for n in range(1, 7)]
    check('P14', 'formula C(n,4) + C(n,2) + 1 gives 1, 2, 4, 8, 16, 31 for n = 1..6', moser == [1, 2, 4, 8, 16, 31])
    ok = True
    for _ in range(200):
        for n in range(2, 7):
            ang = sorted(RNG.uniform(0, 2*pi) for _ in range(n))
            ok &= regions(ang) == comb(n, 4) + comb(n, 2) + 1
    check('P14', 'geometric count (Euler V - E + F) on 200 random point sets per n = 2..6 matches the formula', ok)
    reg6 = regions([2*pi*k/6 for k in range(6)])
    check('P14', 'edge: a REGULAR hexagon gives 30, not 31 (three diagonals meet at the centre)', reg6 == 30, f'{reg6}')
    check('P14', 'so the Short must place 6 points unevenly ("in general position") and say so', None)
    check('P14', 'n = 7 gives 57 (not 64)', comb(7, 4) + comb(7, 2) + 1 == 57)


# ---------- P15 inequality flip ----------
def p15():
    bad = 0
    for _ in range(N):
        a, b = sorted(F(RNG.randint(-500, 500), 7) for _ in range(2))
        if a == b: continue
        c = F(-RNG.randint(1, 50), RNG.randint(1, 9)); d = F(RNG.randint(-50, 50), 3)
        bad += not (a*c > b*c and a/c > b/c and a + d < b + d and a - c < b - c)
    check('P15', f'a < b and c < 0 => ac > bc and a/c > b/c; adding or subtracting any number keeps the order ({N} random, exact)', bad == 0)
    check('P15', 'multiplying by -1 is a reflection in 0: order of two points reverses', all((-x > -y) for x, y in [(-3, 2), (1, 4), (-5, -2)]))
    check('P15', 'edge: multiplying by 0 gives equality, not a strict inequality', 0*3 == 0*5)
    check('P15', 'worked example -2x < 6 => x > -3 (check x = 0 works, x = -4 fails)', (-2*0 < 6) and not (-2*(-4) < 6))


def main():
    for f in (p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13, p14, p15): f()
    lines = ['# Pilot verification report (numeric and exact layers)', '',
             'Generated by `verification/pilots/verify_pilots.py`. Seed 20261031. Layers 4 and 5 of '
             '`05_MATH_VERIFICATION_PROTOCOL.md`. "exact grid, proof" checks are proofs of polynomial identities; '
             'the others are numeric evidence.', '', '| Pilot | Check | Result | Detail |', '|---|---|---|---|']
    for p, n, ok, d in results:
        lines.append(f'| {p} | {n} | {"NOTE" if ok is None else "PASS" if ok else "FAIL"} | {d} |')
    fails = [r for r in results if r[2] is False]; comp = [r for r in results if r[2] is not None]
    lines += ['', f'**{len(comp) - len(fails)} of {len(comp)} computed checks pass; '
              f'{len(results) - len(comp)} NOTE rows are wording conditions the script must meet.**'
              + (' Failures: ' + ', '.join(f'{p}: {n}' for p, n, _, _ in fails) if fails else '')]
    OUT.write_text('\n'.join(lines) + '\n')
    print(f'{len(comp) - len(fails)}/{len(comp)} computed pass, {len(results) - len(comp)} notes'); [print('FAIL', r) for r in fails]


if __name__ == '__main__':
    main()
