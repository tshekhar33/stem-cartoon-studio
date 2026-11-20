"""The film's machines, as numbers. Every ratio on screen and on the covers comes from here, and
tools/verify_math.py checks each one.

TRAIN: a simple three-gear train (hook and climax). Gear 1 has 60 teeth, gear 2 has 30, gear 3 has 6 (a clock-style
pinion). Pitch radius is proportional to the tooth count (one module for all three), so the teeth mesh.
  one turn of gear 1 turns gear 2 by 60/30 = 2 turns; one turn of gear 2 turns gear 3 by 30/6 = 5 turns;
  so gear 3 turns 2 x 5 = 10 times. Meshing gears turn opposite ways: angle rates are -2 and -5, product +10.

ELLIPSES: two identical elliptical gears, each turning about one focus, axles 2a apart (chapter 2). They roll without
slipping; the contact point stays on the line between the axles, r1 + r2 = 2a, and the speed ratio is r1/r2.

PATHS: chapter 3's split. x feeds two trains: path A (x2 then x3 = 6) and path B (x4); a differential adds them:
6 + 4 = 10, the opening's x10 again. (A differential's carrier turns at the average (a + b)/2; its 2:1 output stage
makes the sum.)
"""
import math

# --- the three-gear train -------------------------------------------------------------------------------------------
TEETH = (60, 30, 6)
MODULE = 8.0                                   # px of pitch diameter per tooth at 1080p: r = MODULE * N / 2


def pitch_r(n, module=MODULE):
    return module * n / 2.0


def train_rates(teeth=TEETH):
    """signed angle rates of each gear when gear 1 turns at +1 (meshing reverses the direction)"""
    rates = [1.0]
    for a, b in zip(teeth, teeth[1:]):
        rates.append(-rates[-1] * a / b)
    return rates


def stage_ratios(teeth=TEETH):
    """the speed-up of each mesh (magnitudes): x2, x5"""
    return [a / b for a, b in zip(teeth, teeth[1:])]


# --- the elliptical pair ---------------------------------------------------------------------------------------------
EA, EE = 150.0, 0.6                            # semi-major axis (px) and eccentricity
EC = EA * EE                                   # focus offset from the centre
EP = EA * (1 - EE * EE)                        # semi-latus rectum


def rho(theta):
    """distance from the pivot focus to the ellipse at polar angle theta (0 = the nearest vertex)"""
    return EP / (1 + EE * math.cos(theta))


def driven_angle(alpha):
    """polar angle on the driven ellipse that touches the driver's point at polar angle alpha: rho(beta) = 2a - rho(alpha),
    on the same side of the axis, so the two arcs roll"""
    r2 = 2 * EA - rho(alpha)
    cb = (EP / r2 - 1) / EE
    cb = max(-1.0, min(1.0, cb))
    b = math.acos(cb)
    a = alpha % (2 * math.pi)
    return b if a <= math.pi else 2 * math.pi - b


def ratio_at(alpha):
    """speed of the driven gear over the driver's when the contact is at the driver's polar angle alpha: r1 / r2"""
    r1 = rho(alpha)
    return r1 / (2 * EA - r1)


# --- chapter 3: two paths and a differential ---------------------------------------------------------------------------
PATH_A = (2.0, 3.0)                            # x -> u (x2), u -> a (x3)
PATH_B = (4.0,)                                # x -> b (x4)


def path_total():
    a = PATH_A[0] * PATH_A[1]
    b = PATH_B[0]
    carrier = (a + b) / 2.0                    # a differential averages its two inputs
    return a, b, 2.0 * carrier                 # the 2:1 output stage makes the sum
