#!/usr/bin/env python3
"""Lint video titles (and title/thumbnail word overlap) against the Channel Growth Playbook gates.

Rules checked (CHANNEL_GROWTH_PLAYBOOK.md, section 3, and the Growth Plan doc):
  - long-video title is 40-60 characters (shorter is a WARN: the playbook's own examples are shorter)
  - no emoji, hashtags, "99%", teacher-blame phrases, or banned script phrases
  - no shouting capitals (any all-caps word of 3+ letters)
  - title words repeated on the thumbnail: WARN only (amended 14 Oct 2026; Median's top videos repeat the title on
    the thumbnail every time, see MEDIAN_TEARDOWN.md, so repetition vs complement is a test, not a rule)
  - thumbnail text: a light kicker plus a heavy payload; load (3+-letter words, plus 1 for an equation) over 7
    FAILs, over 4 WARNs
Not checkable here: invented/misspelled words, "read aloud once", and whether the video proves the claim.
Those remain manual gates.

Usage: python3 title_lint.py            # lints the built-in candidate list
"""
import re
import sys

BANNED = [
    "have you ever wondered", "let's dive in", "today we'll explore", "boom", "poof",
    "watch closely", "mind-blowing", "insane", "literally", "this changes everything",
    "but here's the thing", "teachers lied", "teacher lied", "no one told you",
    "never teach", "tap below", "satisfying", "flummox", "99%",
]
STOP = {"the", "a", "an", "of", "to", "is", "are", "in", "on", "and", "or", "it", "its", "with", "for", "not", "than", "as", "at", "by", "how", "why", "what"}
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿\U0001F000-\U0001F2FF]")


def words(s):
    """Alphabetic words of 3+ letters (digits and bare symbols are ignored on purpose)."""
    return {w for w in re.findall(r"[A-Za-z]{3,}", s.lower()) if w not in STOP}


def lint(title, thumb=""):
    notes, level = [], "PASS"

    def bump(l, msg):
        nonlocal level
        notes.append(msg)
        if l == "FAIL" or (l == "WARN" and level == "PASS"):
            level = l

    n = len(title)
    if n > 60:
        bump("FAIL", f"{n} chars (>60)")
    elif n < 40:
        bump("WARN", f"{n} chars (<40)")
    if EMOJI.search(title):
        bump("FAIL", "emoji")
    if "#" in title:
        bump("FAIL", "hashtag")
    low = title.lower()
    for b in BANNED:
        if b in low:
            bump("FAIL", f'banned phrase "{b}"')
    for w in re.findall(r"[A-Za-z]{3,}", title):
        if w.isupper():
            bump("FAIL", f'shouting capitals "{w}"')
    overlap = words(title) & words(thumb)
    if overlap:
        bump("WARN", "title repeats thumbnail words (a test, not a rule): " + ", ".join(sorted(overlap)))
    # visual load: words of 3+ letters, plus 1 if the text carries an equation or number
    ntok = len(re.findall(r"[A-Za-z]{3,}", thumb)) + (1 if re.search(r"[0-9½²³^/′…∫÷×=+−√π?]", thumb) else 0)
    if ntok > 7:
        bump("FAIL", f"thumbnail load {ntok} (words + equation) > 7")
    elif ntok > 4:
        bump("WARN", f"thumbnail load {ntok}: keep a small kicker over a payload of 4 or fewer")
    return level, n, "; ".join(notes) or "ok"


# (id, title, thumbnail text on the image; "" = no text)
CANDIDATES = [
    # --- course episodes proposed in COURSE-PLAN-v1.md
    ("A1 x^3 (plan #7)", "Why the Derivative of x³ Is 3x²", ""),
    ("A2 product rule", "The Product Rule's Wrong Answer Is the Piece We Throw Away", "u′v′"),
    ("A3 chain rule", "Why the Chain Rule Multiplies Instead of Adds", ""),
    ("A4 origin of e", "Why Infinite Compounding Doesn't Mean Infinite Money", "2.718"),
    ("A5 ladder", "Why a Sliding Ladder's Top Falls Faster and Faster", "0.4 → 250"),
    ("B1 0/0 (plan #6)", "Why 0/0 Can Be Any Number", "2  0  100"),
    ("C1 half a t squared", "Why Falling Distance Grows With the Square of Time", "½ ?"),
    ("C2 Taylor I", "How Do You Compute sin(x) With Only Plus and Times?", ""),
    ("D1 stretch", "What a Derivative Does to the Number Line", ""),
    # --- already in the Growth Plan's next-10 list (for comparison)
    ("plan #1 IBP", "Integration by Parts Is One Rectangle", ""),
    ("plan #2 i^i", "Why i^i Is a Real Number", "i^i = 0.2079"),
    ("plan #3 1/x", "Why 1/x Breaks the Power Rule", ""),
    ("plan #8 log", "What a Logarithm Actually Counts", "3"),
    # --- re-packaging proposals for high-retention, low-CTR videos (MEDIAN_TEARDOWN.md section 6)
    ("re: theorem", "Why Does Integration Undo Differentiation?", "WHY DOES ∫ UNDO d/dx?"),
    ("re: speed", "How Is Speed at One Instant Not Just 0 ÷ 0?", "SPEED AT ONE INSTANT 0 m ÷ 0 s = ?"),
    ("re: 0.999", "Why 0.999… Is Exactly 1 (and Why It Feels Wrong)", "WHY 0.999… = 1"),
    # --- Median-style pairings for upcoming videos (title = the full question, thumbnail = its core)
    ("next: Moon", "Why Doesn't the Moon Just Fall Into the Earth?", "WHY DOESN'T IT FALL?"),
    ("next: Gauss", "Why Can a Surface Know What's Inside It?", "WHY ∮E·dA = q/ε₀ ?"),
    ("next: e", "What the Number e Really Is (It's Not Just 2.718)", "WHAT e REALLY IS 2.718…"),
    ("next: i^i", "Why i^i Is a Real Number – A Proof, Not a Trick", "WHY i^i = 0.2079"),
    ("next: 0/0", "Why 0/0 Can Be Any Number, Yet Is Undefined", "0 ÷ 0 = ?"),
    ("next: x^3", "Why the Derivative of x³ Is 3x² – Seen on a Cube", "WHY d/dx x³ = 3x²"),
    # --- published titles that the Growth Plan flags (current, as shown there)
    ("old: speed at instant", "How Can You Measure Speed at One Exact Instant", ""),
    ("old: hit", "This Visualization Makes Calculus Click \U0001F631", ""),
    ("old: visual calculus", "Why This Visual Calculus Clicks More Than ANY Lecture Ever Did", ""),
]

if __name__ == "__main__":
    w = max(len(c[0]) for c in CANDIDATES)
    bad = 0
    for cid, title, thumb in CANDIDATES:
        level, n, msg = lint(title, thumb)
        bad += level == "FAIL"
        print(f"{level:4s} | {cid:{w}s} | {n:2d} | {title} | thumb='{thumb}' | {msg}")
    print(f"\n{bad} FAIL, rest PASS/WARN. WARN <40 chars is advisory (see plan section 7, open question 3).")
    sys.exit(0)
