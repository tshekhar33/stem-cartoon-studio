# Packaging: The Calculus Secret That Drains Your Area

Drafted 16 Nov 2026 from the owner's Studio chain (package 1 title; covers of packages 1 and 4; Studio's script word
for word). **Nothing is published.** The owner decides.

**Title (41 characters):** The Calculus Secret That Drains Your Area

## Covers (`covers.py`, `renders/signed_area_v1/covers/`)

| Cover | What it shows | Lint |
|---|---|---|
| A (package 1) | "AREA CAN DECREASE"; the film's curve with green strips under the hill and red strips in the valley, the valley circled in red | WARN: repeats "area" (a test, not a rule) |
| B (package 4) | "CURVE DIPS BELOW"; the hill filled cyan "+3", the valley filled red "−5", an arrow into the valley (the AI image said +5 and −8; the script says 3 and 5) | PASS |

Both are drawn from `curve.py`, so +3 and −5 are the curve's real areas. Run A against B in Test & Compare under the
one title. Both read at 160 px (`legibility_160px.png`).

## Description draft (planned chapters; re-timed from the recording)

```
Calculate the area of this wave like a normal shape and you get 8. The definite integral says −2. Below the axis the
integral doesn't add area, it takes it away. Thin rectangles with a signed height, a painter, a car that reverses
and a tank that drains show what the integral is really tracking.

0:00 The exam trap
0:24 The minus sign in the slice
1:18 Two different questions
2:11 Net accumulation
3:12 The final answer
3:59 What 1/x does
```

**Pinned comment:** "Quick check: a car drives 7 miles forward, then 7 miles back. What's the integral of its velocity, and
what does its odometer say?"

**End screen:** left slot, "This Is Ridiculous! Why Calculus Fails For 1/x (Visual Proof)" (the handoff names it);
right slot, best for viewer. Run prompt 5 of `CHANNEL_GROWTH_PLAYBOOK.md` section 9 for keywords, hashtags and tags.
