#!/usr/bin/env python3
"""Check every number and claim in the signed-area script, storyboard and covers.
Run: python3 projects/signed_area/tools/verify_math.py"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from curve import f, running, W1, W2, H1, H2, X_END   # noqa: E402

checks = []


def ok(name, cond):
    checks.append((name, bool(cond)))


def integrate(g, a, b, n=200000):
    h = (b - a) / n
    return h * sum(g(a + (i + 0.5) * h) for i in range(n))


close = lambda a, b, tol=1e-6: abs(a - b) <= tol

A_pos = integrate(f, 0, W1)
A_neg = integrate(f, W1, X_END)
ok("hump area above the axis is 5", close(A_pos, 5.0))
ok("dip area below the axis is 8 (integral -8)", close(A_neg, -8.0))
ok("integral over the whole curve is -3", close(integrate(f, 0, X_END), -3.0))
ok("area between curve and axis is 13 (integral of |f|)", close(integrate(lambda x: abs(f(x)), 0, X_END), 13.0))
ok("thirteen is 5 + 8", 5 + 8 == 13)
ok("minus three is 5 - 8", 5 - 8 == -3)
ok("f >= 0 on the hump, f <= 0 on the dip", all(f(W1 * i / 100) >= 0 for i in range(101)) and
   all(f(W1 + W2 * i / 100) <= 1e-12 for i in range(101)))
ok("the curve crosses zero once inside, at x = W1", close(f(W1), 0.0, 1e-9))
hl = H1 * math.pi / W1 * math.cos(math.pi)
hr = -H2 * math.pi / W2
ok("slopes match at the crossing (smooth curve)", close(hl, hr, 1e-9))
# strips
for n in (8, 20, 100):
    h = X_END / n
    rs = sum(f((i + 0.5) * h) * h for i in range(n))
    ok(f"{n} midpoint strips sum to about -3 ({rs:.3f})", abs(rs + 3) < (0.2 if n == 8 else 0.05 if n == 20 else 0.003))
ok("a height of 3 occurs on the hump (max about 3.93)", H1 > 3)
ok("a depth of 4 occurs in the dip (min about -4.97)", H2 > 4)
ok("a strip 0.1 wide and 3 high adds 0.3", close(0.1 * 3, 0.3, 1e-12))
ok("a strip 0.1 wide, 4 below the axis, adds -0.4", close(0.1 * -4, -0.4, 1e-12))
# split at the crossing and flip
ok("cut at the crossing, flip, add: 5 + 8 = 13", close(integrate(f, 0, W1) - integrate(f, W1, X_END), 13.0))
# car: velocity f in m/s
ok("car: forward 5 m while velocity is positive", close(A_pos, 5.0))
ok("car: 8 m back while velocity is negative", close(-A_neg, 8.0))
ok("car: odometer 13 m", close(integrate(lambda x: abs(f(x)), 0, X_END), 13.0))
ok("car: ends 3 m behind the start (displacement -3)", close(integrate(f, 0, X_END), -3.0))
# tank: rate f in litres per second
xs = [X_END * i / 2000 for i in range(2001)]
lv = [running(x) for x in xs]
ok("running total closed form matches the integral", all(close(running(x), integrate(f, 0, x, 20000), 1e-5)
                                                       for x in (0.5, 1.7, 2.0, 3.1, X_END)))
ok("level rises to 5", close(max(lv), 5.0, 1e-4) and close(running(W1), 5.0, 1e-12))
ok("level peaks where the curve crosses zero", close(xs[lv.index(max(lv))], W1, X_END / 2000 + 1e-9))
ok("level ends at -3", close(lv[-1], -3.0, 1e-9))
ok("if the dip held 5: the level ends where it began", close(5 - 5, 0))
ok("... though 10 litres moved through the pipe", 5 + 5 == 10)
# 1/x and the power rule
for n in (-3, -2, -0.5, 0, 1, 2, 5):
    a, b = 1.0, 2.0
    ok(f"power rule for x^{n} on [1,2]", close(integrate(lambda x: x ** n, a, b), (b ** (n + 1) - a ** (n + 1)) / (n + 1)))
ok("power rule at n = -1 divides by zero (n + 1 = 0)", -1 + 1 == 0)
ok("1/x never dips below the axis for x > 0", all(1 / x > 0 for x in (0.01, 1, 10, 1e6)))
ok("area under 1/x from 1 to 2 exists: ln 2", close(integrate(lambda x: 1 / x, 1, 2), math.log(2)))
# covers
ok("cover B labels +5 and -8 match the curve", close(A_pos, 5) and close(A_neg, -8))
bad = [n for n, c in checks if not c]
print(f"{len(checks) - len(bad)} / {len(checks)} checks pass")
for n in bad:
    print("FAIL", n)
raise SystemExit(1 if bad else 0)
