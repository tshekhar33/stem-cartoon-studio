#!/usr/bin/env python3
"""Robust word-level forced alignment for long narrations (pocketsphinx, offline).

A single 400 s alignment can fall off the grammar, so the narration is split into acts at long pauses chosen by
dynamic programming against each act's share of syllables, and every act is aligned on its own audio window.
If an act fails, it is split further at sentence boundaries (same DP, smaller windows) until every piece aligns.
usage: force_align_chunked.py narration.wav  -> audio/timing.forced.json
"""
import json, math, re, subprocess, sys
from pathlib import Path
import numpy as np
from pocketsphinx import Decoder

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from force_align import tokens            # noqa: E402  (word -> spoken tokens map)
from build_script import syl              # noqa: E402

SR = 16000

def pauses(wav, db=-38, d=0.25):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", wav, "-af", f"silencedetect=noise={db}dB:d={d}",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
    return list(zip(st, en))

def split_points(units, pz, t0, t1, minpause):
    """Choose len(units)-1 pauses in (t0, t1) so cumulative time matches cumulative syllables (DP)."""
    cand = [(a, b) for a, b in pz if a > t0 + 0.3 and b < t1 - 0.3 and b - a >= minpause]
    k = len(units) - 1
    if k == 0: return []
    if len(cand) < k: return None
    w = np.array(units, float); target = np.cumsum(w)[:-1] / w.sum()
    pos = np.array([((a + b) / 2 - t0) / (t1 - t0) for a, b in cand])
    INF = 1e18; n = len(cand)
    best = np.full((k + 1, n + 1), INF); prev = np.zeros((k + 1, n + 1), int); best[0, 0] = 0.0
    for i in range(1, k + 1):
        for j in range(i, n + 1):
            for p in range(i - 1, j):
                c = best[i - 1, p] + (pos[j - 1] - target[i - 1]) ** 2 * 100 - 0.02 * (cand[j - 1][1] - cand[j - 1][0])
                if c < best[i, j]: best[i, j] = c; prev[i, j] = p
    j = int(np.argmin(best[k, k:])) + k
    out = []
    for i in range(k, 0, -1):
        out.append(cand[j - 1]); j = prev[i, j]
    return out[::-1]

def align_window(raw, t0, t1, flat):
    a, b = max(0, int((t0 - 0.12) * SR) * 2), int((t1 + 0.12) * SR) * 2
    dec = Decoder(samprate=SR, bestpath=False, beam=1e-60, wbeam=1e-40, pbeam=1e-60)
    dec.set_align_text(" ".join(flat))
    dec.start_utt(); dec.process_raw(raw[a:b], full_utt=True); dec.end_utt()
    segs = dec.seg()
    if segs is None: return None
    off = a / 2 / SR
    out = [(re.sub(r"\(\d+\)$", "", s.word), off + s.start_frame / 100.0, off + (s.end_frame + 1) / 100.0) for s in segs
           if s.word not in ("<s>", "</s>", "<sil>", "(NULL)") and not s.word.startswith("[")]
    return out if [w for w, _, _ in out] == flat else None

def main():
    wav = sys.argv[1]
    tm = json.load(open(HERE / "audio" / "timing.planned.json"))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ar", str(SR), "-ac", "1", "-f", "s16le", "-"],
                         capture_output=True).stdout
    dur = len(raw) / 2 / SR
    pz = pauses(wav)
    speech0 = pz[0][1] if pz and pz[0][0] < 0.05 else 0.0
    speech1 = pz[-1][0] if pz and pz[-1][1] > dur - 0.05 else dur
    S = tm["sentences"]
    sent_syl = [sum(syl(re.sub(r"[^\w\-]", "", w["w"])) for w in s["words"]) for s in S]
    dec0 = Decoder(samprate=SR)
    miss = {t for s in S for w in s["words"] for t in tokens(w["w"]) if dec0.lookup_word(t) is None}
    if miss: sys.exit(f"not in dictionary: {sorted(miss)}")
    times = {}

    def solve(idx, t0, t1, depth=0):
        flat, owner = [], []
        for si in idx:
            for wi, w in enumerate(S[si]["words"]):
                for t in tokens(w["w"]): flat.append(t); owner.append((si, wi))
        res = align_window(raw, t0, t1, flat)
        if res is not None:
            for (w, a, b), key in zip(res, owner):
                tt = times.setdefault(key, [a, b]); tt[1] = b
            print(f"{'  ' * depth}aligned {S[idx[0]]['id']}..{S[idx[-1]]['id']}  {t0:7.2f}-{t1:7.2f}")
            return True
        if len(idx) == 1:
            print(f"{'  ' * depth}FAILED {S[idx[0]]['id']} {t0:.2f}-{t1:.2f}"); return False
        half = [idx[: len(idx) // 2], idx[len(idx) // 2:]]
        units = [sum(sent_syl[i] for i in h) for h in half]
        for mp in (0.30, 0.20, 0.12):
            sp = split_points(units, pz, t0, t1, mp)
            if sp: break
        if not sp:
            print(f"{'  ' * depth}no split for {S[idx[0]]['id']}..{S[idx[-1]]['id']}"); return False
        cut_a, cut_b = sp[0]
        return solve(half[0], t0, cut_a + 0.05, depth + 1) and solve(half[1], cut_b - 0.05, t1, depth + 1)

    acts = [[i for i, s in enumerate(S) if s["act"] == a["id"]] for a in tm["acts"]]
    units = [sum(sent_syl[i] for i in g) for g in acts]
    cuts = split_points(units, pz, speech0, speech1, 0.55)
    if cuts is None: sys.exit("could not find act boundaries")
    bounds = [speech0] + [x for c in cuts for x in c] + [speech1]
    ok = True
    for g, (t0, t1) in zip(acts, zip(bounds[0::2], bounds[1::2])):
        ok &= solve(g, max(0.0, t0 - 0.05), min(dur, t1 + 0.05))
    if not ok: sys.exit("alignment incomplete")
    out = json.loads(json.dumps(tm)); out["planned"] = False
    for si, s in enumerate(out["sentences"]):
        cue_idx = {k: min(range(len(s["words"])), key=lambda i: abs(s["words"][i]["t0"] - v)) for k, v in s["cues"].items()}
        for wi, w in enumerate(s["words"]):
            w["t0"], w["t1"] = round(times[(si, wi)][0], 3), round(times[(si, wi)][1], 3)
        s["start"], s["end"] = s["words"][0]["t0"], s["words"][-1]["t1"]
        s["cues"] = {k: s["words"][i]["t0"] for k, i in cue_idx.items()}
    for act in out["acts"]:
        ss = [s for s in out["sentences"] if s["act"] == act["id"]]
        act["start"], act["end"] = ss[0]["start"], ss[-1]["end"]
    out["narration_end"] = out["sentences"][-1]["end"]
    out["duration"] = round(out["narration_end"] + 12.0, 3)
    mono = [w["t0"] for s in out["sentences"] for w in s["words"]]
    assert all(b >= a - 1e-6 for a, b in zip(mono, mono[1:])), "non-monotonic word times"
    json.dump(out, open(HERE / "audio" / "timing.forced.json", "w"), indent=1)
    for a in out["acts"]: print(f"  {a['id']:4s} {a['start']:7.2f}-{a['end']:7.2f}")
    print("narration end", out["narration_end"], "film", out["duration"])

if __name__ == "__main__":
    main()
