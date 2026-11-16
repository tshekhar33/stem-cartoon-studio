"""The one curve of the film (and the covers), sized to Studio's chosen script: a half-sine hump of area 3 above the
axis, then a half-sine dip of area 5 below it (depth exactly 5 at the bottom), joined with matching slopes. The car
chapter reads the same shape with its axes scaled by ten (30 forward, 50 back). Checked in tools/verify_math.py."""
import math

K = 10 / math.pi                           # height/width ratio shared by both arches (slopes match at the crossing)
W2 = math.pi / 2                           # dip width: area 2*K*W2^2/pi = 5 and depth K*W2 = 5
H2 = K * W2                                # dip depth (5)
W1 = math.sqrt(3 * math.pi / (2 * K))      # hump width: area 3
H1 = K * W1                                # hump height (about 3.87)
X_END = W1 + W2
A_POS, A_NEG = 3.0, 5.0


def f(x):
    if 0 <= x <= W1:
        return H1 * math.sin(math.pi * x / W1)
    if W1 < x <= X_END:
        return -H2 * math.sin(math.pi * (x - W1) / W2)
    return 0.0


def running(x):
    """the running total: integral of f from 0 to x, in closed form"""
    if x <= 0:
        return 0.0
    if x <= W1:
        return H1 * W1 / math.pi * (1 - math.cos(math.pi * x / W1))
    if x <= X_END:
        return A_POS - H2 * W2 / math.pi * (1 - math.cos(math.pi * (x - W1) / W2))
    return A_POS - A_NEG
