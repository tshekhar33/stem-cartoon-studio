#!/usr/bin/env python3
"""Check every number in the RECORDED narration (script_source.py). (id, claim, computed, spoken, tolerance)."""
import math

G = 9.81
R_EARTH = 6371e3
R_MOON = 384_400e3
T_MOON = 27.32 * 86400
GM = 3.986e14
checks = []
def chk(sid, claim, val, spoken, tol):
    checks.append((abs(val - spoken) <= tol, sid, claim, val, spoken, tol))

a_moon = (2 * math.pi * R_MOON / T_MOON) ** 2 / R_MOON
chk("h11", "Moon's fall below its straight line in 1 s (mm)", 0.5 * a_moon * 1e3, 1.4, 0.05)
chk("h11", "age of the Moon (billion years)", 4.5, 4.5, 0.1)
# strobe: flashes every 0.1 s
for i, cm in ((1, 5), (2, 20), (3, 45), (4, 80)):
    chk("s3", f"fall after flash {i} (cm)", 0.5 * G * (0.1 * i) ** 2 * 100, cm, 2.0)
chk("s6", "B's sideways step at 2 m/s per 0.1 s (cm)", 2.0 * 0.1 * 100, 20, 0)
t5 = math.sqrt(2 * 5 / G)
chk("s14", "5 m fall time (s)", t5, 1.0, 0.02)
chk("s15", "8 m/s for that time (m)", 8 * t5, 8, 0.1)
chk("m16", "speed gained per second of fall (m/s)", G, 10, 0.2)
chk("o4", "Earth's curve drops below a tangent over 8 km (m)", 8000 ** 2 / (2 * R_EARTH), 5, 0.1)
chk("o5", "fall in the first second (m)", 0.5 * G, 5, 0.1)
chk("o6", "speed whose 1 s drop matches the curve (km/s)", math.sqrt(G * R_EARTH) / 1000, 8, 0.1)
v_iss = math.sqrt(GM / (R_EARTH + 400e3))
chk("o12", "orbital speed at 400 km (km/s), 'nearly eight'", v_iss / 1000, 7.7, 0.1)
chk("o14", "gravity at 400 km vs the ground", (R_EARTH / (R_EARTH + 400e3)) ** 2, 0.90, 0.02)
chk("n1", "Moon's orbital speed (km/s)", 2 * math.pi * R_MOON / T_MOON / 1000, 1.0, 0.03)
chk("n3", "Moon distance / Earth radius", R_MOON / R_EARTH, 60, 0.6)
chk("n5", "60 x 60", 60 * 60, 3600, 0)
chk("n6", "ball's fall in its first second (m)", 0.5 * G, 5, 0.1)
chk("n8", "4.9 m / 3600 (mm)", 0.5 * G / 3600 * 1e3, 1.4, 0.05)
chk("n11", "sagitta of a 1 km chord on the Moon's orbit (mm)", 1000 ** 2 / (2 * R_MOON) * 1e3, 1.4, 0.1)
chk("n13", "both numbers agree (mm)", abs(0.5 * G / 3600 * 1e3 - 0.5 * a_moon * 1e3), 0.0, 0.05)
chk("n17", "Moon's orbital eccentricity (slightly oval)", 0.0549, 0.055, 0.001)
chk("n17", "Moon's recession (cm per year), 'about four'", 3.8, 4, 0.3)
chk("e3", "table ball's sideways speed in the strobe (m/s)", 0.20 / 0.1, 2, 0)
chk("e5", "5, 20, 45 = 5 x 1, 5 x 4, 5 x 9", 5 * 9, 45, 0)
bad = [c for c in checks if not c[0]]
for ok, sid, claim, val, spoken, tol in checks:
    print(f"{'PASS' if ok else 'FAIL'}  {sid:4s} {claim:56s} computed {val:12.5g}  spoken {spoken:g}")
print(f"\n{len(checks) - len(bad)} / {len(checks)} pass")
raise SystemExit(1 if bad else 0)
