"""Check every number spoken or shown in "What Is Calculus, Really?" (script_source.py).

Model: a suburban train starts from rest at a steady 0.5 m/s^2, so distance s(t) = t^2/4 m and speed v(t) = t/2 m/s.
The whole run: 40 s speeding up to 20 m/s, 60 s cruising, 40 s braking at 0.5 m/s^2, with a zero-mean wobble
added only during the cruise (whole periods, so it adds no distance).
Run: python3 projects/calculus_what_is/tools/verify_math.py
"""
import math

checks = []


def check(name, ok, detail=""):
    checks.append((name, bool(ok), detail))


s = lambda t: t * t / 4.0
v = lambda t: t / 2.0

# hook: 40 s out of the station, 72 km/h
check("v(40) = 20 m/s", abs(v(40) - 20) < 1e-12)
check("20 m/s x 3.6 = 72 km/h", abs(20 * 3.6 - 72) < 1e-12)
check("s(40) = 400 m", abs(s(40) - 400) < 1e-12)
check("acceleration 0.5 m/s^2 is plausible for a suburban train (0.3-1.0)", 0.3 <= 0.5 <= 1.0)

# zoom: shrinking windows from t = 40
for h, said in ((1, 20.25), (0.1, 20.025), (0.01, 20.0025), (0.001, 20.00025)):
    avg = (s(40 + h) - s(40)) / h
    check(f"average speed over {h} s = {said}", abs(avg - said) < 1e-9, f"{avg:.8f}")
check("distance covered 40->41 s = 20.25 m", abs(s(41) - s(40) - 20.25) < 1e-12)
for h in (1, 0.1, 0.01, 0.001, 0.37):
    check(f"window h={h}: average = 20 + h/4", abs((s(40 + h) - s(40)) / h - (20 + h / 4)) < 1e-9)
check("derivative of t^2/4 is t/2 (numeric, t=13)", abs((s(13 + 1e-6) - s(13 - 1e-6)) / 2e-6 - 6.5) < 1e-6)

# odometer: strips under v = t/2 on [0, 40]
def sums(n):
    w = 40 / n
    left = sum(v(k * w) * w for k in range(n))
    right = sum(v((k + 1) * w) * w for k in range(n))
    return left, right

for n, (L, R) in ((4, (300, 500)), (10, (360, 440)), (100, (396, 404))):
    l, r = sums(n)
    check(f"{n} strips: left {L}, right {R}", abs(l - L) < 1e-9 and abs(r - R) < 1e-9, f"{l:.6f}, {r:.6f}")
check("triangle area 1/2 x 40 x 20 = 400 = s(40)", abs(0.5 * 40 * 20 - s(40)) < 1e-12)

# the whole run: speed up 40 s, cruise 60 s, brake 40 s. The film (sh_odo.v_run) adds two zero-mean wobbles:
# 0.6 m/s with 3 whole periods in the cruise, and 0.5 m/s with 9 whole periods over the whole 140 s ("real speed
# wobbles all the way"). Whole periods integrate to zero, so the total stays 2 km.
def run_v(t, wobble=0.6, m=3, w_all=0.5, m_all=9):
    if t < 0 or t > 140:
        return 0.0
    if t <= 40:
        base = 0.5 * t
    elif t <= 100:
        base = 20.0 + wobble * math.sin(2 * math.pi * m * (t - 40) / 60)
    else:
        base = 20.0 - 0.5 * (t - 100)
    return base + w_all * math.sin(2 * math.pi * m_all * t / 140)

N = 140000
dist = sum(run_v((k + 0.5) * 140 / N) for k in range(N)) * 140 / N
check("whole run with wobble = 2,000 m = 2 km", abs(dist - 2000) < 1e-3, f"{dist:.4f} m")
check("trapezoid without wobble = (60 + 140)/2 x 20 = 2,000 m", abs((60 + 140) / 2 * 20 - 2000) < 1e-12)
check("braking 0.5 m/s^2 takes 20 m/s to 0 in 40 s", abs(20 - 0.5 * 40) < 1e-12)
check("speed never negative on the run (to rounding)", min(run_v(k * 0.01) for k in range(14001)) >= -1e-9)
for n_, want in ((5, 1904), (9, 1970), (12, 1983), (50, 1999), (200, 2000)):
    tot = sum(run_v(k * 140 / n_) for k in range(n_)) * 140 / n_
    check(f"whole run, {n_} left strips = {want:,} m (as shown)", round(tot) == want, f"{tot:.2f} m")

# fundamental theorem: area under t/2 from 0 to T equals T^2/4
for T in (10, 40, 77):
    area = sum(v((k + 0.5) * T / 10000) for k in range(10000)) * T / 10000
    check(f"area under t/2 on [0,{T}] = T^2/4", abs(area - s(T)) < 1e-6)

# footnote: window error h/4 m/s; 0.1 s -> 2.5 cm/s
check("0.1 s window is off by 0.025 m/s = 2.5 cm/s", abs(0.1 / 4 - 0.025) < 1e-12)

# the close: each honest window, in km/h, heading for 72 (shown beside the needle)
for h_, kmh in ((1, "72.9"), (0.1, "72.09"), (0.01, "72.009"), (0.001, "72.0009")):
    val = (s(40 + h_) - s(40)) / h_ * 3.6
    check(f"window {h_:g} s reads {kmh} km/h", abs(val - float(kmh)) < 1e-9, f"{val:.9f}")
check("slope triangle on the tangent: 200 m over 10 s = 20 m/s", abs((400 + 20 * 10 - 400) / 10 - 20) < 1e-12)

# history (dates checked against sources in FACT-CHECK.md; arithmetic only here)
check("Zeno (fl. c. 450 BC) is nearly 2,500 years ago", 2400 <= 2026 + 450 <= 2500)

bad = [c for c in checks if not c[1]]
for name, ok, detail in checks:
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""))
print(f"\n{len(checks) - len(bad)}/{len(checks)} pass")
raise SystemExit(1 if bad else 0)
