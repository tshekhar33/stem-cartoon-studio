#!/usr/bin/env python3
"""script_source.py -> script.md, captions.srt, audio/timing.json (planned timing).

Planned timing models a calm explainer voice (~140 wpm body, faster hook). When the locked narration exists,
run tools/retime_from_audio.py to replace sentence boundaries with measured ones; every visual cue is keyed
to sentence ids and [[tags]], so a re-render re-locks the film to the real voice.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import script_source as S

SPS = {"hook": 0.231, "body": 0.258}          # seconds per syllable (calibrated to the ElevenLabs "Adam" read of the x³ film: 148 wpm incl. pauses)
WORD_GAP = 0.035                              # seconds between words
PUNCT = {":": 0.22, ",": 0.11, ".": 0.30, "?": 0.0}   # internal pauses (sentence-final handled by pause_before)

OVERRIDE = {"x": 1, "e": 1, "r": 1, "ph": 2, "millimetre": 4, "layers": 2, "airliners": 3, "logarithm": 4,
            "logarithms": 4, "arithmetic": 4, "earthquakes": 2, "eighty-one": 3, "twenty-three": 3, "twenty-seven": 4,
            "thirty-two": 3, "forty-two": 3, "twenty-four": 3, "sixty-one": 3, "seventy-one": 4, "seventy-two": 4,
            "sixty-nine": 3, "twenty-five": 3, "fourteen": 2, "twenty-two": 3, "sixteen": 2, "hundredth": 2,
            "thousandth": 2, "eighth": 1, "ten-digit": 3, "whole-number": 3, "oughtred": 2, "napier": 3,
            "navigators": 4, "astronomers": 4, "decibels": 3, "magnitude": 3, "hydrogen": 3, "acidity": 4,
            "octave": 2, "frequency": 3, "compounding": 3, "proportional": 4, "radioactive": 5, "bacteria": 4,
            "percent": 2, "every": 2, "area": 3, "engineers'": 3, "centuries": 3, "apollo": 3, "gigantic": 3,
            "candles": 2, "candle": 2, "trillion": 2, "instantly": 3, "superpower": 4, "subtracting": 3}

def syl(word):
    w = re.sub(r"[^a-z\-]", "", word.lower())
    if not w: return 1
    if w in OVERRIDE: return OVERRIDE[w]
    if "-" in w: return sum(syl(p) for p in w.split("-") if p)
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1: n -= 1
    return max(1, n)

def parse(text):
    """-> list of (word_with_punct, [tags before it])"""
    toks, tags = [], []
    for part in re.split(r"(\[\[[a-z0-9_]+\]\])", text):
        m = re.fullmatch(r"\[\[([a-z0-9_]+)\]\]", part)
        if m:
            tags.append(m.group(1)); continue
        for w in part.split():
            toks.append((w, tags)); tags = []
    if tags and toks:
        toks[-1] = (toks[-1][0], toks[-1][1] + tags)
    return toks

def plan(extra_tail=S.TAIL_END_SCREEN):
    t = 0.0
    sentences, acts = [], []
    for act_id, act_name, lines in S.ACTS:
        act_start = None
        for sid, text, pause, kind in lines:
            t += pause
            if act_start is None: act_start = t
            toks = parse(text)
            spp = SPS[kind]
            words, cues = [], {}
            cur = t
            for w, tags in toks:
                core = re.sub(r"[^\w\-]", "", w)
                d = syl(core) * spp
                for tg in tags: cues[tg] = round(cur, 3)
                words.append({"w": w, "t0": round(cur, 3), "t1": round(cur + d, 3)})
                cur += d + WORD_GAP
                if w[-1] in ":,." and w[-1] in PUNCT and w != toks[-1][0]:
                    cur += PUNCT[w[-1]]
            end = round(cur - WORD_GAP, 3)
            sentences.append({"id": sid, "act": act_id, "text": re.sub(r"\[\[[a-z0-9_]+\]\]", "", text),
                              "start": round(t, 3), "end": end, "words": words, "cues": cues})
            t = end
        acts.append({"id": act_id, "name": act_name, "start": round(act_start, 3), "end": round(t, 3)})
    narration_end = t
    return {"fps": 30, "planned": True, "sentences": sentences, "acts": acts,
            "narration_end": round(narration_end, 3), "duration": round(narration_end + extra_tail, 3)}

def srt_time(x):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def main():
    tm = plan()
    (ROOT / "audio").mkdir(exist_ok=True)
    (ROOT / "audio" / "timing.json").write_text(json.dumps(tm, indent=1))
    # captions: cap each at the next sentence onset
    out, ss = [], tm["sentences"]
    for i, s in enumerate(ss):
        end = min(s["end"] + 0.15, ss[i + 1]["start"] - 0.02) if i + 1 < len(ss) else s["end"] + 0.4
        out.append(f"{i+1}\n{srt_time(s['start'])} --> {srt_time(end)}\n{s['text']}\n")
    (ROOT / "captions.srt").write_text("\n".join(out))
    # script.md
    md = ["# 42 Folds to the Moon (logarithms) — narration script (planned timing)", "",
          "Narrator: the ElevenLabs voice used for the x³ film (Adam), for series continuity. See audio/ELEVENLABS-SCRIPT.md.",
          "Numbers are written as spoken. `[tag]` marks a word-level visual trigger. Times are *planned*, not measured.", ""]
    words_total = 0
    for act_id, act_name, lines in S.ACTS:
        a = next(a for a in tm["acts"] if a["id"] == act_id)
        md += [f"## {act_id} — {act_name}  ({a['start']:.1f}–{a['end']:.1f} s)", ""]
        for sid, text, pause, kind in lines:
            s = next(x for x in ss if x["id"] == sid)
            words_total += len(s["text"].split())
            marked = re.sub(r"\[\[([a-z0-9_]+)\]\]", r"⟦\1⟧", text)
            md.append(f"- **{sid}** `{s['start']:.2f}–{s['end']:.2f}` {marked}")
        md.append("")
    md += ["---", f"Words: {words_total}. Narration ends at {tm['narration_end']:.1f} s; end-screen hold to {tm['duration']:.1f} s "
           f"({int(tm['duration']//60)}:{tm['duration']%60:04.1f}). Mean pace {words_total/(tm['narration_end']/60):.0f} wpm including pauses.", ""]
    (ROOT / "script.md").write_text("\n".join(md))
    print(f"sentences={len(ss)} words={words_total} narration_end={tm['narration_end']:.1f}s duration={tm['duration']:.1f}s "
          f"pace={words_total/(tm['narration_end']/60):.0f} wpm")
    for a in tm["acts"]:
        print(f"  {a['id']:4s} {a['start']:6.1f} -> {a['end']:6.1f}  ({a['end']-a['start']:.1f}s)  {a['name']}")

if __name__ == "__main__":
    main()
