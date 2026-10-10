"""Frame renderer + ffmpeg pipe.   python -m mograph.render --film path/film.py --scale 0.5 --out out.mp4
A film module exposes class Film(scale) with: duration, fps, draw(ctx, t), blur_samples(t), bloom(t), post_params(t).
Optional: frame = (w, h) logical size (default 1920x1080, e.g. (1080, 1920) for vertical Shorts)."""
import argparse, importlib.util, json, multiprocessing as mp, os, subprocess, sys, time
import numpy as np

_G = {}

def load_film(path, scale):
    spec = importlib.util.spec_from_file_location("film_mod", path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod.Film(scale)

def _init(path, scale):
    from .ctx import Ctx
    from .fx import Post
    _G["film"] = load_film(path, scale); _G["ctx"] = Ctx(scale, *getattr(_G["film"], "frame", (1920, 1080)))
    _G["post"] = Post(_G["ctx"].w, _G["ctx"].h, scale)

def render_frame(film, ctx, post, t, fidx):
    acc = None
    for off, w in film.blur_samples(t):
        ctx.bloom = film.bloom(t + off)
        ctx.begin(t + off); film.draw(ctx, t + off)
        arr = ctx.finish()[..., :3].astype(np.float32)
        acc = arr * w if acc is None else acc + arr * w
    rgba = np.clip(acc + 0.5, 0, 255).astype(np.uint8)
    return post.apply(rgba, fidx, **film.post_params(t))

def _job(a):
    fidx, t = a
    return fidx, render_frame(_G["film"], _G["ctx"], _G["post"], t, fidx).tobytes()

def _bounds_job(a):
    fidx, t = a
    ctx = _G["ctx"]; ctx.bloom = (1, 1); ctx.begin(t); _G["film"].draw(ctx, t)
    return fidx, t, list(ctx.bounds)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--film", required=True); ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--out"); ap.add_argument("--audio"); ap.add_argument("--t0", type=float, default=0.0)
    ap.add_argument("--t1", type=float, default=None); ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--crf", type=int, default=18); ap.add_argument("--preset", default="medium")
    ap.add_argument("--stills", default=None, help="comma list of times -> PNGs in --still-dir")
    ap.add_argument("--still-dir", default="stills"); ap.add_argument("--bounds", default=None)
    ap.add_argument("--bounds-fps", type=float, default=10.0)
    a = ap.parse_args()
    film = load_film(a.film, a.scale); fps = film.fps
    ctxm = mp.get_context("spawn")
    t_start = time.time()
    if a.stills:
        from PIL import Image
        os.makedirs(a.still_dir, exist_ok=True)
        ts = [float(x) for x in a.stills.split(",")]
        jobs = [(int(round(t * fps)), t) for t in ts]
        with ctxm.Pool(min(a.workers, len(jobs)), initializer=_init, initargs=(a.film, a.scale)) as pool:
            fw, fh = getattr(film, "frame", (1920, 1080))
            for (fi, b), t in zip(pool.imap(_job, jobs), ts):
                w, h = int(round(fw * a.scale)), int(round(fh * a.scale))
                Image.fromarray(np.frombuffer(b, np.uint8).reshape(h, w, 3)).save(f"{a.still_dir}/t{t:08.3f}.png")
        print(f"stills done {len(ts)} in {time.time()-t_start:.1f}s"); return
    if a.bounds:
        t1 = a.t1 if a.t1 is not None else film.duration
        n = int((t1 - a.t0) * a.bounds_fps)
        jobs = [(i, a.t0 + i / a.bounds_fps) for i in range(n)]
        out = []
        with ctxm.Pool(a.workers, initializer=_init, initargs=(a.film, a.scale)) as pool:
            for fi, t, bl in pool.imap(_bounds_job, jobs, chunksize=8): out.append({"t": t, "b": bl})
        json.dump(out, open(a.bounds, "w")); print(f"bounds {len(out)} samples in {time.time()-t_start:.1f}s"); return
    t1 = a.t1 if a.t1 is not None else film.duration
    n0, n1 = int(round(a.t0 * fps)), int(round(t1 * fps))
    fw, fh = getattr(film, "frame", (1920, 1080))
    w, h = int(round(fw * a.scale)), int(round(fh * a.scale))
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-"]
    if a.audio: cmd += ["-i", a.audio]
    cmd += ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", a.preset, "-crf", str(a.crf),
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-movflags", "+faststart"]
    if a.audio: cmd += ["-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2"]
    cmd += [a.out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    jobs = [(i, i / fps) for i in range(n0, n1)]
    done = 0
    with ctxm.Pool(a.workers, initializer=_init, initargs=(a.film, a.scale)) as pool:
        for fi, b in pool.imap(_job, jobs, chunksize=3):
            ff.stdin.write(b); done += 1
            if done % 150 == 0:
                el = time.time() - t_start
                print(f"  {done}/{len(jobs)} frames  {el:.0f}s  eta {el/done*(len(jobs)-done):.0f}s", flush=True)
    ff.stdin.close(); rc = ff.wait()
    print(f"rendered {len(jobs)} frames ({len(jobs)/fps:.2f}s) -> {a.out} in {time.time()-t_start:.0f}s rc={rc}")
    sys.exit(rc)

if __name__ == "__main__":
    main()
