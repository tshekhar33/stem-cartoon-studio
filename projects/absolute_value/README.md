# The Hidden Geometry of Absolute Value

Production started 2026-10-31. The owner supplied a 3:27 ElevenLabs "Liam" recording. They
called it a remake of DFulks Math's "Unexpected Beauty of Absolute Value"
(https://youtu.be/jsYB7xXxRXA, 55K views in 4 days), and asked for three things:

- a film on the recording;
- a diagnosis of why their own videos lose on CTR, retention or AVD;
- thumbnails and a title in his style.

**Status:** 480p proof v1 delivered 2026-10-31:
`/mnt/project-files/absolute_value/renders/av_preview_v1_480p.mp4` (3:40). Every QA gate passes
(`proof/QA-REPORT-v1.md`). The diagnosis, title options and thumbnails A/B/C are in
`publish/ANALYSIS.md` and `publish/av_thumb_*_v1.png`. Nothing is published. The 1080p master
waits for the owner's review.

## What the film shows

The recording's eight paragraphs, one chapter each:

1. Fold the number line: −3 lands on 3.
2. The bars measure how far, not which way.
3. y = x becomes the V of y = |x|.
4. |x − 2| = 3 by standing at 2 and walking three steps either way.
5. Three right and four up is seven steps, but five straight (Pythagoras).
6. |3 + 4i| = 5 and the circle |z| = 5.
7. The triangle inequality, with b turning about the tip of a and a live |a + b|.
8. |−3| = 3 as a ruler that ignores direction.

## Files

| Item | Where |
|---|---|
| Delivered recording (unmodified) | `public/audio/voiceover_elevenlabs_liam_v1.mp3`, also at `/mnt/project-files/absolute_value/audio/` |
| Transcript (decoded from the audio; no script came with it) and word timings | `analysis/transcript_v1.txt`, `analysis/word_timings_v1.json`, `analysis/word_timings_edit_v1.json` |
| Three pauses after the questions | `tools/edit_voice.py` (rebuilds `public/audio/narration_edit_v1.wav`, not committed) |
| Design contract | `design/VISUAL-SYSTEM.md` |
| Scenes S01–S08, chapter clock, Delta's steps | `src/` |
| Sound effects (synthesised, D-major pentatonic) | `tools/sfx.py` |
| Proof v1: QA report, tool output, contact sheet | `proof/` |
| Diagnosis, title options, thumbnails, thumbnail source, captions | `publish/` |
