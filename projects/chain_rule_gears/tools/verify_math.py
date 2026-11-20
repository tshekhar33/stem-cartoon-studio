#!/usr/bin/env python3
"""Check every number and mechanism the film shows (gears.py), and the covers.
Voice lines that are not true as spoken are not failed here: they are listed in research/STUDIO-AI-REVIEW.md for the
owner. This file prints them as NOTE lines so they are not forgotten.
Run: python3 projects/chain_rule_gears/tools/verify_math.py"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gears as Gm   # noqa: E402

checks = []


def ok(name, cond):
    checks.append((name, bool(cond)))


close = lambda a, b, tol=1e-9: abs(a - b) <= tol

# --- hook: the three-gear train -------------------------------------------------------------------------------------
r = Gm.train_rates()
st = Gm.stage_ratios()
ok("one turn of the first gear turns the middle gear twice (60/30)", close(abs(r[1]), 2.0))
ok("one turn of the middle gear spins the final gear five times (30/6)", close(st[1], 5.0))
ok("so the final gear turns ten times: 2 x 5 = 10 (on screen x1, x2, x10)", close(abs(r[2]), 10.0) and close(st[0] * st[1], 10))
ok("meshing gears turn opposite ways; the signs multiply too: (-2)(-5) = +10", r[1] < 0 and r[2] > 0)
ok("the turn rates multiply, they do not add: 2 + 5 = 7 is not 10", not close(st[0] + st[1], abs(r[2])))
ok("one module for all three gears, so the teeth mesh: tooth pitch 2 pi r / N is the same",
   all(close(2 * math.pi * Gm.pitch_r(n) / n, math.pi * Gm.MODULE) for n in Gm.TEETH))
ok("the middle gear's teeth cancel: (60/30)(30/6) = 60/6", close(st[0] * st[1], Gm.TEETH[0] / Gm.TEETH[2]))
for n2 in (20, 45, 12):
    alt = Gm.stage_ratios((60, n2, 6))
    ok(f"swap the middle gear for {n2} teeth: x{alt[0]:.3g} times x{alt[1]:.3g} is still x10", close(alt[0] * alt[1], 10.0))
ok("the pinion has 6 teeth, as clock pinions do (6 to 12 leaves)", 6 <= Gm.TEETH[2] <= 12)

# --- chapter 1: steps add, stretches multiply -------------------------------------------------------------------------
ok("walk: 2 miles + 3 miles = 5 miles (on screen in miles, as spoken)", 2 + 3 == 5)
ok("double then triple is x6, not 3 units added", 2 * 3 == 6 and 2 + 3 != 6)
dx = 0.01
du = 2 * dx
dy = 3 * du
ok("dx stretched x2 is du; du stretched x3 is dy = 6 dx", close(dy, 6 * dx, 1e-12))
# the derivative is the local stretch factor: u = x^2 near x = 1 stretches a tiny interval about x2
u = lambda x: x * x
ok("a derivative is a local scaling ratio: (u(1 + h) - u(1)) / h -> 2", abs((u(1 + 1e-6) - u(1)) / 1e-6 - 2) < 1e-5)

# --- chapter 2: the elliptical pair ------------------------------------------------------------------------------------
lo, hi = Gm.ratio_at(0.0), Gm.ratio_at(math.pi)
ok("the ratio crawls when the contact is close to the driver's axle: (1 - e)/(1 + e) = 1/4", close(lo, 1 / 4, 1e-12))
ok("the ratio surges when the contact is far from the driver's axle: (1 + e)/(1 - e) = 4", close(hi, 4.0, 1e-12))
ok("contact stays on the line of axles: r1 + r2 = 2a",
   all(close(Gm.rho(a) + Gm.rho(Gm.driven_angle(a)), 2 * Gm.EA, 1e-9) for a in (0.1, 0.9, 1.7, 2.6, 3.0)))
# rolling without slip: the arcs that pass the contact are equal, and the speed ratio is r1 / r2


def arc(theta0, theta1, n=4000):
    s, h = 0.0, (theta1 - theta0) / n
    for i in range(n):
        t = theta0 + (i + 0.5) * h
        rr = Gm.rho(t)
        dr = (Gm.rho(t + 1e-6) - Gm.rho(t - 1e-6)) / 2e-6
        s += math.hypot(rr, dr) * abs(h)
    return s


for a in (0.5, 1.4, 2.5):
    b = Gm.driven_angle(a)
    ok(f"no slip at alpha = {a}: driver arc = driven arc ({arc(0, a):.2f} px)", abs(arc(0, a) - arc(b, math.pi)) < 1e-3)
    h = 1e-6
    rate = abs(Gm.driven_angle(a + h) - Gm.driven_angle(a - h)) / (2 * h)
    ok(f"speed ratio at alpha = {a} equals r1 / r2 ({rate:.4f})", abs(rate - Gm.ratio_at(a)) < 1e-5)
ok("equal tooth speed at the contact: w1 r1 = w2 r2", all(close(1.0 * Gm.rho(a), Gm.ratio_at(a) * Gm.rho(Gm.driven_angle(a)), 1e-9)
                                                          for a in (0.3, 1.2, 2.2)))
# over one driver turn the driven gear also makes exactly one turn
tot, n = 0.0, 20000
for i in range(n):
    a = 2 * math.pi * (i + 0.5) / n
    tot += Gm.ratio_at(a) * (2 * math.pi / n)
ok("over one driver turn the driven gear makes exactly one turn", abs(tot - 2 * math.pi) < 1e-6)

# the chain rule for a changing ratio: a nonlinear chain, numerically
fx = lambda x: math.sin(x) + 2 * x                    # u(x)
gu = lambda uu: uu ** 3 / 3 + uu                      # y(u)
x0, h = 0.7, 1e-6
lhs = (gu(fx(x0 + h)) - gu(fx(x0 - h))) / (2 * h)
rhs = (fx(x0) ** 2 + 1) * (math.cos(x0) + 2)
ok("chain rule on a changing ratio: dy/dx = dy/du * du/dx (numerical)", abs(lhs - rhs) < 1e-5)

# --- chapter 3: paths add, links multiply -------------------------------------------------------------------------------
a, b, z = Gm.path_total()
ok("path A: x2 then x3 = 6", close(a, 6.0))
ok("path B: x4", close(b, 4.0))
ok("the differential adds the paths: 6 + 4 = 10 (the opening's x10 again)", close(z, 10.0))
F = lambda uu, vv: 3 * uu + vv                         # z(u, v)
U, V = lambda x: 2 * x, lambda x: 4 * x
lhs = (F(U(1 + h), V(1 + h)) - F(U(1 - h), V(1 - h))) / (2 * h)
ok("multivariable chain rule: dz/dx = dz/du du/dx + dz/dv dv/dx = 3*2 + 1*4", abs(lhs - 10) < 1e-6)
# a nonlinear two-path example
F2 = lambda uu, vv: uu * vv
U2, V2 = lambda x: x * x, lambda x: math.sin(x)
lhs = (F2(U2(x0 + h), V2(x0 + h)) - F2(U2(x0 - h), V2(x0 - h))) / (2 * h)
rhs = V2(x0) * 2 * x0 + U2(x0) * math.cos(x0)
ok("two paths, nonlinear: the stretches along each path add", abs(lhs - rhs) < 1e-6)

# --- the close: the chain rule on curved space still holds (Jacobians multiply) ----------------------------------------
def jac(fn, p, e=1e-6):
    cols = []
    for k in range(len(p)):
        q1 = list(p); q2 = list(p)
        q1[k] += e; q2[k] -= e
        a1, a2 = fn(q1), fn(q2)
        cols.append([(x1 - x2) / (2 * e) for x1, x2 in zip(a1, a2)])
    return [[cols[j][i] for j in range(len(p))] for i in range(len(cols[0]))]


sph = lambda p: [math.cos(p[0]) * math.cos(p[1]), math.sin(p[0]) * math.cos(p[1]), math.sin(p[1])]   # a map onto a sphere
fl = lambda p: [p[0] + 0.3 * p[1] ** 2, 0.5 * p[1] + 0.1 * p[0]]                                        # a bend of the plane
pt = [0.4, 0.3]
J1, J2 = jac(fl, pt), jac(sph, fl(pt))
prod = [[sum(J2[i][k] * J1[k][j] for k in range(2)) for j in range(2)] for i in range(3)]
Jc = jac(lambda p: sph(fl(p)), pt)
ok("onto a curved surface the chain rule still holds: the Jacobians multiply",
   all(abs(prod[i][j] - Jc[i][j]) < 1e-6 for i in range(3) for j in range(2)))

# --- covers -----------------------------------------------------------------------------------------------------------
ok("cover A badges x2 and x5 multiply to the ringed x10", close(st[0] * st[1], 10.0))
ok("cover B: the gear labels dy/du and du/dx are the stage ratios x5 and x2", close(st[1], 5.0) and close(st[0], 2.0))

bad = [n for n, c in checks if not c]
print(f"{len(checks) - len(bad)} / {len(checks)} checks pass")
for n in bad:
    print("FAIL", n)
for note in (
        "g5 says du/dx is 'the instant gear radius'; it is the ratio of the two contact radii, r1/r2 (screen shows r1/r2)",
        "g7 says u is 'the linear speed where teeth touch'; u is the middle gear's turning; the tooth speed is shared",
        "g8 says the contact speed cancels; what cancels is the middle gear's turn, du (each mesh: w1 r1 = w2 r2)",
        "c2-c3 say calculus 'jams' and something 'replaces' the chain rule on curved space; it still holds (above)",
):
    print("NOTE", note)
raise SystemExit(1 if bad else 0)
