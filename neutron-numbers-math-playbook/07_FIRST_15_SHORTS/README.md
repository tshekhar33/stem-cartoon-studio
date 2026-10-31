# 07: The first 15 pilot Shorts

These are 15 pilot concepts, taken from the top of `06_PRIORITIZED_CONCEPT_BACKLOG.csv`. They were chosen for **range**: every domain (NUM, ALG, FUN, RAT, GEO, MEN, TRG, STA, PRB, PRF) and six of the eight story structures (`03` §2) are used at least once. Concepts the channel has already published (Thales, inscribed angle, 0.999…) were excluded.

Each pilot file contains:
- the concept and its curriculum alignment;
- the structure;
- 3 hooks, scored with `strategy/retention_system.md` §4, and the selected hook with the reason;
- the full narration script, with its word count and an estimated duration at voice speed 1.08;
- a time-coded storyboard;
- the visual mechanics;
- the verification record (the six layers of `05`);
- the payoff and the follow-up Short.

**The three best pilots** also have a production pack in `best3/`:
- a frame-level plan, exact geometry specifications, the Manim scene architecture, timing and a production checklist;
- a proof-of-concept Manim scene, rendered and inspected (`best3/README.md`).

## Status of every pilot (honest gates)

| Gate | What happened | What it does *not* mean |
|---|---|---|
| **Math gate (script stage)** | `verification/pilots/verify_pilots.py` runs exact grid proofs for the polynomial identities, 1,000+ random instances, and the edge cases. Result: **56 of 56 computed checks pass; 6 NOTE rows** are wording conditions written into the scripts. The report is `verification/pilots/verify_report.md`. Each pilot also has a written layer 1–6 record. | Not a final-render pass. Protocol `05` requires a second math pass on the rendered video (layer 3, frame by frame). |
| **Pedagogy review** | A separate critical pass in this session against `03` §9 and LS §15. | Not an independent reviewer. Author, verifier and critic were the same AI session, recorded as separate passes (`05`, "Who verifies"). The owner should sign off. |
| **Production** | Proof-of-concept renders (540×960, silent) for the 3 best pilots only. | No pilot is production-ready. None has narration, sound, a master render or captions. |

`PASSED.txt` lists the concept IDs that passed the **script-stage** math gate. `curriculum/build_atlas.py` reads it into the `math_gate` column of the backlog.

## The 15 pilots

| # | Concept ID | Working title | Domain | Structure | Selected hook | Est. length |
|---|---|---|---|---|---|---|
| P01 | ALG-ID-SQUAREBINOM | Why (a + b)² Isn't a² + b² | ALG | S5 mistake → refutation | H5 misconception | 33 s |
| P02 | GEO-ANG-POLYSUM | Every Polygon Turns You Exactly Once | GEO | S1 impossible result | H2 instruction with stakes | 40 s |
| P03 | RAT-SCALE-AREAVOL | Twice as Big Is 8 Times as Heavy | RAT | S3 prediction → transformation | H4 quick bet | 34 s |
| P04 | PRB-COMPLEMENT | Roll 6 Dice: Is a Six Guaranteed? | PRB | S3 prediction → transformation | H4 quick bet | 40 s |
| P05 | TRG-SINERULE | The Sine Rule Is Hiding in a Circle | TRG | S4 two formulas, one object | H6 two-for-one | 48 s |
| P06 | MEN-CIR-AREA | Peel a Circle Into a Triangle | MEN | S4 two formulas, one object | H1 impossible claim | 42 s |
| P07 | FUN-LIN-PERP | Why Perpendicular Slopes Multiply to −1 | FUN | S2 rule → contradiction | H2 instruction with stakes | 38 s |
| P08 | STA-MEDIAN-OUTLIER | When the Average Misleads | STA | S6 real world → model | H7 real question | 37 s |
| P09 | ALG-QUAD-COMPSQ | Completing the Square, Literally | ALG | S4 two formulas, one object | H1 impossible claim | 43 s |
| P10 | FUN-GRAPH-TRANSLATE | Why f(x + 2) Moves Left | FUN | S3 prediction → transformation | H4 quick bet | 37 s |
| P11 | PRB-CONDITIONAL | 99% Accurate, and Most Positives Are Wrong | PRB | S3 prediction → transformation | H4 quick bet | 44 s |
| P12 | GEO-CONG-CRITERIA | The Missing Congruence Rule | GEO | S5 mistake → refutation | H1 impossible claim | 41 s |
| P13 | NUM-PCT-SUCCESSIVE | Up 20%, Down 20%: Why You Lose | NUM | S5 mistake → refutation | H5 misconception | 32 s |
| P14 | PRF-CONJECTURE | The Pattern That Breaks at 31 | PRF | S3 prediction → transformation | H4 quick bet | 41 s |
| P15 | ALG-INEQ-FLIP | Why the Inequality Sign Flips | ALG | S2 rule → contradiction | H3 rule, then exception | 36 s |

Estimated lengths assume about 2.7 spoken words per second at voice speed 1.08, plus the discovery holds and the 1.5 s sign-off. Re-time each one from the real narration onsets, as the earlier Shorts were.

## Why these three are the best three

| Pilot | Visual compression | School relevance | Feasibility | Series value |
|---|---|---|---|---|
| **P02 polygon turns** | The whole theorem is one continuous transformation: shrink the polygon to a point. | Shared US and UK (HSG-CO.C.10, GCSE G3); it gives both angle-sum formulas | Computed geometry only; nn_kit as is | Opens "Geometry That Explains Itself" for new viewers |
| **P05 sine rule** | One slide of one vertex turns a general triangle into a right triangle. | GCSE Higher G22; CCSS G-SRT.D.10–11 | Reuses the circle and point rig from the published Thales and inscribed-angle Shorts | A same-object follow-up to the channel's best converter (the Thales rule, `08` §5) |
| **P01 (a + b)²** | The counterexample, the picture and the general morph all happen on one square. | The most common algebra error at both GCSE and Algebra I | The simplest build: rectangles and labels | Starts the "Algebra You Can See" chain: P01 → difference of squares → P09 |

## Experiment arms already built into the pilots

- **E1 (reveal first vs prediction first).**
  - Reveal arm: P02, P05, P06, P09.
  - Prediction arm: P03, P04, P10, P14.
- **E2 (misconception hook vs question hook).**
  - Misconception arm: P01, P13.
  - Question arm: P04, P10.
  - Pair P13 with P04 as the first matched pair: both are counting or probability traps of similar difficulty.
- **E8 (exam-line ending vs loop ending).**
  - Exam-line ending: P02, P09, P15.
  - Loop ending: P03, P07, P13.

Assign the arms in `09` so that only one experiment runs per series at a time.
