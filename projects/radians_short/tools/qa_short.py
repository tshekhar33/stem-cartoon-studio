"""Automated checks on a finished Short (preview or master).

    ~/.venv-manim/bin/python tools/qa_short.py SHORT.mp4 [OUT_PREFIX] [--ref ACCEPTED.mp4]

Reports, against the Short's own clock (src/short_timeline.py):
  container   codecs, profile, pixel format, size, frame rate, audio format, box order (fast start),
              subtitle streams (must be none: captions ship as a separate .srt)
  frames      decoded frame count against DURATION x FPS
  decode      any error while decoding every video and audio packet
  black       black frames (blackdetect, 0.1 s minimum)
  loudness    integrated loudness, loudness range and true peak (ebur128)
  motion      true freezes >= 1 s, stretches >= 2 s where nothing but ambient drift moves,
              low-motion runs >= 5 s, the largest frame-to-frame jumps, and the mean motion per
              second, optionally beside an accepted film (--ref) for a density comparison
With OUT_PREFIX it also writes OUT_PREFIX_sheet.jpg (one still every 2 s plus the last frame) and
OUT_PREFIX_cues_N.jpg (stills at every high-risk cue), both with YouTube Shorts' UI zones shaded.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "src"))
sys.path.insert(0, str(HERE / "tools"))
import short_scene as sc  # noqa: E402
from qa_stills import ZONES, to_px  # noqa: E402
from short_timeline import DURATION, FPS  # noqa: E402

W, H = 180, 320     # analysis size (portrait)
B = 10              # block size for the local-activity measure
LAG = 15            # frames: a quarter second at 60 fps catches slow fades of small labels


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration,bit_rate:stream=index,codec_type,codec_name,profile,pix_fmt,width,"
                          "height,r_frame_rate,sample_rate,channels,duration,color_space,color_primaries,"
                          "color_transfer", "-of", "json", str(path)],
                         check=True, capture_output=True, text=True).stdout
    return json.loads(out)


def top_boxes(path):
    """Top-level MP4 box names in file order (moov before mdat means fast start)."""
    names = []
    with open(path, "rb") as f:
        while True:
            head = f.read(8)
            if len(head) < 8:
                break
            size, name = int.from_bytes(head[:4], "big"), head[4:].decode("latin-1")
            if size == 1:
                size = int.from_bytes(f.read(8), "big")
                f.seek(size - 16, 1)
            elif size == 0:
                names.append(name)
                break
            else:
                f.seek(size - 8, 1)
            names.append(name)
    return names


def decode_errors(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "null", "-"],
                       capture_output=True, text=True)
    return r.returncode, r.stderr.strip()


def black_frames(path):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", str(path), "-vf", "blackdetect=d=0.1:pix_th=0.10",
                        "-an", "-f", "null", "-"], capture_output=True, text=True)
    return re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", r.stderr)


def loudness(path):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", str(path), "-vn", "-filter_complex", "ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True, text=True)
    tail = r.stderr[r.stderr.rfind("Summary:"):]
    get = lambda k: float(re.search(k + r":\s+(-?[\d.]+)", tail).group(1))  # noqa: E731
    return get("I"), get("LRA"), get("Peak")


def motion(path, w=W, h=H):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", str(path), "-vf",
                          f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    hist, diffs, local = [], [], []
    while True:
        buf = p.stdout.read(w * h)
        if len(buf) < w * h:
            break
        cur = np.frombuffer(buf, np.uint8).astype(np.int16).reshape(h, w)
        if hist:
            diffs.append(float(np.abs(cur - hist[-1]).mean()))
        if len(hist) == LAG:
            a = np.abs(cur - hist[0])
            local.append(float(a.reshape(h // B, B, w // B, B).mean(axis=(1, 3)).max()))
            hist.pop(0)
        hist.append(cur)
    p.wait()
    # diffs[k]: whole-frame change from frame k to k+1; local[k]: busiest block, frame k to k+LAG
    return np.array(diffs), np.array(local)


def runs(mask):
    out, start = [], None
    for i, v in enumerate(list(mask) + [False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            out.append((start, i - start))
            start = None
    return out


def stills(path, times, w, h):
    """The decoded frames shown at the given times, exactly (frame n = round(t x FPS)), in one pass."""
    idx = [min(max(round(t * FPS), 0), round(DURATION * FPS) - 1) for t in times]
    want = sorted(set(idx))
    expr = "+".join(f"eq(n\\,{n})" for n in want)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(path), "-vf",
                        f"select='{expr}',scale={w}:{h}", "-fps_mode", "passthrough", f"{tmp}/f%03d.png"],
                       check=True)
        got = {n: Image.open(f"{tmp}/f{k + 1:03d}.png").convert("RGB") for k, n in enumerate(want)}
    return [got[n] for n in idx]


def sheet(path, times, out, w=270, h=480, cols=6, labels=None):
    font = ImageFont.load_default()
    ims = stills(path, times, w, h)
    rows = (len(ims) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * w, rows * (h + 24)), (20, 20, 20))
    for i, (t, im) in enumerate(zip(times, ims)):
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        for (x0, y0), (x1, y1) in ZONES:
            d.rectangle([to_px(x0, y1, w, h), to_px(x1, y0, w, h)], fill=(255, 40, 40, 40),
                        outline=(255, 60, 60, 150))
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
        x, y = (i % cols) * w, (i // cols) * (h + 24)
        canvas.paste(im, (x, y + 24))
        lab = f"{t:.2f}s" + (f"  {labels[i]}" if labels else "")
        ImageDraw.Draw(canvas).text((x + 5, y + 6), lab, fill=(235, 235, 235), font=font)
    canvas.save(out, quality=88)
    return out


# High-risk cues: just before, at and after every state change the narration hangs on.
CUES = [
    (0.0, "frame 0"), (1 / FPS, "frame 1"), (0.10, "flip"), (0.45, "zoom out"), (0.85, "settled"),
    (sc.T_BREAKS - 0.05, "pre break"), (sc.T_BREAKS + 0.12, "break"), (sc.T_BREAKS + 0.6, "broken"),
    (sc.T_EVERY + 0.3, "every student"), (sc.T_GRAB - 0.05, "pre grab"), (sc.T_GRAB + 0.3, "grab"),
    (sc.T_RADIAN + 0.2, "RAD flip"), (sc.T_SINE + 0.5, "typing"), (sc.T_YOUGET + 0.2, "result"),
    (sc.T_EXACT + 0.4, "exactly"), (sc.T_NOW + 0.15, "fly start"), (sc.T_NOW + 0.35, "fly mid"),
    (sc.T_DEGREES + 0.2, "DEG flip"), (sc.DEG_KEYS[3][0], "retype"), (sc.T_BEFORE + 0.2, "before"),
    (sc.T_GUESS + 0.3, "guess"), (sc.T_SAME + 0.4, "countdown"), (sc.T_HIT - 0.04, "pre hit"),
    (sc.T_HIT + 0.04, "hit"), (sc.T_STAMP + 0.25, "57x"), (sc.T_SMALLER + 0.3, "smaller"),
    (sc.T_PAN0 - 0.03, "pre pan"), ((sc.T_PAN0 + sc.T_PAN1) / 2, "mid pan"), (sc.T_PAN1 + 0.05, "post pan"),
    (sc.T_SLOPE + 0.3, "slope"), (sc.T_COSINE + 0.3, "cosine"), (sc.T_NOTOTHER + 0.1, "stretch"),
    (sc.T_NOTOTHER + 0.4, "stretch mid"), (sc.T_NOTOTHER + 0.7, "stretched"), (sc.T_CUT - 0.02, "pre cut"),
    (sc.T_CUT + 0.02, "cut"), (28.62, "lift"), (29.3, "bend"), (29.8, "bent"), (30.4, "question"),
    (31.5, "never memorise"), (sc.T_CTA - 0.02, "pre CTA"), (sc.T_CTA + 0.25, "CTA in"),
    (sc.T_CTA + 0.6, "CTA"), (DURATION - 0.5 / FPS, "last frame"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("prefix", nargs="?")
    ap.add_argument("--ref")
    a = ap.parse_args()
    info = probe(a.path)
    print("container:", json.dumps(info["format"]))
    for s in info["streams"]:
        print("stream:", json.dumps(s))
    subs = [s for s in info["streams"] if s["codec_type"] == "subtitle"]
    print(f"subtitle streams: {len(subs)} ({'ok' if not subs else 'FAIL'})")
    boxes = top_boxes(a.path)
    fast = "moov" in boxes and "mdat" in boxes and boxes.index("moov") < boxes.index("mdat")
    print(f"top-level boxes: {' '.join(boxes)} -> fast start {'ok' if fast else 'FAIL'}")

    rc, err = decode_errors(a.path)
    print(f"full decode: exit {rc}, {'no errors' if not err else 'ERRORS: ' + err[:500]}")
    bl = black_frames(a.path)
    print(f"black stretches >= 0.1 s: {len(bl)}", ", ".join(f"{s}-{e}" for s, e in bl))
    i, lra, tp = loudness(a.path)
    print(f"loudness: {i:.1f} LUFS integrated, LRA {lra:.1f} LU, true peak {tp:.1f} dBTP")

    d, loc = motion(a.path)
    n = len(d) + 1
    clock = round(DURATION * FPS)
    print(f"frames decoded {n}, Short clock {clock}: {'ok' if n == clock else 'MISMATCH'}")
    freeze = [(s, l) for s, l in runs(d < 0.02) if l >= FPS]
    print(f"true freezes >= 1 s: {len(freeze)}", ", ".join(f"{s / FPS:.2f}s+{l / FPS:.2f}" for s, l in freeze))
    hold = sorted(((l + LAG, s) for s, l in runs(loc < 4.0) if l + LAG >= 2 * FPS), reverse=True)
    print(f"stretches >= 2 s with nothing but ambient drift moving: {len(hold)}",
          ", ".join(f"{s / FPS:.2f}s+{l / FPS:.2f}" for l, s in hold))
    per_s = [float(d[k:k + FPS].mean()) for k in range(0, len(d), FPS)]
    low = [(s, l) for s, l in runs(np.array(per_s) < 0.25) if l >= 5]
    print(f"low-motion runs >= 5 s (mean change < 0.25 per frame): {len(low)}",
          ", ".join(f"{s}s+{l}s" for s, l in low))
    print("mean motion per second:", " ".join(f"{v:.2f}" for v in per_s))
    print(f"mean motion, whole Short: {d.mean():.3f}; median {np.median(d):.3f}")
    top = np.argsort(d)[::-1][:10]
    print("largest frame-to-frame changes:", ", ".join(f"{(k + 1) / FPS:.2f}s ({d[k]:.1f})" for k in sorted(top)))
    if a.ref:
        info_r = probe(a.ref)
        vs = next(s for s in info_r["streams"] if s["codec_type"] == "video")
        rw, rh = int(vs["width"]), int(vs["height"])
        sw, sh = (320, 180) if rw > rh else (W, H)
        dr, _ = motion(a.ref, sw, sh)
        print(f"reference {pathlib.Path(a.ref).name}: mean motion {dr.mean():.3f}, median {np.median(dr):.3f}; "
              f"this Short / reference = {d.mean() / dr.mean():.2f}x")

    if a.prefix:
        times = list(np.arange(0.0, DURATION, 2.0)) + [DURATION - 0.5 / FPS]
        print("contact sheet:", sheet(a.path, times, f"{a.prefix}_sheet.jpg", cols=6))
        for k in range(0, len(CUES), 15):
            part = CUES[k:k + 15]
            print("cue sheet:", sheet(a.path, [t for t, _ in part], f"{a.prefix}_cues_{k // 15 + 1}.jpg",
                                      cols=5, labels=[lab for _, lab in part]))


if __name__ == "__main__":
    main()
