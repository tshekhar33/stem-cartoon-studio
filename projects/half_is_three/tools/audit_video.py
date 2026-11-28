#!/usr/bin/env python3
"""Video audits on a rendered file: black frames, freeze, motion-density low runs, cue response latency, contact sheets.
usage: audit_video.py video.mp4 outdir"""
import json, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parents[1]

def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)

def decode_small(video, w=240, h=135):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", str(video), "-vf", f"scale={w}:{h}:flags=area,format=gray", "-f", "rawvideo", "-"],
                         stdout=subprocess.PIPE)
    buf = p.stdout.read(); p.wait()
    return np.frombuffer(buf, np.uint8).reshape(-1, h, w).astype(np.float32)

def main(video, outdir):
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    rep = []
    info = json.loads(run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate,nb_frames,duration,codec_name,pix_fmt", "-of", "json", str(video)]).stdout)["streams"][0]
    rep.append(f"video: {info}")
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-vf", "blackdetect=d=0.05:pic_th=0.98:pix_th=0.03,freezedetect=n=-55dB:d=1.4", "-an", "-f", "null", "-"])
    blk = [l for l in r.stderr.splitlines() if "black_start" in l]; frz = [l for l in r.stderr.splitlines() if "freeze_start" in l or "freeze_duration" in l]
    rep.append(f"black segments: {len(blk)}"); rep += ["  " + l.split("]")[-1].strip() for l in blk[:12]]
    rep.append(f"freeze events (>=1.4 s identical at -55 dB): {len(frz)//2 if frz else 0}"); rep += ["  " + l.split("]")[-1].strip() for l in frz[:20]]
    fr = decode_small(video); n = len(fr); fps = 30.0
    d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))                   # mean abs diff per frame step
    rep.append(f"frames decoded {n}; motion density mean {d.mean():.3f} median {np.median(d):.3f} (0-255 scale, 240x135)")
    thr = max(0.03, 0.25 * float(np.median(d)))
    runs, start = [], None
    for i, v in enumerate(d):
        if v < thr and start is None: start = i
        if (v >= thr or i == len(d) - 1) and start is not None:
            if (i - start) / fps >= 1.0: runs.append((start / fps, i / fps))
            start = None
    rep.append(f"low-motion runs >= 1.0 s (diff < {thr:.3f}): {len(runs)}")
    rep += [f"  {a:6.1f}s - {b:6.1f}s ({b-a:.1f}s)" for a, b in sorted(runs, key=lambda x: x[0] - x[1])[:15]]
    long5 = [(a, b) for a, b in runs if b - a >= 5]
    rep.append(f"low-motion runs >= 5 s: {len(long5)}")
    # cue response: activity just after a cue vs just before
    tm = json.load(open(HERE / "audio" / "timing.json")); cues = {}
    for s in tm["sentences"]: cues.update(s["cues"])
    slow = []
    for k, tc in sorted(cues.items(), key=lambda kv: kv[1]):
        i = int(tc * fps)
        if i + 8 >= len(d): continue
        pre = d[max(0, i - 12):i - 3].mean(); post = d[i:i + 7].mean()
        if post < pre * 1.15 and post < 3 * thr * 1.5:
            slow.append((k, tc, pre, post))
    rep.append(f"cues with no visible activity rise within 0.23 s: {len(slow)} of {len(cues)}")
    rep += [f"  {k:8s} {tc:7.2f}s  pre {pre:.2f}  post {post:.2f}" for k, tc, pre, post in slow]
    (out / "video_audit.txt").write_text("\n".join(rep)); print("\n".join(rep))
    # contact sheets
    for name, step in (("contact_10s", 10), ("contact_semantic", None)):
        if step:
            times = list(np.arange(5, n / fps, step))
        else:
            times = sorted({round(s["start"] + 0.4, 1) for s in tm["sentences"]})
        tiles = []
        for t in times:
            f = out / f"_t{t:07.2f}.png"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", str(video), "-frames:v", "1", "-vf", "scale=320:-1", str(f)])
            tiles.append(f)
        cols = 6
        rows = (len(tiles) + cols - 1) // cols
        lst = (out / f"{name}.txt").resolve(); lst.write_text("".join(f"file '{p.resolve()}'\nduration 1\n" for p in tiles))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-vf", f"tile={cols}x{rows}:padding=4:color=black", "-frames:v", "1", str((out / f"{name}.png").resolve())])
        for p in tiles: p.unlink()
        lst.unlink()

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
