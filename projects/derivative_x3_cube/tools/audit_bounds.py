#!/usr/bin/env python3
"""Layout audit from the bounds registry (render with: python -m mograph.render --film film.py --bounds out.json --bounds-fps 10).
Checks every sampled instant for: text leaving the safe area, text in the reserved bottom band, text-text overlap or
< 2% frame width of clearance between unrelated text blocks."""
import json, sys
from itertools import combinations
W, H = 1920.0, 1080.0
SAFE_X, SAFE_Y = 96.0 - 2, 54.0 - 2
MIN_GAP = 0.02 * W            # 38.4 px
BOTTOM = H * 0.88

def family(rid):
    return ".".join(rid.split(".")[:2]) if rid.split(".")[0] in ("table", "nudge", "calc", "eq", "bar", "count", "ro", "graph", "readout") else rid

def overlap(a, b, pad=0.0):
    ax0, ay0, ax1, ay1 = a; bx0, by0, bx1, by1 = b
    return ax0 - pad < bx1 and bx0 - pad < ax1 and ay0 - pad < by1 and by0 - pad < ay1

def main(path, out_md=None):
    data = json.load(open(path))
    issues = {}
    for smp in data:
        t = smp["t"]; texts = [(b[0], tuple(b[1:5])) for b in smp["b"] if b[5] == "text"]
        for rid, bb in texts:
            if bb[0] < SAFE_X or bb[2] > W - SAFE_X or bb[1] < SAFE_Y or bb[3] > H - SAFE_Y:
                issues.setdefault(("safe", rid), []).append(t)
            if bb[1] > BOTTOM:
                issues.setdefault(("bottom-band", rid), []).append(t)
        for (ra, a), (rb, b) in combinations(texts, 2):
            if ra == rb: continue
            same = family(ra) == family(rb)
            if overlap(a, b) and not (same and {ra.split('.')[-1][:4], rb.split('.')[-1][:4]} & {'head', 'tail'} and ra.split('.')[:-1] == rb.split('.')[:-1] ):
                issues.setdefault(("overlap", ra, rb), []).append(t)
            elif overlap(a, b, MIN_GAP * 0.5) and not same:
                issues.setdefault(("tight", ra, rb), []).append(t)
    lines = [f"bounds audit: {len(data)} samples, {len(issues)} distinct findings"]
    for k, ts in sorted(issues.items(), key=lambda kv: (kv[0][0], kv[1][0])):
        lines.append(f"{k[0].upper():12s} {' / '.join(k[1:])}: {len(ts)} samples, {min(ts):.1f}s-{max(ts):.1f}s")
    txt = "\n".join(lines); print(txt)
    if out_md: open(out_md, "w").write("```\n" + txt + "\n```\n")
    return issues

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
