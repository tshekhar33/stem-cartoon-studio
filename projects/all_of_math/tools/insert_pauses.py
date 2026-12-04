#!/usr/bin/env python3
"""Give the recorded narration a natural rhythm (STUDIO-PLAYBOOK.md sections 9-10) without touching a word, and
shift every measured word time to match.

The ElevenLabs read leaves almost the same 0.3 s between every pair of sentences and 0-0.2 s at commas, which sounds
read rather than spoken. This edit makes the silences follow the meaning:

- sentence gaps by what just happened: a chapter start gets a music interlude (CHAPTER), a payoff sentence an "aha"
  silence (PAYOFF), a question a thinking beat (QUESTION), the hook stays tight (BASE_HOOK), the rest BASE;
- breaths inside long sentences: a comma gets COMMA, a colon, semicolon or dash gets CLAUSE;
- a short held beat before the few numbers that are the point of their sentence (BEATS).

Every cut is made at the quietest 20 ms of its gap (measured, not assumed), and only where that point is below
QUIET dBFS, so no syllable is cut; a break with no quiet point is skipped and reported. A short lead-in lets the
first frame (the cover) land before the voice.

Target mode (the determinants film: the owner asked for 3:30 from a 2:26 recording): the hook stays tight, and nothing
before FREEZE seconds of the recording grows. After it, the missing time is spread evenly by weight (a chapter break
gets the most, then a payoff, a question, a sentence gap, a dash, a comma), each gap up to its CAP, and the report
shows how many seconds were added in each 30 s of the film, so the added time is even rather than piled up.

in:  audio/narration_v1.mp3, audio/timing.forced.json
out: audio/narration_edit.wav (48 kHz mono), audio/timing.json, audio/pause_edits.json
Run: .venv/bin/python projects/all_of_math/tools/insert_pauses.py
"""
import importlib.util
import json
import re
import subprocess
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("script_source", HERE / "script_source.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

SR = 48000
LEAD = 0.4
CHAPTER = 2.4                # a music interlude where each chapter starts (it carries the chapter card)
PAYOFF = 1.5                 # after a payoff: the picture locks, a sound cue, silence
QUESTION = 1.0               # after a question: a beat to think
BASE, BASE_HOOK = 0.6, 0.45  # the least gap between sentences; the hook stays tight
COMMA, CLAUSE = 0.28, 0.42   # breaths inside a sentence
BEAT = 0.32                  # the held beat before a key number
BEATS = ("four", "is4", "minus1", "sixth", "twopi")   # cue tags whose word gets the held beat
QUIET = -50.0                # dBFS: a cut is made only where the quietest 20 ms is below this
TAIL = S.TAIL_END_SCREEN + getattr(S, "QUESTION_HOLD", 0.0)   # after the last word: a hold, then the end screen
TARGET_END = (S.FILM_TARGET - TAIL) if S.FILM_TARGET else None   # natural rhythm when no length is asked
FREEZE = 31.2                # recording seconds: the hook (0-31.1 s) never grows
WEIGHT = {"chapter": 3.0, "payoff": 2.0, "question": 1.5, "other": 1.0, "clause": 0.6, "comma": 0.4, "beat": 0.5}
CAP = {"chapter": 5.0, "payoff": 3.6, "question": 2.6, "other": 2.2, "clause": 1.0, "comma": 0.7, "beat": 0.8}
FADE = int(0.003 * SR)


def load():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(HERE / "audio" / "narration_v1.mp3"), "-ar", str(SR),
                          "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def quietest(x, a, b):
    """-> (time, dBFS) of the quietest 20 ms window centred in [a, b]."""
    w, h = int(0.02 * SR), int(0.005 * SR)
    i0, i1 = int(a * SR), int(b * SR)
    best = (None, 0.0)
    for k in range(max(0, i0 - w // 2), max(i0 - w // 2 + 1, i1 - w // 2), h):
        seg = x[k:k + w]
        if len(seg) < w:
            break
        db = 20 * np.log10(np.sqrt(np.mean(seg * seg)) + 1e-9)
        if best[0] is None or db < best[1]:
            best = ((k + w // 2) / SR, db)
    return best


def main():
    meta = {sid: (p, kind, text) for _, _, items in S.ACTS for sid, text, p, kind in items}
    T = json.loads((HERE / "audio" / "timing.forced.json").read_text())
    x = load()
    sents = T["sentences"]
    firsts = {items[0][0] for _, _, items in S.ACTS[1:]}
    hook = {sid for sid, *_ in S.ACTS[0][2]}
    gaps, skipped = [], []
    # sentence gaps
    for a, b in zip(sents, sents[1:]):
        _, akind, atext = meta[a["id"]]
        kind = ("chapter" if b["id"] in firsts else "payoff" if akind == "payoff" else
                "question" if atext.rstrip().endswith("?") else "hook" if b["id"] in hook else "other")
        tgt = {"chapter": CHAPTER, "payoff": PAYOFF, "question": QUESTION, "hook": BASE_HOOK, "other": BASE}[kind]
        at, db = quietest(x, a["end"], b["start"])
        gaps.append({"at": at, "db": db, "kind": kind, "gap": b["start"] - a["end"], "tgt": tgt,
                     "why": f"{a['id']}->{b['id']}"})
    # breaths and beats inside sentences
    for s in sents:
        W = s["words"]
        for i, (w, nx) in enumerate(zip(W, W[1:])):
            beat = next((k for k, v in s["cues"].items() if k in BEATS and abs(v - nx["t0"]) < 1e-3), None)
            if re.search(r"[,:;—]$", w["w"]):
                kind, tgt = ("clause", CLAUSE) if re.search(r"[:;—]$", w["w"]) else ("comma", COMMA)
            elif beat:
                kind, tgt = "beat", BEAT
            else:
                continue
            at, db = quietest(x, w["t1"] - 0.06, nx["t0"] + 0.06)
            why = f"{s['id']} after '{w['w']}'" + (f" (before {beat})" if beat else "")
            if db > QUIET:
                skipped.append(f"{why}: quietest {db:.1f} dBFS")
                continue
            gaps.append({"at": at, "db": db, "kind": kind, "gap": max(0.0, nx["t0"] - w["t1"]), "tgt": tgt,
                         "why": why})
    end = sents[-1]["end"] + LEAD + sum(max(0, g["tgt"] - g["gap"]) for g in gaps)
    for g in gaps:                               # a gap already longer than its target keeps its length
        g["tgt"] = max(g["tgt"], g["gap"])
    end = sents[-1]["end"] + LEAD + sum(g["tgt"] - g["gap"] for g in gaps)
    # fit (the hub film): when the natural rhythm alone overshoots the target, shrink the small beats first (commas,
    # clauses, plain sentence gaps, questions, held beats), then, only if needed, the chapter and payoff beats
    if TARGET_END and end > TARGET_END:
        for group in (("comma", "clause", "other", "question", "beat", "hook"), ("payoff", "chapter")):
            sel = [g for g in gaps if g["kind"] in group and g["tgt"] > g["gap"]]
            extra = sum(g["tgt"] - g["gap"] for g in sel)
            over = end - TARGET_END
            if over <= 0 or extra <= 0:
                continue
            f = max(0.0, 1.0 - over / extra)
            for g in sel:
                new = g["gap"] + f * (g["tgt"] - g["gap"])
                end -= g["tgt"] - new
                g["tgt"] = new
    pool = [g for g in gaps if g["at"] >= FREEZE and g["kind"] in WEIGHT]
    for _ in range(60):                          # spread the missing time evenly by weight, up to each cap
        short = TARGET_END - end if TARGET_END else 0.0
        room = [g for g in pool if g["tgt"] < CAP[g["kind"]] - 1e-6]
        if short <= 1e-3 or not room:
            break
        wsum = sum(WEIGHT[g["kind"]] for g in room)
        for g in room:
            add = min(short * WEIGHT[g["kind"]] / wsum, CAP[g["kind"]] - g["tgt"])
            g["tgt"] += add
            end += add
    edits = [{"at": 0.0, "insert": LEAD, "why": "lead-in"}]
    for g in sorted(gaps, key=lambda g: g["at"]):
        if g["tgt"] - g["gap"] > 0.02:
            edits.append({"at": round(g["at"], 4), "insert": round(g["tgt"] - g["gap"], 3),
                          "why": f"{g['why']} {g['kind']}: measured {g['gap']:.2f} s, now {g['tgt']:.2f} s "
                                 f"(cut at {g['db']:.0f} dBFS)"})
    # build the audio: silence inserted at each cut, with 3 ms fades either side
    parts, last = [], 0
    ramp = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, FADE)).astype(np.float32)
    for e in edits:
        k = int(round(e["at"] * SR))
        seg = x[last:k].copy()
        if len(seg) > FADE and e["at"] > 0:
            seg[-FADE:] *= ramp[::-1]
        parts += [seg, np.zeros(int(round(e["insert"] * SR)), np.float32)]
        last = k
        if k + FADE < len(x) and e["at"] > 0:
            x[k:k + FADE] *= ramp
    parts.append(x[last:])
    y = np.concatenate(parts)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    str(HERE / "audio" / "narration_edit.wav")], input=y.tobytes(), check=True)

    def shift(t):
        return round(t + sum(e["insert"] for e in edits if e["at"] <= t), 3)

    for s in sents:
        s["start"], s["end"] = shift(s["start"]), shift(s["end"])
        for w in s["words"]:
            w["t0"], w["t1"] = shift(w["t0"]), shift(w["t1"])
        s["cues"] = {k: shift(v) for k, v in s["cues"].items()}
    for a in T["acts"]:
        a["start"], a["end"] = shift(a["start"]), shift(a["end"])
    T["narration_end"] = sents[-1]["end"]
    T["duration"] = round(sents[-1]["end"] + TAIL, 3)
    T["audio_duration"] = round(len(y) / SR, 3)
    T["planned"] = False
    T["edited"] = "tools/insert_pauses.py"
    (HERE / "audio" / "timing.json").write_text(json.dumps(T, indent=1))
    (HERE / "audio" / "pause_edits.json").write_text(json.dumps({"edits": edits, "skipped": skipped}, indent=1))
    added = sum(e["insert"] for e in edits)
    by = {}
    for e in edits[1:]:
        k = re.search(r" (\w+): measured", e["why"]).group(1)
        by[k] = by.get(k, 0) + e["insert"]
    print(f"{len(edits)} edits, {added:.2f} s added; narration ends {T['narration_end']:.2f} s; film {T['duration']:.2f} s")
    print("  by kind: " + ", ".join(f"{k} {v:.1f} s" for k, v in sorted(by.items(), key=lambda kv: -kv[1])))
    for s in skipped:
        print(f"  skipped (no quiet point): {s}")
    # how even is the added time? seconds added in each 30 s of the edited film
    win = {}
    for e in edits:
        t_out = shift(e["at"])
        win[int(t_out // 30)] = win.get(int(t_out // 30), 0.0) + e["insert"]
    print("  added per 30 s of the film: " + ", ".join(f"{30 * k}-{30 * k + 30} s: {v:.1f}" for k, v in sorted(win.items())))


if __name__ == "__main__":
    main()
