"""Precompute the maths behind the pictures (zeros, explicit-formula curves, error and race data).

    ~/.venv-manim/bin/python tools/precompute.py      -> analysis/rdata.json

pi(x) ~ R(x) - sum_k 2 Re R(x^rho_k) - 1/ln x + arctan(pi/ln x)/pi   (Riemann's explicit formula, Riesel-Gohl form),
with R(y) = sum_n mu(n)/n li(y^(1/n)) and li(x^rho) = Ei(rho ln x) for complex rho.
"""
import json
import pathlib

import mpmath as mp
import numpy as np

mp.mp.dps = 20
OUT = pathlib.Path(__file__).resolve().parent.parent / "analysis" / "rdata.json"
MU = [0, 1, -1, -1, 0, -1, 1, -1, 0, 0, 1, -1, 0, -1, 1, 1, 0]
KMAX = 100

zeros = [float(mp.zetazero(k).imag) for k in range(1, KMAX + 1)]
xs = np.linspace(1.6, 60, 500)


def wave(x, g):
    """2 Re R(x^rho) for rho = 1/2 + i g."""
    lx = mp.log(x)
    rho = mp.mpc(0.5, g)
    s = 0
    for n in range(1, 16):
        if MU[n] == 0 or x ** (1 / n) < 1.05:
            continue
        s += MU[n] / n * mp.ei(rho * lx / n)
    return float(2 * mp.re(s))


base = [float(mp.riemannr(x) - 1 / mp.log(x) + mp.atan(mp.pi / mp.log(x)) / mp.pi) for x in xs]
W = [[wave(x, g) for x in xs] for g in zeros]
# primes, error data, race
N = 10 ** 6
s = np.ones(N + 1, bool)
s[:2] = False
for i in range(2, 1001):
    if s[i]:
        s[i * i::i] = False
P = np.nonzero(s)[0]
pi_cum = np.cumsum(s)
ex = np.unique(np.round(np.geomspace(2657, N, 900)).astype(int))
ex = np.unique(np.concatenate([ex, np.linspace(2657, N, 900).astype(int)]))
err = [float(mp.li(int(x)) - pi_cum[x]) for x in ex]
ceil_ = [float(mp.sqrt(x) * mp.log(x) / (8 * mp.pi)) for x in ex]
rx = np.linspace(0, N, 301).astype(int)
race = {d: [int(((P <= x) & (P % 10 == d)).sum()) for x in rx] for d in (1, 3, 7, 9)}
OUT.write_text(json.dumps({"zeros": zeros, "xs": xs.tolist(), "base": base, "waves": W,
                           "primes_1000": P[P < 1000].tolist(), "ex": ex.tolist(), "err": err, "ceil": ceil_,
                           "rx": rx.tolist(), "race": race}))
print("ok", len(ex), err[-1], ceil_[-1], {d: v[-1] for d, v in race.items()})
