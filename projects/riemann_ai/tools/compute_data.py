"""Every number the film draws, computed once with mpmath and saved, so Manim never calls mpmath.

    ~/.venv-math/bin/python tools/compute_data.py analysis/riemann_data.json

Writes:
  zeros      imaginary parts of the first 100 nontrivial zeta zeros (all on Re s = 1/2)
  eta        partial sums of the alternating zeta series 1 - 2^-s + 3^-s - ... at the first zero,
             N = 0..4000, as [re, im]
  li_grid    [log10 x, li(x)] for x from 2 to 10^6 (Gauss's curve in the hook)
  zeta_real  [s, zeta(s)] for real s from 1.08 to 4 (the smooth sum)
  wave_x     x grid for the explicit formula, 1.5 to 12.5
  smooth     sum over n <= 3 of mu(n)/n * (li(y) - ln 2 + int_y^inf dt / (t (t^2 - 1) ln t)),
             y = x^(1/n): Riemann's smooth curve
  wave_k     the k-th zero's wave, sum over n of mu(n)/n * (-2 Re Ei(rho_k ln y)), for k = 1..100
  check      the largest gap between smooth + 100 waves and the true prime count, away from the jumps
"""
import json
import sys

import mpmath as mp

mp.mp.dps = 20
MU = {1: 1, 2: -1, 3: -1}


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def main(out):
    P = primes_upto(10 ** 6)
    zeros = [float(mp.zetazero(k).imag) for k in range(1, 101)]
    print("zeros", zeros[:3], len(zeros))

    rho1 = mp.mpc(0.5, zeros[0])
    acc, eta = mp.mpc(0), [[0.0, 0.0]]
    for n in range(1, 4001):
        acc += (-1) ** (n + 1) * mp.power(n, -rho1)
        eta.append([float(acc.real), float(acc.imag)])
    print("eta(rho1) by mpmath:", abs(mp.altzeta(rho1)), "partial sum N=4000:", eta[-1])

    li_grid = [[float(e), float(mp.li(mp.power(10, e)))] for e in mp.linspace(mp.log10(2), 6, 601)]

    zeta_real = [[float(s), float(mp.zeta(s))] for s in mp.linspace(1.08, 4, 293)]

    xs = [1.5 + 0.02 * i for i in range(551)]

    def tail(y):
        return mp.quad(lambda t: 1 / (t * (t * t - 1) * mp.log(t)), [y, mp.inf])

    smooth = []
    for x in xs:
        v = 0
        for n, m in MU.items():
            y = mp.power(x, mp.mpf(1) / n)
            v += mp.mpf(m) / n * (mp.li(y) - mp.log(2) + tail(y))
        smooth.append(float(v))
    waves = []
    for k, g in enumerate(zeros):
        rho = mp.mpc(0.5, g)
        row = []
        for x in xs:
            v = 0
            for n, m in MU.items():
                ly = mp.log(x) / n
                v += mp.mpf(m) / n * (-2 * mp.re(mp.ei(rho * ly)))
            row.append(round(float(v), 6))
        waves.append(row)
        if k % 10 == 9:
            print("waves done", k + 1)

    # check: smooth + 100 waves against the true prime count, at least 0.15 from any jump
    worst = 0.0
    for i, x in enumerate(xs):
        if min(abs(x - p) for p in P[:10]) < 0.15:
            continue
        pi = sum(1 for p in P[:10] if p <= x)
        approx = smooth[i] + sum(w[i] for w in waves)
        worst = max(worst, abs(approx - pi))
    print("largest gap from pi(x) with 100 zeros, away from jumps:", worst)

    data = {"zeros": zeros, "eta": eta, "li_grid": li_grid, "zeta_real": zeta_real,
            "wave_x": xs, "smooth": [round(v, 6) for v in smooth], "wave_k": waves,
            "check": {"pi_1e6": len(P), "li_1e6": float(mp.li(10 ** 6)),
                      "li_minus_pi": float(mp.li(10 ** 6)) - len(P),
                      "zeta2_10": float(sum(mp.mpf(1) / n ** 2 for n in range(1, 11))),
                      "zeta2_1000": float(sum(mp.mpf(1) / n ** 2 for n in range(1, 1001))),
                      "pi2_6": float(mp.pi ** 2 / 6),
                      "eta_at_rho1": float(abs(mp.altzeta(rho1))),
                      "x09_1e6": float(mp.power(10, 5.4)), "x78_1e6": float(mp.power(10, 5.25)),
                      "waves100_max_gap": worst}}
    json.dump(data, open(out, "w"))
    print(json.dumps(data["check"], indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
