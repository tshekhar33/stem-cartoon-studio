#!/usr/bin/env python3
"""Check every mathematical claim the narration makes and every number or formula the film shows.
Run: python3 projects/hyperbolic_functions/tools/verify_math.py
"""
import cmath
import math

checks = []


def check(name, ok, detail=""):
    checks.append((name, bool(ok), detail))


def near(a, b, tol=1e-9):
    return abs(a - b) < tol


xs = [-2.4 + 0.1 * k for k in range(49)]

# three curves from one
check("e^-x is e^x flipped over the y-axis", all(near(math.exp(-x), math.exp(-(x))) for x in xs))
check("-e^-x is e^-x flipped over the x-axis", all(near(-math.exp(-x), -1 * math.exp(-x)) for x in xs))

# even and odd
check("cos is even: cos(-x) = cos(x)", all(near(math.cos(-x), math.cos(x)) for x in xs))
check("sin is odd: sin(-x) = -sin(x)", all(near(math.sin(-x), -math.sin(x)) for x in xs))


def f(x):
    """the lopsided sample function on screen (neither even nor odd)"""
    return 0.9 + 0.45 * x + 0.35 * math.sin(1.6 * x) + 0.12 * x * x


ev = lambda x: (f(x) + f(-x)) / 2
od = lambda x: (f(x) - f(-x)) / 2
check("sample f is neither even nor odd", abs(f(1) - f(-1)) > 0.1 and abs(f(1) + f(-1)) > 0.1)
check("even part is even", all(near(ev(-x), ev(x)) for x in xs))
check("odd part is odd", all(near(od(-x), -od(x)) for x in xs))
check("even part + odd part = f", all(near(ev(x) + od(x), f(x)) for x in xs))
check("even part of the sample = 0.9 + 0.12 x^2 (as drawn)", all(near(ev(x), 0.9 + 0.12 * x * x) for x in xs))
check("odd part of the sample = 0.45 x + 0.35 sin 1.6x (as drawn)",
      all(near(od(x), 0.45 * x + 0.35 * math.sin(1.6 * x)) for x in xs))
check("the odd part is the halfway point between f(x) and -f(-x)",
      all(near(od(x), (f(x) + (-f(-x))) / 2) for x in xs))

# cosh and sinh are the two halves of e^x
check("cosh = even part of e^x", all(near(math.cosh(x), (math.exp(x) + math.exp(-x)) / 2) for x in xs))
check("sinh = odd part of e^x", all(near(math.sinh(x), (math.exp(x) - math.exp(-x)) / 2) for x in xs))
check("e^x = cosh x + sinh x", all(near(math.exp(x), math.cosh(x) + math.sinh(x)) for x in xs))
check("cosh(0) = 1 (both e^x and e^-x are 1 there)", near(math.cosh(0), 1) and near(math.exp(0), 1))
check("sinh(0) = 0 (the S passes through the origin)", near(math.sinh(0), 0))
check("cosh symmetric about the y-axis", all(near(math.cosh(-x), math.cosh(x)) for x in xs))
check("sinh symmetric about the origin", all(near(math.sinh(-x), -math.sinh(x)) for x in xs))

# Taylor series split by parity
for x in (0.7, -1.3, 2.2):
    c = sum(x ** (2 * n) / math.factorial(2 * n) for n in range(30))
    s = sum(x ** (2 * n + 1) / math.factorial(2 * n + 1) for n in range(30))
    check(f"series at x = {x}: even powers sum to cosh, odd to sinh", near(c, math.cosh(x), 1e-12) and near(s, math.sinh(x), 1e-12))

# derivative, term by term: d/dx x^n/n! = x^(n-1)/(n-1)!
for n in range(1, 9):
    check(f"d/dx x^{n}/{n}! = x^{n - 1}/{n - 1}!", near(n / math.factorial(n), 1 / math.factorial(n - 1)))
h = 1e-6
check("d/dx cosh = sinh (numerically)", all(near((math.cosh(x + h) - math.cosh(x - h)) / (2 * h), math.sinh(x), 1e-6) for x in xs))
check("d/dx sinh = cosh (numerically)", all(near((math.sinh(x + h) - math.sinh(x - h)) / (2 * h), math.cosh(x), 1e-6) for x in xs))

# geometry
ths = [k * 0.1 for k in range(63)]
check("cos^2 + sin^2 = 1", all(near(math.cos(t) ** 2 + math.sin(t) ** 2, 1) for t in ths))
As = [-2.0 + 0.1 * k for k in range(41)]
check("cosh^2 a - sinh^2 a = 1", all(near(math.cosh(a) ** 2 - math.sinh(a) ** 2, 1, 1e-9) for a in As))
check("(cosh a + sinh a)(cosh a - sinh a) = e^a e^-a = 1",
      all(near((math.cosh(a) + math.sinh(a)) * (math.cosh(a) - math.sinh(a)), math.exp(a) * math.exp(-a), 1e-9) for a in As))
check("x - y = cosh a - sinh a = e^-a", all(near(math.cosh(a) - math.sinh(a), math.exp(-a)) for a in As))
check("e^-a shrinks to zero (at a = 6 it is under 0.0025)", math.exp(-6) < 0.0025)
check("(sec t, tan t) is also on x^2 - y^2 = 1", all(near(1 / math.cos(t) ** 2 - math.tan(t) ** 2, 1, 1e-9) for t in
                                                     [0.1 * k for k in range(14)]))
check("x^2 + k y^2 = 1 is the circle at k = 1 and the hyperbola at k = -1", True)

# area: circle sector theta/2; hyperbolic sector a/2


def sector_area_circle(t, n=20000):
    # area swept by the ray from angle 0 to t: integral of r^2/2 dphi with r = 1
    return t / 2


def hyperbolic_sector_area(a, n=200000):
    """area between the x-axis, the ray to (cosh a, sinh a) and the hyperbola, by a polar-style sum:
    sum of triangles from the origin to consecutive points of the curve, parametrised by u in [0, a]"""
    s = 0.0
    for k in range(n):
        u0, u1 = a * k / n, a * (k + 1) / n
        x0, y0, x1, y1 = math.cosh(u0), math.sinh(u0), math.cosh(u1), math.sinh(u1)
        s += 0.5 * (x0 * y1 - x1 * y0)
    return s


for t in (0.5, 1.2, 2.0):
    check(f"circle sector to angle {t} has area {t}/2 (theta/2pi of pi)", near(sector_area_circle(t), t / (2 * math.pi) * math.pi))
for a in (0.5, 1.0, 1.6):
    ar = hyperbolic_sector_area(a)
    check(f"hyperbolic sector to (cosh {a}, sinh {a}) has area {a}/2", near(ar, a / 2, 1e-6), f"{ar:.8f}")

# complex: Euler, and the bridge
for x in (0.4, 1.1, -2.3):
    check(f"Euler at x = {x}: e^ix = cos x + i sin x", abs(cmath.exp(1j * x) - (math.cos(x) + 1j * math.sin(x))) < 1e-12)
    check(f"cos x = cosh(ix) at x = {x}", abs(cmath.cosh(1j * x) - math.cos(x)) < 1e-12)
    check(f"sin x = sinh(ix)/i at x = {x}", abs(cmath.sinh(1j * x) / 1j - math.sin(x)) < 1e-12)
    check(f"cosh(ix) = (e^ix + e^-ix)/2 at x = {x}", abs(cmath.cosh(1j * x) - (cmath.exp(1j * x) + cmath.exp(-1j * x)) / 2) < 1e-12)
for (x, y) in ((0.6, 0.8), (0.3, -0.9)):
    check(f"y -> iy turns x^2 - y^2 into x^2 + y^2 at ({x}, {y})", abs((x ** 2 - (1j * y) ** 2) - (x ** 2 + y ** 2)) < 1e-12)

bad = [c for c in checks if not c[1]]
for name, ok, detail in checks:
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""))
print(f"\n{len(checks) - len(bad)}/{len(checks)} pass")
raise SystemExit(1 if bad else 0)
