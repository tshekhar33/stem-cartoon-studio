"""Every number in film 2 ("This Fraction Fakes π to 6 Decimal Places"), checked before the script is recorded.

Run: python3 projects/pi_fraction/verify_fraction.py
"""
import math
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 80
PI = Decimal("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899")
ok = True


def check(name, cond, detail=""):
    global ok
    ok = ok and bool(cond)
    print(("PASS  " if cond else "FAIL  ") + name + ("  " + detail if detail else ""))


def dec(fr):
    return Decimal(fr.numerator) / Decimal(fr.denominator)


def digits_matching(x):
    """how many leading characters of pi's decimal expansion x gets right, counting the 3 (3.14 -> 3)"""
    a, b = str(PI), str(x)
    n = 0
    for ca, cb in zip(a, b):
        if ca != cb:
            break
        if ca.isdigit():
            n += 1
    return n


# the measuring game: continued fraction of pi
def cf(x, n):
    out = []
    for _ in range(n):
        a = int(x)
        out.append(a)
        x = x - a
        if x == 0:
            break
        x = 1 / x
    return out


terms = cf(PI, 12)
check("the game on pi: 3, 7, 15, 1, 292, 1, 1, 1, 2, 1, 3, 1", terms == [3, 7, 15, 1, 292, 1, 1, 1, 2, 1, 3, 1], str(terms))


def convergent(ts):
    fr = Fraction(ts[-1])
    for a in reversed(ts[:-1]):
        fr = a + 1 / fr
    return fr


conv = [convergent(terms[:k]) for k in range(1, 6)]
check("stopping after 3, 7, 15, 1 gives 3, 22/7, 333/106, 355/113", conv[:4] == [Fraction(3), Fraction(22, 7),
      Fraction(333, 106), Fraction(355, 113)])
check("stopping after 292 gives 103993/33102", conv[4] == Fraction(103993, 33102))
m = [digits_matching(dec(f)) for f in conv[:4]]
check("digits right: 3 -> 1, 22/7 -> 3, 333/106 -> 5, 355/113 -> 7", m == [1, 3, 5, 7], str(m))
check("355/113 is pi to six decimal places (3.141592 9 vs 3.141592 6)", str(dec(Fraction(355, 113)))[:8] == str(PI)[:8]
      and str(dec(Fraction(355, 113)))[8] != str(PI)[8], str(dec(Fraction(355, 113)))[:10])

# the leftovers: pi = 3 x 1 + r1, 1 = 7 r1 + r2, r1 = 15 r2 + r3, r2 = 1 r3 + r4, r3 = 292 r4 + r5
r = [Decimal(1), PI - 3]
fits = [3]
for k in range(4):
    q = int(r[-2] / r[-1])
    fits.append(q)
    r.append(r[-2] - q * r[-1])
check("the leftovers fit 7, 15, 1, then 292 times", fits == [3, 7, 15, 1, 292], str(fits))
check("the piece that fits 292 times is tiny: about three hundred-thousandths of the stick", r[4] < Decimal("0.0000302"),
      f"{float(r[4]):.7f}")
err = abs(PI - dec(Fraction(355, 113)))
check("355/113 is off by about 0.00000027 (under three ten-millionths)", Decimal("2.6e-7") < err < Decimal("2.7e-7"),
      f"{float(err):.3e}")
check("the error is about 1 / (113^2 x 292), the size the 292 predicts", abs(float(err) * 113 ** 2 * 292 - 1) < 0.02,
      f"{float(err) * 113 ** 2 * 292:.4f}")

# the fence round the Earth (mean diameter 12,742 km)
off = Decimal(12742000) * err
check("a fence round the Earth with 355/113 for pi is off by under three and a half metres", off < Decimal("3.5"),
      f"{float(off):.2f} m")

# the jam: the first fraction closer to pi than 355/113 needs a bottom number over sixteen thousand
best_q = None
for q in range(1, 20000):
    p = round(q * math.pi)
    for pp in (p - 1, p, p + 1):
        if abs(PI - Decimal(pp) / Decimal(q)) < err and Fraction(pp, q) != Fraction(355, 113):
            best_q = (pp, q)
            break
    if best_q:
        break
check("every fraction closer than 355/113 has a bottom number over sixteen thousand", best_q is not None and best_q[1] > 16000,
      f"first: {best_q[0]}/{best_q[1]}")
check("no fraction with a bottom number under 113 comes as close as 355/113",
      min(abs(PI - Decimal(round(q * math.pi)) / Decimal(q)) for q in range(1, 113)) > err)

# a fraction's game always ends (Euclid on whole numbers: the leftovers are whole steps of 1/q, and shrink)
def euclid(p, q):
    out = []
    while q:
        out.append(p // q)
        p, q = q, p - (p // q) * q
    return out
check("Euclid on 355 and 113 stops: 3, 7, 16", euclid(355, 113) == [3, 7, 16], str(euclid(355, 113)))
check("Euclid on 333 and 106 stops: 3, 7, 15", euclid(333, 106) == [3, 7, 15])

# the square: the diagonal measured by the side fits once, then the leftovers fit twice, forever
s2 = Decimal(2).sqrt()
check("the square's game: 1, 2, 2, 2, 2, 2, 2, 2 (root two)", cf(s2, 8) == [1, 2, 2, 2, 2, 2, 2, 2], str(cf(s2, 8)))
a_, b_ = s2, Decimal(1)
ratios = []
for _ in range(5):
    q = int(a_ / b_)
    a_, b_ = b_, a_ - q * b_
    ratios.append(a_ / b_)
check("each leftover is the same shape again: side / leftover stays 1 + root 2", all(abs(x - (1 + s2)) < Decimal("1e-60")
      for x in ratios[1:]))

print("ALL PASS" if ok else "SOME FAIL")
raise SystemExit(0 if ok else 1)
