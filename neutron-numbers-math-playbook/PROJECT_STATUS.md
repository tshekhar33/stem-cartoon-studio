# Project status: Visual Mathematics Playbook

**As of:** 2026-10-31. **Branch:** `claude/sharp-noether-v5q9oc`. Not merged, not published; awaiting owner review.

## 1. Deliverables

| Deliverable | Status | Notes |
|---|---|---|
| 01 Curriculum atlas, matrix, coverage | **Done** | 165 concepts; coverage US 168/168, UK 97/97, NCERT 41/41 |
| 02 Competitor and retention research | **Done, with a major gap** | No competitor video could be watched (hosts blocked); first frames "not observed" |
| 03 Storytelling system | **Done** | 8 structures; opening, middle, payoff, conversion; story gate |
| 04 Visual and audio style guide | **Done** | |
| 05 Verification protocol and checklist | **Done** | |
| 06 Backlog and ranked report | **Done** | Priorities: A 64, B 71, C 26, Alternative format 4 |
| Episode blueprint (A–J) | **Done** | `production/episode_blueprint.md` |
| 07 First 15 pilots | **Done (script stage)** | All 15 pass the script-stage math gate |
| 07 Best 3: packs and PoC renders | **Done (PoC only)** | P01, P02, P05: silent 540×960 renders; safe zone PASS, no freeze, 0 decode errors |
| 08 Analytics and experiments | **Done** | E1–E11; E11 (pad vs no pad) added after the learning-science review |
| 09 Roadmap | **Done** | 12 weeks, plus a low-capacity alternative |
| 10 Source register | **Done** | 327 sources |
| README, PROJECT_STATUS, EXECUTIVE_REVIEW | **Done** | |

## 2. Gates: what actually passed

| Gate | Scope | Result | How it was checked |
|---|---|---|---|
| Math, script stage (`05` layers 1–6) | 15 pilots | **PASS ×15** | `verify_pilots.py`: 56 of 56 computed checks pass (exact grid proofs for identities, ≥ 1,000 random instances, edge cases), plus 6 NOTE rows (wording conditions); a written layer 1–6 record in each pilot file |
| Math, final render (layer 3) | — | **Not done** | No masters exist. Required before any upload |
| Layer 3 on PoC renders | P01, P02, P05 | **PASS after fixes** | Contact sheets at 1 fps. One real error was found and fixed: P05's first render slid A through B, showing a degenerate triangle |
| Pedagogy review | 15 pilots | **Self-review only** | A separate pass against `03` §9 and the LS rules, by the same AI session. Not independent |
| Safe zone (`tools/safe_zone_check.py`, 10 fps) | 3 PoCs | **PASS** | P01 failed twice (bottom zone, top zone during a swap) before its fixes |
| Freeze (`freezedetect d=2.5`) | 3 PoCs | **PASS** | P05 failed with 3 holds and P01 with 1 hold before their fixes |
| Narration, sound, loudness, captions | — | **Not done** | Not attempted. The PoCs are silent |
| Production-ready | — | **None** | No pilot is production-ready under the brief's rule (math + pedagogy + production all passed) |

## 3. Verification found these problems (all fixed in the scripts)

1. **P11:** the backlog title "A 99% Accurate Test Can Be Wrong Most of the Time" was false (overall accuracy is 99%). It is now "…Most Positives Are Wrong", with the rarity condition stated.
2. **P14:** six *evenly spaced* points give **30** regions, not 31, because three diagonals meet at the centre. The script uses uneven points and says so.
3. **P02:** "outside angles add to 360°" needs **convex** (a non-convex dart gives 475° unsigned). The convex condition is now in the script; the hook stays true for any simple polygon.
4. **P05 (render):** the slide from the acute to the obtuse case passed through vertex B. It now fades across instead.
5. **P09:** the NCERT deletion of completing the square is recorded only by a secondary site. The text was corrected to "absent from the current text".

## 4. Review passes (agent roles, labelled honestly)

| Role (brief) | Who did it | Independence |
|---|---|---|
| A Research architect | This session plus research sub-agents (US, UK, NCERT, competitor and platform, learning science) | Sub-agents worked from separate briefs; same model family |
| B Curriculum analyst | Sub-agents (objective CSVs) plus this session (atlas) | — |
| C Math verification lead | This session (`verify_pilots.py` and the layer records) | **Not independent** of the author |
| D Learning designer | This session (03, 04, retention system) | — |
| E Growth strategist | This session (08, 09) | — |
| F Critical reviewer | This session, as a separate pass on each pilot (layer 6) and on each PoC render | **Not independent.** Owner or second-reader sign-off recommended before upload |

## 5. Known limits and blockers

- **Network policy.** The official hosts (corestandards.org, gov.uk, ncert.nic.in, cbseacademic.nic.in, youtube.com, support.google.com and others) were blocked by DNS from this environment. Research used hash-matched or provenance-recorded mirrors and search extracts, labelled in every row. The owner can allow these hosts in the cloud environment's network access settings.
- **No competitor frames or transcripts.** Nothing was invented. The CSV says "not observed".
- **No audience geography or retention curves** in the repository. E0 in week 1 collects them.
- **vidIQ:** not used (the connected account has 4 credits; the second account needs a reconnect at https://claude.ai/customize/connectors and a new session).
- **SymPy unavailable.** Exact rational-grid evaluation replaces symbolic checks; for polynomial identities this is a proof.
- **US course placement** comes from a community transcription of CCSS Appendix A. The UK Year 10/11 order is model knowledge.
- **Editorial scores are judgement.** `08` replaces them with data over time.

## 6. Next actions (owner)

1. Review `EXECUTIVE_REVIEW.md` and the three PoC renders in `07_FIRST_15_SHORTS/best3/*/poc_540x960.mp4`.
2. Approve or change the week 1–3 plan (`09`).
3. Export retention curves and geography for all published Shorts (E0).
4. Optionally: allow the blocked hosts; reconnect vidIQ; watch 20 competitor openings and fill the empty CSV columns.
5. Then a production session can take P01, P02 and P05 to masters: narration with Kokoro af_heart, sound v2, master 60 fps, all gates, and layer 3 on the master.

## 7. Owner decision, 2026-10-31

- The owner rejected the playbook's dark proof-of-concept visuals: "keep our geometry Thales theorem workflow intact".
- Geometry Shorts are built in the Euclid-series house workflow, as in `projects/thales_converse_circle_short`:
  - cream background, serif MathTex headlines, Delta;
  - one big object, a one-move proof, a loop.
- Two playbook rules are added on top:
  - the Shorts safe zone;
  - sound v2.
- The `best3/` renders are parked. `04_VISUAL_AND_AUDIO_STYLE_GUIDE.md` still describes the midnight palette and needs a revision to match.
- First build: **P05, the sine rule**, as `projects/sine_rule_circle_short`. Master: `renders/sine_rule_circle_short_v1_1080x1920_60fps.mp4` (42.6 s). Math 15/15 PASS; safe zone, freeze, decode, loudness and loop all pass; not uploaded.
- Second build: **P12, side-side-angle**, as `projects/ssa_two_triangles_short`. Master: `renders/ssa_two_triangles_short_v1_1080x1920_60fps.mp4` (38.6 s). Math 13/13 PASS; safe zone, freeze, decode, loudness and loop all pass; not uploaded.
- Third build: **the cosine rule**, as `projects/cosine_rule_squares_short`. Master: `renders/cosine_rule_squares_short_v1_1080x1920_60fps.mp4` (42.4 s). Math and layout 15/15 PASS; safe zone, freeze, decode, loudness and loop all pass; not uploaded.
- Fourth build: **tangent meets the radius at 90°**, as `projects/tangent_radius_short`. Master: `renders/tangent_radius_short_v1_1080x1920_60fps.mp4` (38.4 s). Math and layout 9/9 PASS; safe zone, freeze, decode, loudness and loop all pass; not uploaded.
- Fifth build: **two tangents from one point are equal**, as `projects/two_tangents_short`. Master: `renders/two_tangents_short_v1_1080x1920_60fps.mp4` (36.2 s). Math and layout 9/9 PASS; safe zone, freeze, decode, loudness and loop all pass; not uploaded.
- Sixth build: **opposite angles of a cyclic quadrilateral add to 180°**, as `projects/cyclic_quad_180_short`. Master: `renders/cyclic_quad_180_short_v1_1080x1920_60fps.mp4` (38.85 s). Math and layout 11/11 PASS; safe zone, freeze, decode, loudness and loop all pass; not uploaded. `tools/shorts_sound.py` gained an optional `voice_rms_db` cue-sheet key (default behaviour unchanged).
- Seventh build: **the alternate segment theorem**, as `projects/alternate_segment_short`. Master: `renders/alternate_segment_short_v1_1080x1920_60fps.mp4` (33.95 s). Math and layout 14/14 PASS; safe zone, freeze, decode, loudness and loop all pass; not uploaded.
- Eighth build: **find the centre of a broken plate** (perpendicular bisectors), as `projects/plate_centre_short`. The owner asked for something that does not look like another triangle-and-circle Short: the object is a plate shard, with a two-string probe and a "fair line". Master: `renders/plate_centre_short_v1_1080x1920_60fps.mp4` (33.77 s). Math and layout 11/11 PASS; safe zone, freeze, decode, loudness and loop all pass; not uploaded.
