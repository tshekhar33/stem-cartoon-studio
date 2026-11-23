#!/usr/bin/env python3
"""Check every number and claim in Studio's chosen voice-over (script_source.py), sentence by sentence.
Computed checks must all pass. Facts only a source can settle are SOURCE lines (research/RESEARCH-DOSSIER.md); lines
that are loose or wrong as spoken are NOTE lines (research/STUDIO-AI-REVIEW.md, for the owner to decide).
Run: .venv/bin/python projects/inverse_trig/tools/verify_math.py"""
import mpmath as mp

mp.mp.dps = 40
D = lambda r: r * 180 / mp.pi
R = lambda d: mp.mpf(d) * mp.pi / 180
checks = []


def ok(sid, name, cond):
    checks.append((sid, name, bool(cond)))


half = mp.mpf(1) / 2
# hook
ok("h4", "sin(π/6) = 0.5, π/6 = 0.5236 (about 0.524), and π/6 is exactly 30°",
   abs(mp.sin(mp.pi / 6) - half) < 1e-35 and round(float(mp.pi / 6), 3) == 0.524 and abs(D(mp.pi / 6) - 30) < 1e-35)
xs = [mp.mpf(i) / 100 for i in range(-100, 101)]
vals = [mp.asin(x) for x in xs]
ok("h5", "inverse sine only answers between −90° and 90° (increasing, ends at ±90°)",
   all(a < b for a, b in zip(vals, vals[1:])) and abs(D(vals[0]) + 90) < 1e-30 and abs(D(vals[-1]) - 90) < 1e-30)
# chapter 1
for th in (mp.pi / 6, mp.mpf(1), mp.pi / 2):
    L = mp.quad(lambda t: mp.sqrt(mp.sin(t) ** 2 + mp.cos(t) ** 2), [0, th])
    ok("a1", f"on a circle of radius 1 the arc for angle {float(th):.4f} rad has that length", abs(L - th) < 1e-30)
ok("a2", "sin⁻¹(0.5) = π/6, about 0.524", abs(mp.asin(half) - mp.pi / 6) < 1e-35)
ok("a3", "sin⁻¹(0.5) = 0.524 but 1/sin(0.5) = 2.086 (0.5 in radians)",
   round(float(mp.asin(half)), 3) == 0.524 and round(float(1 / mp.sin(half)), 3) == 2.086)
# chapter 2
ok("k2", "sin 30° = sin 150° = sin 390° = sin 510° = 0.5",
   all(abs(mp.sin(R(d)) - half) < 1e-35 for d in (30, 150, 390, 510)))
ok("k3", "every 360° more gives the same height: infinitely many angles", all(abs(mp.sin(R(30 + 360 * k)) - half) < 1e-30
                                                                             for k in range(-5, 6)))
ok("k5", "on the right half (−90° to 90°) sine is increasing: every height exactly once",
   all(mp.sin(R(a)) < mp.sin(R(a + 1)) for a in range(-90, 90)))
ok("k6", "cos(−θ) = cos θ: the right half gives each width twice; on 0° to 180° cosine is decreasing (each once)",
   all(abs(mp.cos(R(-a)) - mp.cos(R(a))) < 1e-35 for a in range(1, 90))
   and all(mp.cos(R(a)) > mp.cos(R(a + 1)) for a in range(0, 180)))
ok("k7", "the inverse tangent of one million is 89.99994°, never 90°",
   round(float(D(mp.atan(10 ** 6))), 5) == 89.99994 and D(mp.atan(mp.mpf(10) ** 30)) < 90)
# chapter 3
ok("z4", "sin⁻¹(sin 120°) = 60°", abs(D(mp.asin(mp.sin(R(120)))) - 60) < 1e-30)
ok("z5", "sin⁻¹(sin 10) = 3π − 10, roughly −0.575", abs(mp.asin(mp.sin(10)) - (3 * mp.pi - 10)) < 1e-35
   and round(float(3 * mp.pi - 10), 3) == -0.575)
ok("z6", "sin⁻¹x + cos⁻¹x = 90° for every x in [−1, 1]", all(abs(D(mp.asin(x) + mp.acos(x)) - 90) < 1e-30 for x in xs))
# chapter 4
ok("s3", "near height 0 the arc grows one to one: d/dx sin⁻¹x = 1 at x = 0", abs(mp.diff(mp.asin, 0) - 1) < 1e-30)
d999 = mp.diff(mp.asin, mp.mpf("0.999"))
ok("s4", f"at height 0.999 a tiny step walks about 22 times as far along the arc ({float(d999):.2f})",
   round(float(d999)) == 22)
ok("s5", "d/dx sin⁻¹x = 1/√(1 − x²)", all(abs(mp.diff(mp.asin, x) - 1 / mp.sqrt(1 - x * x)) < 1e-25
                                         for x in map(mp.mpf, ("-0.9", "0.1", "0.5", "0.95"))))
ok("s6", "d/dx tan⁻¹x = 1/(1 + x²)", all(abs(mp.diff(mp.atan, x) - 1 / (1 + x * x)) < 1e-25
                                        for x in map(mp.mpf, ("-3", "0", "0.5", "10"))))
# chapter 5
ok("p3", "the area under 1/(1 + x²) from 0 to 1 = tan⁻¹(1) = π/4",
   abs(mp.quad(lambda t: 1 / (1 + t * t), [0, 1]) - mp.pi / 4) < 1e-35 and abs(mp.atan(1) - mp.pi / 4) < 1e-35)
ok("p4", "1 − 1/3 + 1/5 − 1/7 + … = π/4", abs(mp.nsum(lambda k: (-1) ** k / (2 * k + 1), [0, mp.inf]) - mp.pi / 4) < 1e-20)
ok("p5", "1671 is more than 250 years after 1400", 1671 - 1400 > 250)
s1000 = mp.fsum((-1) ** k / mp.mpf(2 * k + 1) for k in range(1000))
ok("p6", f"1,000 terms: the sum is {float(s1000):.4f}, four times it is 3.1406", round(float(4 * s1000), 4) == 3.1406)
# the handoff
a1, a2 = mp.atan(half), mp.atan(mp.mpf(1) / 3)
ok("x1", "tan⁻¹(1/2) = 26.565…°, tan⁻¹(1/3) = 18.434…°, together exactly 45°",
   str(D(a1)).startswith("26.565") and str(D(a2)).startswith("18.434") and abs(D(a1 + a2) - 45) < 1e-35)

SOURCES = [
    ("p5", "Madhava of Sangamagrama (Kerala, about 1350–1425) is credited with the arctangent series; none of his own "
           "texts survive; later Kerala texts (Nilakantha, Jyeshthadeva's Yuktibhasa, about 1530) attribute it to him."),
    ("p5", "James Gregory found the series in 1671; Leibniz in 1673."),
]
NOTES = [
    ("h6", "'what breaks the geometry the moment that height exceeds one?': the film never answers it, and p1 calls π "
           "'our opening riddle'. Fix: end the hook on π, or answer it once (a height above one never meets the circle)."),
    ("a1", "'literally': a banned word (CHANNEL_GROWTH_PLAYBOOK.md section 6). Fix: delete it."),
    ("s4", "'the curvature flattens horizontally': a circle's curvature never changes; its direction turns flat near the "
           "top. Fix: 'the circle flattens out'."),
    ("p5", "'This discovery belongs to Madhava': no text of his survives; it is credited to him by later Kerala texts. "
           "Fix: 'is credited to Madhava'."),
    ("p4", "'Expanding this curve yields 1 − 1/3 + 1/5 − 1/7': loose. 1/(1 + x²) expands to 1 − x² + x⁴ − …; the areas "
           "of those pieces from 0 to 1 are 1, 1/3, 1/5 …. The screen shows the steps."),
    ("p6", "'summing 1,000 terms yields 3.1406': the sum is 0.7851 (π/4); four times it is 3.1406. The screen shows ×4."),
    ("a3", "'1/sin(0.5) is 2.086' holds in radians (in degrees it would be 114.6). The screen says radians."),
]

fails = [c for c in checks if not c[2]]
for sid, name, good in checks:
    print(f"{'PASS' if good else 'FAIL'} {sid:3s} {name}")
for sid, s in SOURCES:
    print(f"SOURCE {sid:3s} {s}")
for sid, s in NOTES:
    print(f"NOTE {sid:3s} {s}")
print(f"\n{len(checks) - len(fails)} / {len(checks)} computed checks pass; {len(SOURCES)} sourced facts; {len(NOTES)} NOTE lines")
raise SystemExit(1 if fails else 0)
