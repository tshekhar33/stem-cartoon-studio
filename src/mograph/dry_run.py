"""Draw every frame of a film (all motion-blur samples, no bloom, no post) at a small scale and report any exception,
before a long render does it for you at minute ten.

usage: PYTHONPATH=src .venv/bin/python -m mograph.dry_run --film projects/x/film.py [--workers 4] [--scale 0.15]
"""
import argparse
import importlib.util
import multiprocessing as mp
import time
import traceback


def _work(args):
    path, scale, k0, step = args
    from mograph.ctx import Ctx
    spec = importlib.util.spec_from_file_location("film", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    f = m.Film(scale)
    ctx = Ctx(scale, *getattr(f, "frame", (1920, 1080)))
    n = int(round(f.duration * f.fps))
    bad = []
    for k in range(k0, n, step):
        t = k / f.fps
        for off, _w in f.blur_samples(t):
            try:
                ctx.begin(t + off)
                f.draw(ctx, t + off)
            except Exception as e:                      # noqa: BLE001 (report everything)
                bad.append((round(t + off, 3), repr(e)[:160], traceback.format_exc().splitlines()[-3:]))
                break
    return len(range(k0, n, step)), bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--film", required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--scale", type=float, default=0.15)
    a = ap.parse_args()
    t0 = time.time()
    with mp.Pool(a.workers) as pool:
        res = pool.map(_work, [(a.film, a.scale, k, a.workers) for k in range(a.workers)])
    frames = sum(r[0] for r in res)
    bad = sorted(b for r in res for b in r[1])
    print(f"dry run: {frames} frames drawn in {time.time() - t0:.0f} s; {len(bad)} frames with errors")
    for t, e, tb in bad[:15]:
        print(f"  t={t}: {e}")
        for line in tb:
            print("     ", line)
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
