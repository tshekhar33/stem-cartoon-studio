#!/usr/bin/env python3
"""Exact checks behind every number the logarithm film speaks or shows. Exits non-zero on any failure."""
import math
from fractions import Fraction as F

OK, BAD = 0, 0
def check(name, cond, detail=""):
    global OK, BAD
    if cond: OK += 1; print(f"PASS {name}" + (f"  ({detail})" if detail else ""))
    else: BAD += 1; print(f"FAIL {name}" + (f"  ({detail})" if detail else ""))

T = F(1, 10_000)                       # sheet thickness: 0.1 mm in metres
h = lambda n: T * 2 ** n               # stack height after n folds (metres, exact)
MOON, BURJ, CRUISE_MAX, ISS_TYP = 384_400_000, 828, 12_000, 420_000   # metres

check("folds 1-3 give 2, 4, 8 layers", [2 ** n for n in (1, 2, 3)] == [2, 4, 8])
check("fold 23 taller than Burj Khalifa (828 m)", h(23) > BURJ, f"{float(h(23)):.1f} m")
check("fold 22 still shorter than Burj Khalifa", h(22) < BURJ, f"{float(h(22)):.1f} m")
check("fold 27 above airliner cruise (<= 12 km)", h(27) > CRUISE_MAX, f"{float(h(27))/1000:.2f} km")
check("fold 32 passes the ISS orbit (~400-420 km)", h(32) > ISS_TYP, f"{float(h(32))/1000:.1f} km")
check("fold 41 falls short of the Moon", h(41) < MOON, f"{float(h(41))/1000:,.0f} km")
check("fold 42 reaches the Moon (384,400 km)", h(42) >= MOON, f"{float(h(42))/1000:,.0f} km")

ratio = F(MOON) / T
l10, l2 = math.log10(ratio), math.log2(ratio)
check("sheet-to-Moon ratio is 3.844e12", ratio == 3_844_000_000_000)
check("log10 ratio ~ 12.6 ('twelve and a half ticks')", 12.5 <= l10 < 12.7, f"{l10:.3f}")
check("log2 ratio rounds up to 42 folds", math.ceil(l2) == 42, f"{l2:.3f}")
check("2^10 = 1024 ('a thousand and twenty-four')", 2 ** 10 == 1024)
check("12.5 x 10/3 is 'about forty-two'", abs(12.5 * 10 / 3 - 42) < 0.5, f"{12.5*10/3:.2f}")
check("change of base factor 1/log10(2) ~ 3.3", abs(1 / math.log10(2) - 3.3) < 0.05, f"{1/math.log10(2):.4f}")
check("log2 = log10 x 3.32 reproduces 41.8", abs(l10 / math.log10(2) - l2) < 1e-9)

check("2^3 = 8 and log2 8 = 3", 2 ** 3 == 8 and math.log2(8) == 3)
check("log10 1000 = 3", 10 ** 3 == 1000)
check("log3 81 = 4 (four letter-folds into thirds)", 3 ** 4 == 81)
check("log5 5 = 1", 5 ** 1 == 5)
check("log of 1 is 0 in bases 2, 3, 10", all(b ** 0 == 1 for b in (2, 3, 10)))
check("log2 1/8 = -3 (halve three times)", F(1, 2) ** 3 == F(1, 8) and F(2) ** -3 == F(1, 8))

check("logs of 10, 100, 1000, 10000 are 1..4", [round(math.log10(10 ** k)) for k in range(1, 5)] == [1, 2, 3, 4])
check("log10 5000 is between 3 and 4", 3 < math.log10(5000) < 4, f"{math.log10(5000):.3f}")
check("10-digit numbers have log between 9 and 10", 9 <= math.log10(10 ** 9) and math.log10(10 ** 10 - 1) < 10)
check("floor(log10 n) = digits - 1 (sampled)", all(math.floor(math.log10(n)) == len(str(n)) - 1
      for n in (7, 42, 999, 1000, 5000, 98765, 1234567, 9_999_999_999)))

check("8 x 4 = 32 and log2 32 = 5 = 3 + 2", 8 * 4 == 32 and 2 ** 5 == 32)
check("slide rule: log 2 + log 3 = log 6", abs(math.log10(2) + math.log10(3) - math.log10(6)) < 1e-12)
check("division: log2(32/4) = 5 - 2", 2 ** (5 - 2) == 32 // 4)

check("one magnitude step = 10^1.5 ~ 32x energy", abs(10 ** 1.5 - 31.62) < 0.01, f"{10**1.5:.2f}")
check("two magnitude steps = 1000x energy", abs(10 ** 3.0 - 1000) < 1e-9)
check("trillion in power = 120 dB", 10 * math.log10(10 ** 12) == 120)
check("every 10 dB = x10 power", 10 * math.log10(10) == 10)
check("pH 2 vs 7: 10^5 = 100,000x hydrogen ions", 10 ** (7 - 2) == 100_000)
check("second candle doubles the light; one more in 100 is +1%", 2 / 1 == 2 and abs(101 / 100 - 1.01) < 1e-12)

check("compound yearly: 2.00", (1 + 1) ** 1 == 2)
check("compound twice: 2.25", F(3, 2) ** 2 == F(9, 4))
m, d = (1 + 1 / 12) ** 12, (1 + 1 / 365) ** 365
check("compound monthly ~ 2.61", abs(m - 2.61) < 0.005, f"{m:.4f}")
check("compound daily ~ 2.71", abs(d - 2.71) < 0.006, f"{d:.4f}")
check("limit is e = 2.718...", abs((1 + 1e-9) ** 1e9 - math.e) < 1e-6 and abs(math.e - 2.718) < 0.001, f"{math.e:.6f}")
check("ln 2 = 0.693", abs(math.log(2) - 0.693) < 0.0005, f"{math.log(2):.5f}")
check("continuous doubling time at r% = 69.3 / r", all(abs(math.log(2) / (r / 100) - 69.3147 / r) < 1e-3 for r in (1, 5, 9)))
ex = lambda r: math.log(2) / math.log(1 + r / 100)   # annual compounding doubling time
check("rule of 72 almost exact near 8%", abs(ex(8) - 72 / 8) / ex(8) < 0.002, f"exact {ex(8):.3f} y vs 9")
check("9% a year doubles in about 8 years", abs(ex(9) - 8) < 0.1, f"exact {ex(9):.3f} y")
check("rule of 72 beats 69.3 for annual compounding at 6-10%",
      all(abs(72 / r - ex(r)) < abs(69.3 / r - ex(r)) for r in (6, 7, 8, 9, 10)))
hh = 1e-6
check("e^x: slope equals height (x = 0.5, 1, 2)", all(abs((math.exp(x + hh) - math.exp(x - hh)) / (2 * hh) - math.exp(x)) < 1e-5 * math.exp(x)
      for x in (0.5, 1, 2)))

print(f"\n{OK} passed, {BAD} failed")
raise SystemExit(1 if BAD else 0)
