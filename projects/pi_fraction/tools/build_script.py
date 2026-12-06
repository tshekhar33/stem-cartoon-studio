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

SPS = {k: 0.205 for k in ("hook", "promise", "story", "build", "check", "payoff", "objection", "footnote", "close", "signoff",
                          "body", "question")}
# seconds per syllable: film 1's recording (Dan, Friendly Relaxed, 5 Dec 2026) spoke its sentences 11 % slower than the
# 0.185 measured on the determinants film, about 0.206 s a syllable; its gaps were shorter than the planned beats, and
# the pause edit refills them to FILM_TARGET.
WORD_GAP = 0.035                              # seconds between words
PUNCT = {":": 0.22, ",": 0.11, ".": 0.30, "?": 0.0, "!": 0.0, "\u2014": 0.18}   # internal pauses (sentence-final handled by pause_before)

OVERRIDE = {"g": 1, "m": 1, "a": 1, "f": 1, "b": 1, "pip's": 1, "nova": 2, "origin": 3, "metres": 2,
            "metre": 2, "kilometres": 4, "kilometre": 4, "millimetres": 4, "displacement": 3, "odometer": 4,
            "vector": 2, "vectors": 2, "velocity": 4, "instantaneous": 5, "speedometer": 4, "carousel": 3,
            "acceleration": 5, "accelerate": 4, "centripetal": 4, "tangent": 2, "parabola": 4, "fictitious": 3,
            "non-inertial": 5, "inertial": 3, "inertia": 3, "coefficient": 4, "anti-lock": 3, "newtons": 2,
            "newton": 2, "newton's": 2, "kilograms": 3, "voyager": 3, "seventeen": 3, "seventy-five": 4,
            "twenty-seven": 4, "twenty-eight": 3, "eighty-five": 3, "four-hundred-metre": 6, "ten-metre": 3,
            "five-metre": 3, "constant-acceleration": 8, "eighty-kilogram": 6, "skateboards": 3, "everything": 3,
            "every": 2, "area": 3, "experiment": 4, "terminal": 3, "raindrop": 2, "raindrops": 2, "parachute": 3,
            "skydiver": 3, "fridge": 1, "toolbox": 2, "realises": 3, "remembers": 3, "aboard": 2,
            "stubbornness": 3, "fifteen": 2, "fourteen": 2, "thousand": 2, "hundred": 2, "billion": 2,
            "squared": 1, "flashes": 2, "interfere": 3, "rotate": 2, "centre": 2, "exhaust": 2, "hooves": 1,
            "weightless": 2, "curvature": 3, "orbit": 2, "orbits": 2, "station's": 2, "distance": 2, "alpge": 3, "riemann": 2, "hypothesis": 4, "euler": 2, "levinson": 3, "conrey": 2,
            "zeta": 2, "verification": 5, "mathematician": 5, "mathematicians": 5, "mathematics": 4,
            "radians": 3, "radian": 3, "inverse": 2, "sine": 1, "cosine": 2, "arc-sine": 2, "madhava": 3,
            "kerala": 3, "leibniz": 2, "gregory": 3, "zigzag": 2, "derivative": 4, "composition": 4,
            "continuously": 5, "horizontal": 4, "vertical": 3, "infinitely": 4, "infinite": 3, "dilemma": 3,
            "geometry": 4, "calculates": 3, "seventy-one": 4, "seventy-three": 4, "twenty-six": 3,
            "eighty-nine": 3, "forty-five": 3, "twenty-two": 3, "trig": 1, "pi": 1, "x": 1, "upwards": 2,
            "reverse": 2, "glowing": 2, "riddle": 2, "discovery": 4, "converges": 3, "decimals": 3,
            "determinant": 4, "determinants": 4, "parallelogram": 5, "parallelepiped": 6, "counter-clockwise": 4,
            "transformation": 4, "reflection": 3, "algebra": 3, "universe": 3, "physical": 3, "brackets": 2,
            "rectangle": 3, "footprint": 2, "footage": 2, "left-handed": 3, "information": 4, "independent": 4,
            "coordinates": 4, "imaginary": 5, "dimension": 3, "dimensions": 3, "preserved": 2, "perpendicular": 5,
            "cross-product": 3, "geometric": 3, "paradox": 3, "bizarre": 2, "realm": 1, "matrix": 2, "d": 1,
            "everyday": 3, "rigorous": 3, "fundamental": 4, "intuition": 4, "integers": 3, "operation": 4,
            "flawlessly": 3, "physically": 4, "finite": 2, "squarely": 2, "recreates": 3, "primary": 3,
            "arithmetic": 4, "mathematically": 5, "camera": 3, "illegal": 3, "verified": 3, "decimal": 3,
            "positions": 3, "definition": 4, "entirely": 3, "partner": 2, "primes": 1, "fractions": 2,
            "weirder": 2, "negative": 3, "inventing": 3, "perfectly": 3, "whole": 1, "balances": 3,
            # added for the hub film (all_of_math)
            "ruh-loh": 2, "zoo": 1, "chong-jur": 2, "oiler": 2, "oiler's": 2, "bar-bee-ay": 3, "lambert": 2,
            "probability": 5, "theory": 3, "fountain": 2, "diamond": 2, "staircase": 2, "irrational": 4,
            "navigators": 4, "spacecraft": 2, "lily": 2, "quarter": 2, "sixteenth": 2, "twenty-fifth": 3,
            "twenty-fifths": 3, "twenty-four": 3, "ninths": 1, "ninth": 1, "sixty-one": 3, "thirty-two": 3,
            "thirty-three": 3, "twenty-two": 3, "fifty-five": 3, "straight-line": 2, "seven-sided": 3,
            "maths": 1, "favourite": 3, "inherited": 4, "sixths": 1, "sixth": 1, "decades": 2, "pence": 1,
            "survivals": 3, "survive": 2, "machines": 2, "polynomial": 5, "experiments": 4, "regions": 2,
            "region": 2, "everything": 3, "mathematicians": 5, "go-womp": 2, "chessboard": 2, "hexagon": 3,
            "hexagons": 3, "warehouse": 2, "episode": 3, "ordinary": 4, "diagonals": 4}

def syl(word):
    w = re.sub(r"[^a-z\-]", "", word.lower())
    if not w: return 1
    if w in OVERRIDE: return OVERRIDE[w]
    if "-" in w: return sum(syl(p) for p in w.split("-") if p)
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1: n -= 1
    return max(1, n)

def say_key(w):
    return w.rstrip(".,?!:;\u2014")


def parse(text):
    """-> list of (word_with_punct, [tags before it]); an em dash ends the word before it"""
    toks, tags = [], []
    for part in re.split(r"(\[\[[a-z0-9_]+\]\])", text):
        m = re.fullmatch(r"\[\[([a-z0-9_]+)\]\]", part)
        if m:
            tags.append(m.group(1)); continue
        for w in part.replace("\u2014", "\u2014 ").split():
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
            toks = parse(S.spell(text))
            spp = SPS[kind]
            words, cues = [], {}
            cur = t
            for w, tags in toks:
                core = re.sub(r"[^\w\-]", "", w)
                spoken = getattr(S, "SAY", {}).get(say_key(w))
                d = (sum(syl(x) for x in spoken.split()) if spoken else syl(core)) * spp
                for tg in tags: cues[tg] = round(cur, 3)
                words.append({"w": w, "t0": round(cur, 3), "t1": round(cur + d, 3)})
                cur += d + WORD_GAP
                if w[-1] in ":,.\u2014" and w[-1] in PUNCT and w != toks[-1][0]:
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
    (ROOT / "audio" / "timing.planned.json").write_text(json.dumps(tm, indent=1))
    if not (ROOT / "audio" / "timing.json").exists() or json.loads((ROOT / "audio" / "timing.json").read_text()).get("planned"):
        (ROOT / "audio" / "timing.json").write_text(json.dumps(tm, indent=1))
    # captions: cap each at the next sentence onset
    out, ss = [], tm["sentences"]
    for i, s in enumerate(ss):
        end = min(s["end"] + 0.15, ss[i + 1]["start"] - 0.02) if i + 1 < len(ss) else s["end"] + 0.4
        out.append(f"{i+1}\n{srt_time(s['start'])} --> {srt_time(end)}\n{s['text']}\n")
    (ROOT / "captions.planned.srt").write_text("\n".join(out))
    # script.md
    md = ["# This Fraction Fakes π to 6 Decimal Places — narration with planned timing", "",
          "Narrator: ElevenLabs (to be recorded from audio/ELEVENLABS-SCRIPT.md, fully spelled).",
          "The maths is written as it reads on screen; the timing counts the spoken words. `[tag]` marks a word-level visual trigger. Times are *planned*, not measured.", ""]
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
    (ROOT / "script_timing.md").write_text("\n".join(md))
    print(f"sentences={len(ss)} words={words_total} narration_end={tm['narration_end']:.1f}s duration={tm['duration']:.1f}s "
          f"pace={words_total/(tm['narration_end']/60):.0f} wpm")
    for a in tm["acts"]:
        print(f"  {a['id']:4s} {a['start']:6.1f} -> {a['end']:6.1f}  ({a['end']-a['start']:.1f}s)  {a['name']}")

if __name__ == "__main__":
    main()
