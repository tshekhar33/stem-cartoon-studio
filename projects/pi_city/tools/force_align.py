#!/usr/bin/env python3
"""Word-level forced alignment of the narration to the script with pocketsphinx (bundled en-us model, offline).
usage: force_align.py narration.wav  -> audio/timing.forced.json (+ report). Script words map to spoken tokens
(x -> ex, dx -> dee ex, n -> en, hyphenated numbers split). Each word gets measured t0/t1; cue tags follow their word."""
import json, re, subprocess, sys
from pathlib import Path
from pocketsphinx import Decoder
HERE = Path(__file__).resolve().parents[1]
SPOKEN = {"y": ["why"], "x": ["ex"], "dx": ["dee", "ex"], "n": ["en"], "a": ["a"], "ph": ["p", "h"], "oughtred": ["ought", "red"], "millimetre": ["millimeter"], "e": ["e"], "r": ["r"], "engineers'": ["engineers"], "seismograph": ["seismic", "graph"], "alpge": ["alpoge"], "zu": ["zoo"], "chongzhi": ["chong", "jur"], "go-womp": ["go", "womp"], "gołąb": ["go", "womp"]}

sys.path.insert(0, str(HERE))
import script_source as _S                                                     # noqa: E402
# how this recording says Studio's numbers; the voice (Dan) reads "20 November" as "November twentieth"
SAY_ALIGN = dict(getattr(_S, "SAY", {}))
SAY_ALIGN.update({"20": "november", "November": "twentieth"})


def tokens(word):
    key = word.rstrip(".,?!:;\u2014")
    if key in SAY_ALIGN:
        return [t for t in re.split(r"[\s\-]+", SAY_ALIGN[key].lower()) if t]
    w = re.sub(r"[^a-z0-9\-']", "", word.lower().replace("\u2014", "-"))
    if w in SPOKEN: return SPOKEN[w]
    return [p for p in w.split("-") if p]

def main():
    wav = sys.argv[1]
    src = HERE / "audio" / "timing.planned.json"
    tm = json.load(open(src))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ar", "16000", "-ac", "1", "-f", "s16le", "-"], capture_output=True).stdout
    flat, owner = [], []
    for si, s in enumerate(tm["sentences"]):
        for wi, w in enumerate(s["words"]):
            for t in tokens(w["w"]): flat.append(t); owner.append((si, wi))
    dec = Decoder(samprate=16000, bestpath=False)
    missing = [t for t in set(flat) if dec.lookup_word(t) is None]
    if missing: sys.exit(f"not in dictionary: {missing}")
    dec.set_align_text(" ".join(flat))
    dec.start_utt(); dec.process_raw(raw, full_utt=True); dec.end_utt()
    segs = [(seg.word, seg.start_frame / 100.0, (seg.end_frame + 1) / 100.0) for seg in dec.seg()
            if seg.word not in ("<s>", "</s>", "<sil>", "(NULL)") and not seg.word.startswith("[")]
    segs = [(re.sub(r"\(\d+\)$", "", w), a, b) for w, a, b in segs]
    if len(segs) != len(flat):
        sys.exit(f"alignment returned {len(segs)} tokens for {len(flat)} expected")
    out = json.loads(json.dumps(tm)); out["planned"] = False
    times = {}
    for (w, a, b), (si, wi), exp in zip(segs, owner, flat):
        assert w == exp, (w, exp)
        t = times.setdefault((si, wi), [a, b]); t[1] = b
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
    out["duration"] = round(out["narration_end"] + 9.0, 3)
    json.dump(out, open(HERE / "audio" / "timing.forced.json", "w"), indent=1)
    for s in out["sentences"]: print(f"{s['id']:4} {s['start']:7.2f}-{s['end']:7.2f}  {s['text'][:60]}")
    print("narration end", out["narration_end"])

if __name__ == "__main__":
    main()
