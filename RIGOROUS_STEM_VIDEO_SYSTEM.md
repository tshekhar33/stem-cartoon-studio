# Rigorous STEM Video Generation System

This is the default production system for narrated, faceless STEM videos in
this workspace. It was distilled from the derivative project: its successful
ideas, its weak first pass, and the layout, motion, and color defects corrected
through versions 2–4.

The system is designed to make each project measurably better than the last.
It is not a style preset. Every new recording still determines its own subject,
pace, visual metaphors, and edit structure.

## The governing idea

> One spoken claim creates one visible obligation.

A visual obligation may be fulfilled by a figure, transformation, measurement,
written mathematical step, comparison, or deliberate hold on existing
evidence. A title card, decorative motion, or generic background does not
fulfill an explanatory obligation.

The unit of editing is therefore not the scene or sentence. It is the smallest
spoken phrase that changes what the viewer should understand.

## Project routing

Use this system when any of the following is true:

- the user provides narration or a reference recording;
- the video is a normal-length YouTube STEM explanation;
- the edit is faceless and depends on diagrams, equations, simulations, or
  classroom writing;
- the user requests word-level editing or a visual explanation for each idea.

For an original music-led short without a new reference recording, use
`ENERGETIC_SHORT_WORKFLOW.md`. The technical and QA gates in this system still
apply where relevant.

## Non-negotiable quality constitution

1. **Accuracy before animation.** Every mathematical, scientific, and numerical
   claim must be verified before it is visualized.
2. **Word-level visual coverage.** Every semantic explanation must have visible
   evidence synchronized to its spoken trigger.
3. **Object permanence.** Reuse and transform the same conceptual objects so the
   viewer does not repeatedly reconstruct the world.
4. **Resolved frames before motion.** Design the fully resolved keyframes before
   implementing transitions.
5. **One dominant focus.** Every freeze-frame must make the intended target
   obvious without subtitles.
6. **Geometry must survive its limiting case.** A line, gap, arrow, or region
   must remain visible when the mathematics approaches zero, infinity, or
   coincidence.
7. **No color-only meaning.** Overlapping or adjacent quantities must also
   differ by thickness, opacity, dash, marker, or spatial treatment.
8. **Explanation and evidence share one viewing angle.** Labels, equations, and
   figures that explain one another stay in the same local visual zone.
9. **Motion has grammar.** Create means introduction, transform means identity,
   movement means variation, dimming means context, and zoom means scale.
10. **Proof before master.** A full proof, targeted still audit, and correction
    pass must succeed before the upload master is rendered.
11. **Intermediate frames are designed frames.** A text draw, transform, brace,
    or callout must remain legible at spoken onset and throughout its transition,
    not only after the animation resolves.
12. **Demonstration outranks display.** A dashboard, status card, icon row, or
    explanatory sentence does not replace a physical, geometric, or measured
    demonstration of the spoken claim.
13. **Semantic state is atomic.** When a referent changes state, every caption,
    equation highlight, and callout that depends on the old state must retire or
    update in the same transition.
14. **A derivation is one persistent object lineage.** Consecutive algebra or
    calculus steps may not be presented as unrelated resolved frames. Preserve
    the source equation, track copied tokens into their destinations, and let
    the camera reveal the next workspace without resetting the mathematics.
15. **The hook must show the real mathematical subject.** A metaphorical loop,
    machine, or mystery object does not satisfy the hook if the actual equation,
    graph, or geometric consequence is absent during the first claim.
16. **Scene ownership is exclusive at semantic boundaries.** The outgoing
    chapter must fully retire before the incoming chapter owns the frame. Broad
    crossfades that briefly show two unrelated explanatory states are forbidden.
17. **Caption delivery is an explicit contract.** When captions are requested
    as a separate upload artifact, the master must contain neither burned-in
    captions nor a subtitle stream; verify this with a stream audit.
18. **Resolved holds must breathe.** When narration leaves a readable figure
    resolved for more than 0.75 seconds, retain a perceptible closed motion
    cycle: a tracer, orbit, breathing boundary, circulating particle, or other
    object-local loop. Atmospheric motion may sustain attention after the claim
    is established, but it never substitutes for semantic evidence. No fully
    identical composition may persist longer than 1.4 seconds.
19. **Proof and master share one temporal model.** Proof resolution may be
    lower, but frame rate and updater semantics must match the master. Every
    continuous updater uses absolute time or multiplies by `dt`; fixed change
    per rendered frame is forbidden.
20. **Each project earns its own art direction.** A palette, background,
    typography pair, focus device, or transition vocabulary may not be inherited
    merely because it worked previously. Compare the proposed identity with the
    last three workspace films and document what makes it subject-specific.
21. **Pixel motion is not semantic motion.** Freeze detection is necessary but
    insufficient. Run a calibrated low-motion-density audit and inspect every
    long run. Tiny scans, particles, pulses, or moving highlights do not clear a
    semantically inert interval.
22. **Opening continuity is a measured quantity, not merely a matching object.**
    The title's promise must survive every first-minute handoff. When a tank
    becomes a graph or a diagram becomes an equation, animate the shared value,
    units, geometry, or causal relationship. A new analogy before the first
    checkable payoff requires an explicit bridge and a reason in the retention
    plan.
23. **Do not compress the hardest proof into the ending.** Map each dependency,
    visible action, and reading hold before setting runtime. A short film may
    need a narrower thesis, not a faster final theorem.

## Required project artifacts

Every project keeps these records:

```text
project-name/
├── README.md
├── PROJECT-BRIEF.md
├── FACT-CHECK.md
├── EDIT-DECISION-LIST.md
├── source_license_notes.md
├── POSTMORTEM.md
├── analysis/
│   ├── VOICEOVER-ANALYSIS.md
│   ├── RETENTION-PLAN.md
│   ├── WORD-LEVEL-VISUAL-SCORE.md
│   └── OBJECT-LIFECYCLE.md
├── research/
│   └── VISUAL-REFERENCE-STUDY.md
├── design/
│   ├── VISUAL-SYSTEM.md
│   ├── RESOLVED-KEYFRAMES.md
│   └── audit-timestamps.txt
├── src/ or manim_project/
├── public/
│   └── audio/
├── proof/
└── output/
```

The template directory `STEM_VIDEO_PROJECT_TEMPLATE/` contains starting
versions of the required planning and QA files.

# Stage-gated workflow

Work proceeds through the following gates. A later phase does not begin until
the current gate is satisfied.

## Gate 0 — Intake and scope lock

Record:

- target platform and aspect ratio;
- expected duration and frame rate;
- audience and assumed prerequisites;
- narration language and accent;
- faceless, on-camera, or hybrid treatment;
- whether a supplied recording is narration, style reference, or both;
- requested similarity to references;
- branding, fonts, colors, CTA, and caption strategy;
- required deliverables and deadline constraints.

When information is missing, infer only low-risk production details. Ask the
user when the choice would change the concept, voice, platform, or visual
language.

**Gate 0 passes when:** the project brief identifies the viewer, format,
recording role, deliverables, and creative constraints.

## Gate 1 — Audio and recording forensics

Preserve the supplied recording unchanged. Then:

1. Measure duration, channels, sample rate, loudness, true peak, and silence.
2. Create a transcript with word-level timestamps.
3. Correct mathematical terms, symbols, names, and numerical transcription.
4. Map pauses, emphasis, rhetorical questions, chapter turns, and final tail.
5. Separate the recording's subject and teaching structure from its surface
   style.
6. If the recording is a reference rather than final narration, document its
   hook, pace, transition grammar, density, and edit rhythm before scripting.

For a narration-led YouTube video, target a final mix near -16 LUFS integrated
and keep true peak at or below -1.5 dBTP unless the platform or user requests
otherwise. Preserve a clean voice-first mix.

**Gate 1 passes when:** the exact source duration, corrected transcript,
word-level timing, chapter map, and audio condition are documented.

## Gate 2 — Conceptual architecture and fact check

Write:

- one-sentence thesis;
- prerequisite knowledge;
- mathematical or scientific spine;
- hook, mechanism, payoff, synthesis, and next question;
- every displayed number, equation, unit, and causal claim;
- ambiguity, caveat, and edge-case notes.

Test each major claim in isolation. For a mathematical derivation, independently
reproduce the result. For changing or specialized facts, use primary or official
sources and record them in `FACT-CHECK.md`.

The concept should answer three viewer questions:

1. What is the surprising problem?
2. What visible mechanism resolves it?
3. What can the viewer now predict or understand?

**Gate 2 passes when:** all claims are verified and the explanation has a
coherent dependency order.

### Gate 2 retention pass — before detailed visual scoring

Read `MATH_VIDEO_STUDIO/RETENTION_PLAYBOOK.md` and complete the project's
`analysis/RETENTION-PLAN.md`. Map the eight beats, then score 0:00–0:45 at
3–10-second resolution. Identify the title/thumbnail promise, the first
checkable visual result, setup cost, and the unresolved question after that
result. Every representation handoff must name its invariant and how the
viewer sees it cross the boundary. The best-performing channel video carries
2 L/min × 3 min = 6 L from a filling tank into a graph rectangle; this is the
kind of causal continuity to preserve. Audit the most demanding final payoff
for dependency count and reading time as well as the opening.

Timing targets from the retention audit are *test hypotheses*, not release
rules or guaranteed AVD effects. Use the video's actual Studio curves to
revise them when available; public views alone do not establish retention.

**Gate 2 retention pass succeeds when:** the opening's question, first proof,
representation handoffs, and next question are legible in a silent phone-size
review, and the final proof has enough visual steps to be followed.

## Gate 3 — Reference study without imitation

Study only references relevant to the new subject and format. Extract:

- object permanence and scene continuity;
- attention hierarchy;
- visual density;
- color semantics;
- equation construction;
- diagram-to-equation transitions;
- camera and zoom behavior;
- pacing and resolution holds;
- classroom-writing behavior;
- use of insets and magnification.

Record principles, not branding. Do not copy channel assets, signature
compositions, exact palettes, or footage.

**Gate 3 passes when:** the research notes explain what production principles
will be used, why they fit the narration, and what will deliberately not be
copied.

## Gate 4 — Word-level visual score

Split the transcript into semantic triggers. For each trigger record:

| Field | Meaning |
|---|---|
| Spoken trigger | Exact phrase or key word |
| Start/end | Word-timed interval |
| Viewer question | What uncertainty exists at this moment? |
| Visual obligation | What must become visible or change? |
| Object action | Create, write, transform, move, indicate, dim, zoom, or hold |
| Persistent objects | What must remain recognizable? |
| Exit state | What resolved frame should the viewer see? |
| Risk | Overlap, tiny geometry, color collision, clipping, or transition risk |

Do not animate every filler word. Do visually answer every semantic claim.

Metrics:

- Semantic visual coverage must be 100%.
- The visual response should begin within 0.20 seconds of the key spoken word
  unless a deliberate anticipation or delayed reveal is documented.
- A new formula may not appear in final form before its dependencies have been
  introduced.
- Each spoken mathematical term must trigger a local reveal, highlight, pulse,
  or leader on the exact equation component it names. A static complete formula
  does not satisfy word-level coverage.
- A screen containing motion or changing text still fails coverage if the
  viewer cannot infer the spoken causal claim from the visible evidence.
- The hook receives the same word-level score as the body. It must make the
  subject, experiment, stakes, and open question visible before exposition.
- The first micro-payoff must be a visible result the viewer can check. Naming
  the method or declaring the answer does not count. Track the title's promise
  and the same mathematical quantity across physical, graphical, and symbolic
  representations, even when their drawings differ.
- When the narration continues a derivation, the current equation must remain
  identifiable while the next term is inserted, substituted, cancelled,
  factored, or moved. Showing the source and result in separate compositions is
  a continuity failure even when both frames are individually correct.
- Every chapter must end on a readable resolved state.

**Gate 4 passes when:** no explanatory phrase is represented only by generic
text, decoration, or an unrelated visual.

## Gate 5 — Object lifecycle and scene architecture

Create an object-lifecycle table:

| Object | Introduced | Changes | Persists through | Removed | Semantic role |
|---|---:|---|---:|---:|---|

This prevents duplicate labels, forgotten overlays, and unrelated objects
surviving into a new idea.

Assign stable screen zones:

- source or earlier state;
- active geometric action;
- equation or transformation;
- result or later state;
- local annotation;
- reserved subtitle and platform-UI band.

Rules:

- Explanatory text and its figure should normally have centers no farther apart
  than 30% of frame width.
- A local label should be placed within 12% of frame width of its target or use
  a clear leader.
- Maintain at least 2% of frame width between unrelated text and geometry.
- Do not place essential evidence in the bottom 12% of a 16:9 frame.
- Use far-left/far-right separation only for an intentional comparison.
- Do not leave an empty card or formula container on screen while the narration
  explains content that belongs inside it.
- For physical analogies, derive start, end, zero, full, and threshold markers
  from the rendered object's geometry. Do not place them by visual estimate.

**Gate 5 passes when:** every object has a known spatial slot and lifecycle.

## Gate 6 — Visual system and perceptual preflight

Define the visual system before animation:

- background, structural ink, context color, and semantic accents;
- equation, prose, and classroom-writing typefaces;
- line widths, point sizes, arrowheads, and dash patterns;
- safe margins and minimum readable sizes;
- card, inset, and callout behavior;
- transition vocabulary;
- chapter-level background or work-surface changes.

### Density and hierarchy

- Maximum seven meaningful objects on screen.
- Maximum two saturated accent colors during a normal explanation; allow more
  only when the purpose is direct comparison.
- One prose sentence maximum.
- The active object should occupy roughly 25–45% of frame height when it is the
  primary evidence.
- Inactive context normally falls to 18–35% opacity.

### Color adjacency rules

- The main curve and an overlapping secant may not use neighboring hues.
- Four or more comparison lines use a deliberately separated palette, not a
  sequence of grays or near-cyans.
- Red is reserved for invalid, dangerous, false, or error states.
- Green is reserved for a resolved model or accepted result when that semantic
  convention is used.
- If two lines can coincide, also distinguish them by stroke width, dash,
  marker, endpoint, or outline.
- Run a grayscale audit: the active object must remain findable even when color
  is removed.

### Geometry invariants

For every animated diagram, identify screen-space invariants:

- minimum visible line length;
- minimum point radius;
- minimum gap before an inset replaces the main view;
- maximum label-to-target distance;
- maximum zoom crop;
- minimum arrow length and tip size.

Example: a secant between two converging points should be drawn as an extended
line whose direction comes from the points, not as the shrinking point-to-point
segment itself.

### Transition safety

- Use `Transform` only when two objects represent the same entity and have
  compatible topology.
- Use fade/write replacement for unrelated text, different formula structures,
  or shapes whose morph would create filled artifacts.
- A full equation, multi-object group, diagram, card, chip, or pill may not be
  squeezed into an object with different topology. Stage the old object out,
  fully vacate its lane, then admit the new object. A conceptual relationship
  is not, by itself, permission to morph outlines.
- When two unrelated semantic groups reuse the same zone, use an atomic swap:
  fully remove the old group before introducing the new group. Do not crossfade
  them through one another. Preserve the cue budget by shortening the two
  sequential phases rather than allowing a collision.
- A simultaneous crossfade is allowed only when the interpolated bounds remain
  separated by at least 2% of frame width at every sampled transition state.
- For open Manim paths, explicitly keep fill opacity at zero.
- Change curve visibility with stroke opacity rather than generic object
  opacity when fill behavior is uncertain.
- Remove or dim obsolete objects before the next explanatory group arrives.
- Treat arrows, braces, and leaders as lifecycle dependents of their owning
  derivation. Retire them atomically with that owner before an incoming label,
  equation, or result enters any part of their bridge lane. Moving a reminder
  into the arrow path and clearing it later is still a collision.
- Treat captions as dependent objects in the lifecycle map. If their target
  disappears, transforms, fails, or repairs, the caption must disappear or
  change atomically with it.
- Treat focus boxes, rings, underlines, and spotlights as dependents of one
  explicit owner. When attention moves to a different owner, fully retire the
  old focus object and create a new one; never morph a highlight across other
  labels or geometry.
- Composite UI-like components must reserve independent internal zones for
  labels, values, and state descriptions. Test the longest production strings
  at final resolution; a clean outer card does not prove its contents fit.

**Gate 6 passes when:** the resolved style, color roles, invariants, and
transition rules are documented.

## Gate 7 — Resolved keyframes before animation

Render still keyframes at final aspect ratio for:

- hook;
- each chapter's principal claim;
- every dense equation;
- every multi-line comparison;
- every inset or zoom;
- final synthesis;
- cover.

Inspect these at full resolution and at 1280×720.

For each keyframe ask:

1. What does the eye see first?
2. Is that the spoken subject?
3. Can figure and explanation be viewed without scanning across the screen?
4. Does any text touch a curve, arrow, point, card, or other text?
5. Could any line disappear into another?
6. Is every label inside the frame and away from platform UI?
7. Is the mathematical relationship evident without narration?

**Gate 7 passes when:** all high-risk resolved frames are readable before
motion is implemented.

Keyframes must instantiate the same reusable constructors, sizes, and zone
ownership as the production scene. A hand-built approximation is not valid
evidence for the final layout.

## Gate 8 — Implementation

Choose tools by visual responsibility:

- **Manim:** graphs, geometry, equations, symbolic transforms, number lines,
  live mathematical construction.
- **Remotion:** editorial compositing, footage, UI, mixed media, caption systems,
  and deterministic timeline assembly.
- **Blender or 3D tools:** only when genuine spatial reasoning requires 3D.
- **Raster generation:** only for illustrative plates that cannot be expressed
  more accurately as code-native vectors.

Implementation rules:

- Bind cue timings to the word-level score.
- Keep scene functions chapter-sized.
- Centralize colors, typography, sizes, and reusable constructors.
- Prefer stable object mutation over replacing the full scene.
- Build diagrams from mathematical values, not eyeballed screenshots.
- Give every deliberate narration hold longer than 0.75 seconds a closed,
  non-destructive motion cycle that preserves label and equation readability.
- Preserve editable source and deterministic render commands.

**Gate 8 passes when:** the project renders end-to-end at proof resolution and
all planned visual obligations are implemented.

## Gate 9 — Proof render and visual QA

The QA sequence is mandatory:

1. Type-check or compile source.
2. Render a complete half-resolution proof.
3. Create a whole-video contact sheet at 10–15 second intervals and a second
   transcript-derived audit at semantic onsets, midpoints, exits, and every
   high-risk state change.
4. Extract targeted frames for every high-risk cue:
   - just before introduction;
   - exact spoken onset;
   - 25%, 50%, and 75% through text-draw or topology-changing transitions;
   - mid-transition;
   - fully resolved;
   - limiting or extreme state.
   Count simultaneously displayed equations at those same transition samples;
   a resolved-frame equation budget does not prove the mid-transition budget.
5. Inspect high-risk frames at final resolution.
6. Watch the proof once for teaching flow and once with attention only on
   layout, object lifecycle, and color.
7. Run the freeze-frame checklist below.
8. Run black-frame detection and a calibrated identical-frame/freeze audit on
   the complete proof. Inspect the longest flagged interval visually; small
   background movement does not excuse a semantically inert explanation.
9. Run a calibrated motion-density comparison against an accepted film of the
   same format. Inspect every continuous low-motion run of five seconds or more
   and document whether the visible state advances the narrated causal claim.
10. Verify that proof and master render at the same frame rate and that no
    updater applies a fixed change per rendered frame.

### Freeze-frame checklist

- [ ] No text-text, text-geometry, or card-geometry overlap.
- [ ] No clipping at frame edges.
- [ ] The full target–brace–label group stays inside the safe margin.
- [ ] Active evidence is not hidden in the bottom band.
- [ ] Figure and explanation occupy one viewing zone.
- [ ] Similar lines are perceptually distinct.
- [ ] Limiting geometry remains visible.
- [ ] No unrelated old object remains.
- [ ] No empty explanatory container persists.
- [ ] No misleading transform artifact appears.
- [ ] All numbers, symbols, signs, and units are correct.
- [ ] A single dominant object is identifiable.
- [ ] The resolved frame holds long enough to read.
- [ ] Every resolved hold longer than 0.75 seconds contains a perceptible
      closed motion cycle without moving the reading target.

Any failure returns the project to the relevant earlier gate. Do not patch only
the screenshot; correct the underlying layout, lifecycle, or invariant.

**Gate 9 passes when:** the proof, contact sheet, targeted stills, and full-size
risk frames are clean.

## Gate 10 — Master, audio, and technical validation

Render the final intermediate once after the visual gate passes.

Required validation:

- expected resolution, aspect ratio, and frame rate;
- H.264 or requested delivery codec;
- yuv420p for broad YouTube compatibility unless otherwise requested;
- AAC-LC stereo at 48 kHz for upload delivery;
- fast-start metadata;
- exact or documented duration;
- full video and audio decode with no errors;
- integrated loudness, true peak, and loudness range;
- regenerate and inspect the whole-video contact sheet from the muxed upload
  master;
- regenerate and inspect the semantic/transition timestamp audit from the
  muxed upload master;
- caption end time;
- final frame and cover;
- upload master, proof, captions, cover, editable source, and QA report.

Captions should remain separate when burned-in text would compete with
mathematical figures.

**Gate 10 passes when:** the upload master decodes cleanly and every promised
artifact exists.

## Gate 11 — Postmortem and system improvement

After user review, record:

- what produced comprehension and engagement;
- Studio R15/R30/R60, AVD, average percentage viewed, and curve changes when
  available, interpreted by traffic source and viewer segment; mark absent
  Studio data as unverified rather than inferring retention from public views;
- what failed and why;
- whether the failure came from concept, layout, motion, color, timing, tooling,
  or QA;
- which gate should have caught it;
- the new preventive rule;
- reusable code or visual-system improvements;
- final benchmark metrics.

Every repeated defect must become either:

- a workspace instruction;
- a checklist item;
- an automated audit;
- a reusable constructor;
- or a pre-render gate.

This is how the system improves across projects instead of merely fixing each
video independently.

# Quality score

Score the proof before final render:

| Category | Weight |
|---|---:|
| Conceptual and mathematical accuracy | 20 |
| Word-level visual coverage | 20 |
| Attention control and hierarchy | 15 |
| Layout, proximity, and readability | 15 |
| Motion grammar and object permanence | 10 |
| Color separation and accessibility | 10 |
| Narration sync and audio | 5 |
| Technical delivery and project records | 5 |

The final render requires at least 90/100 and no blocking defect.

Blocking defects override the score:

- incorrect mathematics or units;
- missing visual explanation for a core claim;
- overlap or clipping of explanatory content;
- disappearing limiting geometry;
- indistinguishable overlapping lines;
- unreadable 720p proof;
- unsynchronized core animation;
- render, mux, or decode errors.

# Cross-project lessons now embedded in the system

| Observed failure | Root cause | Permanent prevention |
|---|---|---|
| A strong geometric hook lost its object to a second story before a local proof | The beat framework tracked segment labels but not the quantity/question carried through the handoff | Gate 2 retention plan records a first checkable result and a visible invariant across every first-minute representation change |
| A top-viewed film felt intuitive early but viewers reported losing the final theorem | The last proof introduced multiple new dependencies with too little reading time | Gate 2 retention plan budgets the hardest payoff step by step and allows the thesis to narrow instead of accelerating the ending |
| Generic first edit | Built scenes before a word-level visual contract | Gate 4 requires 100% semantic visual coverage |
| Text and figure overlaps | Motion was designed before resolved frames | Gates 5 and 7 lock zones and keyframes first |
| Secant disappeared as points approached | Geometry length was tied to point separation | Gate 6 requires screen-space invariants |
| Important evidence sat at the bottom | No explicit attention-priority zone | Gate 5 reserves the bottom band |
| Figure and explanation were far apart | Layout used available space instead of gaze proximity | Gate 5 imposes local viewing zones |
| Algebra triangle was sidelined | Supporting geometry lacked a semantic anchor | Object lifecycle and proximity rules |
| Curves gained accidental fills | Generic opacity changed path fill behavior | Transition safety rules for open paths |
| Text morphs created filled artifacts | Transform used across incompatible shapes | Topology-aware transition rule |
| Input labels overlapped during replacement | Text transformed inside content-sized containers | Fixed slots and sequential replacement |
| Similar secant colors merged with the curve | Palette was semantic but not adjacency-tested | Color adjacency and redundancy audit |
| Residual defects survived v2 | Contact sheets alone missed risky instants | Targeted start/mid/end/extreme frame audit |
| A safe object had a clipped annotation | The target was margin-checked but its brace and label were not | Audit the complete target–brace–label group |
| Live writing briefly doubled glyphs | The resolved phrase was clean but the intermediate draw topology was not | Audit spoken onset and 25/50/75% transition frames; stage by word or fade when needed |
| Complete equations appeared before their narration | Formula creation was scene-timed instead of token-timed | Gate 4 now requires term-level reveal or highlight on the spoken component |
| Tank start/end readings were visually approximate | Semantic markers were positioned by eye instead of object geometry | Gate 5 derives physical markers from actual extrema and surfaces |
| Question prompts escaped their cards | Content width was not constrained by its layout owner | Bounded zones own and fit every prompt, formula, and lower explanation band |
| Keyframes passed while production layouts still failed | Keyframes used approximations rather than final constructors | Gate 7 requires production-identical constructors and dimensions |
| A final mux could differ from the audited proof | QA stopped at the pre-master render | Gate 10 repeats whole-video and targeted audits on the upload master |
| Brief transition collisions survived otherwise clean resolved frames | Old and new semantic groups crossfaded through the same zone | Atomic sequential swaps are required for zone reuse; audit the exact mid-swap frame |
| A status card fit the frame but its label and state collided internally | The component had one unconstrained content row | Composite components reserve and test independent content zones with the longest final strings |
| A polished dashboard still felt generic | Screen activity was mistaken for explanation | Demonstration-only coverage: every causal claim changes a physical, geometric, or measured state |
| Old captions remained after a figure failed or repaired | Captions were not lifecycle dependents | Semantic-state transitions atomically retire or update all dependent captions and highlights |
| Fixed-interval contact sheets skipped short but important states | Audit timing ignored narration structure | Generate a second audit from semantic onsets, midpoints, exits, and high-risk transitions |
| A focus box swept through unrelated branch labels | Attention was transformed between different owners | Highlights are lifecycle dependents: retire the old highlight, then create the new owner-local highlight |
| Resolved frames met the equation limit but transitions briefly exceeded it | Equation budgeting ignored incoming and outgoing states | Count equations at onset, 25/50/75%, and resolved audit frames |
| Equation-to-chip morphs produced stretched glyph smears | Conceptual identity was mistaken for compatible visual topology | Stage topology-incompatible objects out and back in; audit transition interiors at final resolution |
| A derivation arrow crossed a remembered factor before product assembly | The reminder was positioned inside the outgoing arrow's bridge lane | Give dependents separate lanes and retire the complete derivation owner before admitting the result |
| Clean equation frames still produced a confusing derivation | Consecutive steps were composed as separate scenes, so token identity and logical dependency were lost | Use one persistent equation lineage, tracked substitutions, and camera moves across a continuous ledger |
| A visually active hook concealed the actual problem | Metaphor was treated as mathematical evidence | Render the real equation or geometric consequence from frame zero and let the metaphor grow from it |
| Narration and visuals described different operations | Animation timing was assigned to scenes instead of spoken semantic triggers | Bind every operation to word timestamps, audit one frame per second, and conduct a dedicated A/V-sync watch |
| The CTA was clean but mistimed | Closing lines were treated as decoration | Hook, synthesis, and CTA use the same word-level timing contract as the lesson |
| A hook changed values but still felt frozen | Its state changes did not land on the narration's semantic onsets | Audit the hook at each spoken beat and require a meaningful focal-state change at least every three seconds |
| External captions were requested but the upload master still carried a subtitle stream | Caption strategy was not enforced during muxing | Make caption mode a Gate 0 contract and verify zero subtitle streams before delivery |
| Two chapters briefly occupied the same frame | Broad opacity fades gave both scenes semantic ownership | Use exclusive scene gates and audit frames immediately before and after every boundary |
| Scene gates were exclusive but handoffs still felt abrupt | Continuity depended on crossfading complete layouts | Carry one small inherited semantic object through the boundary while keeping full-scene ownership exclusive |
| Correctly timed narration holds still felt inert | Resolved figures stopped moving while the voice continued | Require closed motion cycles on holds and run a calibrated full-film freeze audit |
| A later edit drifted even though every cue had a timestamp | One scheduler treated the cue as an animation finish while another treated it as the start | Give start cues and resolved-state cues separate named helpers; record the time semantic in the score and audit the exact spoken onset |
| A limit showed the dependent result without the independent-variable journey | The output marker was animated without its causal input probes | Every directional or limiting claim must animate the independent and dependent states together, including graph evidence when present |
| A copy transform briefly doubled text inside an occupied slot | Conceptual inheritance was expressed as a path through the destination glyph lane | Use a slot-local entrance or a nonintersecting bridge for duplicated labels; audit transition onset and 25/50/75% samples |
| A chapter title was visually polished but mathematically ambiguous | Headings were reviewed as decoration rather than factual claims | Fact-check every title, chip, and annotation with the same rigor as displayed equations |
| Decorative label boxes made the film feel cheap | Borders were used as styling instead of carrying mathematical meaning | Use open typography by default; permit enclosing shapes only when they encode a region, area, machine, or measured boundary |
| Ambient particles looked active but still failed the freeze detector | Motion was too dim or sub-pixel to register at delivery resolution | Test every ambient loop alone at the delivery frame rate, resolution, and freeze threshold before integrating it into a hold |
| A supplied visual direction was reduced to a loose theme | The implementation substituted a new visual thesis for the user's shot-level plan | Treat a supplied direction file as a controlling artifact: audit conformance scene by scene, record only necessary corrections, and do not replace its core grammar without explicit approval |
| Production showed retired objects although keyframes were clean | A mutable Manim canvas was flattened into a cached initial family | Run an actual chapter-boundary video test; render the current canvas tree per frame, and compare production frames to production-constructor stills before the full master |
| Mathematical footprints appeared without their causal journey | Output marks were scheduled independently of the sample traveler | Deposit each footprint on that input bead's arrival; store the actual mapped value at the arrival time |
| Differently named Manim renders could corrupt one another | Uncached partial clips are scoped by scene, not final output filename | Serialize renders of a scene or give every concurrent render an isolated media directory; audit the final decoded file |
| A film technically avoided frozen frames but still felt hung | Sub-pixel decorative motion evaded the freeze detector while the semantic state stayed unchanged | Add a calibrated motion-density audit, compare with an accepted film, and inspect every five-second low-motion run for causal progress |
| Proof motion differed from the master | A fixed rotation increment was applied once per frame while proof and master used different frame rates | Proof and master share one frame rate; every continuous updater is a function of absolute time or `dt` |
| Several projects acquired the same neon-on-dark Manim look | A successful palette and focus vocabulary became an unexamined default | Every project documents a subject-specific art direction and a last-three-project similarity check before keyframes |
| A QA report passed frames the user immediately identified as broken | Sampling and checklist assertions were treated as evidence without adversarial transition review | A user-supplied counterexample invalidates the release; preserve it in a rejection audit and rebuild the failed gate rather than defending the score |

Project-specific accounts are preserved in `derivative/POSTMORTEM.md` and
`Integration meaning/POSTMORTEM.md`.
- **Arrow/glyph collision rule:** build arrows from the exterior boundary of
  their owner objects, with explicit clearance. When linking two equation
  terms, reserve a bridge lane above or below both term boxes. Audit the full
  arrow-growth interval—not only its resolved frame—so neither the shaft nor
  the tip crosses a glyph.
- **Full-scene boundary audit rule:** inspect every handoff at least at
  `cut - 0.4 s`, the exact cut, and `cut + 0.4 s`. Inspect representative
  high-motion handoffs at 0.1-second intervals. A small inherited bridge may
  be the sole semantic owner during the handoff; two complete compositions,
  a black flash, or an unowned empty frame are blocking defects.
- **Global frame-budget rule:** round authored boundaries once on the final
  master clock; assign each reel the difference between consecutive rounded
  boundaries. Do not independently round every clip duration or retain Manim's
  extra terminal frames. If a source is a frame short, bounded tail padding is
  preferable to cumulative A/V drift. Assert the exact assembled frame count
  and picture/audio duration, then audit the final muxed file. A proof approval
  must be bound to the reviewed file's hash, not merely a PASS-file's existence.
- **Inherited-layer overlap rule:** a mixed-media edit must audit the retained
  mathematical reels as well as its new inserts. Check registered text bounds
  through transitions, reserve space for the complete geometric motion envelope,
  and bound long author/theorem lines. Disclose deleted or fully occluded source
  states separately; they are not evidence that the source itself passed. Pair
  automated bounds checks with decoded full-resolution transition stills.

## Sound-off explanation gate — vector rebuild lesson, 2026-10-03

A detailed narration paired with sparse arrows and a moving dot can pass
technical checks while failing the explanation. For every meaningful claim,
require a visible premise, a causal operation or measured comparison, and a
checkable result. Review the decoded proof with sound off and write the inference
that the viewer can obtain from the picture. A state name, cue count, correct
formula, decorative cursor, or passed layout test is insufficient. Attach readings
to their actual quantities; preserve a before-state or invariant across changes.
When no independent viewer tests comprehension, report structured self-review
and keep audience comprehension unverified.
