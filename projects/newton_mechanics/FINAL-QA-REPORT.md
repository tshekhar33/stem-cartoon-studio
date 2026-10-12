# Final QA report: The Moon Is Falling (v1, the user's narration)

**Status: for user review. Nothing is published or merged.**

## Deliverables

| Artifact | Where | Notes |
|---|---|---|
| Upload master | `renders/newton_mechanics_v1/newton_upload_master_v1.mp4` (195.4 MB; **git-ignored**, session container only) | H.264 High, 1920×1080, 30 fps, CRF 18, preset medium, yuv420p, bt709. AAC-LC 256 kb/s, 48 kHz stereo. 442.0 s, 13,260 frames. SHA-256 `ae868dd347393c697eb3868353ab1de7482deab6372e6188842f9904bb2ee433`. |
| Review copy, 1080p | `renders/newton_mechanics_v1/newton_review_1080p_crf24_v1.mp4` (46.8 MiB, in git) | Same audio stream as the master. Video re-encoded at CRF 24 (slow) with light denoise. SHA-256 `bf6e094a7e2b75b51f845aad65184b74b6c4be1f241795ae1e4a1e7e59f6d930`. |
| Chat copy, 720p | `renders/newton_mechanics_v1/newton_review_720p_v1.mp4` (26.6 MiB, in git) | Two-pass at 400 kb/s, AAC 96 kb/s. SHA-256 `fc0f34af885a1e353b529571faba113bb938c4518e77f5a9be1aa61f41d035ba`. |
| Covers, 1280×720 | `renders/newton_mechanics_v1/covers/` | A, the lead (Moon with "1.4 mm/s"); B (two balls, "?"); C ("FALLING FOREVER"). All checked at 160 px wide. |
| Captions | `captions.srt` | 103 cues from measured word times. Separate file, not burned in. |
| Editable source | `projects/newton_mechanics/`, `src/mograph/stickrig.py` | The master was rendered from commit `c9b022c`. Rebuild steps are in `README.md`. |
| Audits | `proof/audit_v1/` (540p proof), `proof/audit_master_v1/` (master) | Video audit text and contact sheets (every 10 s, and per sentence) |

## Narration, timing and sound

- **Narration.** The user's file `narration_mix_final_1.mp3`: 442.06 s, voice plus a soft music bed, −14.0 LUFS. It is kept as `audio/narration_upload_1.mp3`, which is git-ignored.
- **Transcript.** No text came with the file, so the transcript was reconstructed from the audio (`audio/TRANSCRIPT-NOTES.md`):
  - pocketsphinx recognition, constrained decoding and phoneme checks;
  - 977 words in 83 sentences;
  - 7 function words are still uncertain. They affect captions only.
- **Word timing is measured.** All 83 sentences force-aligned in `forced` mode. 808 of 980 tokens are anchored (82 %), with 0 non-monotonic steps (`audio/alignment_report.txt`). Every visual is keyed to a word time.
- **Sound.**
  - No second music bed: the user's bed stays as recorded.
  - 226 synthesised effects (pops, whooshes, thuds, strobe flash, paper flutter, pump hiss, ticks, soft bells), 30.7 per minute.
  - The effects are ducked 10 dB whenever the voice is present, detected from the user's own mix.
  - The voice is not compressed or normalised. There is only a static −1.1 dB trim, for headroom.

## Measured on the muxed master

| Check | Result |
|---|---|
| Streams | h264 High 1920×1080 yuv420p, 30/1 fps, 13,260 frames. AAC-LC 48 kHz stereo. 442.0 s. |
| Full decode | `ffmpeg -v error -i master -f null -` gave no errors |
| Loudness (`ebur128=peak=true`) | **−15.1 LUFS** integrated, LRA 2.7 LU, **true peak −2.4 dBFS**. The user's file was −14.0 LUFS; the difference is the static trim. |
| Black frames (`pix_th=0.03`, needed on a dark stage) | **0** |
| Freeze (`freezedetect n=-55dB d=1.4`) | **0**. The 540p proof v1 had 22; see fix 1. |
| Low-motion runs ≥ 1 s / ≥ 5 s | **0 / 0** |
| Cue response (activity rise within 0.23 s) | 82 of 188 tags are flagged. This metric is now weak: the constant camera float and drifting dot grid raise the baseline, so small label pops no longer stand out. The per-sentence contact sheet (`contact_semantic.png`, 0.4 s after each sentence start) was inspected instead. Each sentence shows its intended picture. |
| Maths | `tools/verify_math.py`: 26 of 26 pass |
| Whole-film smoke test | Every frame time (13,260 × 3 blur samples) drawn at low resolution with no exceptions |

## Fixes made during QA

1. **Holds froze.** The proof v1 had 22 freeze events of 1.4 s or more on quiet, dark frames. Fixes:
   - a stronger rostrum float (±7 px, scale 1.004–1.016);
   - a slowly drifting dot grid;
   - the Moon drifting along its orbit in the long Moon shots;
   - moving cloud streaks over the big Earth.

   Master: 0.
2. **Proof v1 crashed at 2:20.** A look-at target (the book) was undefined just before it appeared. Look-at and grip now skip a missing target, and the whole film is smoke-tested at every frame time before each long render.
3. **Layout.**
   - B's start point moved so it no longer passes through A mid-air.
   - The A/B labels now hide once Pip picks the balls up, so they no longer cover Pip's face.
   - In the F = ma shot, the balls were re-spaced so the small one no longer rolls through the big one, and Pip walks out of the equation.
   - The cards in the Moon test moved above the Moon.
   - The 8 km/s diagram no longer overlaps the throwing scene.
   - The wall is now a brick wall, not a building.
   - Labels were enlarged to 30 px or more where they must be read.
4. **Staging.** The sheet is now lifted from the floor and laid on the book; it no longer pops there.
5. **Sound.** An early loudnorm pass compressed the voice by about 2.8 dB. It was replaced with a static true-peak trim, so the voice keeps its recorded dynamics.

## Gate status

| Gate | Status |
|---|---|
| Reference study, rig v2 and test reel | Done (earlier delivery) |
| Narration in the user's own voice | Met (the user's recording, used as is) |
| Transcript and captions | Captions are built from measured timing. A few function words are uncertain; see `audio/TRANSCRIPT-NOTES.md`. If you send the script text, the captions can be corrected exactly. |
| Fact check | 26 of 26 numbers verified (`FACT-CHECK.md`) |
| Proof before master, audits | Done |
| Loudness and true peak | −15.1 LUFS, −2.4 dBTP (after AAC: master −2.4, 720p copy −1.7) |
| Human watch passes (teaching flow, phone-size cold read, layout) | **Not done.** The assistant inspected stills, crop grids, contact sheets and audits, but cannot watch in real time. A human pass is required. |
| Vertical Short | Not made yet. It can be cut natively at 1080×1920 from the hook, the same way as the logarithm Short. |

## Known limits

1. **No human has checked word sync.** Pocketsphinx timing is good to about ±0.1 s.
2. **The cue-response metric is unreliable** with constant background motion. Semantic contact sheets were used instead.
3. **Characters are small in the wide physics shots** (the wall, the throw tower). Pip's acting is clearest in the bench, book, push and float shots.
4. **The music bed belongs to the user's file.** The effects were placed to sit under it and were not tuned to its chords.
