# 04: Visual and audio style guide (Shorts first)

This guide builds on what the studio has already tested in production. Sources:
- `SHORTS_PLAYBOOK_V2.md`: the owner's decisions of 2026-10-21 and 2026-10-24, the safe-zone audit, the design lessons and the sound rules.
- `LONGFORM_PLAYBOOK.md`.
- The 2026-10 Shorts (`projects/sin_to_cos_short`, `projects/omega_sum_short`).

The reusable code is `production/manim_components/nn_kit.py`. Learning-science rationale is cited as [L-n], pointing to `research/learning_science/learning_science.md`; the evidence class for each rule is given there.

**What is measured and what is not.** Several rules here are owner decisions or production lessons, not audience-tested facts. They are marked **(owner)** or **(lesson)**. Treat them as house style, not proven retention levers. The experiments in `08_SHORTS_ANALYTICS_AND_EXPERIMENTS.md` decide whether they stay.

## 1. Principles

1. **One dominant mathematical object per beat.** If two things move, one is the hero and the other is subordinate (muted, thinner, smaller). [coherence / signaling]
2. **The equation comes out of the picture.** A symbol appears at the moment, and in the place, where the picture shows the quantity it names. Never put a legend away from the object. [spatial and temporal contiguity]
3. **Minimal text, all of it necessary.** Every on-screen word is either the claim, the open question, a label on the object, or the exam line. Do not caption what the voice is saying word for word. [redundancy]
4. **Semantic colour.** A colour means one role across the whole channel (§3).
5. **Meaningful motion only.** Movement shows a mathematical change. There is no decorative ambient motion, no camera drift and no 3D unless the mathematics is 3D. [coherence]
6. **Phone first.** Every frame must read at 360 px wide (the size of a phone screen in the feed), with the Shorts UI on top.

## 2. Frame, safe zone and layout

The master is 1080×1920 at 60 fps. Scene units are 9 × 16, so 1 unit = 120 px.

| Zone | Units | Use |
|---|---|---|
| Safe box | x −4.05 … 3.24, y −4.0 … 6.4 (centre x = −0.405) | Everything goes here. It is a hard gate: `tools/safe_zone_check.py` must print PASS on the proof and on the master. |
| Headline band | y ≈ 4.4 … 6.2 | A kicker (small, muted) over one big headline line (`head()`) |
| Stage | y ≈ −1.6 … 4.3 | The hero object. It spans 55–75% of the safe width. |
| Caption band | y ≈ −3.9 … −1.7 | The result line, the exam line, choices, and Delta at the hook and payoff |
| Keep-out | right 14% (buttons), bottom 25% (title and channel), top 10%, left 5% | Nothing, including glows and fades in transit |

- **Centre on the safe box,** not the frame: x = −0.405.
- **Animate inside the box.** A fade-in that moves by 0.2 units must start inside the box too; the gate checks every frame.

## 3. Colour tokens (midnight palette; owner decision 2026-10-21)

| Token | Hex | Role (never reuse a colour for another role in the same video) |
|---|---|---|
| BG | #14161B | Background, under the vignette image `assets/backgrounds/midnight_vignette_1080x1920.png` |
| INK | #ECEFF4 | Text, neutral strokes, spokes and construction lines that matter |
| MUTE | #8B93A1 | Kickers, guides, axes, ghosts, the inactive state |
| BLUE | #58C4DD | The hero object; given quantities |
| YELLOW | #F9D65C | The answer, the claim and the invariant: the thing that stays true |
| RED | #FC6255 | The part being moved, attacked or changed; a contradiction |
| TEAL | #5CD0B3 | A derived relation (a rate, a perpendicular, a matching length) |

- **At most two saturated accents** at once, besides INK.
- **Colour-blind safety.** Never encode a difference by red against teal or green alone; add a shape, a label or a position cue.
- **Yellow is reserved** for the answer and the invariant. Spending it on decoration weakens the payoff.

## 4. Type

- **Face:** Lexend (OFL), Bold for display and Regular for small asides. Greek letters fall back to Commissioner Bold (OFL), because Lexend has no Greek; `T()` handles it.
- **No default LaTeX type** for words or numbers (owner). Use `MathTex` only for structures Lexend cannot set: stacked fractions, radicals and large operators. When you do, set it in INK, at a size matching the surrounding type.
- **Shared baseline.** Mixed sizes on one line go through `row()`. Operators float at the middle of the x-height, with a thin space around them. Never align by bottom edge: it drops "=" and descenders.
- **Sizes at 1080 width (Text font_size):**

  | Element | Size |
  |---|---|
  | Kicker | 54 |
  | Headline | 100–124 |
  | The result digit or answer | up to 140 |
  | Caption row | 72–110 |
  | Labels on objects | 56–72 |
  | Minimum anywhere | 40 |

  Below 40, nothing reads on a phone.
- **Frame 0:** a plain-words claim of at most about 6 words. No notation the viewer must decode (∠P, AD/DB).
- **Spelling and wording for a US+UK audience:**
  - Prefer words that are the same in both, e.g. "middle" for centre/center, and say "maths" or "math" only when unavoidable.
  - The TTS voice is US English; on screen, avoid the variant word rather than pick a side.
  - Units: show both systems only when the problem needs units at all; prefer unitless geometry.
- **One headline at a time,** swapped with `swap()` (a fade up). Never stack two headlines.

## 5. Strokes, dots, marks

| Element | Spec |
|---|---|
| Hero strokes | width 6–8 with `glow()` halos |
| Secondary strokes | width 3–5 with no glow, or a light glow at op 0.5 |
| Guides | dashed, width 2, opacity 0.3–0.4, MUTE |
| Points | `gdot()`, radius 0.11–0.14 |
| Arrows | `arrow()`; the tip vertex sits exactly on the target point |
| Right angles | `right_angle()`, side 0.34; only on real right angles |
| Angle arcs | radius 0.6–0.8, coloured by role |
| Labels | next to the object they name; one letter or number. Words on objects only when the viewer must read them. |

## 6. Geometry rules

- **Compute every constrained point from its constraint.** Points on circles come from the angle; intersections come from equations. Never hand-place a point that the mathematics determines.
- **Readouts show computed values,** rounded consistently. A rounded readout must never contradict the claim (e.g. "89.9°").
- **Keep degenerate positions off-screen** while a claim is shown: no collapsed triangles, and no point sitting on an endpoint.
- **Uniform scale** for figures.

## 7. Motion and pacing

**Object-preserving transforms.**
- Move, rotate, slide or fold the same object.
- Use `Transform` or `ReplacementTransform` only between shapes whose parts correspond.
- Never morph unrelated shapes for spectacle. The sin → cos v1 curl between a wave and a circle looked like a glitch; v2 replaced it with a wave that winds into the circle, and a cut **(lesson)**.

**Durations.**

| Change | Duration |
|---|---|
| Micro change (label, highlight) | 0.3–0.6 s |
| Key transformation | 0.7–1.2 s, `smooth` |
| Hold after a key reveal | about 0.8–1.2 s of quiet, before the next spoken claim |

The silence after a reveal is in the channel narration gate; it is a hypothesis.

**Freeze gate.** No fully static hold of 2.5 s or more in a Short: `freezedetect n=0.00003 d=2.5` on the master. A hold should come with live detail (a readout updating, a point still moving), not decorative motion.

**Emphasis vocabulary.** Use only these, sparingly:
- a scale pulse (1.12, `there_and_back`);
- `Flash` (small);
- `ShowPassingFlash` along a segment ("energy along this side");
- a colour change to YELLOW when something becomes the answer.

Avoid `Indicate` (it recolours) and `Circumscribe` near margins (it crossed the safe zone in v1 work).

**Cuts.**
- A hard cut is allowed when the same object or angle carries across it (B-roll in, B-roll out).
- Otherwise, transform.
- No cut purely for movement.

**B-roll.** Drawn in code, showing the same geometry as the mathematics (a Ferris wheel for the unit circle, a tug of war for vectors that sum to 0), for 1.5–2 s, and cut back to the same angle or quantity.

**Loop.** The last frame equals frame 0 (pixel check). Treat it as cheap insurance, not a lever: the triangle Short loop did not lift average viewed above 100% **(lesson, n = 1)**.

**Clock.** Schedules read `self.clk` (renderer time) in `ShortScene`; never a dt sum **(lesson)**.

## 8. Character: Delta

Delta appears only at the hook and the payoff: small, bottom-left in the caption band, `delta_dark()` **(owner)**. Delta points at the object; it never speaks text.

## 9. Narration standards (Kokoro TTS)

- **Voice:** `af_heart`, speed 1.08 for Shorts and 1.00 for long-form (`LONGFORM_PLAYBOOK.md`). Keep the voice consistent across the channel; a changing voice weakens identity.
- **The first words carry the claim.** Tension comes within the first 3 spoken words. Never open with an instruction ("Put this point…") **(lesson: Thales)**.
- **Sentences:** 6–16 words, varied. One idea per sentence. A question is used at most twice per Short: the opening question and the guess.
- **Speak mathematics in words:**

  | Write | Narration says |
  |---|---|
  | x² | "x squared" |
  | √2 | "root two" |
  | 3/4 | "three quarters", or "three over four" when it is a ratio |
  | −3 | "negative three" (number); "minus three" (subtraction) |
  | π | "pi" |
  | θ | "theta" |
  | ≤ | "is at most" |
  | ∠ABC | "the angle at B" |

  Never put symbols in the TTS text. Test unusual words once (omega, cosine, Thales: "THAY-leez").
- **Do not narrate what the screen already shows.** The voice gives the reason; the picture gives the fact.
- **Authored pauses** (`make_narration.py` per line):

  | Point | Pause |
  |---|---|
  | Default | 0.30–0.35 s |
  | After a guess question | 0.8 s |
  | After the final claim | 0.45 s |

- **Banned phrases** (CHANNEL_GROWTH_PLAYBOOK §6): "Have you ever wondered", "Let's dive in", "Today we'll explore", "Mind-blowing", "Insane", "Teachers lied", "No one told you", "But here's the thing", and any subscribe request before the payoff.
- **Sign-off:** "Follow, and remember." (house), after the payoff.

## 10. Sound (owner review 2026-10-24: "too hectic and loud")

The tool is `tools/shorts_sound.py`, driven by a curated `audio/sfx_cues.json`.
- **Cues:** at most about one per 4 s, and only for a cut (swish), something landing or closing (tock), the guess pause (two ticks), the answer (chime), and the payoff (a reveal, once).
- **No sound on headline swaps** or routine moves.
- **Levels:** the sounds peak 18–28 dB under the voice before loudness normalisation. In narration pauses, the mix sits 15–23 dB under speech.
- **Bed:** a calm pad, low-passed under 1.6 kHz, no drums, ducked 9 dB under speech.
- **Master:** −14 LUFS integrated, true peak ≤ −2 dBFS (`loudnorm` plus `alimiter`), AAC 192 kb/s at 48 kHz.

## 11. Production specification (per Short)

| Item | Spec |
|---|---|
| Proof render | 540×960 at 30 fps, `--disable_caching` |
| Master | 1080×1920 at 60 fps, then `tmix=frames=3:weights='1 2 1'`, H.264 CRF 17, yuv420p, faststart |
| Gates | safe zone PASS (proof and master); no freeze ≥ 2.5 s; no scene drift; loop pixel check; 0 decode errors; loudness; captions (SRT, capped at the next phrase onset); verification PASS on the final render |
| Mobile review | contact sheets at 0.5 s steps, plus every transition, viewed at 270 px wide; check frame 0 at 360 px |
| Versioning | new artifacts go to new versioned paths; existing renders are never overwritten |

## 12. Reusable components (`production/manim_components/nn_kit.py`)

| Component | Purpose |
|---|---|
| `ShortScene` | Vertical frame, vignette, frame clock, `at()`, `cue()`, drift log |
| `T`, `row`, `head`, `swap` | Type on a shared baseline, the two-line headline, the headline swap |
| `glow`, `gdot`, `arrow`, `right_angle` | Neon strokes, dots, arrows and marks |
| `sched` | Piecewise motion schedules (continuous motion across cuts) |
| `nil` | The placeholder for a hidden `always_redraw` rig (avoids the stray-dot bug) |
| `fit_safe` and the safe-zone constants | Composition limits |
