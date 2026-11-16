# Packaging: The Calculus Secret That Drains Your Area

Drafted 16 Nov 2026 from the owner's Studio chain (package 1 title; covers of packages 1 and 4). **Nothing is
published.** The owner decides.

**Title (41 characters):** The Calculus Secret That Drains Your Area

## Covers (`covers.py`, `renders/signed_area_v1/covers/`)

| Cover | What it shows | Lint |
|---|---|---|
| A (package 1) | "AREA CAN DECREASE"; the film's curve with green strips under the hump and red strips in the dip, the dip circled in red | WARN: repeats "area" (a test, not a rule) |
| B (package 4) | "CURVE DIPS BELOW"; the hump filled cyan "+5", the dip filled red "−8", an arrow into the dip | PASS |

Both are drawn from `curve.py`, so +5 and −8 are the curve's real areas. Run A against B in Test & Compare under the
one title. Both read at 160 px (`legibility_160px.png`).

## Description draft (planned chapters; re-timed from the recording)

```
What's the integral of a curve with an area of 5 above the axis and 8 below it? Not 13: it's −3. Below the axis
the integral doesn't add area, it takes it away. We see why with thin strips, a car that reverses, and a water tank
that drains, and why the minus sign is the most useful part.

0:00 The exam trap
0:36 Strips with a sign
1:09 The integral or the area?
1:39 A car that reverses
2:09 A tank that drains
2:56 The curve that never dips
```

**Pinned comment:** "Quick check: a car drives 7 m forward, then 7 m back. What's the integral of its velocity, and what does
its odometer say?"

**End screen:** left slot, "This Is Ridiculous! Why Calculus Fails For 1/x (Visual Proof)" (the handoff names it);
right slot, best for viewer. Run prompt 5 of `CHANNEL_GROWTH_PLAYBOOK.md` section 9 for keywords, hashtags and tags.
