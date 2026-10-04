# Final QA report — "Why the Derivative of x³ Is 3x²" (course episode A1), build v1

**Status: draft for user review. Nothing is published. Creative acceptance is pending.**
**Open gates:** the narration is not recorded; the human watch gates are not done; retention is unverified (see "Failed or open gates").

## Deliverables

| Artifact | Where | Notes |
|---|---|---|
| Archival master (video + sound design, no narration) | `renders/derivative_x3_cube_v1/x3_cube_upload_master_v1.mp4` (819 MB; **git-ignored**) | H.264 High, 1920×1080, 30 fps, CRF 17 / preset slow, bt709 yuv420p, AAC-LC 256 kb/s. SHA-256 `22b8f45c4cda76f0282133e34085716d0df649c5817d5a6e530762185fedee90`. ~28.4 Mb/s because film grain survives CRF 17; this is why it cannot live in git. |
| Review copy | `renders/derivative_x3_cube_v1/x3_cube_review_1080p_crf22_v1.mp4` (63.6 MB, in git) | Same frames and audio stream as the master, video re-encoded at CRF 22 (grain removed, same picture otherwise). SHA-256 `620df50c083b33b3989dd3e8232deb49fa6866ba77b78352b461ecb55bec8fea`. SSIM-Y 0.949 versus the master, which is almost all grain. Use for review, not as the upload file. |
| Phone-size review copy | `renders/derivative_x3_cube_v1/x3_cube_review_720p_crf23_v1.mp4` (14.9 MB, in git) | 1280×720, same audio re-encoded at 160 kb/s AAC. SHA-256 `04af307ccaab01f3b745f505b86dc17232e303cb7440310db9fd88a7508dcdf8`. This is the copy delivered into the session; the 63.6 MB copy failed to upload twice with a server 502. |
| Covers (1280×720) | `renders/derivative_x3_cube_v1/covers/cover_A.png` (3 NOT 6), `cover_B.png` (exploded view, no text), `cover_C.png` (no text) | A and B checked at 160 px wide. See `FACT-CHECK.md` wording hazard 5 before using A. |
| Captions | `projects/derivative_x3_cube/captions.srt` | Separate file; none burned in; no subtitle stream in either video. **Timings are the planned timings, not measured from a voice recording.** |
| Editable source | `projects/derivative_x3_cube/` and `src/mograph/` | Commit `9a6ba31` is the last change to film, engine and cue sheet; the master was rendered from that code. |
| Audits | `proof/audit_v2…v4*`, `renders/…/audit_master/` | Video audits, bounds audits, contact sheets, 183 timestamp frames from the muxed master (`timestamps_1–6.png`). |

The master is reproducible from this repository (command in `README.md`, about 55 minutes on 4 cores, 3250 s measured). x264 threading can change the bit-exact output on a re-render, so the SHA-256 above identifies this particular encode.

## Measured on the muxed master

| Check | Result |
|---|---|
| Container/streams | 1 video (h264 High, 1920×1080, yuv420p, bt709 primaries/transfer/matrix, 30/1 fps, 6851 frames, 228.366667 s) + 1 audio (AAC-LC, 48 kHz stereo, 228.366 s). **0 subtitle streams.** |
| Full decode | `ffmpeg -v error -i master -f null -` produced no errors. |
| Loudness (`ebur128=peak=true`) | **−16.3 LUFS** integrated, LRA 8.4 LU, **true peak −2.0 dBFS** (target: near −16 LUFS, ≤ −1.5 dBTP). |
| Black frames | 0. |
| Freeze (`freezedetect n=-55dB d=1.4`) | 0 events. |
| Low-motion runs ≥ 1 s / ≥ 5 s (240×135 mean abs diff) | 0 / 0. |
| Cue response (visible activity rise within 0.23 s of the 48 cue tags) | 39 of 48 respond; 9 flagged (`vol, hund, count, why, two1, two2, four, t3, three_fac`). |
| Audit timestamps (183, one per boundary −0.4/0/+0.4 s, cue before/onset/resolved, extremes) | All 183 frames extracted from the muxed master and inspected on six labelled sheets. No overlap, clipping or obsolete object found beyond the items below. |

## Measured on the proof (540p, v4, same film code)

| Check | Result |
|---|---|
| Freeze events | **0** (v2 had 4 and v3 had 3, all in Act 6; fixed, see "Fixes made during QA"). |
| Low-motion runs ≥ 1 s | 0. |
| Cue response | 5 of 48 flagged (`vol, hund, count, two1, three_fac`). |
| Bounds audit (`audit_bounds.py`, 2283 samples at 10 fps) | 6 findings, all explained: `plate.x1` enters through the bottom band for 0.2 s at 130.6–130.8 s while the camera settles; `f2.prefix/f3.prefix` overlap for one sample at 195.7 s, which is the intended x³→x⁴ cross-fade; `count.3/count.label` and three `table.head/table.tail` pairs are tight by design, as digit/label and head/tail lockups. |

**Why the proof and master audits differ.** The 540p veryfast proof drops the 1.8 % film grain, so its motion numbers show real picture changes. At CRF 17 the grain survives in the master and raises the pixel-motion floor from about 0.09 to about 0.38. The master's cue-response flags are therefore less sensitive than the proof's, and the master's freeze and low-motion results would pass even for a nearly static picture. The proof audit is the stricter evidence for the "no identical composition longer than 1.4 s" rule, and the master was rendered from the identical film code. Per the system's own rule 21, pixel motion is not semantic motion; the semantic checks are the sheets and the object lifecycle documents.

## Fixes made during QA (so the history is honest)

1. **Audio true peak failed once.** The first master mux measured −1.3 dBFS, above the −1.5 dBTP limit, because the AAC encode raised the peak. Fixed by re-normalising with a −2.4 dBTP pre-AAC target and remuxing; the video stream was copied (stream MD5 `e0c954fc07f28cb9387919823aa12e1d`, identical before and after). Result: −2.0 dBFS.
2. **Act 6 near-static holds** (freeze events at 192–194, 203.6–206.3, 211–213 s) got a closed motion cycle: a specular band that sweeps across the boxes (1.9–2.0 s), a 1-2-3…n counting pass, and a dashed boundary under the ghost examples. The freeze audit on v4 shows 0.
3. **Coverage gap** at the start of Act 6 sentence f2 (about 1 s of empty stage while "x cubed is" was spoken): the `x³ =` prefix now enters on the spoken words.
4. **Hook handoff overlap** between the 3-faces row and the title equation at 20.9–21.1 s (3 bounds samples) removed; ratio-table header and rows re-spaced after the title equation came within tight distance.
5. **Weak cue response** went from 15 to 5 flagged cues on the proof by adding 2.2 % camera punch-ins with bloom swell and a chroma burst on twelve landing sentences.
6. Earlier layout and glyph fixes (superscript minus, lens label clipping, scrim edges, chip/operator spacing, "NOT TO SCALE" collision) were made while iterating on the first proof; they are visible in the commit history.

## Gate status against `RIGOROUS_STEM_VIDEO_SYSTEM.md` and `QA-CHECKLIST.md`

| Gate / item | Status |
|---|---|
| Project brief, fact check, source/licence record | Done (`PROJECT-BRIEF.md`, `FACT-CHECK.md`, `source_license_notes.md`). 23 exact-arithmetic checks, all pass, re-run for this report. |
| Retention plan, word-level visual score, object lifecycle | Done (`analysis/`). Retention claims are **unverified**: no Studio data exist. |
| Art direction vs the last three films | Done: 7 of 7 dimensions differ (`design/ART-DIRECTION-BRIEF.md`); `STYLE_HISTORY.json` entry added with status pending. |
| Edit decision list, resolved keyframes | Done (`EDIT-DECISION-LIST.md`, `design/RESOLVED-KEYFRAMES.md`, generated from the live timeline). Acceptance boxes ticked by the assistant after the sheet review; user acceptance pending. |
| Source compiles; full proof rendered; master rendered | Done (`compileall`; proofs v1–v4; master). |
| Whole-video contact sheet, timestamp audit, targeted frames | Done on the proof and on the muxed master (see above). |
| Freeze, black-frame, low-motion audits | Passed on the proof and the master (with the grain caveat above). |
| Captions as a separate artifact, none burned in, no subtitle stream | Met for the file contract. **Caption timings are planned, not measured.** |
| Loudness and true peak | Met after the fix above. |
| Hook: result/object by 0:08–0:12, checkable micro-payoff by 0:25 | By design, with the 1.1 s prediction hold at ~9 s and the exact number 8.120601 complete by ~14.5 s. Not measured on an audience. |
| Narration locked voice | **Not met.** The locked voice is not available in this environment; no substitute voice is in any upload artifact. |
| Teaching-flow watch, silent phone-size cold read, layout/colour-only watch | **Not done.** The assistant cannot watch the video in real time; it inspected stills, contact sheets and audits instead. A human pass is required. |
| High-risk frames at final resolution | Partly done: stills and macro/graph frames at 1080p, plus the 183 master frames at 320 px. A human pass is still required for small text at phone size. |

## Failed or open gates and known limits

1. **No narration.** The master carries original sound design only. `script.md` is the narration contract; `audio/README.md` lists the steps to record it, retime every cue (`tools/retime_from_audio.py`) and re-render. All word-level cues are proportional until then, so visual sync with a real voice is **unverified**, and `captions.srt` must be regenerated from the measured timings before it is uploaded.
2. **The proof's voice is a placeholder** (`espeak-ng`), used for sync review only.
3. **Retention, CTR and AVD are unverified.** Hook design follows the repo's playbook and the channel data in the Growth Plan; nothing here is evidence of performance. The postmortem stub lists what to record.
4. **Remaining weak cue responses** are number-roll reveals (`vol, hund, count`) and one quiet beat after a camera settle (`three_fac`), whose visible change sits in small screen regions by design; `two1`, `two2`, `four`, `why` and `t3` appear only in the grain-inflated master audit.
5. **Cover A** makes a claim that is true only for the corner-anchored cube (see `FACT-CHECK.md`). It was not A/B tested.
6. **Custom engine, not Manim.** The repo's `src/`, `projects/` and `renders/` directories were absent from the checkout, so the engine was built here; macOS tools and absolute local paths were not used.
7. **The master is 819 MB** and not in git. It exists only in the session container unless it is delivered separately or re-rendered from the repository.
8. **True-scale thin slabs** (0.01 on a 2-unit cube is about 2 px at 1080p) are carried by a magnifier and a macro dolly, and fade honestly when sub-pixel; Act 4 is symbolic and tagged "NOT TO SCALE".

## Build v2 — narrated (ElevenLabs "Adam" recording, 2026-10-04)

- Narration: `audio/narration_elevenlabs_v1.mp3` (198.6 s, git-ignored); padded 0.3 s and aligned with `tools/align_narration.py` (sentences and in-sentence pauses measured; word onsets inside a phrase estimated by syllables — no speech model was available because model downloads are blocked by the environment's network policy).
- Mix (revised after review: the first mix let SFX sit at voice level): voice set to -16 LUFS as reference; music -20 dB / SFX -14 dB under speech, -12 / -8 dB in pauses; 150 ms look-ahead, word gaps bridged, cosine ramps; per-hit ceiling keeps music 18 dB and SFX 12 dB under the voice while speaking. Measured voice-over-background during speech: median 21.6 dB, 5th percentile 12.8 dB. Final -16.0 LUFS, -2.1 dBTP. Audio remuxed with the video streams copied.
- Master (git-ignored, 753 MB): `renders/derivative_x3_cube_v2/x3_cube_upload_master_v2.mp4`, 1920×1080, 30 fps, 6229 frames, 207.633 s, 0 subtitle streams, full decode clean, **−16.1 LUFS, −1.8 dBTP**. SHA-256 `69e850091cb5e3a58c84f735ceb74038d459386ba8db64ae88ba84786bd5a024`.
- Upload copies (in git): `x3_cube_final_1080p_crf24.mp4` (27.6 MB, SHA-256 `64c798f4…b2709`), `x3_cube_final_1080p_crf22.mp4` (58.5 MB, SHA-256 `8d9077df…56282`). Freeze/black check on the CRF 24 copy: 0 events.
- Narrated proof audits (`proof/audit_vo_v1*`): black 0, freeze 0, low-motion runs 0, cue response 39/48; bounds audit 8 findings, all transitional single samples or by-design lockups. One real glitch fixed before the master (3-box/4-dot handoff).
- Captions: `captions.srt` regenerated from measured timing (43 cues, no overlaps).
- Still open: human watch at phone size; retention unverified until published.

### Build v2 correction — A/V sync (2026-10-04)

The first narrated delivery was out of sync by up to ~7 s from sentence a3 onward: the pause-based sentence matcher (`tools/align_narration.py`) assigned one phrase to the wrong sentence and every later cue inherited the shift. Replaced by word-level forced alignment (`tools/force_align.py`, pocketsphinx with its bundled en-us model, offline): all 490 words measured; every sentence onset coincides with a detected pause. Proof re-audited (`proof/audit_vo_v2*`: black 0, freeze 0, low-motion 0, cue response 40/48, bounds findings unchanged in kind).
Corrected master (git-ignored): 6233 frames, 207.767 s, 0 subtitle streams, decode clean, -16.0 LUFS, -2.2 dBTP, SHA-256 `87655fac2792fb6f22cf311c7b0d27333863af776c6d0c53cd9c4d0aefd2c5a6`. Upload copies: `x3_cube_final_1080p_crf24.mp4` (27.2 MB, `6bd571a1…c5a6`… see `sha256sum`), `x3_cube_final_1080p_crf22.mp4`. Earlier v2 copies with the drift are superseded (same paths, overwritten).
