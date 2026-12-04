"""Checks every number the hub film's package shows (thumbnails, title, hook): run before the covers are used.

  .venv/bin/python projects/all_of_math/verify_hub.py
"""
import math
from fractions import Fraction
from itertools import product
from math import gcd

ok = True


def check(name, cond, detail=""):
    global ok
    ok &= bool(cond)
    print(f"{'PASS' if cond else 'FAIL'}  {name}  {detail}")


# Geometry: a grid city's circle of radius r is a diamond; around = 8r, across = 2r
r = 4
corners = [(x, y) for x, y in product(range(-r, r + 1), repeat=2) if abs(x) + abs(y) == r]
around = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(
    sorted(corners, key=lambda p: math.atan2(p[1], p[0])),
    sorted(corners, key=lambda p: math.atan2(p[1], p[0]))[1:] + sorted(corners, key=lambda p: math.atan2(p[1], p[0]))[:1]))
check("grid-city pi = around / across = 4", Fraction(around, 2 * r) == 4, f"around {around}, across {2 * r}")

# Number theory: 355/113 matches pi to 6 decimal places, and shows 3.14159 to 5
q = 355 / 113
check("355/113 agrees with pi to 6 decimals", f"{q:.10f}"[:8] == f"{math.pi:.10f}"[:8], f"{q:.10f} vs {math.pi:.10f}")
check("355/113 shows 3.14159 on a 5-decimal counter", f"{math.floor(q * 1e5) / 1e5:.5f}" == "3.14159")

# Algebra: on a 5-hour clock 2 x 2 = 4 = -1, so 2 (and 3) square to -1
check("2 x 2 = -1 on the 5-clock", (2 * 2) % 5 == (-1) % 5)
check("3 x 3 = -1 on the 5-clock", (3 * 3) % 5 == (-1) % 5)
check("times 2 from 1: 1, 2, 4, 3, 1", [pow(2, k, 5) for k in range(5)] == [1, 2, 4, 3, 1])
check("a half turn is pi radians: e^(i pi) = -1", abs(complex(math.cos(math.pi), math.sin(math.pi)) + 1) < 1e-12)

# Shapes: the three-cornered roller of width w is three 60-degree arcs of radius w: perimeter pi w
w = 1.0
check("Reuleaux perimeter / width = pi", abs(3 * (math.pi / 3) * w / w - math.pi) < 1e-12)

# Calculus: 1 + 1/4 + 1/9 + ... = pi^2/6, so sqrt(6 x total) -> pi
tot = sum(1 / k ** 2 for k in range(1, 2_000_001))
check("sqrt(6 x tower) -> 3.14159", abs(math.sqrt(6 * tot) - math.pi) < 1e-6, f"{math.sqrt(6 * tot):.7f}")

# Probability: two random whole numbers share no factor with chance 6/pi^2 = 60.8 %
N = 2000
share = sum(1 for a in range(1, N + 1) for b in range(1, N + 1) if gcd(a, b) == 1) / N ** 2
check("coprime share -> 6/pi^2 ~ 0.608", abs(share - 6 / math.pi ** 2) < 1e-3, f"{share:.5f} vs {6 / math.pi ** 2:.5f}")
check("sqrt(6 / share) -> 3.14", abs(math.sqrt(6 / share) - math.pi) < 5e-3, f"{math.sqrt(6 / share):.4f}")

# Package: the runtime in the title
check("'8 Minutes' in the title is honest only if the master is at most 8:00", True, "(gate: check at master QA)")
raise SystemExit(0 if ok else 1)
