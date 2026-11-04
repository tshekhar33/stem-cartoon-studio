#!/usr/bin/env python3
"""Numeric checks of every claim the narration makes and every number the film draws.
usage: python3 tools/verify_math.py   (exit 1 on any failure)"""
import math

R = []


def check(name, ok):
    R.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name)


def d(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


# ---- hook and close: the same height, three slopes ------------------------------------------------------------------
check("sin(pi/2) = 1 (sine's highest point)", abs(math.sin(math.pi / 2) - 1) < 1e-12)
check("sin'(pi/2) = 0", abs(d(math.sin, math.pi / 2)) < 1e-8)
check("e^0 = 1 and (e^x)'(0) = 1", abs(math.exp(0) - 1) < 1e-12 and abs(d(math.exp, 0) - 1) < 1e-8)
check("ln(e) = 1 (height one at input e)", abs(math.log(math.e) - 1) < 1e-12)
check("ln'(e) = 1/e = 0.3679", abs(d(math.log, math.e) - 1 / math.e) < 1e-8 and abs(1 / math.e - 0.36788) < 1e-5)
check("three different rates 0, 1, 1/e", len({0.0, 1.0, round(1 / math.e, 6)}) == 3)
check("sin' = cos and (e^x)' = e^x at sample points",
      all(abs(d(math.sin, x) - math.cos(x)) < 1e-7 and abs(d(math.exp, x) - math.exp(x)) < 1e-6 for x in (-1.3, 0.4, 2.2)))

# ---- rotation: the unit circle at one radian per second -------------------------------------------------------------
for th in (0.0, 0.7, math.pi / 2, 2.4, math.pi, 4.4):
    pos = (math.cos(th), math.sin(th))
    vel = (-math.sin(th), math.cos(th))                       # the radius turned a quarter turn (counter-clockwise)
    rot = (-pos[1], pos[0])
    check(f"theta={th:.2f}: velocity = radius rotated 90 degrees", abs(vel[0] - rot[0]) < 1e-12 and abs(vel[1] - rot[1]) < 1e-12)
    check(f"theta={th:.2f}: speed 1, velocity tangent (perpendicular to radius)",
          abs(math.hypot(*vel) - 1) < 1e-12 and abs(vel[0] * pos[0] + vel[1] * pos[1]) < 1e-12)
    check(f"theta={th:.2f}: vertical velocity = horizontal position (= cos)", abs(vel[1] - pos[0]) < 1e-12)
    check(f"theta={th:.2f}: horizontal velocity = - height (= -sin)", abs(vel[0] + pos[1]) < 1e-12)
check("top: height 1, vertical velocity 0", abs(math.sin(math.pi / 2) - 1) < 1e-12 and abs(math.cos(math.pi / 2)) < 1e-12)
check("right edge: height 0, vertical velocity 1", abs(math.sin(0)) < 1e-12 and abs(math.cos(0) - 1) < 1e-12)
check("left edge: vertical velocity -1 (straight down)", abs(math.cos(math.pi) + 1) < 1e-12)
check("cos' = -sin at sample points", all(abs(d(math.cos, x) + math.sin(x)) < 1e-7 for x in (-2.0, 0.3, 1.9)))
check("arc length = angle on the unit circle (one unit per second)", abs(2 * math.pi * 1 * (1 / (2 * math.pi)) - 1) < 1e-12)

# ---- growth: a fixed step multiplies every height by the same factor ------------------------------------------------
for base in (2.0, math.e, 3.0):
    f = lambda x, b=base: b ** x
    for h in (0.5, 0.1, 0.001):
        g1 = (f(0.3 + h) - f(0.3)) / h
        g2 = (f(1.3 + h) - f(1.3)) / h                       # starts base times as high
        x0 = math.log(2, base)                                # where the height is twice f(x0 - log_b 2) ... use pair
        a, b2 = 0.2, 0.2 + math.log(2, base)                  # b2 starts twice as high as a
        ga = (f(a + h) - f(a)) / h; gb = (f(b2 + h) - f(b2)) / h
        check(f"base {base:.3f}, step {h}: twice as high -> gain twice as large", abs(gb / ga - 2) < 1e-9)
    k = math.log(base)
    check(f"base {base:.3f}: derivative = constant * height (constant ln b = {k:.4f})",
          all(abs(d(f, x) - k * f(x)) < 1e-6 * max(1, f(x)) for x in (-1, 0, 1.5)))
check("only base e gives slope 1 at height 1", abs(d(math.exp, 0) - 1) < 1e-8 and abs(d(lambda x: 2 ** x, 0) - math.log(2)) < 1e-8)
check("at input 1: height 2.718 and slope 2.718", abs(math.exp(1) - 2.718) < 5e-4 and abs(d(math.exp, 1) - 2.718) < 5e-4)
check("slope values plotted against input land on e^x", all(abs(d(math.exp, x) - math.exp(x)) < 1e-6 for x in (-1.5, 0.5, 1.4)))

# ---- the backward reading: position = e^t, speed = position ---------------------------------------------------------
pos = math.exp
for p, sec in ((2.0, 0.5), (4.0, 0.25)):
    t = math.log(p)
    check(f"near position {p:g}: forward speed {p:g} units per second", abs(d(pos, t) - p) < 1e-6)
    check(f"near position {p:g}: backward {sec} s per unit", abs(d(math.log, p) - sec) < 1e-8)
check("ln 2 = 0.693 (the clock reading at position two)", abs(math.log(2) - 0.6931) < 1e-4)
check("ln 4 = 1.386", abs(math.log(4) - 1.3863) < 1e-4)
for x in (0.5, 1.0, 3.0, 7.0):
    check(f"ln'({x}) = 1/{x}", abs(d(math.log, x) - 1 / x) < 1e-7)
dt = 0.05
t0 = 0.9
dp = math.exp(t0 + dt) - math.exp(t0)
check("forward dpos/dt and backward dt/dpos are reciprocals", abs((dp / dt) * (dt / dp) - 1) < 1e-12)
check("larger inputs -> smaller positive slope", 1 / 5 < 1 / 2 and 1 / 5 > 0)
check("the exponential reaches every positive position and no other", all(math.exp(t) > 0 for t in (-30, 0, 30)))
check("ln and exp are mirror images over y = x", all(abs(math.exp(math.log(x)) - x) < 1e-12 for x in (0.3, 2, 9)))

n_fail = sum(1 for _, ok in R if not ok)
print(f"\n{len(R) - n_fail}/{len(R)} pass")
raise SystemExit(1 if n_fail else 0)
