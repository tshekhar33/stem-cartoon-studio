"""Automated checks on an assembled preview or master.

    ~/.venv-manim/bin/python tools/qa_preview.py FILM.mp4 [SHEET.png]

Reports container facts, the frame count against the film clock, frame-to-frame motion
(true freezes, holds where only the background ripples move, the largest jumps) and the pixel
change across every chapter cut compared with the frames around it, both over the whole frame
(a layout that jumps) and in the busiest 8x8 block at full resolution (one small object that
changes style or position, which the whole-frame mean averages away). With SHEET.png it also
writes a contact sheet with one still every 8 seconds.
"""
import json
import pathlib
import subprocess
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
from chapter import BOUNDS, FILM_END  # noqa: E402
from chapter import FPS  # noqa: E402

W, H = 320, 180
B = 10      # block size for the local-activity measure
LAG = 15    # frames: a half-second window catches slow fades of small labels


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration:stream=codec_type,codec_name,width,height,r_frame_rate,"
                          "sample_rate,channels,duration", "-of", "json", str(path)],
                         check=True, capture_output=True, text=True).stdout
    return json.loads(out)


def motion(path):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", str(path), "-vf",
                          f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                         stdout=subprocess.PIPE)
    hist, diffs, local = [], [], []
    while True:
        buf = p.stdout.read(W * H)
        if len(buf) < W * H:
            break
        cur = np.frombuffer(buf, np.uint8).astype(np.int16).reshape(H, W)
        if hist:
            diffs.append(float(np.abs(cur - hist[-1]).mean()))
        if len(hist) == LAG:
            a = np.abs(cur - hist[0])
            local.append(float(a.reshape(H // B, B, W // B, B).mean(axis=(1, 3)).max()))
            hist.pop(0)
        hist.append(cur)
    p.wait()
    # diffs[k]: whole-frame change from frame k to k+1
    # local[k]: busiest 10x10 block's change from frame k to frame k+LAG
    return np.array(diffs), np.array(local)


def frame_at(path, i, w, h):
    """Decoded frame i (grey, full size); seeking half a frame early lands exactly on it."""
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{(i - 0.5) / FPS:.4f}", "-i", str(path),
                          "-frames:v", "1", "-vf", "format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).astype(np.int16).reshape(h, w)


def block_max(a, b, blk=8):
    h, w = (a.shape[0] // blk) * blk, (a.shape[1] // blk) * blk
    d = np.abs(a - b)[:h, :w].reshape(h // blk, blk, w // blk, blk).mean(axis=(1, 3))
    iy, ix = np.unravel_index(np.argmax(d), d.shape)
    return float(d.max()), (int(ix) * blk, int(iy) * blk)


def runs(mask):
    out, start = [], None
    for i, v in enumerate(list(mask) + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            out.append((start, i - start))
            start = None
    return out


def main(path, sheet=None):
    info = probe(path)
    print("container:", json.dumps(info["format"]))
    for s in info["streams"]:
        print("stream:", json.dumps(s))
    d, loc = motion(path)
    n = len(d) + 1
    film = round(FILM_END * FPS)
    print(f"frames decoded {n}, film clock {film}: {'ok' if n == film else 'MISMATCH'}")

    freeze = [(s, l) for s, l in runs(d < 0.02) if l >= FPS]
    print(f"true freezes >= 1 s: {len(freeze)}",
          ", ".join(f"{s / FPS:.1f}s+{l / FPS:.1f}" for s, l in freeze))
    # a still stretch of L frames shows up as a run of L - LAG quiet windows
    hold = sorted(((l + LAG, s) for s, l in runs(loc < 4.0) if l + LAG >= 2.5 * FPS), reverse=True)
    print(f"stretches >= 2.5 s with nothing but the ripples moving: {len(hold)}",
          ", ".join(f"{s / FPS:.1f}s+{l / FPS:.1f}" for l, s in hold[:15]))

    print("chapter cuts (change across the cut vs the median of the 10 frame pairs around it):")
    for scene, (a, _) in list(BOUNDS.items())[1:]:
        k = round(a * FPS) - 1          # diffs[k]: last frame of the previous chapter -> first of this
        around = np.concatenate([d[k - 5:k], d[k + 1:k + 6]])
        med = float(np.median(around))
        flag = "JUMP?" if d[k] > max(1.0, 4 * med) else "ok"
        print(f"  {a:8.3f}s into {scene:14s} cut {d[k]:6.2f}  around {med:5.2f}  {flag}")
    vs = next(x for x in info["streams"] if x["codec_type"] == "video")
    fw, fh = int(vs["width"]), int(vs["height"])
    print("chapter cuts, busiest 8x8 block at full size (cut pair vs the 4 pairs around it):")
    for scene, (a, _) in list(BOUNDS.items())[1:]:
        f0 = round(a * FPS)
        fr = {i: frame_at(path, i, fw, fh) for i in range(f0 - 3, f0 + 3)}
        cut_v, where = block_max(fr[f0 - 1], fr[f0])
        nb = [block_max(fr[i], fr[i + 1])[0] for i in (f0 - 3, f0 - 2, f0, f0 + 1)]
        flag = "JUMP?" if cut_v > max(12.0, 3 * max(nb)) else "ok"
        print(f"  {a:8.3f}s into {scene:14s} cut {cut_v:6.1f} at x={where[0]:3d} y={where[1]:3d}  "
              f"around {' '.join(f'{x:5.1f}' for x in nb)}  {flag}")
    top = np.argsort(d)[::-1][:8]
    print("largest frame-to-frame changes:",
          ", ".join(f"{(k + 1) / FPS:.2f}s ({d[k]:.1f})" for k in sorted(top)))

    if sheet:
        from PIL import Image, ImageDraw
        import tempfile
        ts = np.arange(4.0, FILM_END, 8.0)
        ims = []
        with tempfile.TemporaryDirectory() as tmp:
            for i, t in enumerate(ts):
                f = pathlib.Path(tmp) / f"{i}.png"
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.3f}", "-i", str(path),
                                "-frames:v", "1", "-vf", "scale=427:240", str(f)], check=True)
                im = Image.open(f).convert("RGB")
                ImageDraw.Draw(im).rectangle([0, 0, 64, 16], fill=(0, 0, 0))
                ImageDraw.Draw(im).text((4, 3), f"{int(t // 60)}:{t % 60:04.1f}", fill=(255, 255, 255))
                ims.append(im)
        cols = 5
        rows = (len(ims) + cols - 1) // cols
        out = Image.new("RGB", (427 * cols, 240 * rows), "white")
        for i, im in enumerate(ims):
            out.paste(im, ((i % cols) * 427, (i // cols) * 240))
        out.save(sheet)
        print(f"contact sheet: {sheet} ({len(ims)} stills)")


if __name__ == "__main__":
    main(*sys.argv[1:3])
