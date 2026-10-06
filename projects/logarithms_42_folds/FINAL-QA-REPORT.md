# Final QA report — "Why 42 Folds of Paper Would Reach the Moon" (logarithms), build v1

**Status: for user review. Nothing is published or merged.**

**Open items:**

- The END lines z1–z3 are not in the recording. The last 20 s of narration therefore play as music and picture only, on planned timing.
- The human watch passes are not done.
- Retention is unverified.

## Deliverables

| Artifact | Where | Notes |
|---|---|---|
| Upload master | `renders/logarithms_42_folds_v1/log42_upload_master_v1.mp4` (270 MB; **git-ignored**, session container only) | H.264 High, 1920×1080, 30 fps, CRF 18, preset medium, bt709, yuv420p. AAC-LC 256 kb/s, 48 kHz stereo. 432.833 s, 12,985 frames. SHA-256 `54bfd95ece690657a24225ea10b8627d0f556f6e1e2176674249de23a226545d`. |
| Review copy, 1080p | `renders/logarithms_42_folds_v1/log42_review_1080p_crf24_v1.mp4` (59.2 MiB, in git) | Same audio stream as the master. Video re-encoded at CRF 24 (slow) with light denoise. Decodes clean. SHA-256 `bdcb9205d076bf77180239f6aeac147adc982a1f486978ff5c253f409580b996`. |
| Chat copy, 720p | `renders/logarithms_42_folds_v1/log42_review_720p_v1.mp4` (28.2 MiB, in git; SHA-256 `d12ed5fdd8919013331a8625e1df7c5c1415b8d9d22f80971409cfd447eb5445`) | Two-pass at 440 kb/s, AAC 96 kb/s. This is the copy sent into the session (the upload limit is 30 MiB). |
| Covers, 1280×720 | `renders/logarithms_42_folds_v1/covers/` | A is the lead (paper column to the Moon, "42"). B is the sheet edge-on with "42?". C is `log(Moon) = 42`. All three checked at 160 px wide. |
| Captions | `projects/logarithms_42_folds/captions.srt` | 99 cues, built from the measured word times. Separate file; none burned in; no subtitle stream. END lines left out until they are recorded. |
| Editable source | `projects/logarithms_42_folds/`, `src/mograph/` | The master was rendered from commit `95d1721`. Rebuild steps are in `README.md`. |
| Audits | `projects/logarithms_42_folds/proof/` | `audit_v1/`, `audit_v2/` (video audits, contact sheets), `bounds_audit_v1.txt` and `bounds_audit_v2.txt`. |

## Narration and sync

- The narration is the user's ElevenLabs file (`audio/narration_elevenlabs_v1.mp3`, 399.6 s, voice continuity kept). It is converted to 48 kHz mono with a 0.3 s lead-in (`audio/narration_v1.wav`).
- **Word timing is measured, not planned.** Pocketsphinx recognises 998 words. These are matched to the 1,007 script tokens with 859 anchors (85 %). Each sentence is then force-aligned inside its anchor window. Every recorded sentence aligned in `forced` mode with 0 non-monotonic steps (`audio/alignment_report.txt`).
- Every visual action keys to a word or tag time from `audio/timing.json`. Nothing is placed by hand on a timeline.
- **END (z1–z3) runs on planned timing** (`measured: false`). The voice ends at 399.74 s; the picture runs to 420.84 s, then the 12 s end screen.

## Measured on the muxed master

| Check | Result |
|---|---|
| Streams | h264 High 1920×1080 yuv420p bt709, 30/1 fps, 12,985 frames, 432.833 s. AAC-LC 48 kHz stereo, 432.833 s. 0 subtitle streams. |
| Full decode | `ffmpeg -v error -i master -f null -` reported no errors (48 s). |
| Loudness (`ebur128=peak=true`) | **−16.1 LUFS** integrated, LRA 4.1 LU, **true peak −2.1 dBFS**. Targets: −16 LUFS and ≤ −1.5 dBTP. |
| Voice over background during speech | Median 22.3 dB, 5th percentile 14.1 dB, worst 300 ms window 3.8 dB. Music sits −20 dB and SFX −14 dB under speech; −12 dB and −8 dB in pauses; per-hit ceilings 18 dB and 12 dB under the voice. |
| Semantic contact sheets | 142 frames, 0.6 s after each sentence starts and 0.2 s before it ends, extracted from the master and inspected. |

## Measured on the proof (540p, v2, identical film code)

| Check | Result |
|---|---|
| Black frames | 0 |
| Freeze (`freezedetect n=-55dB d=1.4`) | **0** (v1 had 104; see the fixes below) |
| Low-motion runs ≥ 1 s / ≥ 5 s | 0 / 0 |
| Cue response (visible activity rise within 0.23 s of a cue tag) | 112 of 148 respond. The 36 flagged tags mostly sit on a lead-in word while the action lands on the specific word a beat later, for example "Sheet to Moon" before "twelve and a half". The rest are small-region reveals such as pencil underlines. |
| Bounds audit, 4,328 samples at 10 fps | No persistent text overlap. The remaining SAFE findings are intended: the slide rule's shifted top scale and the CH2 log tape run off the page by design. The rest are 1–4 samples during page pans or a tag lifting off (listed in `bounds_audit_v2.txt`). |
| Maths | `tools/verify_math.py`: 44 of 44 pass. |

## Fixes made during QA (so the history is honest)

1. **Holds froze.** Proof v1 had 104 freeze events of 1.4 s or more, because the paper light sweep was too faint to register. Two fixes:
   - a rostrum-style camera float (±5 px, scale 1.004–1.012, periods 7–12 s) on stage and content;
   - idle breathing and head sway for Pleat and Bit.

   Proof v2: 0 freezes, 0 low-motion runs.
2. **Layout, from bounds audit v1:**
   - Labels moved out of the bottom caption band: "EARTH", "SIZES NOT TO SCALE", the pH caption, the piano note names.
   - Labels pulled inside the safe margin: the ledger, 384,400 km, ×32 energy, ×2, and the END stair labels.
   - Overlap fixed between the slot labels "folds" and "3" / "?".
   - The CH5 n7 card moved off the dashed ceiling label.
   - The rolled-away "69.3" is no longer drawn.
   - The rule-of-72 tag hangs lower.
3. **Glyphs.** Charter has no →, ≈ or ✗. Text helpers now borrow STIX for → and ≈, and ✗ is drawn as strokes.
4. **True peak.** The first mux measured −1.3 dBFS: AAC added about 0.8 dB. The mix was re-normalised to a −2.4 dBTP pre-AAC target and remuxed with the video stream copied (stream MD5 `baa4cbc055fc464f9eac49e233c9f4ee`, identical before and after). Result: −2.1 dBFS. `tools/make_audio.py` now targets −2.4 dBTP.
5. **Earlier passes** (stills reviews per chapter) restaged CH1 at a larger scale and gave every chapter character-driven props. They also fixed word-lookup bugs, such as "one" counted twice in a sentence or apostrophes stripped from words. These changes are in the commit history.

## Gate status

| Gate | Status |
|---|---|
| Brief, fact check, source/licence notes, reference study (principles only) | Done (`PROJECT-BRIEF.md`, `FACT-CHECK.md`, `source_license_notes.md`, `research/VISUAL-REFERENCE-STUDY.md`). No reference frames, drawings or script text are in the repository. |
| Retention plan, EDL, art direction | Done. Retention claims are **unverified** because no Studio data exist. |
| Narration locked voice | Met for h1–n13 (the user's ElevenLabs voice). **Not met for z1–z3**, which have not been recorded. |
| Captions as a separate file, measured timing | Met for h1–n13. |
| Full proof, master, audits | Done (above). |
| Loudness and true peak | Met after fix 4. |
| Teaching-flow watch, silent phone-size cold read, layout-only watch | **Not done.** The assistant inspected stills, contact sheets and audits, but cannot watch in real time. A human pass is required. |

## Known limits and next steps

1. **Record z1–z3** with the same voice, append them after n13, then re-run alignment, mix, captions and render (`README.md`). Everything re-locks to the words automatically.
2. Two short establishing gaps would tighten in the same re-render:
   - about 0.6 s of empty stage at 174.5–175.0 s, before the change-of-base tapes unroll;
   - about 0.8 s at 115.0–115.8 s, before the crease ruler.
3. A few sentence openings rest on one object for under 1 s before the first word cue, for example the bank at 328.7 s and the speaker at 271 s.
4. Pocketsphinx timing is good to about ±0.1 s. No human has checked word sync.
5. Covers A, B and C have not been A/B tested; the plan is in `PACKAGING.md`.
