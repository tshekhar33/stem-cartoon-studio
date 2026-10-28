# Episode blueprint template

Copy this template to `07_FIRST_15_SHORTS/<nn>_<slug>.md` for a pilot, or to `concepts/<domain>/<concept_id>.md` for a later episode. Fill every section. A blank section means the blueprint is not ready. Never mark a blueprint production-ready while section B's status is not PASS.

## A. Curriculum metadata
- Concept ID (from `curriculum/curriculum_matrix.csv`):
- Topic → micro-concept:
- Alignment:
  - US: CCSS code(s) and typical course
  - UK: DfE ref, tier
  - NCERT: chapter.section, or "not in NCERT 10"
- Target learner: the course or year, and what they already know.
- Prerequisites: concept IDs.

## B. Mathematical foundation (per `05_MATH_VERIFICATION_PROTOCOL.md`)
- Exact statement, with quantifiers and assumptions:
- Underlying intuition, in one sentence:
- Proof, or a named standard proof with a reference:
- The visual is: proof / illustration / intuition.
- Important restrictions and edge cases:
- Common misconceptions (sourced where possible: `research/learning_science/misconceptions.md`):
- Verification findings and status: PASS / REVISE / FAIL.

## C. Hook engineering
| # | Type | Frame 0 (≤ 6 words on screen, plus the object in motion) | First spoken line (claim in the first 3 words) | Why a viewer might stay | What could cause a swipe |
|---|---|---|---|---|---|
| 1 | Visual contradiction / surprise | | | | |
| 2 | Curiosity question | | | | |
| 3 | Practical / exam challenge | | | | |

Selected hook, with the reason. No hook is guaranteed; name the experiment variable it tests (`08`).

## D. Core visual mechanic (the compression object)
- The object:
- Each transformation and what it reveals, in order:
- Which rules or ideas this one object connects:
- Classification (proof / illustration / intuition), and what the narration must say because of it:

## E. Retention architecture (time-coded storyboard)
| Time (s) | Picture (what changes) | Words on screen | Narration | Purpose (answer / new relation / clarify / set up a prediction / expose a misconception / prepare the payoff) |
|---|---|---|---|---|

Mark these: the first frame; the open question; the first meaningful insight; the guess or prediction; the payoff; the end state (loop to frame 0).

## F. Production assets
- Manim scene requirements and objects (kit components used):
- Animation sequence (beats and durations):
- On-screen text, in full:
- Colour roles (`04` §3):
- Diagram specs (coordinates, sizes, units):
- Real-world B-roll (only if educationally justified; same geometry):
- Voice-sync notes (word cues):
- Sound cues (`sfx_cues.json`; at most one per 4 s):

## G. Final narration script (TTS-ready; no symbols)
Line ids and text, with the pause after each line.

## H. Learning payoff
What the viewer now understands, and how they can use it (one problem type they can now do or check).

## I. Continuation
The genuine next concept, and why it follows. Put it in the pinned comment or description, not as a withheld answer.

## J. Quality assessment (1–5, with notes)
| Mathematical correctness | Visual clarity | Opening strength | Narrative momentum | Payoff quality | Production feasibility | Audience relevance |
|---|---|---|---|---|---|---|

Gates (`15` in the brief): mathematical / learning / hook / retention / payoff / brand. List any unmet gate here.
