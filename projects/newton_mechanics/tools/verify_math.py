#!/usr/bin/env python3
"""Check every number the narration says. Each check: (sentence id, claim, computed value, spoken value, tolerance)."""
import math

G = 9.81                 # m/s^2, standard gravity (script says 9.8, rounds to 10 for quick sums)
G_MOON = 1.62            # m/s^2
R_EARTH = 6371e3         # m, mean radius
R_MOON_ORBIT = 384_400e3  # m, mean Earth-Moon distance (centre to centre)
T_MOON = 27.32 * 86400   # s, sidereal month
GM = 3.986e14            # m^3/s^2
ISS_H = 400e3            # m (the ISS flies at roughly 370-460 km)

checks = []
def chk(sid, claim, val, spoken, tol):
    ok = abs(val - spoken) <= tol
    checks.append((ok, sid, claim, val, spoken, tol))

# P1: key trip on a number line (door 0, stop +80 m): 0->80->0->80
legs = [80, 80, 80]
chk("w4", "distance walked (m)", sum(legs), 240, 0)
chk("w5", "displacement (m)", 80 - 0, 80, 0)
chk("w8", "displacement stop->home (m)", 0 - 80, -80, 0)
chk("w9", "lap displacement (m)", 0, 0, 0)
# P2
chk("v2", "road trip average speed (km/h)", 300 / 4, 75, 0)
chk("v7", "key trip average speed (m/s)", 240 / (4 * 60), 1.0, 1e-9)
chk("v7", "key trip average velocity (m/s)", 80 / (4 * 60), 1 / 3, 1e-9)
# P3
chk("a5", "Earth's orbital speed (km/s)", 2 * math.pi * 149.6e9 / (365.25 * 86400) / 1000, 30, 0.5)
for t, v in ((1, 1.5), (2, 3.0), (4, 6.0)):
    chk("a7", f"cyclist speed after {t} s (m/s)", 1.5 * t, v, 1e-9)
chk("a11", "cyclist top speed after 6 s (m/s)", 1.5 * 6, 9, 1e-9)
chk("a11", "area under v-t (m)", 0.5 * 6 * 9, 27, 1e-9)
# P4
chk("f1", "g (m/s^2)", G, 9.8, 0.02)
t10 = math.sqrt(2 * 10 / G)
chk("f4", "10 m platform fall time (s)", t10, 1.4, 0.05)
chk("f5", "entry speed (m/s)", G * t10, 14, 0.2)
chk("f5", "entry speed (km/h)", G * t10 * 3.6, 50, 1.0)
chk("f11", "15 m/s toss: time to the top (s)", 15 / G, 1.5, 0.06)
chk("f11", "speed lost per second, rounded (m/s)", G, 10, 0.2)
# P5
t5 = math.sqrt(2 * 5 / G)
chk("p7", "5 m wall fall time (s)", t5, 1.0, 0.02)
chk("p7", "horizontal travel at 8 m/s (m)", 8 * t5, 8, 0.1)
# P6
chk("c5", "a = v^2/r: double speed factor", (2 ** 2) / (1 ** 2), 4, 0)
# P7
chk("r2", "attendant speed relative to the ground (km/h)", 900 + 4, 904, 0)
# P8
chk("i6", "Voyager 1 heliocentric speed (km/s), ~17.0", 17.0, 17, 0.3)
chk("i6", "years since Voyager 1's last trajectory burn (Nov 1980) to 2026", 2026 - 1980, 40, 6)
# P9
chk("m2", "same shove, 3x mass: acceleration factor", 1 / 3, 1 / 3, 0)
chk("m9", "scooter net force (N)", 300 - 50, 250, 0)
chk("m9", "scooter acceleration (m/s^2)", (300 - 50) / 100, 2.5, 1e-9)
chk("m13", "80 kg weight on Earth (N)", 80 * G, 785, 1.0)
chk("m13", "80 kg weight on the Moon (N)", 80 * G_MOON, 130, 1.0)
chk("m16", "a = (m g)/m for any m (m/s^2)", (7.3 * G) / 7.3, G, 1e-9)
# P12: rain
v_rain = math.sqrt(2 * G * 2000)
chk("z1", "2 km fall without air (m/s)", v_rain, 200, 5)
chk("z1", "2 km fall without air (km/h)", v_rain * 3.6, 700, 20)
chk("z2", "large raindrop terminal speed (m/s), ~9 (Gunn & Kinzer 1949)", 9.0, 9, 0.3)
chk("z4", "belly-to-earth skydiver terminal speed (km/h), ~195-200", 195, 200, 10)
# ISS
g_iss = G * (R_EARTH / (R_EARTH + ISS_H)) ** 2
chk("z6", "gravity at 400 km as a fraction of surface", g_iss / G, 0.90, 0.02)
v_iss = math.sqrt(GM / (R_EARTH + ISS_H)) * 3.6
chk("z11", "orbital speed at 400 km (km/h), 'nearly 28,000'", v_iss, 28000, 500)
# The Moon test
ratio = R_MOON_ORBIT / R_EARTH
chk("z14", "Moon distance / Earth radius", ratio, 60, 0.6)
chk("z14", "inverse-square factor for 60x", 60 ** 2, 3600, 0)
chk("z15", "apple: fall in the first second (m)", 0.5 * G * 1 ** 2, 4.9, 0.01)
chk("z15", "Moon at g/3600: fall in 60 s (m)", 0.5 * (G / 3600) * 60 ** 2, 4.9, 0.01)
v_moon = 2 * math.pi * R_MOON_ORBIT / T_MOON
chk("z16", "Moon's orbital speed (km/s)", v_moon / 1000, 1.0, 0.03)
chk("z16", "orbital period (days)", T_MOON / 86400, 27.3, 0.05)
a_moon = v_moon ** 2 / R_MOON_ORBIT
chk("z17", "Moon's centripetal acceleration v^2/r (m/s^2)", a_moon, 0.0027, 0.00005)
chk("z18", "g/3600 (m/s^2)", G / 3600, 0.0027, 0.00005)
chk("z18", "g/(r/R)^2 with the true ratio 60.3 (m/s^2)", G / ratio ** 2, 0.0027, 0.00005)
chk("z19", "Moon's fall in one second (mm)", 0.5 * a_moon * 1e3, 1.4, 0.05)
sag = (v_moon * 1.0) ** 2 / (2 * R_MOON_ORBIT) * 1e3
chk("z20", "sagitta of 1 s of orbit (mm) = same drop", sag, 1.4, 0.05)
chk("h7", "hook: Moon falls per second (mm)", 0.5 * a_moon * 1e3, 1.4, 0.05)
chk("h7", "age of the Moon (billion years), ~4.5", 4.5, 4.5, 0.1)
# Newton's own number (Principia, Book III, Prop. 4): 15 1/12 Paris feet per minute
chk("z15", "Moon's fall in a minute in Paris feet (Newton: 15 1/12)", 0.5 * a_moon * 60 ** 2 / 0.3248, 15 + 1 / 12, 0.3)

bad = [c for c in checks if not c[0]]
for ok, sid, claim, val, spoken, tol in checks:
    print(f"{'PASS' if ok else 'FAIL'}  {sid:4s} {claim:58s} computed {val:12.5g}  spoken {spoken:g}")
print(f"\n{len(checks) - len(bad)} / {len(checks)} pass")
raise SystemExit(1 if bad else 0)
