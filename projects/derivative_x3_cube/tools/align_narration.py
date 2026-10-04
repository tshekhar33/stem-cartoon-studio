#!/usr/bin/env python3
"""Align the planned cue sheet to a real narration recording without a speech model.
usage: align_narration.py narration.wav [--silence-db -34] [--min-gap 0.16]

Two levels:
1. sentences: speech segments (ffmpeg silencedetect) are split into the 38 scripted sentences by dynamic
   programming (cost: squared log ratio of measured vs planned duration);
2. phrases: inside each sentence, every detected pause is snapped to the nearest punctuation boundary
   (, . : ?) estimated by syllable count; words are then distributed by syllables over the SPOKEN parts
   of each phrase (pauses excluded). Cue tags follow the word they were planned on.
Reads the planned sheet (audio/timing.planned.json if present, else audio/timing.json) and writes
audio/timing.measured.json. Sentence and phrase boundaries are measured; word onsets inside a phrase are
syllable-proportional estimates."""
import json, re, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from retime_from_audio import speech_segments, assign   # noqa: E402

HERE = Path(__file__).resolve().parents[1]
SYL_OVERRIDE = {"x": 1, "dx": 2, "n": 1, "a": 1}          # spoken "ex", "dee ex"


def syllables(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    if w in SYL_OVERRIDE: return SYL_OVERRIDE[w]
    if not w: return 1
    groups = re.findall(r"[aeiouy]+", w)
    n = len(groups)
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1: n -= 1
    return max(1, n)


def speech_within(segs, a, b):
    """speech sub-intervals of [a, b]."""
    out = []
    for s, e in segs:
        s2, e2 = max(s, a), min(e, b)
        if e2 - s2 > 1e-3: out.append((s2, e2))
    return out or [(a, b)]


def speech_time_map(parts):
    """map a fraction of spoken time (0..1) to a clock time, skipping pauses."""
    tot = sum(e - s for s, e in parts)
    def f(u):
        target = u * tot
        for s, e in parts:
            if target <= (e - s) + 1e-9: return s + target
            target -= (e - s)
        return parts[-1][1]
    return f, tot


def main():
    wav = sys.argv[1]
    db = float(sys.argv[sys.argv.index("--silence-db") + 1]) if "--silence-db" in sys.argv else -34.0
    gap = float(sys.argv[sys.argv.index("--min-gap") + 1]) if "--min-gap" in sys.argv else 0.16
    src = HERE / "audio" / ("timing.planned.json" if (HERE / "audio" / "timing.planned.json").exists() else "timing.json")
    tm = json.load(open(src))
    assert tm.get("planned"), f"{src} is not the planned sheet"
    segs, dur = speech_segments(wav, db, gap)
    planned = [s["end"] - s["start"] for s in tm["sentences"]]
    groups = assign(segs, planned)
    out = json.loads(json.dumps(tm)); out["planned"] = False
    report = []
    for s, (a, b) in zip(out["sentences"], groups):
        words = s["words"]
        # cue tag -> planned word index (cue time equals a word onset in the planned sheet)
        cue_idx = {k: min(range(len(words)), key=lambda i: abs(words[i]["t0"] - v)) for k, v in s["cues"].items()}
        syl = [syllables(w["w"]) for w in words]
        # phrases: split after words ending in punctuation
        phrases, cur = [], []
        for i, w in enumerate(words):
            cur.append(i)
            if re.search(r"[,.:?;!]$", w["w"]): phrases.append(cur); cur = []
        if cur: phrases.append(cur)
        parts = speech_within(segs, a, b)
        pauses = [(parts[k][1], parts[k + 1][0]) for k in range(len(parts) - 1)]
        f, tot = speech_time_map(parts)
        cum, tsyl = [], sum(syl)
        acc = 0
        for ph in phrases[:-1]:
            acc += sum(syl[i] for i in ph); cum.append(acc / tsyl)
        est = [f(u) for u in cum]                                 # estimated clock time of each phrase boundary
        # snap: each pause (longest first) claims the nearest free boundary within 0.9 s
        bound = [None] * len(est)
        for (p0, p1) in sorted(pauses, key=lambda p: p[0] - p[1]):
            mid = 0.5 * (p0 + p1)
            cands = [k for k in range(len(est)) if bound[k] is None and abs(est[k] - mid) < 0.9]
            # keep monotonic order with already-snapped boundaries
            cands = [k for k in cands if all((bound[j] is None) or ((j < k) == (bound[j][1] <= p0 + 1e-6)) for j in range(len(est)))]
            if cands:
                k = min(cands, key=lambda k: abs(est[k] - mid)); bound[k] = (p0, p1)
        # phrase intervals: snapped boundaries are exact; others by syllables between the neighbouring snapped points
        edges = [(a, a)] + [bd for bd in bound] + [(b, b)]
        known = [i for i, e in enumerate(edges) if e is not None]
        for i0, i1 in zip(known[:-1], known[1:]):
            if i1 - i0 > 1:
                seg_a, seg_b = edges[i0][1], edges[i1][0]
                sub = speech_within(segs, seg_a, seg_b); g, _ = speech_time_map(sub)
                ph_syl = [sum(syl[j] for j in phrases[k]) for k in range(i0, i1)]
                tot_s = sum(ph_syl); acc = 0
                for k in range(i0 + 1, i1):
                    acc += ph_syl[k - 1 - i0]; tt = g(acc / tot_s); edges[k] = (tt, tt)
        for k, ph in enumerate(phrases):
            pa, pb = edges[k][1], edges[k + 1][0]
            sub = speech_within(segs, pa, pb); g, _ = speech_time_map(sub)
            tot_s = sum(syl[i] for i in ph); acc = 0
            for i in ph:
                words[i]["t0"] = round(g(acc / tot_s), 3); acc += syl[i]; words[i]["t1"] = round(g(acc / tot_s), 3)
        s["start"], s["end"] = round(a, 3), round(b, 3)
        s["cues"] = {k: words[i]["t0"] for k, i in cue_idx.items()}
        report.append(f"{s['id']:4} {a:7.2f}-{b:7.2f}  phrases {len(phrases):2d}  pauses {len(pauses):2d}  snapped {sum(x is not None for x in bound)}")
    for act in out["acts"]:
        ss = [s for s in out["sentences"] if s["act"] == act["id"]]
        act["start"], act["end"] = ss[0]["start"], ss[-1]["end"]
    out["narration_end"] = out["sentences"][-1]["end"]
    out["duration"] = round(out["narration_end"] + 9.0, 3)
    if src.name == "timing.json":
        shutil.copy(HERE / "audio" / "timing.json", HERE / "audio" / "timing.planned.json")
    json.dump(out, open(HERE / "audio" / "timing.measured.json", "w"), indent=1)
    print("\n".join(report))
    print(f"recording {dur:.2f}s; narration end {out['narration_end']:.2f}s (planned {tm['narration_end']:.2f}s); film {out['duration']:.2f}s")


if __name__ == "__main__":
    main()
