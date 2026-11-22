"""Quick look: the prime-counting staircase pi(x) rebuilt from the first N zeta zeros with Riemann's formula
pi0(x) = R(x) - sum_rho R(x^rho) - 1/ln x + arctan(pi/ln x)/pi, where R(y) = sum_n mu(n)/n li(y^(1/n)) and li(x^(rho/n)) = Ei(rho ln x / n).
Writes research/test_staircase.png (a scratch check of the planned signature picture, not a film frame)."""
import math
import sys
from pathlib import Path

import mpmath as mp
import skia

mp.mp.dps = 20
MU = {1: 1, 2: -1, 3: -1, 5: -1, 6: 1, 7: -1, 10: 1, 11: -1, 13: -1, 14: 1, 15: 1}
Z = [mp.zetazero(k) for k in range(1, 101)]


def R_real(x):
    return float(sum(m / n * mp.li(mp.mpf(x) ** (mp.mpf(1) / n)) for n, m in MU.items()))


def R_zero(x, rho):
    lx = mp.log(x)
    return sum(m / n * mp.ei(rho * lx / n) for n, m in MU.items())


def pi_from_zeros(x, N):
    lx = math.log(x)
    s = R_real(x) - 1 / lx + math.atan(math.pi / lx) / math.pi
    for rho in Z[:N]:
        s -= 2 * float(mp.re(R_zero(x, rho)))
    return s


def primes(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


X1 = 60.0
P = primes(int(X1))
W, H = 1600, 900
s = skia.Surface(W, H); c = s.getCanvas(); c.clear(skia.Color(10, 12, 18))
def X(x): return 80 + (x - 1.5) / (X1 - 1.5) * (W - 140)
def Y(y): return H - 80 - y * (H - 160) / 19
def stroke(rgb, w): return skia.Paint(AntiAlias=True, Color=skia.Color(*rgb), Style=skia.Paint.kStroke_Style, StrokeWidth=w)
# true staircase
p = skia.Path(); cnt = 0; p.moveTo(X(1.5), Y(0))
for q in P:
    p.lineTo(X(q), Y(cnt)); cnt += 1; p.lineTo(X(q), Y(cnt))
p.lineTo(X(X1), Y(cnt)); c.drawPath(p, stroke((240, 240, 240), 4))
for N, col in ((0, (120, 140, 180)), (3, (46, 230, 255)), (30, (255, 224, 27)), (100, (255, 122, 26))):
    q = skia.Path(); first = True
    xs = [1.6 + (X1 - 1.6) * i / 700 for i in range(701)]
    for x in xs:
        y = pi_from_zeros(x, N)
        (q.moveTo if first else q.lineTo)(X(x), Y(y)); first = False
    c.drawPath(q, stroke(col, 3 if N < 100 else 2.5))
    print("N", N, "done", file=sys.stderr)
s.makeImageSnapshot().save(str(Path(__file__).with_name("test_staircase.png")), skia.kPNG)
print("ok")
