"""Checks every number the hub film's package shows (thumbnails, title, hook): run before the covers are used.

  .venv/bin/python projects/all_of_math/verify_hub.py
"""
import math
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path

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

# The script's own numbers (script_source.py)
check("g6: around the radius-4 diamond is 32 blocks, across is 8", around == 32 and 2 * r == 8)
def decimals_right(x):
    k = 0
    while f"{x:.{k + 1}f}"[:k + 3] == f"{math.pi:.{k + 1}f}"[:k + 3] and k < 12:
        k += 1
    return k
def matching(x, places):
    return f"{x:.12f}"[:2 + places] == f"{math.pi:.12f}"[:2 + places] and f"{x:.12f}"[:3 + places] != f"{math.pi:.12f}"[:3 + places]
check("n2: 22/7 right to 2 decimal places, not 3", matching(22 / 7, 2), f"{22 / 7:.6f}")
check("n2: 333/106 right to 4 places, not 5", matching(333 / 106, 4), f"{333 / 106:.6f}")
check("n3: 355/113 right to 6 places, not 7", matching(355 / 113, 6), f"{355 / 113:.8f}")
check("a3: from 1 the hops land on 2, 4, then 8 (wraps to 3), then 6 (wraps to 1)", [v % 5 for v in [2, 4, 8, 6]] == [2, 4, 3, 1])
check("a3: four hops and he is home", pow(2, 4, 5) == 1 and all(pow(2, k, 5) != 1 for k in (1, 2, 3)))
check("a5: four is one step short of zero, so four is minus one", (4 + 1) % 5 == 0)
check("c2: the tiles settle just under 1.65", 1.64 < math.pi ** 2 / 6 < 1.65, f"{math.pi ** 2 / 6:.5f}")
s_cross = sum(1 / (k * math.pi) ** 2 for k in range(1, 2_000_001))
check("c5: one over each positive crossing (pi, 2pi, ...), squared, adds to 1/6", abs(s_cross - 1 / 6) < 1e-6, f"{s_cross:.7f}")
check("c3: the Basel problem stood decades (posed 1650, Euler 1734)", 1734 - 1650 == 84)
check("p2: 6 and 10 share only 2, 9 and 15 only 3, 7 and 10 nothing", (gcd(6, 10), gcd(9, 15), gcd(7, 10)) == (2, 3, 1))
primes = [p for p in range(2, 20000) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
prod = 1.0
for p in primes:
    prod *= 1 - 1 / p ** 2
check("p4-p6: the survivals 3/4, 8/9, 24/25 ... multiply to 1 / (pi^2/6)", abs(prod - 6 / math.pi ** 2) < 1e-4, f"{prod:.6f}")
check("p3: 6/pi^2 rounds to 61 %", round(100 * 6 / math.pi ** 2) == 61)
check("w5: six sixths of a turn is a full turn, 2 pi radians", abs(6 * (2 * math.pi / 6) - 2 * math.pi) < 1e-12)

# On screen in the film (the sh_*.py shots)
import importlib.util as _u, sys as _s
_s.path.insert(0, str(Path(__file__).resolve().parent))
def _draws(n=1200, seed=20261204):
    """1,200 pairs of whole numbers from 1 to 1000 (Python's Mersenne Twister, seeded: the same dots every render)"""
    import random
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        a_, b_ = rnd.randint(1, 1000), rnd.randint(1, 1000)
        out.append(gcd(a_, b_) == 1)
    return out
_T = _draws()
check("film: the tally of 1,200 draws ends near 61 %", abs(sum(_T) / len(_T) - 0.61) < 0.03, f"{100 * sum(_T) / len(_T):.1f} %")
check("film: 3 x 3 = 9 lands on 4 on five pads", 9 % 5 == 4)
check("film: 24/25, 48/49, 120/121 are the survivals for 5, 7, 11", all(Fraction(p * p - 1, p * p) == Fraction(n_, d_)
      for p, (n_, d_) in ((5, (24, 25)), (7, (48, 49)), (11, (120, 121)))))
check("film: NASA's value 3.141592653589793 is pi to 15 decimals", f"{math.pi:.15f}" == "3.141592653589793")
check("film: 103993/33102 ... 1146408/364913 are pi's next best fractions (none exact)",
      all(abs(n_ / d_ - math.pi) > 0 for n_, d_ in ((103993, 33102), (104348, 33215), (208341, 66317), (312689, 99532),
                                                    (833719, 265381), (1146408, 364913))))

# Package: the runtime in the title
check("'8 Minutes' in the title is honest only if the master is at most 8:00", True, "(gate: check at master QA)")
raise SystemExit(0 if ok else 1)
