# Project brief — "Why the Derivative of x³ Is 3x²"

Course slot **A1** of the calculus visual-intuition course (`courses/calculus_visual_intuition/COURSE-PLAN-v1.md`).
Chosen first because it is the only gap-filling episode that scores 5/5 on the topic gate: Class 11–12 students use the rule, the "why" is a real question, one picture answers it, the x³ Short passed 100k views, and the contradiction fits in 0–3 words ("3 not 6").

## Audience and outcome

- **Target viewer:** Class 11–12 and first-year students who can differentiate x³ but have never seen why the answer is a *3x²*.
- **Existing knowledge:** volume of a cube, what "d/dx" asks for. Nothing else.
- **After watching they can:** (1) explain 3x² as the area of three faces; (2) say why rods and corner vanish as the nudge shrinks; (3) predict d(xⁿ)/dx = n·xⁿ⁻¹ for whole n by counting.

## Format

| Field | Value |
|---|---|
| Platform | YouTube long video (the channel's best long video was 3:19) |
| Aspect / resolution / fps | 16:9, 1920×1080, 30 fps |
| Planned duration | 3:48 (narration 3:39 + 9 s silent end-screen hold) |
| Language / accent | English; narration voice = the channel's locked voice (not available in this environment) |
| Treatment | Faceless |

## Recording

- **Narration:** none supplied. `script.md` is the locked text; `audio/timing.json` holds *planned* timings; `tools/retime_from_audio.py` re-locks every cue to the real recording.
- **Script locked:** yes (v1), pending user review.
- **No macOS `say`, no substitute voice in any upload artifact** (CLAUDE.md voice-continuity rule). A clearly labelled *guide track* exists only in the proof, for sync review.

## Creative constraints

- **Desired visual character:** premium motion-graphics film. Lit 3D stage, camera moves, kinetic type, bloom/grain/chromatic finish. Every foreground element is an independent layer (UNIVERSAL_LAYERING_STANDARD).
- **Reference channels:** none copied. Principles in `research/VISUAL-REFERENCE-STUDY.md`.
- **Not to imitate:** any channel's palette, assets or signature compositions.
- **Branding:** Neutron & Numbers; no on-screen logo in v1.
- **Captions:** separate SRT only. The master has no burned-in captions and no subtitle stream.
- **CTA:** none inside the video. End screen to the next course episode (reserved right-hand zone, last 9 s).

## Deliverables

- [x] Upload master (no narration track; sound design only)
- [x] Proof (half-res, same frame rate, with labelled guide narration)
- [x] Cover (three variants: object+contradiction, reframed, no-text)
- [x] Captions (`captions.srt`)
- [x] Editable source (`src/mograph/`, `projects/derivative_x3_cube/`)
- [x] Fact check, source/license record, contact sheets, targeted audit, QA report, postmortem stub

## Scope lock

- **Assumptions:** nudge dx = 0.01 and side x = 2 are the working example throughout; slabs/rods/speck are drawn **to scale** in Acts 0–3 and flagged "not to scale" in Act 4.
- **User decisions still required:** (1) locked narration recording; (2) the standard sign-off line (none is defined in the repo, so the film ends on the next question); (3) final title/thumbnail choice after Test & Compare.
- **Approval-sensitive actions:** nothing is published or merged. Files go to `renders/derivative_x3_cube_v1/` on a feature branch.
