# Project brief: The Moon Is Falling (Newtonian mechanics), v1

**Request.** The user asked for an English film on Newtonian mechanics in the visual style of a user-supplied Vietnamese explainer (median channel, "Cơ Học Newton", 25:40). It should use a **similar hook and outline**, but **must not be a duplicate English version**. The user also asked for **much more human-like stick-figure acting** than our previous film (42 Folds), whose doodle characters fell short of the reference's lines-and-circles figures.

**Audience.** Curious viewers aged about 13 and up, and beginners in physics. No calculus. Arithmetic is shown on screen.

**Deliverables (same pipeline as 42 Folds):**
- reference study;
- rig v2 and a motion test reel, for approval;
- script and recording script, for the user to record in ElevenLabs;
- after the narration arrives: a word-aligned build, sound design, the voice-first mix, captions, a proof, audits, the 1080p master, covers, a vertical Short and a QA report.

**What happened next.** The user recorded and sent their own shorter script (7:22, voice plus a soft music bed). The film is built on that recording; the 22-minute draft stays in `script_long_draft.py`.

**Gates.**

| # | Gate | Status |
|---|---|---|
| 1 | Reference study (principles only) | Done: `research/VISUAL-REFERENCE-STUDY.md` |
| 2 | Rig v2 and test reel | Delivered (`renders/newton_mechanics_v1/rig_test_reel_v1_1080p.mp4`). The user sent the narration next, which was taken as the go-ahead. |
| 3 | Narration | The user's recording. The transcript was reconstructed from audio (`audio/TRANSCRIPT-NOTES.md`). |
| 4 | Fact check of the recorded narration | 26 of 26 numbers pass (`tools/verify_math.py`, `FACT-CHECK.md`) |
| 5 | Build, proof, audits, master, covers, QA | See `FINAL-QA-REPORT.md` |

**Constraints:**
- No reference frames, drawings or script text in the repository.
- Original characters, palette and examples.
- Render a preview before the master.
- Existing renders stay untouched; new artifacts go in `renders/newton_mechanics_v1/`.
- No merge or publish without user review.
