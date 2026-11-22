#!/usr/bin/env python3
"""Numbers behind every planned picture of the Riemann Hypothesis film, computed rather than remembered.
Run: .venv/bin/python projects/riemann_hypothesis/research/compute_rh.py  ->  research/rh_numbers.json"""
import json
import math
from pathlib import Path

import mpmath as mp

mp.mp.dps = 30
OUT = Path(__file__).with_name("rh_numbers.json")
res = {}

# 1. the first nontrivial zeros (s = 1/2 + i*gamma); Riemann computed the first few himself
zeros = [mp.zetazero(k) for k in range(1, 101)]
res["first_zeros_gamma"] = [float(z.imag) for z in zeros[:20]]
res["all_on_line_first_100"] = all(abs(z.real - 0.5) < 1e-20 for z in zeros)
res["zeta_at_first_zero_abs"] = float(abs(mp.zeta(zeros[0])))

# 2. trivial zeros and the value at s = 2
res["zeta_minus2_minus4_minus6"] = [float(mp.zeta(-2)), float(mp.zeta(-4)), float(mp.zeta(-6))]
res["zeta_2"], res["pi2_over_6"] = float(mp.zeta(2)), float(mp.pi ** 2 / 6)
res["partial_sum_1_to_10_at_2"] = float(sum(mp.mpf(1) / n ** 2 for n in range(1, 11)))


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(n + 1) if sieve[i]]


P = primes_upto(2_000_000)
# 3. Euler's product over primes at s = 2
prod = mp.mpf(1)
for p in P[:1000]:
    prod *= 1 / (1 - mp.mpf(p) ** -2)
res["euler_product_first_1000_primes_at_2"] = float(prod)

# 4. counting primes against the smooth guesses
tab = []
for x in (10, 100, 1000, 10_000, 100_000, 1_000_000):
    pi_x = sum(1 for p in P if p <= x)
    li = float(mp.li(x))
    tab.append({"x": x, "pi": pi_x, "Li": round(li, 1), "x_over_lnx": round(x / math.log(x), 1),
                "Li_minus_pi": round(li - pi_x, 1), "sqrtx_lnx_over_8pi": round(math.sqrt(x) * math.log(x) / (8 * math.pi), 1)})
res["prime_counts"] = tab
# Schoenfeld (1976): if RH, |pi(x) - Li(x)| < sqrt(x) ln x / (8 pi) for x >= 2657
res["schoenfeld_bound_holds_on_table"] = all(abs(r["Li_minus_pi"]) < r["sqrtx_lnx_over_8pi"] for r in tab if r["x"] >= 2657)

# 5. the explicit formula for Chebyshev's psi: each zero pair adds a wave sqrt(x) * cos(gamma ln x - phase) * 2/|rho|
def psi_true(x):
    s = 0.0
    for p in P:
        if p > x:
            break
        pk = p
        while pk <= x:
            s += math.log(p)
            pk *= p
    return s


def psi_from_zeros(x, n):
    x = mp.mpf(x)
    s = x - mp.log(2 * mp.pi) - 0.5 * mp.log(1 - x ** -2)
    for z in zeros[:n]:
        s -= 2 * mp.re(x ** z / z)
    return float(s)


samples = [10.5, 20.5, 30.5, 50.5, 75.5, 99.5]
res["psi_reconstruction"] = {str(x): {"true": round(psi_true(x), 3), **{f"N{n}": round(psi_from_zeros(x, n), 3)
                                                                         for n in (0, 5, 20, 100)}} for x in samples}
err = {n: max(abs(psi_from_zeros(x, n) - psi_true(x)) for x in samples) for n in (5, 20, 100)}
res["psi_max_error_by_zeros"] = {f"N{n}": round(e, 3) for n, e in err.items()}

# 6. why 1/2 matters: a zero at beta + i*gamma adds a wave of size about x^beta / |rho|
res["wave_size_at_x_1e12"] = {f"beta={b}": float(mp.mpf(10) ** (12 * b)) for b in (0.5, 0.6, 0.75, 0.9)}

# 7. fraction of zeros proven on the critical line, by year (as published)
res["critical_line_progress"] = [
    ("1914", "Hardy", "infinitely many zeros on the line"),
    ("1942", "Selberg", "a positive fraction"),
    ("1974", "Levinson", "more than 1/3"),
    ("1989", "Conrey", "more than 2/5"),
    ("2020", "Pratt, Robles, Zaharescu, Zeindler", "more than 5/12 (about 41.7%)"),
    ("Aug 2026", "Alpoge and Furman (proof produced with Claude)", "at least 2/3, simple and on the line; 0.6725 with the Montgomery-Taylor window"),
    ("Nov 2026", "Alpoge with Claude, Lean library", "all of them (claimed; Lean-checked; not yet accepted by Clay)"),
]
OUT.write_text(json.dumps(res, indent=1))
print(json.dumps({k: res[k] for k in ("first_zeros_gamma", "all_on_line_first_100", "zeta_minus2_minus4_minus6", "zeta_2",
                                      "euler_product_first_1000_primes_at_2", "prime_counts", "schoenfeld_bound_holds_on_table",
                                      "psi_max_error_by_zeros", "wave_size_at_x_1e12")}, indent=1)[:3500])
print(json.dumps(res["psi_reconstruction"], indent=0)[:1200])
