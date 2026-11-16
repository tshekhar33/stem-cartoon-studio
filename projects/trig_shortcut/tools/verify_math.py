#!/usr/bin/env python3
"""Check every mathematical claim and number in the trig shortcut script (script_source.py), the storyboard and the
cover. Run: python3 projects/trig_shortcut/tools/verify_math.py"""
from math import sin, cos, tan, radians, sqrt, atan2, degrees, isclose, hypot

checks = []


def ok(name, cond):
    checks.append((name, bool(cond)))


D = radians
ANG = [0, 30, 45, 60, 90]

# hook: the one line
for n, a in enumerate(ANG):
    ok(f"sin {a} = root {n} / 2", isclose(sin(D(a)), sqrt(n) / 2, abs_tol=1e-12))
    ok(f"cos {a} = root {4 - n} / 2 (the line read backwards)", isclose(cos(D(a)), sqrt(4 - n) / 2, abs_tol=1e-12))
ok("angle steps are 30, 15, 15, 30", [b - a for a, b in zip(ANG, ANG[1:])] == [30, 15, 15, 30])
ok("simplified sines are 0, 1/2, root2/2, root3/2, 1",
   all(isclose(sin(D(a)), v, abs_tol=1e-12) for a, v in zip(ANG, [0, .5, sqrt(2) / 2, sqrt(3) / 2, 1])))

# chapter 1: shadows
for a in range(0, 360, 5):
    ok(f"cos^2 + sin^2 = 1 at {a}", isclose(cos(D(a)) ** 2 + sin(D(a)) ** 2, 1))
ok("150 mirrors 30 across the vertical axis: same sine", isclose(sin(D(150)), sin(D(30))))
ok("150: cosine is the negative of cos 30", isclose(cos(D(150)), -cos(D(30))))
for q, (sx, sy) in {1: (1, 1), 2: (-1, 1), 3: (-1, -1), 4: (1, -1)}.items():
    a = 90 * (q - 1) + 37
    ok(f"quadrant {q}: signs of (cos, sin) are the shadow sides {(sx, sy)}",
       (cos(D(a)) > 0) == (sx > 0) and (sin(D(a)) > 0) == (sy > 0))

# chapter 2: hexagon with corners at -30, 30, 90, ...
P = lambda a: (cos(D(a)), sin(D(a)))
lo, hi = P(-30), P(30)
ok("isosceles triangle with sides 1, 1 and a 60-degree corner has third side 1",
   isclose(sqrt(1 + 1 - 2 * cos(D(60))), 1))
ok("the side from the -30 corner to the 30 corner has length 1", isclose(hypot(hi[0] - lo[0], hi[1] - lo[1]), 1))
ok("that side is upright", isclose(hi[0], lo[0]))
ok("the floor cuts it in half (midpoint height 0)", isclose((hi[1] + lo[1]) / 2, 0, abs_tol=1e-12))
ok("so the 30-degree corner has height 1/2", isclose(hi[1], 0.5))
ok("Pythagoras: floor shadow root(1 - 1/4) = root3/2 = cos 30", isclose(sqrt(1 - .25), cos(D(30))))
ok("flip across the 45-degree line swaps the shadows: (cos30, sin30) -> (cos60, sin60)",
   isclose(cos(D(60)), sin(D(30))) and isclose(sin(D(60)), cos(D(30))))
ok("45: shadows equal, 2 x^2 = 1, x = root2/2", isclose(cos(D(45)), sin(D(45))) and isclose(2 * cos(D(45)) ** 2, 1)
   and isclose(cos(D(45)), sqrt(2) / 2))

# chapter 3: tangent
for a in (10, 30, 45, 60, 80):
    c, s = cos(D(a)), sin(D(a))
    ok(f"{a}: the radius extended meets the wall x=1 at height tan (similar triangles: tan/1 = sin/cos)",
       isclose(s / c, tan(D(a))))
for n, a in enumerate(ANG[:-1]):
    ok(f"tan {a} = root {n} / root {4 - n}", isclose(tan(D(a)), sqrt(n) / sqrt(4 - n), abs_tol=1e-12))
ok("tan row is 0, 1/root3, 1, root3", all(isclose(tan(D(a)), v, abs_tol=1e-12)
                                       for a, v in zip(ANG[:-1], [0, 1 / sqrt(3), 1, sqrt(3)])))
ok("at 90 the line gives root4 / root0 (cos 90 = 0)", isclose(cos(D(90)), 0, abs_tol=1e-12))
ok("tan 89 is about 57", round(tan(D(89))) == 57)
ok("tan 89.9 is about 573", round(tan(D(89.9))) == 573)
ok("tan 91 is about -57: the line through the centre meets the wall below the floor", round(tan(D(91))) == -57)

# chapter 4: the counting
ok("sin^2 at the five angles are 0, 1/4, 1/2, 3/4, 1", all(isclose(sin(D(a)) ** 2, n / 4, abs_tol=1e-12)
                                                         for n, a in enumerate(ANG)))
dbl = [2 * a for a in ANG]
ok("doubled angles are 0, 60, 90, 120, 180", dbl == [0, 60, 90, 120, 180])
sh = [cos(D(a)) for a in dbl]
ok("their floor shadows are 1, 1/2, 0, -1/2, -1", all(isclose(x, v, abs_tol=1e-12) for x, v in zip(sh, [1, .5, 0, -.5, -1])))
ok("four equal steps of 1/2 across the diameter", all(isclose(a - b, .5) for a, b in zip(sh, sh[1:])))
ok("the 1/2 step is the hexagon corner: cos 60 = 1/2", isclose(cos(D(60)), .5))
for a in (10, 30, 45, 60, 75):
    Px, Py = cos(D(2 * a)), sin(D(2 * a))
    ok(f"{a}: from the far end (-1, 0) the doubled point is seen at {a} degrees", isclose(degrees(atan2(Py, Px + 1)), a))
    ok(f"{a}: Thales right angle at the doubled point", isclose((Px + 1) * (Px - 1) + Py * Py, 0, abs_tol=1e-12))
    ok(f"{a}: chord from the near end (1, 0) is 2 sin", isclose(hypot(Px - 1, Py), 2 * sin(D(a))))
    ok(f"{a}: its floor shadow 1 - cos 2a is 2 sin * sin", isclose(1 - Px, 2 * sin(D(a)) ** 2))
    ok(f"{a}: double-angle formula cos 2a = 1 - 2 sin^2 a", isclose(cos(D(2 * a)), 1 - 2 * sin(D(a)) ** 2, abs_tol=1e-12))
gaps = [1 - x for x in sh]
ok("gaps from the near end are 0, 1/2, 1, 3/2, 2", all(isclose(g, v, abs_tol=1e-12) for g, v in zip(gaps, [0, .5, 1, 1.5, 2])))
ok("halving the gaps gives the squared sines", all(isclose(g / 2, sin(D(a)) ** 2, abs_tol=1e-12) for g, a in zip(gaps, ANG)))

# close: hyperbola
from math import cosh, sinh
for a in (0.3, 1.0, 2.0):
    ok(f"(cosh {a}, sinh {a}) lies on x^2 - y^2 = 1", isclose(cosh(a) ** 2 - sinh(a) ** 2, 1))

# cover table (covers.py prints these cells)
from fractions import Fraction
COVER = {"sin": ["0", "1/2", "√2/2", "√3/2", "1"], "cos": ["1", "√3/2", "√2/2", "1/2", "0"],
         "tan": ["0", "√3/3", "1", "√3", "undefined"]}
val = {"0": 0, "1": 1, "1/2": .5, "√2/2": sqrt(2) / 2, "√3/2": sqrt(3) / 2, "√3/3": sqrt(3) / 3, "√3": sqrt(3)}
for f, fn in (("sin", sin), ("cos", cos), ("tan", tan)):
    for a, cell in zip(ANG, COVER[f]):
        if cell == "undefined":
            ok(f"cover: tan 90 undefined", isclose(cos(D(90)), 0, abs_tol=1e-12))
        else:
            ok(f"cover: {f} {a} = {cell}", isclose(fn(D(a)), val[cell], abs_tol=1e-12))

bad = [n for n, c in checks if not c]
print(f"{len(checks) - len(bad)} / {len(checks)} checks pass")
for n in bad:
    print("FAIL", n)
raise SystemExit(1 if bad else 0)
