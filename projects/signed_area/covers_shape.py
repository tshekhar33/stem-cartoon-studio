"""Small drawing helpers shared by the film and the covers' look."""
import math

from kit import paint
from ledger import CRIM


def loop(ctx, cx, cy, rx, ry, a=1.0, w=9.0):
    """the covers' hand-drawn red loop: one and a bit turns with a wobble"""
    if a <= 0.003:
        return
    import skia
    p = skia.Path()
    n = 220
    for i in range(n + 1):
        t = 2 * math.pi * 1.08 * i / n - 0.6
        k = 1 + 0.035 * math.sin(3 * t) + 0.05 * i / n
        q = (cx + rx * k * math.cos(t), cy + ry * k * math.sin(t))
        (p.lineTo if i else p.moveTo)(*q)
    ctx.c.drawPath(p, paint(CRIM, a, w))
