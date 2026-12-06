#!/usr/bin/env python3
"""Anchor-based word alignment for long narrations (pocketsphinx, offline; no model downloads).

1. Free recognition of the whole file in pause-bounded chunks (en-us model) -> recognised words with times.
2. Needleman-Wunsch alignment of the script's spoken tokens to the recognised words -> anchors.
3. Each sentence is force-aligned on its own window [first anchor - margin, last anchor + margin], bounded by
   the neighbouring sentences' anchors. A sentence that fails falls back to syllable interpolation between the
   nearest anchors, and is reported.
usage: align_anchor.py narration.wav  -> audio/timing.forced.json, audio/alignment_report.txt
"""
import json, re, subprocess, sys
from pathlib import Path
from pocketsphinx import Decoder

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, str(HERE))
from force_align import tokens            # noqa: E402
from build_script import syl              # noqa: E402

SR = 16000
FILLERS = ("<s>", "</s>", "<sil>", "(NULL)")
CUSTOM = {"cosine": "K OW S AY N", "radian": "R EY D IY AH N", "reciprocals": "R IH S IH P R AH K AH L Z",
          "exponential's": "EH K S P OW N EH N SH AH L Z", "logarithm's": "L AA G ER IH DH AH M Z",
          "velocity's": "V AH L AA S AH T IY Z", "position's": "P AH Z IH SH AH N Z", "sine's": "S AY N Z",
          "function's": "F AH NG K SH AH N Z", "readouts": "R IY D AW T S", "flattens": "F L AE T AH N Z",
          "hexagon's": "HH EH K S AH G AA N Z", "leibniz's": "L AY B N IH T S IH Z",
          "multipliers": "M AH L T AH P L AY ER Z", "alpoge": "AE L P AH G EY", "claude's": "K L AO D Z",
          "furman": "F ER M AH N", "conrey": "K AA N R IY", "levent": "L EH V AH N T", "wobbles": "W AA B AH L Z",
          "madhava": "M AA D AH V AH", "radians": "R EY D IY AH N Z", "converges": "K AH N V ER JH AH Z",
          "parallelepiped": "P EH R AH L EH L AH P AY P EH D", "parallelogram": "P EH R AH L EH L AH G R AE M",
          "inverts": "IH N V ER T S", "maths": "M AE TH S", "oiler's": "OY L ER Z",
          "survivals": "S ER V AY V AH L Z", "chong": "CH AO NG", "jur": "JH ER", "womp": "W AA M P",
          "favourite": "F EY V ER IH T",
          "hexagons": "HH EH K S AH G AA N Z", "pi's": "P AY Z", "pip's": "P IH P S", "square's": "S K W EH R Z"}
# words missing from the bundled en-us dictionary

def mkdec(**kw):
    d = Decoder(samprate=SR, **kw)
    for w, ph in CUSTOM.items():
        if d.lookup_word(w) is None:
            d.add_word(w, ph, True)
    return d

def load_raw(wav):
    return subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ar", str(SR), "-ac", "1", "-f", "s16le", "-"],
                          capture_output=True).stdout

def pauses(wav, db=-38, d=0.3):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", wav, "-af", f"silencedetect=noise={db}dB:d={d}",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    return list(zip([float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)],
                    [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]))

def recognise(raw, pz, dur, max_len=22.0):
    cuts, t = [0.0], 0.0
    mids = [(a + b) / 2 for a, b in pz]
    while t + max_len < dur:
        cand = [m for m in mids if t + 6 < m < t + max_len]
        nxt = cand[-1] if cand else t + max_len
        cuts.append(nxt); t = nxt
    cuts.append(dur)
    dec = mkdec()
    words = []
    for a, b in zip(cuts[:-1], cuts[1:]):
        dec.start_utt(); dec.process_raw(raw[int(a * SR) * 2:int(b * SR) * 2], full_utt=True); dec.end_utt()
        for s in dec.seg() or []:
            w = re.sub(r"\(\d+\)$", "", s.word)
            if w in FILLERS or w.startswith("["): continue
            words.append((w, a + s.start_frame / 100.0, a + (s.end_frame + 1) / 100.0))
    return words

def nw(script, rec):
    """Global alignment; returns list of (i_script, j_rec) matched pairs (equal or near-equal words)."""
    n, m = len(script), len(rec)
    def sc(a, b):
        if a == b: return 3
        if len(a) > 2 and len(b) > 2 and a[:3] == b[:3]: return 1
        return -1
    G = -1
    D = [[0] * (m + 1) for _ in range(n + 1)]
    P = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): D[i][0] = i * G; P[i][0] = 1
    for j in range(1, m + 1): D[0][j] = j * G; P[0][j] = 2
    for i in range(1, n + 1):
        si = script[i - 1]
        for j in range(1, m + 1):
            best, p = D[i - 1][j - 1] + sc(si, rec[j - 1][0]), 0
            if D[i - 1][j] + G > best: best, p = D[i - 1][j] + G, 1
            if D[i][j - 1] + G > best: best, p = D[i][j - 1] + G, 2
            D[i][j], P[i][j] = best, p
    pairs, i, j = [], n, m
    while i > 0 and j > 0:
        if P[i][j] == 0:
            if sc(script[i - 1], rec[j - 1][0]) > 0: pairs.append((i - 1, j - 1))
            i -= 1; j -= 1
        elif P[i][j] == 1: i -= 1
        else: j -= 1
    return pairs[::-1]

def force(raw, t0, t1, flat):
    a, b = max(0, int(t0 * SR) * 2), int(t1 * SR) * 2
    dec = mkdec(bestpath=False)
    dec.set_align_text(" ".join(flat))
    dec.start_utt(); dec.process_raw(raw[a:b], full_utt=True); dec.end_utt()
    segs = dec.seg()
    if segs is None: return None
    off = a / 2 / SR
    out = [(re.sub(r"\(\d+\)$", "", s.word), off + s.start_frame / 100.0, off + (s.end_frame + 1) / 100.0)
           for s in segs if s.word not in FILLERS and not s.word.startswith("[")]
    return out if [w for w, _, _ in out] == flat else None

def main():
    wav = sys.argv[1]
    tm = json.load(open(HERE / "audio" / "timing.planned.json"))
    excl = set(sys.argv[sys.argv.index("--exclude") + 1].split(",")) if "--exclude" in sys.argv else set()
    unrec = [s for s in tm["sentences"] if s["act"] in excl]
    tm["sentences"] = [s for s in tm["sentences"] if s["act"] not in excl]
    raw = load_raw(wav); dur = len(raw) / 2 / SR
    pz = pauses(wav)
    rec = recognise(raw, pz, dur)
    S = tm["sentences"]
    flat, owner = [], []
    for si, s in enumerate(S):
        for wi, w in enumerate(s["words"]):
            for t in tokens(w["w"]): flat.append(t); owner.append((si, wi))
    pairs = nw(flat, rec)
    anchor = {}                                   # token index -> (t0, t1) from recognition
    for i, j in pairs: anchor[i] = rec[j][1:]
    tok_idx = {}                                  # sentence -> token indices
    for k, (si, wi) in enumerate(owner): tok_idx.setdefault(si, []).append(k)
    rep = [f"recognised words {len(rec)}, script tokens {len(flat)}, anchors {len(anchor)} ({len(anchor)/len(flat):.0%})"]
    # sentence anchor spans
    span = {}
    for si, ks in tok_idx.items():
        a = [anchor[k] for k in ks if k in anchor]
        span[si] = (a[0][0], a[-1][1], len(a), len(ks)) if a else None
    times = {}
    last_end = 0.0
    for si, ks in tok_idx.items():
        prev_end = next((span[p][1] for p in range(si - 1, -1, -1) if span.get(p)), 0.0)
        next_start = next((span[q][0] for q in range(si + 1, len(S)) if span.get(q)), dur)
        sp = span[si]
        if sp:
            # extend the window towards the neighbours by the expected length of unanchored edge words
            first_k = next(k for k in ks if k in anchor); last_k = [k for k in ks if k in anchor][-1]
            lead = sum(syl(flat[k]) for k in ks if k < first_k) * 0.28 + 0.35
            tail = sum(syl(flat[k]) for k in ks if k > last_k) * 0.28 + 0.35
            t0, t1 = max(prev_end - 0.05, sp[0] - lead), min(next_start + 0.05, sp[1] + tail)
        else:
            t0, t1 = prev_end, next_start
        t0 = max(t0, last_end + 0.02)                      # never start inside the previous sentence's audio
        res = force(raw, t0, t1, [flat[k] for k in ks])
        how = "forced"
        if res is None and sp:
            res = force(raw, max(last_end + 0.02, t0 - 0.6), min(next_start + 0.05, t1 + 0.6), [flat[k] for k in ks]); how = "forced-wide"
        if res is None:
            how = "interpolated"
            a0, a1 = (sp[0], sp[1]) if sp else (t0, t1)
            sy = [syl(flat[k]) for k in ks]; tot = sum(sy); acc = 0; res = []
            for k, y in zip(ks, sy):
                res.append((flat[k], a0 + (a1 - a0) * acc / tot, a0 + (a1 - a0) * (acc + y) / tot)); acc += y
        last_end = res[-1][2]
        for (w, a, b), k in zip(res, ks):
            si_, wi = owner[k]
            tt = times.setdefault((si_, wi), [a, b]); tt[1] = b
        cov = f"{sp[2]}/{sp[3]}" if sp else "0"
        rep.append(f"{S[si]['id']:4s} {how:12s} {res[0][1]:7.2f}-{res[-1][2]:7.2f}  anchors {cov}")
    out = json.loads(json.dumps(tm)); out["planned"] = False
    for si, s in enumerate(out["sentences"]):
        cue_idx = {k: min(range(len(s["words"])), key=lambda i: abs(s["words"][i]["t0"] - v)) for k, v in s["cues"].items()}
        for wi, w in enumerate(s["words"]):
            w["t0"], w["t1"] = round(times[(si, wi)][0], 3), round(times[(si, wi)][1], 3)
        s["start"], s["end"] = s["words"][0]["t0"], s["words"][-1]["t1"]
        s["cues"] = {k: s["words"][i]["t0"] for k, i in cue_idx.items()}
    # excluded (not yet recorded) sentences keep their planned internal timing, shifted after the last measured one
    if unrec:
        src_lines = {sid: pause for _, _, lines in __import__("script_source").ACTS for sid, _, pause, _ in lines}
        shift = out["sentences"][-1]["end"] + src_lines[unrec[0]["id"]] - unrec[0]["start"]
        for s0 in unrec:
            s1 = json.loads(json.dumps(s0)); s1["measured"] = False
            s1["start"] = round(s1["start"] + shift, 3); s1["end"] = round(s1["end"] + shift, 3)
            for w in s1["words"]: w["t0"] = round(w["t0"] + shift, 3); w["t1"] = round(w["t1"] + shift, 3)
            s1["cues"] = {k: round(v + shift, 3) for k, v in s1["cues"].items()}
            out["sentences"].append(s1)
        rep.append(f"NOT RECORDED (planned timing appended): {', '.join(x['id'] for x in unrec)}")
    for act in out["acts"]:
        ss = [s for s in out["sentences"] if s["act"] == act["id"]]
        act["start"], act["end"] = ss[0]["start"], ss[-1]["end"]
    out["narration_end"] = out["sentences"][-1]["end"]
    out["audio_duration"] = round(dur, 3)
    out["duration"] = round(max(out["narration_end"] + 12.0, dur), 3)   # the user's mix carries its own music outro
    mono = [w["t0"] for s in out["sentences"] for w in s["words"]]
    bad = sum(1 for a, b in zip(mono, mono[1:]) if b < a - 1e-6)
    rep.append(f"non-monotonic word steps: {bad}; narration end {out['narration_end']:.2f}; film {out['duration']:.2f}")
    json.dump(out, open(HERE / "audio" / "timing.forced.json", "w"), indent=1)
    (HERE / "audio" / "alignment_report.txt").write_text("\n".join(rep) + "\n")
    print("\n".join(rep))

if __name__ == "__main__":
    main()
