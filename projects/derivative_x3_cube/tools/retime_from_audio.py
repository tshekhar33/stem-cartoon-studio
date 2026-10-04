#!/usr/bin/env python3
"""Re-lock the film to the REAL narration recording.
usage: retime_from_audio.py narration.wav [--silence-db -34] [--min-gap 0.16]
Detects speech segments, assigns them to the 38 scripted sentences by dynamic programming (the split whose sentence
durations best match the planned ones), then linearly maps every word time and cue tag inside each sentence to the
measured start/end. Writes audio/timing.measured.json and backs up audio/timing.json -> timing.planned.json.
Word-level cues are proportional until a forced aligner is available; sentence boundaries are measured."""
import json, math, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]

def speech_segments(wav, db, gap):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", wav, "-af", f"silencedetect=noise={db}dB:d={gap}", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav], capture_output=True, text=True).stdout)
    segs, t = [], 0.0
    sil = list(zip(starts, ends + [dur] * (len(starts) - len(ends))))
    for s, e in sil:
        if s - t > 0.05: segs.append((t, s))
        t = e
    if dur - t > 0.05: segs.append((t, dur))
    return segs, dur

def assign(segs, planned):
    """DP: split m speech segments into len(planned) consecutive groups; cost = squared log duration ratio."""
    m, n = len(segs), len(planned)
    tot_seg = segs[-1][1] - segs[0][0]; k = tot_seg / sum(planned)
    INF = 1e18
    best = [[INF] * (m + 1) for _ in range(n + 1)]; prev = [[0] * (m + 1) for _ in range(n + 1)]
    best[0][0] = 0.0
    for i in range(1, n + 1):
        for j in range(i, m - (n - i) + 1):
            for p in range(i - 1, j):
                dur = segs[j - 1][1] - segs[p][0]
                c = best[i - 1][p] + math.log(max(dur, 1e-3) / (k * planned[i - 1])) ** 2
                if c < best[i][j]: best[i][j] = c; prev[i][j] = p
    groups, j = [], m
    for i in range(n, 0, -1):
        p = prev[i][j]; groups.append((segs[p][0], segs[j - 1][1])); j = p
    return groups[::-1]

def main():
    wav = sys.argv[1]
    db = float(sys.argv[sys.argv.index("--silence-db") + 1]) if "--silence-db" in sys.argv else -34.0
    gap = float(sys.argv[sys.argv.index("--min-gap") + 1]) if "--min-gap" in sys.argv else 0.16
    tm = json.load(open(HERE / "audio" / "timing.json"))
    if not tm.get("planned"):
        sys.exit("audio/timing.json is not the planned timing; restore timing.planned.json first")
    segs, dur = speech_segments(wav, db, gap)
    if len(segs) < len(tm["sentences"]):
        sys.exit(f"only {len(segs)} speech segments for {len(tm['sentences'])} sentences: lower --silence-db or --min-gap")
    planned = [s["end"] - s["start"] for s in tm["sentences"]]
    groups = assign(segs, planned)
    out = json.loads(json.dumps(tm)); out["planned"] = False
    for s, (a, b) in zip(out["sentences"], groups):
        t0, t1 = s["start"], s["end"]; f = lambda x: round(a + (x - t0) / (t1 - t0) * (b - a), 3)
        s["start"], s["end"] = round(a, 3), round(b, 3)
        for w in s["words"]: w["t0"], w["t1"] = f(w["t0"]), f(w["t1"])
        s["cues"] = {k: f(v) for k, v in s["cues"].items()}
    out["narration_end"] = out["sentences"][-1]["end"]
    out["duration"] = round(out["narration_end"] + 9.0, 3)
    shutil.copy(HERE / "audio" / "timing.json", HERE / "audio" / "timing.planned.json")
    json.dump(out, open(HERE / "audio" / "timing.measured.json", "w"), indent=1)
    print(f"measured narration {out['narration_end']:.2f}s vs planned {tm['narration_end']:.2f}s; wrote audio/timing.measured.json")
    print("next: cp audio/timing.measured.json audio/timing.json; re-run tools/make_audio.py; re-render proof and master")

if __name__ == "__main__":
    main()
