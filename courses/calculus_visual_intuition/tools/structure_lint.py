#!/usr/bin/env python3
"""Check a narration's structure against the high-retention blueprint the owner collected from YouTube Studio's
AI (16 Nov 2026; STUDIO-PLAYBOOK.md section 10). A heuristic flagger, like hook_lint.py: it makes the common
failures impossible to miss, it does not predict retention.

Checks (on audio/timing.json: measured word times, or the planned timing a script produces before recording):
  S1  confirmation: the problem, paradox or question is stated within 20 s            WARN if not
      an intro or agenda as the first sentence ("this video is about", "welcome")     WARN
  S2  open loop: a question is asked within 60 s                                       WARN if not
  S3  pace: words per minute over the voice span; visual-first wants about 130-140      WARN above 145, FAIL above 165
  S4  breathing room: sentence gaps of 0.8 s or more, at least one per 30 s             WARN below
  S5  flat section announcements ("let's start with", "now let's move", "part two")    WARN each
  S6  verbal wrap-up cues in the last 20 % ("I hope you enjoyed", "in conclusion")     FAIL each
      a spoken sign-off slogan in the last 20 %                                        WARN (show it on the end card)
  S7  handoff: the last 15 s ask a question or point to the next problem or video      WARN if not

usage: python3 structure_lint.py path/to/timing.json [more.json ...]
"""
import json
import re
import sys

INTRO = r"^(this video is about|in this video|welcome|hi |hello|hey |today,? we|today i)"
TENSION = r"(\?|why|impossible|wrong|paradox|claims|but |breaks|fails|different|never|can't|isn't|doesn't)"
FLAT = r"(let's start with|now let's (move|look at|talk)|part (one|two|three|four)|next,? let's|moving on|let's see the)"
WRAP = r"(hope you enjoyed|in conclusion|that wraps|thanks for watching|see you in the next|leave (them|a comment|your)" \
       r"[^.]*comments|don't forget to subscribe)"
SLOGAN = r"(making the complex, simple)"
HANDOFF = r"(\?|next time|next week|next film|next video|in the next (video|episode)|what happens (when|if)|try (this|it)|your turn)"


def lint(path):
    T = json.load(open(path))
    S = [s for s in T["sentences"] if s.get("measured", True) is not False]
    out = []
    first20 = " ".join(s["text"] for s in S if s["start"] < 20)
    out.append(("PASS" if re.search(TENSION, first20, re.I) else "WARN", "S1",
                f"first 20 s: \"{first20[:90]}...\""))
    if re.search(INTRO, S[0]["text"].strip(), re.I):
        out.append(("WARN", "S1", f"opens with an intro, not the problem: \"{S[0]['text'][:80]}\""))
    q = next((s for s in S if "?" in s["text"]), None)
    out.append(("PASS" if q and q["start"] <= 60 else "WARN", "S2",
                f"first question at {q['start']:.1f} s" if q else "no question asked"))
    words = sum(len(s["words"]) for s in S)
    t_end = S[-1]["end"]
    wpm = words / ((t_end - S[0]["start"]) / 60)
    out.append(("PASS" if wpm <= 145 else "WARN" if wpm <= 165 else "FAIL", "S3",
                f"{wpm:.0f} words per minute ({words} words in {t_end - S[0]['start']:.0f} s); "
                f"visual-first wants 130-140"))
    gaps = [b["start"] - a["end"] for a, b in zip(S[:-1], S[1:])]
    long_gaps = sum(1 for g in gaps if g >= 0.8)
    need = max(1, int(t_end // 30))
    out.append(("PASS" if long_gaps >= need else "WARN", "S4",
                f"{long_gaps} pauses of 0.8 s or more (want {need}+, one per 30 s, after each payoff)"))
    for s in S:
        if re.search(FLAT, s["text"], re.I):
            out.append(("WARN", "S5", f"flat announcement at {s['start']:.0f} s: \"{s['text'][:80]}\""))
    for s in S:
        if s["start"] > 0.8 * t_end and re.search(WRAP, s["text"], re.I):
            out.append(("FAIL", "S6", f"wrap-up cue at {s['start']:.0f} s: \"{s['text'][:80]}\""))
        elif s["start"] > 0.8 * t_end and re.search(SLOGAN, s["text"], re.I):
            out.append(("WARN", "S6", f"spoken sign-off at {s['start']:.0f} s: \"{s['text'][:80]}\" (put it on the end card)"))
    tail = [s for s in S if s["end"] > t_end - 15 and not re.search(WRAP, s["text"], re.I)]
    hand = next((s for s in tail if re.search(HANDOFF, s["text"], re.I)), None)
    out.append(("PASS" if hand else "WARN", "S7",
                f"handoff at {hand['start']:.0f} s: \"{hand['text'][:80]}\"" if hand else
                "the last 15 s neither ask a question nor point to the next problem or video"))
    rank = {"PASS": 0, "WARN": 1, "FAIL": 2}
    verdict = max((o[0] for o in out), key=lambda v: rank[v])
    print(f"== {path}")
    for level, rid, msg in out:
        print(f"   {level} {rid}  {msg}")
    print(f"   VERDICT: {verdict}")
    return verdict


if __name__ == "__main__":
    for p in sys.argv[1:]:
        lint(p)
