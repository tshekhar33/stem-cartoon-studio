# 01: Curriculum atlas

This atlas maps the mathematics a 15–16-year-old meets in three systems to 165 micro-concepts, each of which could be one Short.

| System | Courses covered | Primary audience? |
|---|---|---|
| United States | Common Core (CCSS) high-school standards across Algebra I, Geometry and Algebra II, plus grade 8 | Yes |
| England | DfE GCSE Mathematics content for Years 10–11, Foundation and Higher (AQA, Edexcel, OCR) | Yes |
| India | NCERT Class 10 (rationalised text), with the CBSE 2026-27 syllabus | No (legacy audience) |

**Files**
- `curriculum/atlas_source.py`: the hand-written atlas, one `c(...)` entry per concept. Edit concepts here.
- `curriculum/build_atlas.py`: builds every derived file and checks coverage.
- `curriculum/curriculum_matrix.csv`: the full matrix (29 columns).
- `curriculum/coverage_report.md`: objective-level coverage for each system.
- `06_PRIORITIZED_CONCEPT_BACKLOG.csv` and `06_RANKED_EDITORIAL_REPORT.md`: scored and ranked.
- Research sources: `research/curriculum_sources/{us,uk,ncert_cbse}_research.md` and the objective CSVs in `curriculum/{us,uk,ncert}/`.

Rebuild with `python3 curriculum/build_atlas.py`, and regenerate the tables below with `--tables`.

## 1. Method

1. **Objective lists first.** Three research passes built objective-level CSVs before any concept was written.
   - **US:** 168 rows (142 high-school standards and sub-standards plus 26 grade 8).
   - **UK:** 97 DfE statements, N1–S6.
   - **NCERT:** 89 rows, including 18 deletion or claim rows.
   - Every row's wording is `T1-mirror`. The official sites could not be reached from this environment, so the wording was read from mirrors whose provenance is recorded. For the DfE PDF the copy's SHA-256 matches the hash recorded for the gov.uk file. The research files record each mirror.
2. **Concepts second.** Each concept is a *micro-concept*: one visual idea that fits one Short. It cites the objectives it serves in each system, a core misconception, a visual representation, the proof type, a hook seed, an estimated duration and seven editorial scores.
3. **Coverage check.** `build_atlas.py` checks every cited code against the objective CSVs, in both directions:
   - Every objective must be served by at least one concept.
   - Every cited code must exist in the research CSVs, or it is listed as unverified.
   - Gaps were closed by adding 29 foundational concepts.
4. **Status.** Each concept gets one of:
   - **verified:** every cited code is in a research CSV;
   - **partial:** at least one code is a prerequisite outside the researched range (grades 5–7, or CCSS standards not in the CSV);
   - **unresolved:** no curriculum code (enrichment).
5. **Scoring.** The weights and the priority rules (A/B/C/Alternative format) are in `06_RANKED_EDITORIAL_REPORT.md`. **The weights are editorial preferences, not validated predictors.** `08` replaces judgement with data as Shorts are published.

## 2. The three systems compared

| | US (CCSS, traditional pathway) | England (GCSE, DfE 2013 content) | India (NCERT Class 10 / CBSE) |
|---|---|---|---|
| Who sets content | Each state. CCSS is adopted or adapted per state; Texas (TEKS) and Florida (B.E.S.T.) use their own standards | DfE subject content; the awarding bodies (AQA 8300, Edexcel 1MA1, OCR J560) write specifications against it | NCERT textbook; the CBSE syllabus sets exam scope |
| What "Grade 10 / Year 10–11" means | Usually **Geometry** (Algebra I → Geometry → Algebra II). Accelerated students take Algebra II; integrated students take Mathematics II. There is no national Grade 10 syllabus | A **two-year course** (Years 10–11) with Foundation (grades 1–5) and Higher (4–9) tiers | **One year**, 14 chapters (Revised Edition Oct 2022, "Reprint 2026-27") |
| Tiering | None by standard. "+" standards are for advanced courses | Standard type = all; underlined = assessed for all; **bold = Higher only** (11 statements wholly bold, 37 mixed) | Standard (041) and Basic (241) papers share one syllabus |
| Assessment | State tests vary (e.g. the New York Geometry Regents, the Florida B.E.S.T. EOC; Texas has no Geometry exam) | 3 papers × 1 h 30 min, 80 marks each; AO1/AO2/AO3 = 40/30/30 (Higher) and 50/25/25 (Foundation). Formulae sheets are provided for 2025–2027 | Board exam 80 + internal 20. From 2026: Phase 1 (February, mandatory) and Phase 2 (May, optional) |
| Proof emphasis | G-CO "prove theorems" standards; modelling stars (★) on 67 of 168 rows | A6 "deduce and prove"; G-codes include proofs (e.g. G25 vectors proof) | Theorems proved in the text; the CBSE list states some only "without proof"; Appendix A1 (proofs) is not in the syllabus |
| Notable gaps for our purpose | Course placement varies by state and district | No national scheme of work; the Year 10 vs Year 11 order varies by school | Rationalisation removed 13+ items, including constructions, the frustum, Euclid's lemma and completing the square |

**What this means for the channel.**
- **Geometry and algebraic structure are the shared core:** 128 of 165 concepts are relevant to both the US and the UK (the "shared US+UK" classes).
- **Higher-tier GCSE topics often align with US Geometry and Algebra II rather than Algebra I:** circle theorems, the sine and cosine rules, vectors and conditional probability. A Short tagged "GCSE Higher" can serve a US Geometry student unchanged.
- **NCERT's one-year compression puts its trigonometry, circles and statistics in the same year as GCSE Higher.** The 41 NCERT objectives are all covered, but NCERT-specific content (3 concepts) is not prioritised for the US/UK pivot.

## 3. Alignment classes

| Class | Meaning | Concepts |
|---|---|---|
| shared US+UK | Serves objectives in both primary systems | 90 |
| shared US+UK (+NCERT) | Also in NCERT Class 10 | 38 |
| US-specific | CCSS only (e.g. complex numbers, the parabola's focus and directrix) | 15 |
| UK-specific | GCSE only (e.g. bounds, iteration, histograms with frequency density) | 7 |
| UK+NCERT | GCSE and NCERT, no CCSS code | 6 |
| US+NCERT | CCSS and NCERT, no GCSE code | 5 |
| NCERT-specific | NCERT only | 3 |
| enrichment (no curriculum) | No code; justified by series value | 1 |

Concepts per domain: GEO 35, ALG 34, FUN 22, NUM 20, STA 14, MEN 13, TRG 10, PRB 9, RAT 6, PRF 2.

**ID scheme:** `DOMAIN-SUB-SLUG`, for example `GEO-CIR-THALES`. The domains are NUM (number), ALG (algebra), FUN (functions and graphs), RAT (ratio and proportion), GEO (geometry), MEN (mensuration), TRG (trigonometry), STA (statistics), PRB (probability) and PRF (proof and reasoning).

## 4. Coverage summary (from `curriculum/coverage_report.md`)

| System | Objectives | Covered | Not covered |
|---|---|---|---|
| US (CCSS, researched range) | 168 | 168 | 0 |
| UK (DfE GCSE) | 97 | 97 | 0 |
| NCERT Class 10 (current text) | 41 | 41 | 0 |

- **Deleted NCERT content** (15 rows, including one *refuted* deletion claim: the step-deviation method is still taught) is listed in the coverage report and is not required.
- **Codes cited but not researched (23):** grade 5–7 prerequisites (e.g. 7.G.A.1, 7.RP.A.3) and a few HS standards outside the brief (HSA-APR.C.5, HSF-TF.A.3, HSN-VM.A.1, HSS-CP.B.8, HSS-CP.B.9). Their wording is model knowledge. Concepts citing them are marked **partial**.

## 5. What is unverified (honest limits)

| Item | Status | Where |
|---|---|---|
| Official texts read directly | No. All three systems were read through mirrors (hash-matched for the DfE PDF) | Research files, "access" sections |
| US course placement (`typical_course`) | From a community transcription of CCSS Appendix A, not the official PDF; G-GMD.A.2 is "unclear" | `us_curriculum_research.md` (c), (f) |
| US Grade 10 = Geometry | Default assumption; the only national figure is from 2005 (about 20% took Algebra I before grade 9) | `us_curriculum_research.md` (c) |
| Integrated Mathematics II contents | From memory, flagged | `us_curriculum_research.md` (c) |
| OCR references | Blank: no published DfE-to-OCR mapping was found | `uk_objectives.csv` |
| AQA, Edexcel and OCR current specification versions | Uncertain (one implausible date in a snippet) | `uk_curriculum_research.md` (b) |
| The Year 10 vs Year 11 topic order in England | Model knowledge; schools vary | `uk_curriculum_research.md` (c) |
| Wales, Northern Ireland, Scotland | Different qualifications; outside the atlas | `uk_curriculum_research.md` (d) |
| Old NCERT section numbers for some deletions | Unverified (truncated mirrors) | `ncert_cbse_research.md` (a) |
| NCERT ↔ GCSE/US placement | Not researched | `ncert_cbse_research.md` (e) |
| Editorial scores | Judgement, not data | `06_RANKED_EDITORIAL_REPORT.md` |

## 6. How to extend the atlas

1. Add a `c(...)` entry in `curriculum/atlas_source.py`, citing codes exactly as in the objective CSVs.
2. Run `python3 curriculum/build_atlas.py` and check the coverage report: no new "codes cited but absent".
3. A concept enters production only after its `math_gate` is PASS (`05`). The 15 pilots are marked from `07_FIRST_15_SHORTS/PASSED.txt`.

## 7. Atlas tables (generated: `python3 curriculum/build_atlas.py --tables`)

US and UK columns list codes only. For course placement and tier, see `curriculum_matrix.csv`. "NCERT 10" lists section numbers in the current (rationalised) text.

### NUM

| ID | Micro-concept | US | UK | NCERT 10 | Class | Status |
|---|---|---|---|---|---|---|
| NUM-NEG-TIMESNEG | Negative times negative is positive because two half-turns face forward | 7.NS.A.2 | N2 | — | shared US+UK | partial |
| NUM-PRIME-FTA | Prime factors are a number's unique fingerprint | 6.NS.B.4 | N4 | 1.2 | shared US+UK (+NCERT) | partial |
| NUM-PRIME-HCFLCM | HCF × LCM = product, seen as overlap of prime sets | 6.NS.B.4 | N4 | 1.2 | shared US+UK (+NCERT) | partial |
| NUM-IRR-SQRT2 | No fraction squares to 2: the halving argument | HSN-RN.B.3, 8.NS.A.1 | N8 | 1.3, A1.7 | shared US+UK (+NCERT) | partial |
| NUM-IRR-SUMRULES | Adding a fraction can't cancel infinite non-repetition | HSN-RN.B.3 | — | 1.3 | US+NCERT | verified |
| NUM-EXP-ZERONEG | Zero and negative powers continue the divide-by-a pattern | 8.EE.A.1 | N7 | — | shared US+UK | partial |
| NUM-EXP-FRACTIONAL | Half a power is a square root: (a^½)² = a | HSN-RN.A.1, HSN-RN.A.2 | N7 | — | shared US+UK | verified |
| NUM-SURD-SIMPLIFY | √8 = 2√2: a square hiding inside a square | HSN-RN.A.2 | N8, N6 | — | shared US+UK | verified |
| NUM-DEC-RECUR | 0.999… and 1 are the same number | 8.NS.A.1 | N10 | — | shared US+UK | partial |
| NUM-STD-FORM | Powers of ten as zoom levels | 8.EE.A.3, 8.EE.A.4 | N9 | — | shared US+UK | partial |
| NUM-BOUNDS | The maximum of a − b uses the upper a and the lower b | — | N15, N16 | — | UK-specific | verified |
| NUM-PCT-SUCCESSIVE | Up 20%, down 20% does not return you to the start | 7.RP.A.3 | R9, R16 | — | shared US+UK | partial |
| NUM-PCT-REVERSE | Undo a 20% rise by dividing by 1.2, not taking off 20% | 7.RP.A.3 | R9 | — | shared US+UK | partial |
| NUM-COMPOUND | Growth on growth: the curve bends up | HSF-LE.A.1, HSF-LE.A.2, HSA-SSE.B.3, HSF-LE.B.5 | R16 | — | shared US+UK | verified |
| NUM-COUNT-PRODUCT | Outfits multiply, they don't add | HSS-CP.B.9, 7.SP.C.8 | N5 | — | shared US+UK | partial |
| NUM-COMPLEX-I | Multiplying by i is a quarter turn | HSN-CN.A.1, HSN-CN.A.2 | — | — | US-specific | verified |
| NUM-COMPLEX-QUADROOTS | When the parabola misses the axis, the roots move off the line | HSN-CN.C.7, HSA-REI.B.4 | — | — | US-specific | verified |
| NUM-DEC-ORDER | 0.5 is bigger than 0.45, even though it is shorter | 5.NBT.A.3 | N1 | — | shared US+UK | partial |
| NUM-ORDER-OPS | Why multiplication goes before addition (and where notation is ambiguous) | 6.EE.A.2 | N3 | — | shared US+UK | partial |
| NUM-MODEL-ACCURACY | Estimate first: 4.9 × 21 is about 100 | HSN-Q.A.2, HSN-Q.A.3 | N14 | — | shared US+UK | verified |

### ALG

| ID | Micro-concept | US | UK | NCERT 10 | Class | Status |
|---|---|---|---|---|---|---|
| ALG-ID-SQUAREBINOM | The square of a sum has two extra rectangles | HSA-SSE.A.2, HSA-APR.C.4 | A4 | — | shared US+UK | verified |
| ALG-ID-DIFFSQUARES | Cut a corner off a square and slide it into a rectangle | HSA-SSE.A.2 | A4 | — | shared US+UK | verified |
| ALG-ID-CUBEBINOM | A cube of a sum splits into 8 blocks | HSA-APR.C.5 | — | — | US-specific | unresolved |
| ALG-EXP-AREAMODEL | Multiplying brackets is finding the area of a rectangle | HSA-APR.A.1 | A4 | — | shared US+UK | verified |
| ALG-EXP-FACTORQUAD | Factorising is arranging tiles into a rectangle | HSA-SSE.A.2, HSA-SSE.B.3 | A4 | 4.3 | shared US+UK (+NCERT) | verified |
| ALG-EXP-ALGFRAC | (x + 3)/x is not 3 | HSA-APR.D.6 | A4 | — | shared US+UK | verified |
| ALG-EXP-INDEXLAWS | Multiplying powers counts factors | 8.EE.A.1 | A4, N7 | — | shared US+UK | partial |
| ALG-EQ-BALANCE | An equation is a balance; keep it level | HSA-REI.A.1, HSA-REI.B.3, 8.EE.C.7 | A17 | — | shared US+UK | verified |
| ALG-INEQ-FLIP | Multiplying by −1 is a mirror: the order flips | HSA-REI.B.3 | A22 | — | shared US+UK | verified |
| ALG-INEQ-REGIONS | y > 2x + 1 is everything above a line | HSA-REI.D.12 | A22 | — | shared US+UK | verified |
| ALG-SIM-INTERSECT | Simultaneous equations ask where two lines cross | HSA-REI.C.6, HSA-REI.D.11, 8.EE.C.8 | A19, A21 | 3.2 | shared US+UK (+NCERT) | verified |
| ALG-SIM-ELIM | Adding two true balances gives a true balance | HSA-REI.C.5 | A19 | 3.3, 3.3.1, 3.3.2 | shared US+UK (+NCERT) | verified |
| ALG-SIM-CONSIST | Equal slopes, different intercepts: parallel lines never meet | HSA-REI.C.6 | — | 3.2 | US+NCERT | verified |
| ALG-SIM-NONLINEAR | A line can cross a circle twice, touch it once, or miss | HSA-REI.C.7 | A19 | — | shared US+UK | verified |
| ALG-QUAD-COMPSQ | Completing the square literally completes a square | HSA-REI.B.4, HSA-SSE.B.3 | A11, A18 | — | shared US+UK | verified |
| ALG-QUAD-FORMULA | The quadratic formula is completing the square once, in general | HSA-REI.B.4 | A18 | 4.4 | shared US+UK (+NCERT) | verified |
| ALG-QUAD-DISCRIM | The discriminant measures how far the parabola dips below the axis | HSA-REI.B.4 | — | 4.4 | US+NCERT | verified |
| ALG-QUAD-VERTEX | The completed square shows the lowest point | HSF-IF.C.8 | A11 | — | shared US+UK | verified |
| ALG-QUAD-ZEROPROD | Why factorising solves equations | HSA-SSE.B.3, HSA-REI.B.4 | A18 | 4.3 | shared US+UK (+NCERT) | verified |
| ALG-POLY-ZEROSGRAPH | A cubic can cross the axis at most 3 times | HSA-APR.B.3 | A12 | 2.2 | shared US+UK (+NCERT) | verified |
| ALG-POLY-SUMPROD | The coefficients are built from the roots | — | — | 2.3 | NCERT-specific | verified |
| ALG-POLY-REMAINDER | The remainder is just the height of the graph at a | HSA-APR.B.2 | — | — | US-specific | verified |
| ALG-PROOF-ODDSQUARES | Odd numbers stack into squares | — | A6, A24 | — | UK-specific | verified |
| ALG-PROOF-EVENODD | Odd numbers are pairs plus one | — | A6 | 1.2 | UK+NCERT | verified |
| ALG-ITERATION | Cobweb diagrams spiral into the answer | — | A20 | — | UK-specific | verified |
| ALG-SEQ-ARITHNTH | Constant steps make a straight staircase | HSF-BF.A.2, HSF-LE.A.2, HSF-IF.A.3 | A23, A25 | 5.2, 5.3 | shared US+UK (+NCERT) | verified |
| ALG-SEQ-ARITHSUM | Two copies of the staircase make a rectangle (Gauss) | — | — | 5.4 | NCERT-specific | verified |
| ALG-SEQ-QUADNTH | Second differences reveal the n² part | — | A24, A25 | — | UK-specific | verified |
| ALG-SEQ-GEOM | A geometric sum: shift and subtract | HSA-SSE.B.4, HSF-LE.A.2 | A24 | — | shared US+UK | verified |
| ALG-SEQ-GEOMINF | Infinitely many pieces fill exactly one square | HSA-SSE.B.4 | — | — | US-specific | verified |
| ALG-EXP-INTERPRET | Every part of P(1 + r)ⁿ has a job | HSA-SSE.A.1 | A1, A3 | — | shared US+UK | verified |
| ALG-EQ-MODEL | Turn a sentence into an equation | HSA-CED.A.1, HSA-CED.A.3 | A21, A2 | 4.2, A2.2, A2.3, A2.4 | shared US+UK (+NCERT) | verified |
| ALG-EQ-REARRANGE | Undo the operations in reverse order | HSA-CED.A.4 | A5 | — | shared US+UK | verified |
| ALG-EQ-EXTRANEOUS | Squaring can invent fake answers | HSA-REI.A.2 | — | — | US-specific | verified |

### FUN

| ID | Micro-concept | US | UK | NCERT 10 | Class | Status |
|---|---|---|---|---|---|---|
| FUN-LIN-SLOPESIM | Every slope triangle on a line is similar | 8.EE.B.6, HSF-IF.B.6 | A10, R14 | — | shared US+UK | verified |
| FUN-LIN-SLOPEINT | m tilts, c slides | 8.F.A.3, HSF-LE.A.2, 8.F.B.4, HSS-ID.C.7 | A9, A10 | — | shared US+UK | verified |
| FUN-LIN-PERP | Turning a line 90° turns slope m into −1/m | HSG-GPE.B.5, HSG-GPE.B.4 | A9 | — | shared US+UK | verified |
| FUN-COORD-DISTANCE | The distance formula is Pythagoras on the grid | HSG-GPE.B.7, 8.G.B.8 | G20, G11 | 7.2 | shared US+UK (+NCERT) | verified |
| FUN-COORD-SECTION | Walk m/(m + n) of the way along each axis | HSG-GPE.B.6 | A8, R7 | 7.3 | shared US+UK (+NCERT) | verified |
| FUN-GRAPH-CIRCLE | Every point at distance r: Pythagoras traces a circle | HSG-GPE.A.1 | A16 | — | shared US+UK | verified |
| FUN-GRAPH-CIRCLETAN | Tangent gradient = −1 / (radius gradient) | HSG-C.A.2 | A16, G10 | 10.2 | shared US+UK (+NCERT) | verified |
| FUN-GRAPH-TRANSLATE | Plus inside moves left | HSF-BF.B.3 | A13 | — | shared US+UK | verified |
| FUN-GRAPH-REFLECT | Minus outside flips up-down, minus inside flips left-right | HSF-BF.B.3 | A13 | — | shared US+UK | verified |
| FUN-GRAPH-EXPVSLIN | Doubling overtakes adding, always | HSF-LE.A.1, HSF-LE.A.3 | A12, R16 | — | shared US+UK | verified |
| FUN-GRAPH-RECIP | 1/x never touches the axes | HSF-IF.C.7 | A12 | — | shared US+UK | verified |
| FUN-GRAPH-AREAUNDER | Area under speed = distance | HSF-IF.B.6, HSN-Q.A.1 | A14, A15, R14, R15 | — | shared US+UK | verified |
| FUN-FUNC-NOTATION | A function is a machine: one input, one output | HSF-IF.A.1, HSF-IF.A.2, 8.F.A.1 | A7 | — | shared US+UK | verified |
| FUN-FUNC-COMPINV | An inverse is the mirror image in y = x | HSF-BF.B.4 | A7 | — | shared US+UK | verified |
| FUN-TRIG-GRAPHS | The sine wave is the height of a point going round a circle | HSF-TF.A.2, HSF-IF.C.7 | A12 | — | shared US+UK | verified |
| FUN-TRIG-RADIAN | Half a turn is π radii of arc | HSF-TF.A.1, HSG-C.B.5 | — | — | US-specific | verified |
| FUN-GRAPH-SOLUTIONSET | A line is every answer at once | HSA-REI.D.10 | A9 | 3.2 | shared US+UK (+NCERT) | verified |
| FUN-GRAPH-FEATURES | Read the story a graph tells | HSF-IF.B.4, HSF-IF.B.5, HSF-IF.C.9, 8.F.A.2, 8.F.B.5 | A14 | — | shared US+UK | verified |
| FUN-FUNC-BUILD | Build a function from a situation | HSF-BF.A.1 | A21 | — | shared US+UK | verified |
| FUN-LOG-SOLVE | A logarithm answers "which power?" | HSF-LE.A.4 | — | — | US-specific | verified |
| FUN-TRIG-MODEL | A Ferris wheel is a sine wave with three dials | HSF-TF.B.5 | — | — | US-specific | verified |
| FUN-GRAPH-PARABOLAFOCUS | Every point on a parabola is as far from a dot as from a line | HSG-GPE.A.2 | — | — | US-specific | verified |

### RAT

| ID | Micro-concept | US | UK | NCERT 10 | Class | Status |
|---|---|---|---|---|---|---|
| RAT-SHARE-BAR | Ratios count equal parts | 6.RP.A.3 | R5, R4 | — | shared US+UK | partial |
| RAT-PROP-INVERSE | Inverse proportion keeps the rectangle's area fixed | HSA-CED.A.2 | R10, R13 | — | shared US+UK | verified |
| RAT-SCALE-AREAVOL | Double the size: 4× the paint, 8× the material | 7.G.A.1, HSG-MG.A.1 | G19, R12 | — | shared US+UK | partial |
| RAT-SPEED-COMPOUND | Average speed is total distance over total time | HSN-Q.A.1, 7.RP.A.2, HSG-MG.A.2 | R11, N13 | — | shared US+UK | partial |
| RAT-PCT-MULTIPLIER | "20% off" means ×0.8 | 7.RP.A.3, 6.RP.A.3 | N12, R3, R6, N11 | — | shared US+UK | partial |
| RAT-RATIO-LINEAR | Equal ratios line up through zero | 7.RP.A.2, 8.EE.B.5 | R8, R10, R14 | — | shared US+UK | partial |

### GEO

| ID | Micro-concept | US | UK | NCERT 10 | Class | Status |
|---|---|---|---|---|---|---|
| GEO-ANG-TRISUM | Three angles tear off and line up on a straight line | HSG-CO.C.10, 8.G.A.5 | G3 | — | shared US+UK | verified |
| GEO-ANG-SPHERE270 | A triangle with three right angles exists on a globe | — | — | — | enrichment (no curriculum) | unresolved |
| GEO-ANG-PARALLEL | Slide a crossing along parallel lines: the angles travel with it | 8.G.A.5, HSG-CO.C.9 | G3 | — | shared US+UK | verified |
| GEO-ANG-POLYSUM | Walk around any polygon: you turn exactly once | HSG-CO.C.10 | G3 | — | shared US+UK | verified |
| GEO-TRF-RIGID | Rigid motions move shapes without changing them | HSG-CO.A.2, HSG-CO.A.4, HSG-CO.A.5, HSG-CO.B.6, 8.G.A.1, 8.G.A.2, 8.G.A.3 | G7, G24 | — | shared US+UK | verified |
| GEO-TRF-TWOREFLECT | Two mirrors make a turn | HSG-CO.A.5 | G8 | — | shared US+UK | verified |
| GEO-TRF-ENLARGENEG | Scale factor −1 is a half-turn | — | G7 | — | UK-specific | verified |
| GEO-CONG-CRITERIA | Two sides and a non-included angle can make two triangles | HSG-CO.B.7, HSG-CO.B.8 | G5 | — | shared US+UK | verified |
| GEO-CONG-ISOSCELES | Fold it and the angles land on each other | HSG-CO.C.10 | G6 | — | shared US+UK | verified |
| GEO-SIM-SCALE | Similar means one is a zoom of the other | HSG-SRT.A.1, HSG-SRT.A.2, 8.G.A.4 | G6, G7, R2 | 6.2 | shared US+UK (+NCERT) | verified |
| GEO-SIM-AA | Fix two angles and only the size can change | HSG-SRT.A.3, HSG-SRT.B.5 | G6 | 6.4 | shared US+UK (+NCERT) | verified |
| GEO-SIM-BPT | Slide a parallel cut: the ratios stay equal | HSG-SRT.B.4 | G6, R12 | 6.3 | shared US+UK (+NCERT) | verified |
| GEO-PYTH-REARRANGE | Four triangles rearranged inside one square | 8.G.B.6, 8.G.B.7 | G6, G20 | — | shared US+UK | verified |
| GEO-PYTH-SIMILAR | The altitude cuts a right triangle into two smaller copies of itself | HSG-SRT.B.4 | G6 | — | shared US+UK | verified |
| GEO-PYTH-CONVERSE | 3-4-5 rope makes a perfect right angle | 8.G.B.6 | G20 | A1.6 | shared US+UK (+NCERT) | verified |
| GEO-PYTH-3D | Pythagoras twice | 8.G.B.7 | G20 | — | shared US+UK | verified |
| GEO-TRI-MIDPOINT | Midpoints cut a half-size copy | HSG-CO.C.10 | G6 | — | shared US+UK | verified |
| GEO-TRI-MEDIANS | Every triangle balances on one point | HSG-CO.C.10 | — | — | US-specific | verified |
| GEO-QUAD-VARIGNON | Messy shape, perfect parallelogram | HSG-CO.C.11 | G6 | — | shared US+UK | verified |
| GEO-QUAD-PARAPROPS | A half-turn maps a parallelogram onto itself | HSG-CO.C.11 | G4 | — | shared US+UK | verified |
| GEO-CIR-THALES | Any point on the circle sees the diameter at 90° | HSG-C.A.2 | G10 | — | shared US+UK | verified |
| GEO-CIR-INSCRIBED | Every point on an arc sees a chord at the same angle | HSG-C.A.2 | G10 | — | shared US+UK | verified |
| GEO-CIR-CYCLIC | Two inscribed angles on one circle share the whole turn | HSG-C.A.3 | G10 | — | shared US+UK | verified |
| GEO-CIR-TANRADIUS | The shortest path from the centre to the tangent line is the radius | HSG-C.A.2 | G10, G2 | 10.2 | shared US+UK (+NCERT) | verified |
| GEO-CIR-TANEQUAL | Fold along the line to the centre: the tangents swap | HSG-C.A.4 | G10 | 10.3 | shared US+UK (+NCERT) | verified |
| GEO-CIR-ALTSEG | The tangent "sees" the chord like a point on the far arc | — | G10 | — | UK-specific | verified |
| GEO-CIR-CHORDBISECT | Fold the circle along the perpendicular | HSG-C.A.2 | G10 | — | shared US+UK | verified |
| GEO-CIR-ALLSIMILAR | π exists because every circle is a zoom of every other | HSG-C.A.1 | G17 | — | shared US+UK | verified |
| GEO-CIR-ARCSECTOR | A sector is a fraction of the circle | HSG-C.B.5 | G18, G9 | 11.1 | shared US+UK (+NCERT) | verified |
| GEO-DEF-PRECISE | A circle is all points at one distance from a centre | HSG-CO.A.1 | G1 | A1.2 | shared US+UK (+NCERT) | verified |
| GEO-TRF-SYMMETRY | A rectangle has only 2 mirror lines | HSG-CO.A.3 | G7, G8 | — | shared US+UK | verified |
| GEO-CONSTRUCT-BISECT | The construction works because equal arcs mean equal distances | HSG-CO.D.12 | G2 | — | shared US+UK | verified |
| GEO-CONSTRUCT-HEXAGON | A circle's radius fits exactly six times around it as chords | HSG-CO.D.13 | G2 | — | shared US+UK | verified |
| GEO-BEARINGS | Bearings are clockwise from north, three digits | — | G15 | — | UK-specific | verified |
| GEO-VECTOR-PROOF | Two vectors prove the midpoint theorem in one line | HSN-VM.A.1 | G24, G25 | — | shared US+UK | partial |

### MEN

| ID | Micro-concept | US | UK | NCERT 10 | Class | Status |
|---|---|---|---|---|---|---|
| MEN-AREA-PARALLELOGRAM | Shear a rectangle: the area stays | 6.G.A.1 | G16 | — | shared US+UK | partial |
| MEN-AREA-TRAPEZIUM | Two trapezia make a parallelogram | 6.G.A.1 | G16 | — | shared US+UK | partial |
| MEN-AREA-ABSINC | The height is b sin C | HSG-SRT.D.9 | G23 | — | shared US+UK | verified |
| MEN-CIR-AREA | Unroll a circle into a triangle (or rearrange sectors) | HSG-GMD.A.1, 7.G.B.4 | G17 | 11.1 | shared US+UK (+NCERT) | partial |
| MEN-CAVALIERI | Shear a stack of coins: same volume | HSG-GMD.A.1, HSG-GMD.A.2 | — | — | US-specific | verified |
| MEN-VOL-PRISM | Volume is area slid along a length | HSG-GMD.A.3 | G16 | 12.3 | shared US+UK (+NCERT) | verified |
| MEN-VOL-CONE | Three pyramids fill a cube | HSG-GMD.A.1, HSG-GMD.A.3, 8.G.C.9 | G17 | 12.3 | shared US+UK (+NCERT) | verified |
| MEN-VOL-SPHERE | Hemisphere = cylinder − cone (Archimedes) | HSG-GMD.A.3, HSG-GMD.A.2, 8.G.C.9 | G17 | 12.3 | shared US+UK (+NCERT) | verified |
| MEN-SA-SPHERE | A ball's skin equals four of its shadows | — | G17 | 12.2 | UK+NCERT | verified |
| MEN-SA-CONE | Unroll a cone into a sector | — | G17 | 12.2 | UK+NCERT | verified |
| MEN-UNITS-AREA | A square metre holds ten thousand square centimetres | HSN-Q.A.1 | N13, R1, G14 | — | shared US+UK | verified |
| MEN-CROSS-SECTION | Slice a cube the right way and you get a hexagon | HSG-GMD.B.4 | G12, G13 | — | shared US+UK | verified |
| MEN-DESIGN-CAN | The cheapest can is as tall as it is wide | HSG-MG.A.3 | — | 12.2 | US+NCERT | verified |

### TRG

| ID | Micro-concept | US | UK | NCERT 10 | Class | Status |
|---|---|---|---|---|---|---|
| TRG-RATIO-SIMILAR | sin 30° is the same for every size of triangle | HSG-SRT.C.6 | G20, R12 | 8.2 | shared US+UK (+NCERT) | verified |
| TRG-EXACT-3060 | Cut an equilateral triangle in half | HSF-TF.A.3 | G21 | 8.3 | shared US+UK (+NCERT) | partial |
| TRG-EXACT-45 | Cut a square on its diagonal | HSF-TF.A.3 | G21 | 8.3 | shared US+UK (+NCERT) | partial |
| TRG-COMPLEMENT | Look at the same triangle from the other corner | HSG-SRT.C.7 | — | — | US-specific | verified |
| TRG-PYTHID | Pythagoras on a ladder of length 1 | HSF-TF.C.8 | — | 8.4 | US+NCERT | verified |
| TRG-SINERULE | Every side is the diameter times the sine of its opposite angle | HSG-SRT.D.10, HSG-SRT.D.11 | G22 | — | shared US+UK | verified |
| TRG-COSINERULE | Pythagoras with a correction for the angle | HSG-SRT.D.10 | G22 | — | shared US+UK | verified |
| TRG-ELEVATION | Height = distance × tan θ | HSG-SRT.C.8 | G20 | 9.1 | shared US+UK (+NCERT) | verified |
| TRG-UNITCIRCLE | sin of 150° is the height of a point | HSF-TF.A.2 | A12 | — | shared US+UK | verified |
| TRG-TAN-UNDEF | At 90° the ray is parallel to the tangent line | HSF-TF.A.2 | G21 | 8.3 | shared US+UK (+NCERT) | verified |

### STA

| ID | Micro-concept | US | UK | NCERT 10 | Class | Status |
|---|---|---|---|---|---|---|
| STA-MEAN-BALANCE | Deviations below the mean cancel deviations above | HSS-ID.A.2, 6.SP.A.3 | S4 | 13.2 | shared US+UK (+NCERT) | partial |
| STA-MEDIAN-OUTLIER | One billionaire moves the mean, not the median | HSS-ID.A.3 | S4 | 13.4 | shared US+UK (+NCERT) | verified |
| STA-GROUPED-MEAN | Squash each class to its midpoint | — | S4 | 13.2 | UK+NCERT | verified |
| STA-GROUPED-MEDIAN | Walk into the median class proportionally | — | S3 | 13.4 | UK+NCERT | verified |
| STA-HISTOGRAM | Wider bars must be shorter | HSS-ID.A.1 | S3 | — | shared US+UK | verified |
| STA-BOXPLOT | Cut the sorted data into four equal-count pieces | HSS-ID.A.1, HSS-ID.A.2 | S4, S3 | — | shared US+UK | verified |
| STA-SD | How far is a typical point from the balance point? | HSS-ID.A.2 | — | — | US-specific | verified |
| STA-CORRCAUSE | Ice cream does not cause drowning | HSS-ID.C.9, HSS-ID.B.6, HSS-ID.C.8 | S6 | — | shared US+UK | verified |
| STA-NORMAL | Most data sits within two standard deviations | HSS-ID.A.4 | — | — | US-specific | verified |
| STA-SAMPLING | A biased sample answers the wrong question | HSS-IC.A.1, HSS-IC.B.3, HSS-IC.B.4 | S1, S5 | — | shared US+UK | verified |
| STA-GROUPED-MODE | The modal class formula leans toward the bigger neighbour | — | — | 13.3 | NCERT-specific | verified |
| STA-CHARTS-MISLEAD | A cut-off axis makes a tiny change look huge | HSS-ID.A.1, HSS-IC.B.6 | S2 | — | shared US+UK | verified |
| STA-SIMPSON | Better in every group, worse overall | HSS-ID.B.5, HSS-CP.A.4, HSS-IC.B.6 | P9, S4 | — | shared US+UK | verified |
| STA-RANDOMIZE | Shuffle the labels: could chance alone do this? | HSS-IC.B.5 | S1 | — | shared US+UK | verified |

### PRB

| ID | Micro-concept | US | UK | NCERT 10 | Class | Status |
|---|---|---|---|---|---|---|
| PRB-EQUALLIKELY | Count outcomes only when they're equally likely | HSS-CP.A.1, 7.SP.C.7 | P3, P7 | 14.1 | shared US+UK (+NCERT) | partial |
| PRB-TWODICE | The grid of 36 outcomes has a diagonal of sevens | HSS-CP.A.1, 7.SP.C.8 | P7 | 14.1 | shared US+UK (+NCERT) | partial |
| PRB-COMPLEMENT | At least one six: count the misses | HSS-CP.A.1 | P4 | 14.1 | shared US+UK (+NCERT) | verified |
| PRB-TREE | A tree is a rectangle cut twice | HSS-CP.A.2, HSS-CP.B.8 | P8 | — | shared US+UK | partial |
| PRB-CONDITIONAL | Conditioning shrinks the world to B | HSS-CP.A.3, HSS-CP.A.5, HSS-CP.B.6 | P9 | — | shared US+UK | verified |
| PRB-GAMBLER | After 5 heads, a fair coin is still 50/50 | HSS-CP.A.2 | P8, P5 | — | shared US+UK | verified |
| PRB-RELFREQ | Wobbly at first, steady later | HSS-IC.A.2, 7.SP.C.6 | P5, P1, P2 | — | shared US+UK | partial |
| PRB-VENN-ADD | Don't count the overlap twice | HSS-CP.B.7 | P6, P9 | — | shared US+UK | verified |
| PRB-MONTYHALL | The host's choice carries information | HSS-CP.B.6 | P9 | — | shared US+UK | verified |

### PRF

| ID | Micro-concept | US | UK | NCERT 10 | Class | Status |
|---|---|---|---|---|---|---|
| PRF-CONVERSE | "All squares are rectangles" does not flip | HSG-CO.C.9 | A6 | A1.5, A1.6 | shared US+UK (+NCERT) | verified |
| PRF-CONJECTURE | 1, 2, 4, 8, 16… the next one is 31 | — | A6 | A1.3, A1.4 | UK+NCERT | verified |
