"""Check every number the Koch snowflake script says, by building the real polygon.

Run: python3 analysis/verify_math.py
"""
from fractions import Fraction as F
import math
import numpy as np


def koch_step(pts):
    out = []
    n = len(pts)
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        d = (b - a) / 3
        p, q = a + d, a + 2 * d
        # outward bump: polygon is counter-clockwise, so outward is to the right of a->b
        rot = np.array([[0.5, math.sqrt(3) / 2], [-math.sqrt(3) / 2, 0.5]])  # -60 deg
        tip = p + rot @ d
        out += [a, p, tip, q]
    return out


def area(pts):
    x = np.array([p[0] for p in pts]); y = np.array([p[1] for p in pts])
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def perim(pts):
    return sum(np.linalg.norm(pts[(i + 1) % len(pts)] - pts[i]) for i in range(len(pts)))


s = 1.0
tri = [np.array([0.0, 0.0]), np.array([s, 0.0]), np.array([s / 2, s * math.sqrt(3) / 2])]  # CCW
A0 = math.sqrt(3) / 4 * s * s
c = sum(tri) / 3
R = s / math.sqrt(3)

print("step  sides      perimeter/P0     exact (4/3)^n    area/A0      exact formula    max dist/R  in hexagon")
pts = tri
prev = A0
for n in range(0, 8):
    if n:
        pts = koch_step(pts)
    a = area(pts)
    exact_area = 1 + sum(F(1, 3) * F(4, 9) ** (k - 1) for k in range(1, n + 1))
    dmax = max(np.linalg.norm(p - c) for p in pts) / R
    # hexagon: 3 triangle corners + 3 step-1 tips, circumradius R, flat sides; point inside if
    # its projection on each of the 6 apothem directions <= apothem
    apo = R * math.cos(math.pi / 6)
    dirs = [np.array([math.cos(t), math.sin(t)]) for t in (np.arange(6) * math.pi / 3 + math.pi / 6 + math.atan2(*(tri[0] - c)[::-1]) - math.pi / 6 + math.pi / 6)]
    inside = all(max(np.dot(p - c, u) for u in dirs) <= apo + 1e-12 for p in pts)
    print(f"{n:>4} {len(pts):>6} {perim(pts) / (3 * s):>14.6f} {float(F(4, 3) ** n):>14.6f} "
          f"{a / A0:>12.8f} {float(exact_area):>14.8f} {dmax:>10.6f}  {inside}")
    assert abs(perim(pts) / (3 * s) - (4 / 3) ** n) < 1e-9
    assert abs(a / A0 - float(exact_area)) < 1e-9
    assert a > prev - 1e-15 or n == 0
    prev = a

print()
print("added area per round (fraction of A0): ",
      [str(F(1, 3) * F(4, 9) ** (k - 1)) for k in range(1, 5)])
print("each round / previous round:", F(4, 27) / F(1, 3), F(16, 243) / F(4, 27))
tot = 1 + F(1, 3) / (1 - F(4, 9))
print("limit area / A0 =", tot, "=", float(tot))
print("hexagon area / A0 =", (3 * math.sqrt(3) / 2 * R * R) / A0)
print("share of hexagon filled by the snowflake:", float(tot) / 2)
print()
print("perimeter numbers for a 1 cm triangle side (P = 3 * (4/3)^n cm):")
for n in (1, 2, 3, 5, 10, 20, 50, 100):
    print(f"  step {n:>3}: {3 * (4 / 3) ** n:,.3f} cm   piece length {1 / 3 ** n:.3e} cm   pieces {3 * 4 ** n:,}")
for name, cm in (("1 metre", 100), ("1 km", 1e5), ("Earth's equator 40,075 km", 4.0075e9),
                 ("Earth-Moon 384,400 km", 3.844e10)):
    n = math.ceil(math.log(cm / 3) / math.log(4 / 3))
    print(f"  passes {name} at step {n} ({3 * (4 / 3) ** n:.4g} cm; step {n - 1}: {3 * (4 / 3) ** (n - 1):.4g} cm)")
print("  step where pieces < 0.01 nm (1e-9 cm):", math.ceil(math.log(1e9) / math.log(3)))
print("  step where pieces < 0.1 nm (1e-8 cm):", math.ceil(math.log(1e8) / math.log(3)))
print("  1/3^20 cm =", 1 / 3 ** 20, "cm =", 1 / 3 ** 20 * 1e7, "nm")
print()
print("area after k rounds as % of the limit:")
for k in range(0, 8):
    a = 1 + sum(F(1, 3) * F(4, 9) ** (j - 1) for j in range(1, k + 1))
    print(f"  {k}: {float(a):.6f} A0 = {float(a / tot) * 100:.3f}% of final; still missing {float(tot - a):.6f} A0")
print("fractal dimension log4/log3 =", math.log(4) / math.log(3))
print("halving walk: 1/2+1/4+...(20 terms) =", sum(0.5 ** k for k in range(1, 21)))

def cross2(u, v):
    return u[0] * v[1] - u[1] * v[0]


# independent hexagon test: convex hull of 3 corners + 3 step-1 tips, CCW cross-product test
step1 = koch_step(tri)
hexv = [step1[i] for i in range(12) if i % 4 in (0, 2)]  # corners a and tips, in order
hexv = sorted(hexv, key=lambda p: math.atan2(*(p - c)[::-1]))
pts = tri
for _ in range(6):
    pts = koch_step(pts)
ok = all(all(cross2(hexv[(i + 1) % 6] - hexv[i], p - hexv[i]) >= -1e-12 for i in range(6)) for p in pts)
far = c + 1.01 * (hexv[0] + hexv[1] - 2 * c) / 2  # just outside a hexagon side midpoint
print("step-6 snowflake inside the hexagon:", ok, "| control point outside:",
      not all(cross2(hexv[(i + 1) % 6] - hexv[i], far - hexv[i]) >= 0 for i in range(6)))
w = [np.dot(p - c, (hexv[0] + hexv[1] - 2 * c) / np.linalg.norm(hexv[0] + hexv[1] - 2 * c)) for p in pts]
print("width across hexagon flats (triangle side = 1):", max(w) - min(w), "| tip to tip:", 2 * R)
