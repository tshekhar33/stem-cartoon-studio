# Pilot Short for Shorts v2: cyclic quadrilateral (draft for owner review)

Look: midnight palette, Lexend type (SHORTS_PLAYBOOK_V2.md). Voice: af_heart at 1.08, the Shorts speed. Target: about 35 s.
Title (≤ 50 characters, promise = hook): **I Can Tell This Angle Without Measuring It** (42)

| Beat | Time | Picture (safe zone, dark) | Voice |
|---|---|---|---|
| Hook | 0.0–1.6 | A circle with four points and the quadrilateral. The left corner reads **130°**, live. The right corner shows a big yellow **?**. Delta (dark mode, small) points at the "?". Words: **"no protractor."** | "I can tell you this angle without measuring it." |
| Lock | 1.6–4.5 | The "?" flips to **50°**. A protractor sweeps in and confirms 50° | "This one is a hundred thirty, so that one is fifty. Check it." |
| B-roll | 4.5–6 | A self-drawn clock face. Four hour marks (12, 2, 7, 9) light up and join into the same kind of shape | "Pick any four points on any circle. A clock works." |
| Build | 6–16 | Drag every corner. A live tally **a + c = 180°** holds: 95 + 85, 140 + 40, 70 + 110 | "Drag any corner. These two opposite angles always add to one eighty." |
| Mid-roll rehook | 16–20 (≈ 50%) | **Attack:** pull one corner off the circle. The tally breaks: 168° in red | "Let's break it. Pull one corner off the circle. Gone. So the circle is doing the work." |
| Proof | 20–29 | Each angle lights the arc it sees: a blue arc for one, a yellow arc for the other. Together they cover the whole circle (360°). An angle on the edge is half its arc | "Each corner sees an arc on the far side. These two arcs make the whole circle, three sixty. An angle on the edge is half its arc. Half of three sixty…" |
| Payoff | 29–32 (≈ 85%) | **180°** in big type; both arcs pulse; Delta (small) nods | "…is one eighty. Always." |
| Loop | 32–35 | Back to the frame-0 picture with a new value: **115°** and "?" | "So next time you see one corner, you already know the other. I can tell you this angle…" |

Fact check:
- In a cyclic quadrilateral, opposite angles subtend arcs that together make the full circle.
- Each inscribed angle is half the arc it subtends.
- So opposite angles sum to ½ × 360° = 180°.
- The converse also holds: if opposite angles sum to 180°, the four points lie on a circle. The rehook shows this with the corner pulled off the circle.

Gates (SHORTS_PLAYBOOK_V2.md §5):
- the claim is spoken in the first 3 words ("I can tell");
- the question is locked by 4.5 s;
- B-roll at 4.5–6 s;
- rehook at about 50%; payoff at about 85%; the video loops;
- `safe_zone_check.py` must print PASS.
