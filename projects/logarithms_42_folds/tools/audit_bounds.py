#!/usr/bin/env python3
"""Layout audit from the text-bounds registry (render with: python -m mograph.render --film film.py --bounds out.json
--bounds-fps 10). Flags text leaving the title-safe area, text in the bottom caption band, and text-text overlaps
between different strings. Findings are grouped by string pair and listed with the time span they cover."""
import json, sys
from itertools import combinations
W, H = 1920.0, 1080.0
SAFE_X, SAFE_Y = 96.0 - 2, 54.0 - 2
BOTTOM = H * 0.90

def overlap(a, b, pad=0.0):
    return a[0] - pad < b[2] and b[0] - pad < a[2] and a[1] - pad < b[3] and b[1] - pad < a[3]

def main(path, out_txt=None):
    data = json.load(open(path))
    issues = {}
    for smp in data:
        t = smp["t"]
        texts = [(b[0], tuple(b[1:5])) for b in smp["b"] if b[5] == "text" and b[3] > -50 and b[1] < W + 50 and b[2] > -50]
        texts = [(r, bb) for r, bb in texts if bb[2] > 0 and bb[0] < W]                  # on screen (page pans excluded)
        for rid, bb in texts:
            if bb[0] < SAFE_X or bb[2] > W - SAFE_X or bb[1] < SAFE_Y or bb[3] > H - SAFE_Y:
                issues.setdefault(("safe", rid), []).append(t)
            if bb[1] > BOTTOM:
                issues.setdefault(("bottom-band", rid), []).append(t)
        for (ra, a), (rb, b) in combinations(texts, 2):
            if ra == rb: continue
            if overlap(a, b, -3.0):
                issues.setdefault(("overlap", ra, rb), []).append(t)
    lines = [f"bounds audit: {len(data)} samples, {len(issues)} distinct findings"]
    for k, ts in sorted(issues.items(), key=lambda kv: (kv[0][0], kv[1][0])):
        lines.append(f"{k[0].upper():12s} {' / '.join(k[1:])}: {len(ts)} samples, {min(ts):.1f}s-{max(ts):.1f}s")
    txt = "\n".join(lines); print(txt)
    if out_txt: open(out_txt, "w").write(txt + "\n")
    return issues

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
