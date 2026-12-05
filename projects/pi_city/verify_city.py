"""Checks every number and every geometric sentence of film 1 ("Walk a Circle in This City and pi Comes Out as 4"):
pi under different rules for distance (norms), measured the way pi is defined: the circle's perimeter, measured with
the same rule, divided by its diameter.

  .venv/bin/python projects/pi_city/verify_city.py
"""
import math
import random

ok = True


def check(name, cond, detail=""):
    global ok
    ok &= bool(cond)
    print(f"{'PASS' if cond else 'FAIL'}  {name}  {detail}")


def pi_of(unit_pts, norm):
    """unit_pts: the unit circle of a norm as a closed polygon (or a fine sampling); norm: the same rule.
    pi = perimeter measured with the rule / 2 (the unit circle's diameter is 2 under its own rule)"""
    per = sum(norm((b[0] - a[0], b[1] - a[1])) for a, b in zip(unit_pts, unit_pts[1:] + unit_pts[:1]))
    return per / 2


taxi = lambda v: abs(v[0]) + abs(v[1])
king = lambda v: max(abs(v[0]), abs(v[1]))
eucl = lambda v: math.hypot(*v)

# blocks (taxicab): the circle is a diamond
diamond = [(1, 0), (0, 1), (-1, 0), (0, -1)]
check("blocks: the circle is a diamond and pi = 4", abs(pi_of(diamond, taxi) - 4) < 1e-12)
# radius 4 blocks: around 32, across 8 (as the film counts it)
r = 4
check("blocks, radius 4: around 32, across 8", pi_of([(x * r, y * r) for x, y in diamond], taxi) * 2 == 32 and 2 * r == 8)
# a king on a chessboard (Chebyshev): the circle is a square and pi = 4
square = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
check("king moves: the circle is a square and pi = 4", abs(pi_of(square, king) - 4) < 1e-12)
check("king, radius 4: around 32, across 8", pi_of([(x * 4, y * 4) for x, y in square], king) * 2 == 32)
# every cell a king reaches in 4 moves fills a 9 x 9 square
cells = {(i, j) for i in range(-4, 5) for j in range(-4, 5) if max(abs(i), abs(j)) <= 4}
check("king: the cells within 4 moves fill a 9 x 9 square", len(cells) == 81)

# a city with streets in three directions (60 degrees apart): the circle is a regular hexagon and pi = 3
hexv = [(math.cos(math.pi * k / 3), math.sin(math.pi * k / 3)) for k in range(6)]


def hexnorm(v):
    """the norm whose unit circle is the regular hexagon hexv (its gauge function)"""
    best = 0.0
    for k in range(6):
        a = math.pi * k / 3 + math.pi / 6                 # outward normal of side k
        best = max(best, (v[0] * math.cos(a) + v[1] * math.sin(a)) / math.cos(math.pi / 6))
    return best


check("triangle streets: the circle is a hexagon and pi = 3", abs(pi_of(hexv, hexnorm) - 3) < 1e-9)
check("hexagon: each side is 1 step, six steps around, two across", all(abs(hexnorm((b[0] - a[0], b[1] - a[1])) - 1) < 1e-9
      for a, b in zip(hexv, hexv[1:] + hexv[:1])))
# with three street directions, a walk of one step along each street direction costs 1
dirs = [(1, 0), (0.5, math.sqrt(3) / 2), (-0.5, math.sqrt(3) / 2)]
check("triangle streets: one street step costs one", all(abs(hexnorm(d) - 1) < 1e-9 for d in dirs))

# ordinary distance
circ = [(math.cos(2 * math.pi * k / 20000), math.sin(2 * math.pi * k / 20000)) for k in range(20000)]
check("straight lines: pi = 3.14159", abs(pi_of(circ, eucl) - math.pi) < 1e-6, f"{pi_of(circ, eucl):.6f}")
check("3.14159 sits just above the bottom of [3, 4]", 3 < math.pi < 4 and (math.pi - 3) < (4 - math.pi))


# Golab (1932): every norm gives a pi between 3 and 4. Spot-check random symmetric convex polygons.
def random_norm_pi(n, rnd):
    angs = sorted(rnd.uniform(0, math.pi) for _ in range(n))
    radii = [rnd.uniform(0.5, 1.5) for _ in range(n)]
    pts = [(rr * math.cos(a), rr * math.sin(a)) for a, rr in zip(angs, radii)]
    pts += [(-x, -y) for x, y in pts]
    # convex hull (monotone chain), symmetric by construction
    pts = sorted(set(pts))
    def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    hull = lo[:-1] + up[:-1]
    def gauge(v):
        best = 0.0
        for a, b in zip(hull, hull[1:] + hull[:1]):
            nx, ny = b[1] - a[1], a[0] - b[0]           # outward normal (counter-clockwise hull)
            h = a[0] * nx + a[1] * ny
            if h > 1e-12:
                best = max(best, (v[0] * nx + v[1] * ny) / h)
        return best
    return pi_of(hull, gauge)


rnd = random.Random(1932)
vals = [random_norm_pi(rnd.randint(2, 9), rnd) for _ in range(2000)]
check("Golab spot check: 2,000 random rules all give pi in [3, 4]", all(3 - 1e-9 <= v <= 4 + 1e-9 for v in vals),
      f"min {min(vals):.4f}, max {max(vals):.4f}")

# the slide between the rules (the L^p family, p from 1 to infinity): pi falls from 4 to 3.14159 at straight lines
# (p = 2) and climbs back to 4 (Adler and Tanton, "pi is the minimum value for pi", College Math. J. 31, 2000)
def pi_p(p, n=40000):
    pts = []
    for k in range(n):
        th = 2 * math.pi * k / n
        c, s_ = math.cos(th), math.sin(th)
        r_ = (abs(c) ** p + abs(s_) ** p) ** (-1 / p)
        pts.append((r_ * c, r_ * s_))
    norm = lambda w: (abs(w[0]) ** p + abs(w[1]) ** p) ** (1 / p)
    return pi_of(pts, norm)
ps = [1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 5.0, 10.0, 60.0]
vals_p = [pi_p(p) for p in ps]
check("the slide: pi_p at p = 1 is 4, at p = 2 is pi, large p tends to 4", abs(vals_p[0] - 4) < 1e-6
      and abs(vals_p[4] - math.pi) < 1e-5 and vals_p[-1] > 3.95, " ".join(f"{p:g}:{x:.4f}" for p, x in zip(ps, vals_p)))
check("the slide: pi falls to its least at straight lines, then climbs", all(x >= vals_p[4] - 1e-9 for x in vals_p)
      and all(a_ >= b_ for a_, b_ in zip(vals_p[:5], vals_p[1:5])) and all(a_ <= b_ for a_, b_ in zip(vals_p[4:], vals_p[5:])))
# every route of four blocks from the fountain ends on the diamond's edge
routes = [(4, 0), (3, 1), (2, 2), (1, 3), (0, 4)]
check("four-block routes (4 east; 3 east 1 north; 2 and 2 ...) all end on the diamond", all(abs(i) + abs(j) == 4 for i, j in routes))

# only ordinary distance is the same in every direction: the blocks' unit length differs by direction
check("blocks depend on direction: 1 east vs 1.414 along the diagonal unit", abs(taxi((math.sqrt(0.5), math.sqrt(0.5))) - math.sqrt(2)) < 1e-12)
check("a diamond matches itself after a quarter turn, a hexagon after a sixth",
      all(abs(taxi((-y, x)) - taxi((x, y))) < 1e-12 for x, y in diamond) and
      all(abs(hexnorm((x * 0.5 - y * math.sqrt(3) / 2, x * math.sqrt(3) / 2 + y * 0.5)) - hexnorm((x, y))) < 1e-9 for x, y in hexv))
raise SystemExit(0 if ok else 1)
