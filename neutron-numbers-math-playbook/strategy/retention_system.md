# Retention system: hook engineering and swipe-away fixes

This file turns `03_SHORTS_STORYTELLING_SYSTEM.md` into checks a script and a render must pass. It covers:
- the first 3 seconds, where our own data says viewers are lost;
- the risk points after that;
- the fixes to try, one at a time, when a Short under-performs.

**Status of these rules.**
- Platform behaviour is summarised in `research/video_analysis/platform_metrics.md`.
- Our own numbers are in `research/video_analysis/own_channel_evidence.md`.
- Nothing here is a YouTube-published threshold. Every numeric target is ours (C), to be checked against the rolling baseline in `08` §2.

## 1. Where viewers are lost (what we know)

| Observation | Evidence | Consequence |
|---|---|---|
| 35–49% of viewers swipe away before the Short "counts" as viewed | Stayed to watch 51–64.5% on 3 measured Shorts (OWN) | Frame 0 and the first 1–2 s matter most |
| Viewers who stay mostly watch to the end | Average viewed 81–87% (OWN) | The body is not the bottleneck. Do not cut good explanation to save time |
| Stayed-to-watch falls as reach widens | Thales 58% → 54% → 51% (day 3 → day 9) | Compare Shorts at the same snapshot day |
| The impossible-claim opening held best | Triangle 62–64.5% vs 51–58% (n = 1 per type) | Default hook, to re-test under E1 and E2 |

## 2. Frame-0 checklist (the render gate)

Run this on the first rendered frame, scaled to 360 × 640 px (about a phone feed thumbnail). Pass every item.

1. **One object.**
   - Exactly one recognisable mathematical object (a triangle, circle, graph, square), at least 40% of the safe-box width.
   - No second object competing for attention.
2. **Readable claim.**
   - The claim is at most 8 words in the headline band (y ≈ 4.4..6.2, `04` §2).
   - Each glyph is at least 40 px tall at 1080 × 1920; this is the minimum in `04` §4.
   - It reads in under 1 s.
3. **Contrast.**
   - The object and claim use INK, BLUE or YELLOW on the midnight background. No MUTE text on frame 0.
4. **Safe zone.**
   - Nothing outside the safe box; `tools/safe_zone_check.py` passes.
   - The Shorts UI covers the right edge and the bottom, which is why the safe box is offset (CX = −0.405).
5. **No title card, logo, channel name, greeting or black frame.**
6. **Motion begins within 0.5 s, and it is the mathematics moving.**
7. **Audio starts within 0.2 s** with the first word of the claim. There is no music intro.
8. **The first 3 spoken words carry tension:** the claim, a number, "most people", or an instruction with stakes ("Put this point anywhere…").

## 3. Hook library

Each pilot writes 3 hooks from different rows and scores them with the rubric in §4. "Evidence" means evidence for the mechanism, not for the hook's performance in a feed.

| ID | Hook type | Template | Example | Structure | Evidence |
|---|---|---|---|---|---|
| H1 | Impossible claim | "This [object] has [impossible property]." | "This triangle has three right angles." | S1 | OWN best (n = 1); LS §6 (B/C) |
| H2 | Instruction with stakes | "Put [object] anywhere. [Invariant] every time." | "Put this point anywhere on the circle. Always 90°." | S1 | OWN best subscribers (n = 1) |
| H3 | Rule, then exception | "[Known rule]. Not here." | "Angles add to 180°. Not on this ball." | S2 | LS §5 closeness (B) |
| H4 | Quick bet | "[A] or [B]: which is bigger?" (choices on screen) | "The square or the circle: which has more area?" | S3 | LS §4.1 (A in labs, C in feed) |
| H5 | Misconception | "Most people say [wrong]. It's [right]." | "Most people say (a+b)² is a² + b². Watch." | S5 | LS §4.4, §7 (A/B) |
| H6 | Two-for-one | "[Formula 1] and [Formula 2] are the same picture." | "½bh and ½ab sin C: one triangle." | S4 | Thurm 2025 gap (B) |
| H7 | Real question | "[Real object]. [One measurement]. [Answer they want]." | "One shadow. One angle. The tree's height." | S6 | LS §12 (A, only if on topic) |
| H8 | Countdown or speed | "[Result] in [n] seconds." | "The area of a circle in 20 seconds." | Any | No evidence. Use rarely; it promises speed, not insight |

**Banned hooks:**
- Fake gotchas, where the "trick" is a mathematical error or a hidden misreading.
- Off-topic facts in the first seconds; seductive details do most damage early (LS §12, A).
- "Wait for it" or "watch till the end". These promise a payoff later and admit the opening has none.
- Any hook whose promise the Short does not deliver (LS §14 rule 2).

## 4. Hook scoring rubric (pick the selected hook)

Score each candidate hook from 0 to 2 on each criterion. The maximum is 14. Select the highest; on a tie, choose the hook closer to the school rule.

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| **Instant object** | No object on frame 0 | Object present but small or abstract | One large, familiar object |
| **Tension in ≤ 3 words** | No tension until after 3 s | Tension by 1.5–3 s | Tension in the first 3 words |
| **Closeness** (viewer feels near to knowing) | Unfamiliar topic | Familiar topic, unfamiliar claim | Familiar rule, surprising claim |
| **Honesty** | Overclaims or needs a hidden condition | True, with a condition stated later | True as stated, or condition in the claim |
| **Visual payoff promise** | The answer is a number only | The answer is a picture | The answer is a transformation the viewer will watch |
| **School relevance** | Curiosity only | A named topic | A named rule a student must use |
| **Readability at 360 px** | Needs symbols | Short words plus one symbol | Words or one number only |

Record all 3 scores in the pilot file, with one sentence on why the winner won.

## 5. Risk points after the hook

| Time | Risk | Guard |
|---|---|---|
| 2–5 s | The hook's promise is not visibly pursued; setup begins | The first experimental case starts by 3 s. No definitions before the experiment |
| 5–10 s | Nothing has happened yet | The first micro-payoff (a measured value, a snap) lands by 8–10 s |
| Middle third | A static diagram, a repetitive case, a confusing cut | Intermediate reveals every 6–8 s; one continuous object; at most 2 new symbols |
| Before the discovery | The explanation starts before the viewer has seen the invariant | Discovery first, explanation second (`03` §1) |
| After the discovery | "It's over": viewers leave before the school rule | Start the payoff line within 1 s of the discovery hold. Keep the explanation to one sentence |
| Ending | A long sign-off, an end card | Sign-off ≤ 1.5 s; loop or exam line (`03` §5) |

## 6. Swipe-away fixes (playbook for pattern A in `08`)

Try fixes in this order, **one per Short**, and log each in the experiment file.

1. **Make the object bigger and earlier.** The object must be on frame 0 at full size, not drawn in during the first second.
2. **Cut the first sentence.** If the first spoken sentence is setup, delete it and start on the second.
3. **Move the claim into the first 3 words.** "The angle is always 90°" becomes "Always 90°. Put this point anywhere…".
4. **Add motion to frame 0.** The point is already moving at t = 0; the first frame shows a mid-motion state.
5. **Change the hook type.** Move to the next-best scored hook from §4, for example from H2 to H1.
6. **Simplify the claim's words.** Remove symbols from the headline; say the symbol, show the picture.
7. **Check targeting before blaming the hook.** If the geography or traffic source changed, the audience changed, and a hook fix may not be the answer (`08` pattern A).

## 7. Early-loss fixes (pattern B in `08`)

1. Remove every beat before the first experimental case.
2. Bring the first micro-payoff forward to 8 s or earlier.
3. Replace a spoken definition with a picture of the thing.
4. Check that the hook's promise and the first 10 s are about the same object.

## 8. Middle-loss fixes (pattern C in `08`)

1. Add a quick prediction at the dip: "Guess where this lands." Then reveal within 1.5 s.
2. Remove one experimental case; two well-chosen cases plus a morph beat three static ones.
3. Merge two scenes into one continuous transformation (E3).
4. Replace a new symbol with a label on the object.

## 9. What not to do

- Do not shorten a Short whose average viewed is already at or above the baseline just to look "snappier". Own data says the body holds viewers.
- Do not add music, or raise the bed, to "fill" silence. The evidence-based rule is no background music under narration (LS §15 rule 1, A; Moreno & Mayer 2000).
  - The current house mix keeps a calm pad ducked 9 dB under speech (`04` §10). That is an owner decision, and it conflicts with the evidence.
  - E11 in `08` tests pad against no pad. Until it reports, do not make the bed louder or busier.
- Do not re-upload a published Short with a new hook (`08` §4).
- Do not change two things at once and credit one of them.
