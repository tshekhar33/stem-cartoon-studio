#!/usr/bin/env python3
"""Precompute the film's data with mpmath, once, into data/rh_film.json (the renderer reads it):
  - zeros: heights of the first 100 nontrivial zeros
  - stair: x samples on [1.6, 60] and, for each of the first 100 zeros, its wave -2 Re R(x^rho) in Riemann's formula
    pi0(x) = R(x) - sum_rho R(x^rho) - 1/ln x + arctan(pi / ln x) / pi, plus the smooth part; partial sums give the
    staircase rebuilt from N zeros
  - land: |zeta(sigma + i t)| on the strip, sigma in [-0.25, 1.25], t in [0, 52]
  - counts: pi(x) and Li(x) on a log grid up to 10^6
Run: .venv/bin/python projects/riemann_hypothesis/tools/precompute.py   (about 4 minutes)"""
import json
import math
import time
from pathlib import Path

import mpmath as mp

mp.mp.dps = 18
HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "data" / "rh_film.json"
MU = {1: 1, 2: -1, 3: -1, 5: -1, 6: 1, 7: -1, 10: 1, 11: -1, 13: -1, 14: 1, 15: 1}
t0 = time.time()
Z = [mp.zetazero(k) for k in range(1, 101)]
res = {"zeros": [float(z.imag) for z in Z]}

xs = [1.6 + (60.0 - 1.6) * i / 599 for i in range(600)]
smooth = []
for x in xs:
    lx = math.log(x)
    r = float(sum(m / n * mp.li(mp.mpf(x) ** (mp.mpf(1) / n)) for n, m in MU.items()))
    smooth.append(r - 1 / lx + math.atan(math.pi / lx) / math.pi)
waves = []
for k, rho in enumerate(Z):
    row = []
    for x in xs:
        lx = mp.log(x)
        row.append(round(-2 * float(mp.re(sum(m / n * mp.ei(rho * lx / n) for n, m in MU.items()))), 5))
    waves.append(row)
    if k % 20 == 19:
        print(f"zeros done {k + 1} ({time.time() - t0:.0f} s)")
res["stair"] = {"x": [round(x, 4) for x in xs], "smooth": [round(v, 5) for v in smooth], "waves": waves}

sig = [-0.25 + 1.5 * i / 60 for i in range(61)]
ts = [52.0 * j / 520 for j in range(521)]
def zabs(s, t):
    if abs(s - 1) < 1e-12 and t == 0:
        return 1e4                                   # the pole at s = 1
    return round(min(float(abs(mp.zeta(mp.mpc(s, t)))), 1e4), 4)


land = [[zabs(s, t) for t in ts] for s in sig]
print(f"landscape done ({time.time() - t0:.0f} s)")
res["land"] = {"sigma": sig, "t": ts, "abs": land}


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(n + 1) if sieve[i]]


P = primes_upto(1_000_000)
res["primes_100"] = [p for p in P if p <= 100]
grid = sorted(set([int(10 ** (1 + 5 * i / 300)) for i in range(301)]))
import bisect
res["counts"] = {"x": grid, "pi": [bisect.bisect_right(P, x) for x in grid], "li": [round(float(mp.li(x)), 2) for x in grid]}
OUT.write_text(json.dumps(res))
print(f"wrote {OUT} ({OUT.stat().st_size / 1e6:.1f} MB) in {time.time() - t0:.0f} s")
