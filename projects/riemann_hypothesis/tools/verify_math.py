#!/usr/bin/env python3
"""Check every number and claim in Studio's chosen script and on the covers.
Computed checks must all pass. Facts that only a source can settle are listed as SOURCE lines with where they come from
(research/RESEARCH-DOSSIER.md); voice lines that are not true as spoken are NOTE lines (research/STUDIO-AI-REVIEW.md).
Run: .venv/bin/python projects/riemann_hypothesis/tools/verify_math.py"""
import math

import mpmath as mp

mp.mp.dps = 25
checks = []


def ok(name, cond):
    checks.append((name, bool(cond)))


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(n + 1) if sieve[i]]


P = primes_upto(1_000_100)
isp = lambda n: n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))

# hook
ok("the timeline 1914 to 2026 is 112 years", 2026 - 1914 == 112)
ok("the problem itself is 167 years old (1859 to 2026)", 2026 - 1859 == 167)
# chapter 1
pi_1e6 = sum(1 for p in P if p <= 1_000_000)
li_1e6 = mp.li(10 ** 6)
ok(f"at one million the real count is 78,498 (computed {pi_1e6})", pi_1e6 == 78498)
ok(f"the smooth estimate Li(10^6) rounds to 78,628 ({float(li_1e6):.2f})", round(float(li_1e6)) == 78628)
ok("the wobble at one million is small: Li - pi = 129.5, about 0.17 %", abs(float(li_1e6) - 78498 - 129.55) < 0.1)
for x in (10_000, 100_000, 1_000_000):
    err = abs(float(mp.li(x)) - sum(1 for p in P if p <= x))
    ok(f"the RH bound sqrt(x) ln x / (8 pi) holds at x = {x:,} (error {err:.1f})", err < math.sqrt(x) * math.log(x) / (8 * math.pi))
# chapter 2
ok("zeta(2) = pi^2 / 6", abs(mp.zeta(2) - mp.pi ** 2 / 6) < mp.mpf(10) ** -20)
prod = mp.mpf(1)
for p in P[:2000]:
    prod *= 1 / (1 - mp.mpf(p) ** -2)
ok(f"Euler's product over the first 2,000 primes approaches pi^2/6 ({float(prod):.6f})", abs(prod - mp.pi ** 2 / 6) < 1e-4)
z1 = mp.zetazero(1)
ok(f"the first nontrivial zero is 1/2 + 14.13i ({z1})", abs(z1.real - 0.5) < 1e-20 and f"{float(z1.imag):.2f}" == "14.13")
ok("the trivial zeros -2, -4, -6 lie outside the critical strip", all(abs(mp.zeta(-2 * k)) < 1e-20 for k in (1, 2, 3)))
ok("the first 100 nontrivial zeros all lie on the line Re s = 1/2",
   all(abs(mp.zetazero(k).real - 0.5) < 1e-15 for k in range(1, 101)))
# the explicit formula: zeros rebuild Chebyshev's prime staircase (any zeros: it is an identity, see NOTE e7)
Z = [mp.zetazero(k) for k in range(1, 101)]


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


def psi_zeros(x, n):
    x = mp.mpf(x)
    s = x - mp.log(2 * mp.pi) - 0.5 * mp.log(1 - x ** -2)
    for z in Z[:n]:
        s -= 2 * mp.re(x ** z / z)
    return float(s)


xs = [10.5, 20.5, 30.5, 50.5, 75.5]
e0 = max(abs(psi_zeros(x, 0) - psi_true(x)) for x in xs)
e100 = max(abs(psi_zeros(x, 100) - psi_true(x)) for x in xs)
ok(f"100 zeros rebuild the staircase far better than none (max error {e100:.2f} against {e0:.2f})", e100 < 0.5 * e0)
# chapter 3
X = mp.mpf(10) ** 12
ok("a zero on the line adds a wave of size about sqrt(x): 10^6 at x = 10^12", abs(X ** 0.5 - 10 ** 6) < 1)
ok("a zero at real part 0.75 adds a wave of about x^0.75: 10^9 at x = 10^12, a thousand times louder",
   abs(X ** 0.75 / X ** 0.5 - 1000) < 1e-6)
ok("off-line zeros come in pairs (beta and 1 - beta); the louder one is x^max(beta, 1-beta)", max(0.75, 0.25) == 0.75)
ok("one third < two fifths < two thirds (Levinson 1974, Conrey 1989, Aug 2026)", 1 / 3 < 2 / 5 < 2 / 3)
ok("Hardy 1914 is a century and more before 2026", 2026 - 1914 >= 100)
# outro
ok("11 and 13 are twin primes", isp(11) and isp(13))
ok("1,000,037 and 1,000,039 are twin primes", isp(1_000_037) and isp(1_000_039))
# covers
ok("cover A: the green fill of the 1914-2026 bar is two thirds (proved on the line by Aug 2026)", abs(2 / 3 - 0.6667) < 1e-4)
ok("cover A: 17M rounds the reported 17.4 million lines down, not up", 17.4 >= 17)

bad = [n for n, c in checks if not c]
print(f"{len(checks) - len(bad)} / {len(checks)} computed checks pass")
for n in bad:
    print("FAIL", n)
for s in (
        "17 million lines of Lean (reported 17.4M, 175,187 files): Quanta, the GitHub mirrors",
        "Alpöge's claim dated 20 Nov 2026; Lean FRO / Mathlib statement 21 Nov 2026: Lean blog, SciAm, Quanta",
        "Clay still lists RH as unsolved (22 Nov 2026); prize: refereed publication, general acceptance, two years: Clay rules",
        "Hardy 1914 infinitely many on the line; Levinson 1974 > 1/3; Conrey 1989 > 2/5: standard literature",
        "the first 10 trillion zeros checked: Clay's page (Gourdon 2004); rigorous to height 3e12: Platt and Trudgian 2021",
        "Aug 2026: Alpöge and Furman, at least 2/3 simple and on the line: arXiv:2608.13637",
        "the twin prime conjecture is open as of Nov 2026 (best proved gap bound 246)",
):
    print("SOURCE", s)
for n in (
        "h4 '112-year timeline': 1914 to 2026 (Hardy to now); the problem is 167 years old (1859)",
        "e7 'provided every zero sits in one exact place': the zeros rebuild the staircase wherever they sit (an identity);"
        " where they sit sets how loud each wave is",
        "n3 'shatters prime distribution': the prime number theorem would still hold; the error bound would fail",
        "n11 'the syntax contains no logical flaws': Lean checks every logical step from the axioms, not only the syntax",
        "n13 'two full years of publication': two years after refereed publication, plus general acceptance",
        "n13 'no human has explained': time-sensitive; human expositions are being written; re-check on upload day",
        "c1 'machine verification can conquer': verification checks a proof; finding it was the AI's and Alpöge's work",
):
    print("NOTE", n)
raise SystemExit(1 if bad else 0)
