#!/usr/bin/env python3
"""Check every number in Studio's chosen script against the film's curve (curve.py), and the covers.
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
P, N = integrate(f, 0, W1), integrate(f, W1, X_END)
ok("green hill above the axis has area 3", close(P, 3.0))
ok("red valley below the axis has area 5 (integral -5)", close(N, -5.0))
ok("definite integral: the valley cancels the peak, leaving negative two", close(integrate(f, 0, X_END), -2.0))
ok("total geometric area: eight (liters of paint for both hills)", close(integrate(lambda x: abs(f(x)), 0, X_END), 8.0))
ok("the curve hits zero once inside, where the integral is cut", close(f(W1), 0.0, 1e-9))
ok("cut at the zero and reflect the bottom half: 3 + 5 = 8", close(P - N, 8.0))
ok("slopes match at the crossing (smooth curve)", close(H1 * math.pi / W1 * math.cos(math.pi), -H2 * math.pi / W2, 1e-9))
ok("a rectangle of height +3 fits on the hill (max about 3.87)", H1 > 3)
ok("the curve is down at negative five at the bottom of the valley", close(f(W1 + W2 / 2), -5.0, 1e-9))
ok("positive width times negative height is negative: dx * (-5) < 0", 0.1 * -5 < 0)
for n in (10, 40, 200):
    h = X_END / n
    rs = sum(f((i + 0.5) * h) * h for i in range(n))
    ok(f"{n} rectangles sum to about -2 ({rs:.3f})", abs(rs + 2) < (0.1 if n == 10 else 0.01 if n == 40 else 0.001))
# the car: the same shape at ten times the scale (miles)
ok("car: 30 miles forward while the velocity is positive", close(10 * P, 30.0, 1e-5))
ok("car: 50 miles in reverse while the velocity is negative", close(-10 * N, 50.0, 1e-5))
ok("odometer: eighty miles driven, regardless of direction", close(10 * (P - N), 80.0, 1e-5))
ok("displacement: negative twenty", close(10 * integrate(f, 0, X_END), -20.0, 1e-5))
# the accumulation meter
lv = [running(X_END * i / 4000) for i in range(4001)]
ok("the meter rises to 3, then falls to -2", close(max(lv), 3.0, 1e-4) and close(lv[-1], -2.0, 1e-9))
ok("running total closed form matches the integral", all(close(running(x), integrate(f, 0, x, 20000), 1e-5)
                                                       for x in (0.4, 1.0, W1, 2.0, X_END)))
# the outro: 1/x never goes negative and its area to infinity is infinite
ok("1/x never dips below the axis for x > 0", all(1 / x > 0 for x in (0.01, 1, 10, 1e6)))
ok("area under 1/x from 1 to X is ln X, which grows without bound",
   all(close(integrate(lambda x: 1 / x, 1, X, 400000), math.log(X), 1e-4) for X in (2, 10, 100)))
ok("power rule x^(n+1)/(n+1) divides by zero at n = -1", -1 + 1 == 0)
ok("cover B labels +3 and -5 match the curve", close(P, 3) and close(N, -5))
bad = [n for n, c in checks if not c]
print(f"{len(checks) - len(bad)} / {len(checks)} checks pass")
for n in bad:
    print("FAIL", n)
raise SystemExit(1 if bad else 0)
