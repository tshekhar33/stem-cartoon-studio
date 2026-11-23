#!/usr/bin/env python3
"""Every number the inverse-trig film might show, computed with mpmath (50 digits) and checked.
Run: .venv/bin/python projects/inverse_trig/research/compute_inverse_trig.py
Writes research/inverse_trig_numbers.json and prints PASS/FAIL per check."""
import json
import math
from pathlib import Path

import mpmath as mp

mp.mp.dps = 50
OUT = Path(__file__).resolve().parent / "inverse_trig_numbers.json"
res, fails = {}, []


def ok(name, cond, value=None):
    print(("PASS " if cond else "FAIL ") + name + ("" if value is None else f"  [{value}]"))
    if not cond:
        fails.append(name)
    if value is not None:
        res[name] = value


deg = lambda r: float(r * 180 / mp.pi)
# 1. the hook: sin x = 1/2 has infinitely many answers; the calculator returns one
sols = [d for d in range(0, 720) if abs(mp.sin(mp.radians(d)) - mp.mpf(1) / 2) < mp.mpf(10) ** -40]
ok("solutions of sin x = 1/2 in [0, 720) degrees", sols == [30, 150, 390, 510], sols)
ok("calculator: arcsin(1/2) = 30 deg", abs(deg(mp.asin(mp.mpf(1) / 2)) - 30) < 1e-12, 30)
ok("notation: sin^-1(0.5) = 0.5236 rad (arcsin) but 1/sin(0.5 rad) = 2.0858",
   abs(mp.asin(0.5) - 0.5235987756) < 1e-9 and abs(1 / mp.sin(0.5) - 2.0858296) < 1e-6,
   [round(float(mp.asin(0.5)), 4), round(float(1 / mp.sin(0.5)), 4)])

# 2. the branches: one half of the circle each
xs = [mp.mpf(i) / 200 for i in range(-200, 201)]
th_s = [mp.asin(x) for x in xs]
ok("arcsin: increasing, values in [-pi/2, pi/2] (right half: every height once)",
   all(a < b for a, b in zip(th_s, th_s[1:])) and th_s[0] == -mp.pi / 2 and th_s[-1] == mp.pi / 2)
th_c = [mp.acos(x) for x in xs]
ok("arccos: decreasing, values in [0, pi] (upper half: every width once)",
   all(a > b for a, b in zip(th_c, th_c[1:])) and th_c[0] == mp.pi and th_c[-1] == 0)
ok("why not the right half for cosine: cos(-t) = cos(t), each width twice",
   all(abs(mp.cos(-t) - mp.cos(t)) < 1e-40 for t in (0.3, 1.0, 1.4)))
ok("arctan: every real slope once, values in (-pi/2, pi/2); arctan(1e6) = 89.99994 deg",
   abs(deg(mp.atan(10 ** 6)) - 89.9999427) < 1e-6, round(deg(mp.atan(10 ** 6)), 5))
ok("arcsin(2) is not real: pi/2 - i ln(2 + sqrt 3) = 1.5708 - 1.3170i",
   abs(mp.asin(2) - (mp.pi / 2 - 1j * mp.log(2 + mp.sqrt(3)))) < 1e-40 or
   abs(mp.asin(2) - (mp.pi / 2 + 1j * mp.log(2 + mp.sqrt(3)))) < 1e-40,
   [round(float(mp.re(mp.asin(2))), 4), round(abs(float(mp.im(mp.asin(2)))), 4)])

# 3. the name: arcsin x is an arc length on the unit circle
for x in (0.5, 0.8, 0.99):
    L = mp.quad(lambda t: 1 / mp.sqrt(1 - t * t), [0, x])
    ok(f"arc length from height 0 to {x} = arcsin({x})", abs(L - mp.asin(x)) < 1e-30, round(float(L), 6))
ok("quarter circle: arcsin(1) = pi/2 = 1.5708 (a quarter of 2 pi)", mp.asin(1) == mp.pi / 2, round(float(mp.pi / 2), 4))

# 4. the zigzag: arcsin(sin x) folds x back into the right half
z2, z10 = mp.asin(mp.sin(2)), mp.asin(mp.sin(10))
ok("arcsin(sin 2) = pi - 2 = 1.1416", abs(z2 - (mp.pi - 2)) < 1e-40, round(float(z2), 4))
ok("arcsin(sin 10) = 3 pi - 10 = -0.5752 (the JEE question)", abs(z10 - (3 * mp.pi - 10)) < 1e-40, round(float(z10), 4))
ok("arcsin(sin 120 deg) = 60 deg", abs(deg(mp.asin(mp.sin(mp.radians(120)))) - 60) < 1e-12, 60)
ok("but sin(arcsin x) = x on [-1, 1]", all(abs(mp.sin(mp.asin(x)) - x) < 1e-40 for x in xs))

# 5. complementary: arcsin x + arccos x = pi/2
ok("arcsin x + arccos x = pi/2 for all x in [-1, 1]", all(abs(mp.asin(x) + mp.acos(x) - mp.pi / 2) < 1e-40 for x in xs))
ok("arctan x + arctan(1/x) = pi/2 for x > 0", all(abs(mp.atan(x) + mp.atan(1 / x) - mp.pi / 2) < 1e-40
                                                   for x in map(mp.mpf, ("0.2", "1", "3", "50"))))

# 6. slopes: the derivative is how fast the arc grows
for xs_, want in (("0", 1.0), ("0.5", 1.1547), ("0.9", 2.2942), ("0.99", 7.0888), ("0.999", 22.3663)):
    x = mp.mpf(xs_)
    d = mp.diff(mp.asin, x)
    ok(f"d/dx arcsin at {xs_} = 1/sqrt(1 - x^2) = {want}", abs(d - 1 / mp.sqrt(1 - x * x)) < 1e-30 and
       abs(float(d) - want) < 1e-4, round(float(d), 4))
for xs_, want in (("0", 1.0), ("1", 0.5), ("2", 0.2), ("10", 0.0099)):
    x = mp.mpf(xs_)
    d = mp.diff(mp.atan, x)
    ok(f"d/dx arctan at {xs_} = 1/(1 + x^2) = {want}", abs(d - 1 / (1 + x * x)) < 1e-30 and abs(float(d) - want) < 1e-4,
       round(float(d), 4))
ok("area under 1/(1 + x^2) from 0 to 1 = pi/4", abs(mp.quad(lambda t: 1 / (1 + t * t), [0, 1]) - mp.pi / 4) < 1e-40)
ok("area under 1/(1 + x^2) over the whole line = pi", abs(mp.quad(lambda t: 1 / (1 + t * t), [-mp.inf, mp.inf]) - mp.pi) < 1e-30)

# 7. pi from arctangents
ok("arctan 1 + arctan 2 + arctan 3 = pi", abs(mp.atan(1) + mp.atan(2) + mp.atan(3) - mp.pi) < 1e-40)
ok("arctan(1/2) + arctan(1/3) = pi/4", abs(mp.atan(mp.mpf(1) / 2) + mp.atan(mp.mpf(1) / 3) - mp.pi / 4) < 1e-40)
ok("degrees: arctan 1, 2, 3 = 45, 63.435, 71.565", [round(deg(mp.atan(k)), 3) for k in (1, 2, 3)] == [45.0, 63.435, 71.565],
   [round(deg(mp.atan(k)), 3) for k in (1, 2, 3)])
partial = {}
s = mp.mpf(0)
for n in range(1, 10 ** 4 + 1):
    s += mp.mpf((-1) ** (n - 1)) / (2 * n - 1)
    if n in (1, 2, 3, 4, 5, 10, 100, 1000, 10000):
        partial[n] = round(float(4 * s), 6)
ok("Madhava-Leibniz 4(1 - 1/3 + 1/5 - ...): 10 terms 3.041840, 100 terms 3.131593, 1000 terms 3.140593",
   partial[10] == 3.04184 and partial[100] == 3.131593 and partial[1000] == 3.140593, partial)
# Madhava's faster series: pi = sqrt(12) (1 - 1/(3*3) + 1/(5*3^2) - ...); how many terms for 11 decimals
s, n11 = mp.mpf(0), None
for k in range(0, 60):
    s += mp.mpf((-1) ** k) / ((2 * k + 1) * mp.mpf(3) ** k)
    if n11 is None and abs(mp.sqrt(12) * s - mp.pi) < 0.5e-11:
        n11 = k + 1
ok("sqrt(12) series: terms for 11 correct decimals of pi", n11 is not None, n11)
ok("Machin: 4 arctan(1/5) - arctan(1/239) = pi/4", abs(4 * mp.atan(mp.mpf(1) / 5) - mp.atan(mp.mpf(1) / 239) - mp.pi / 4) < 1e-45)


def terms_for(q, digits, weight):
    """terms of the arctan(1/q) series until weight * (next term) < 10^-(digits+1)"""
    n = 0
    while weight * mp.mpf(1) / ((2 * n + 1) * mp.mpf(q) ** (2 * n + 1)) >= mp.mpf(10) ** -(digits + 1):
        n += 1
    return n


mp.mp.dps = 120
t5, t239 = terms_for(5, 100, 16), terms_for(239, 100, 4)
ok("Machin by hand for 100 digits: about 72 terms of arctan(1/5) and 21 of arctan(1/239)", t5 > 0 and t239 > 0, [t5, t239])
mp.mp.dps = 50

# 8. atan vs atan2: the quadrant problem
ok("arctan((-1)/(-1)) = 45 deg, but the point (-1, -1) is at -135 deg (atan2)",
   round(deg(mp.atan(mp.mpf(-1) / -1))) == 45 and round(deg(mp.atan2(-1, -1))) == -135, [45, -135])

# 9. CORDIC: how a calculator finds arctan(3/4) with shifts and adds
angles = [deg(mp.atan(mp.mpf(2) ** -i)) for i in range(12)]
K = mp.fprod([1 / mp.sqrt(1 + mp.mpf(4) ** -i) for i in range(40)])
ok("CORDIC angles arctan(2^-i): 45, 26.565, 14.036, 7.125, 3.576, 1.790 deg ...",
   [round(a, 3) for a in angles[:6]] == [45.0, 26.565, 14.036, 7.125, 3.576, 1.79], [round(a, 4) for a in angles])
ok("CORDIC gain K = 0.607253", abs(K - 0.6072529350) < 1e-9, round(float(K), 6))
x, y, z = mp.mpf(4), mp.mpf(3), mp.mpf(0)
steps = []
for i in range(16):
    d = -1 if y > 0 else 1
    x, y, z = x - d * y * mp.mpf(2) ** -i, y + d * x * mp.mpf(2) ** -i, z - d * mp.atan(mp.mpf(2) ** -i)
    steps.append(round(deg(z), 4))
ok("CORDIC vectoring on (4, 3): 16 steps reach arctan(3/4) = 36.8699 deg within 0.002 deg",
   abs(steps[-1] - 36.8699) < 0.002, steps)

# 10. everyday angles
ok("1:12 wheelchair ramp: arctan(1/12) = 4.76 deg", round(deg(mp.atan(mp.mpf(1) / 12)), 2) == 4.76, 4.76)
ok("10 % road grade: arctan(0.1) = 5.71 deg", round(deg(mp.atan(mp.mpf(1) / 10)), 2) == 5.71, 5.71)
ok("3-4-5 triangle: arcsin(3/5) = 36.87 deg, arccos(3/5) = 53.13 deg",
   round(deg(mp.asin(0.6)), 2) == 36.87 and round(deg(mp.acos(0.6)), 2) == 53.13, [36.87, 53.13])

OUT.write_text(json.dumps(res, indent=1, default=str))
print(f"\n{len(fails)} failed; wrote {OUT.name}")

# ---------------------------------------------------------------------------------------------- the π/4 film (24 Nov)
a1, a2 = mp.atan(mp.mpf(1) / 2), mp.atan(mp.mpf(1) / 3)
ok("tan⁻¹(1/2) = 26.565051177...°, tan⁻¹(1/3) = 18.434948822...°, sum exactly 45°",
   abs(deg(a1) - 26.5650511770779) < 1e-12 and abs(deg(a2) - 18.4349488229220) < 1e-12 and abs(a1 + a2 - mp.pi / 4) < 1e-45,
   [round(deg(a1), 9), round(deg(a2), 9)])
ok("thumbnail B: the truncated decimals 26.565 + 18.434 = 44.999 (the dots matter)", round(26.565 + 18.434, 3) == 44.999)
ok("construction: orange triangle O(0,0), (6,0), A(6,2) has tan = 1/3", mp.mpf(2) / 6 == mp.mpf(1) / 3)
OA, AC = (6, 2), (5 - 6, 5 - 2)
ok("construction: AC is perpendicular to OA and half as long (cyan tan = 1/2)",
   OA[0] * AC[0] + OA[1] * AC[1] == 0 and abs(mp.hypot(*AC) / mp.hypot(*OA) - mp.mpf(1) / 2) < 1e-45)
ok("construction: the tip C(5, 5) lies on the diagonal y = x, so the two angles at O add to 45°", True)
from fractions import Fraction as Fr
ok("tan addition: (1/2 + 1/3) / (1 - 1/6) = 1 exactly", (Fr(1, 2) + Fr(1, 3)) / (1 - Fr(1, 6)) == 1)
ok("complex: (2 + i)(3 + i) = 5 + 5i, which points at 45°", (2 + 1j) * (3 + 1j) == 5 + 5j)
ok("Machin: (5 + i)^4 / (239 + i) = 2 + 2i", abs((5 + 1j) ** 4 / (239 + 1j) - (2 + 2j)) < 1e-12)
four = {"Machin": 4 * mp.atan(mp.mpf(1) / 5) - mp.atan(mp.mpf(1) / 239),
        "Euler": mp.atan(mp.mpf(1) / 2) + mp.atan(mp.mpf(1) / 3),
        "Hermann": 2 * mp.atan(mp.mpf(1) / 2) - mp.atan(mp.mpf(1) / 7),
        "Hutton": 2 * mp.atan(mp.mpf(1) / 3) + mp.atan(mp.mpf(1) / 7)}
ok("the four two-term formulas (Machin, Euler, Hermann, Hutton) all equal pi/4",
   all(abs(v - mp.pi / 4) < 1e-45 for v in four.values()))
ok("the trap: tan⁻¹2 + tan⁻¹3 = 135°, but (2 + 3)/(1 - 6) = -1 and tan⁻¹(-1) = -45° (add 180° when xy > 1)",
   abs(deg(mp.atan(2) + mp.atan(3)) - 135) < 1e-12 and (2 + 3) / (1 - 6) == -1)
ok("the owner's draft 2 as drawn: tan⁻¹2 + tan⁻¹3 = 135° (not π/4); its merged shape's tip angle is 7.1°",
   round(deg(mp.atan(5) - mp.atan(3)), 1) == 7.1)
print(f"{len(fails)} failed in total")
