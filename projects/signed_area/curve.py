"""The one curve of the film (and the covers): a half-sine hump of area 5 above the axis, then a half-sine dip of area
8 below it, joined with matching slopes at the crossing. Checked in tools/verify_math.py."""
import math

W1 = 2.0                                   # hump width
K = 5 * math.pi / (2 * W1 * W1)            # height/width ratio shared by both arches (slopes match at the crossing)
H1 = K * W1                                # hump height (about 3.93)
W2 = W1 * math.sqrt(8 / 5)                 # dip width (about 2.53)
H2 = K * W2                                # dip depth (about 4.97)
X_END = W1 + W2


def f(x):
    if 0 <= x <= W1:
        return H1 * math.sin(math.pi * x / W1)
    if W1 < x <= X_END:
        return -H2 * math.sin(math.pi * (x - W1) / W2)
    return 0.0


def running(x):
    """the running total (the tank's level): integral of f from 0 to x, in closed form"""
    if x <= 0:
        return 0.0
    if x <= W1:
        return H1 * W1 / math.pi * (1 - math.cos(math.pi * x / W1))
    if x <= X_END:
        return 5.0 - H2 * W2 / math.pi * (1 - math.cos(math.pi * (x - W1) / W2))
    return -3.0
