"""Easing curves (all map [0,1] -> ~[0,1]; inputs are clamped)."""
import math

def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x

def lerp(a, b, t):
    return a + (b - a) * t

def linear(t): return clamp(t)
def smooth(t):
    t = clamp(t); return t * t * (3 - 2 * t)
def smoother(t):
    t = clamp(t); return t * t * t * (t * (6 * t - 15) + 10)
def in_quad(t): t = clamp(t); return t * t
def out_quad(t): t = clamp(t); return 1 - (1 - t) ** 2
def in_cubic(t): t = clamp(t); return t ** 3
def out_cubic(t): t = clamp(t); return 1 - (1 - t) ** 3
def in_out_cubic(t):
    t = clamp(t); return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2
def out_quart(t): t = clamp(t); return 1 - (1 - t) ** 4
def in_out_quart(t):
    t = clamp(t); return 8 * t ** 4 if t < 0.5 else 1 - (-2 * t + 2) ** 4 / 2
def out_expo(t):
    t = clamp(t); return 1.0 if t >= 1 else 1 - 2 ** (-10 * t)
def in_expo(t):
    t = clamp(t); return 0.0 if t <= 0 else 2 ** (10 * t - 10)
def in_out_expo(t):
    t = clamp(t)
    if t <= 0: return 0.0
    if t >= 1: return 1.0
    return 2 ** (20 * t - 10) / 2 if t < 0.5 else (2 - 2 ** (-20 * t + 10)) / 2
def out_back(t, s=1.70158):
    t = clamp(t) - 1; return 1 + t * t * ((s + 1) * t + s)
def in_back(t, s=1.70158):
    t = clamp(t); return t * t * ((s + 1) * t - s)
def out_elastic(t, p=0.38):
    t = clamp(t)
    if t in (0.0, 1.0): return t
    return 2 ** (-10 * t) * math.sin((t - p / 4) * (2 * math.pi) / p) + 1
def spring(t, zeta=0.55, cycles=2.2):
    """Underdamped step response normalised to unit duration (a settle with 1-2 visible overshoots)."""
    t = clamp(t)
    if t >= 1: return 1.0
    w = 2 * math.pi * cycles
    wd = w * math.sqrt(1 - zeta ** 2)
    k = zeta / math.sqrt(1 - zeta ** 2)
    env = math.exp(-zeta * w * t)
    return 1 - env * (math.cos(wd * t) + k * math.sin(wd * t))
def there_and_back(t):
    t = clamp(t); return 1 - abs(2 * t - 1) ** 2 if False else math.sin(math.pi * t)
def pulse(t, period=1.6, lo=0.0, hi=1.0):
    """Closed cycle (for holds): smooth oscillation between lo and hi."""
    return lo + (hi - lo) * 0.5 * (1 - math.cos(2 * math.pi * t / period))

def bezier(x1, y1, x2, y2):
    """CSS/AE-style cubic-bezier easing."""
    def f(x):
        x = clamp(x)
        lo, hi = 0.0, 1.0
        for _ in range(30):
            m = (lo + hi) / 2
            bx = 3 * (1 - m) ** 2 * m * x1 + 3 * (1 - m) * m ** 2 * x2 + m ** 3
            if bx < x: lo = m
            else: hi = m
        m = (lo + hi) / 2
        return 3 * (1 - m) ** 2 * m * y1 + 3 * (1 - m) * m ** 2 * y2 + m ** 3
    return f

def prog(t, t0, dur, ease=smooth):
    """0..1 progress of an event starting at t0 lasting dur."""
    return ease(clamp((t - t0) / dur)) if dur > 0 else (1.0 if t >= t0 else 0.0)

def window(t, a, b, fi=0.3, fo=0.3, ease=smooth):
    """Visibility envelope: 0 before a, fades in over fi, 1 until b-fo, fades out by b."""
    if t <= a or t >= b: return 0.0
    return min(ease((t - a) / fi) if fi > 0 else 1.0, ease((b - t) / fo) if fo > 0 else 1.0)
