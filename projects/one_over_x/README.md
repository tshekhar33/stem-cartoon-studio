# Why the Integral of 1/x Is ln x (re-upload of "Why Does Calculus Break on an Area That Clearly Exists")

Rework, 2026-10-25. The owner's live video (3:50) held viewers well (AVD 1:55, 50.0%; 69% at
0:30) but failed on click-through. They asked for significant changes so they can re-upload it
and make the current upload private or unlisted, without losing retention, with a black theme.

Diagnosis, title options, thumbnails, chapters and the upload checklist:
`/mnt/project-files/one_over_x/ANALYSIS.md` (owner-facing).

**Status:** the owner rejected proof v1 (overlaps, a figure in the hook, loud music and effects).
480p proof v2 (2026-10-25) rebuilt it in the radians film's grammar with the music bed turned
down; the owner then found the effects had vanished and asked for soft, relevant ones in HQ.
**1080p master v1 delivered 2026-10-25:**
`/mnt/project-files/one_over_x/renders/ox_master_v1_1080p.mp4` (3:45) with 88 soft effects, plus
captions `ox_captions_en.srt`. Every QA gate passes (`proof/QA-REPORT-master-v1.md`). Not
published. Proofs v1 and v2 are kept (`proof/QA-REPORT-v1.md`, `proof/QA-REPORT-v2.md`).

## Decisions

- **Same narration.** It is the part that held viewers. No script was supplied and the voice has a
  music bed mixed under it, so the words cannot be re-edited or given pauses. The transcript was
  rebuilt by decoding the audio and scoring candidate phrasings (`analysis/transcript_v1.txt`).
- **Sign-off cut.** The retention graph falls from about 38% to about 15% at 3:34, where the old
  video says "Neutron and Numbers. Making the complex simple." and shows the logo. The new
  soundtrack keeps the voice to 212.79 s, resumes the music at 216.98 s with a 0.4 s equal-power
  crossfade and runs the music tail to 225.07 s for the end screen (`tools/make_soundtrack.py`).
- **New picture, black.** Twelve narration-locked chapters on a pure black frame with one plot
  shared by every chapter, one colour per idea and motion on every sentence
  (`design/VISUAL-SYSTEM.md`). Since v2 the hook is text only, the lane holds one anchor and at
  most three rows, and there are no boxes, chips or stickers.
- **Soft synthesised sound effects** from the trig-table film, mixed under the original voice and
  music: 116 cues in v1 (too loud), 12 in v2 (inaudible), 88 in the master, each kind set between
  the two and pitched to the bed's key.
- **Quieter music (v2).** `tools/reduce_music.py` turns the bed down inside the original track:
  pauses are about 8.6 dB quieter and the voice is unchanged. A clean voice file from the owner
  would allow the bed to be replaced or removed outright.

## Files

| Item | Where |
|---|---|
| The live upload (unmodified source) | `/mnt/project-files/one_over_x/source/original_upload.mp4` |
| Its audio track (stream copy, voice + music) | `public/audio/original_mix.m4a` |
| Transcript and word timings (pocketsphinx forced alignment) | `analysis/transcript_v1.txt`, `analysis/word_timings_v1.json` |
| Design contract | `design/VISUAL-SYSTEM.md` |
| Theme, plot, chapter clock, scenes S01–S12 | `src/` |
| Thumbnail mocks A, B, C and the feed check | `plan/thumb_mock.py`, `plan/export_mock.py`; exported to `/mnt/project-files/one_over_x/plan/` |
| Proofs v1 and v2: QA reports, tool output, contact sheets | `proof/` |

## Build the proof (from this folder)

    ~/.venv-align/bin/python tools/align_voiceover.py public/audio/original_mix.m4a analysis/transcript_v1.txt analysis/word_timings_v1.json
    ~/.venv-manim/bin/python tools/reduce_music.py public/audio/original_mix.m4a public/audio/mix_reduced_v2.wav
    ~/.venv-manim/bin/python tools/make_soundtrack.py public/audio/mix_reduced_v2.wav public/audio/narration_cut_v2.wav --tail public/audio/original_mix.m4a --tail-db -12
    RES=854,480 JOBS=6 tools/render_chapters.sh OUT/media_v2
    ~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/media_v2 public/audio/narration_cut_v2.wav OUT/proof/ox_preview_v2_480p.mp4
    ~/.venv-manim/bin/python tools/qa_preview.py OUT/proof/ox_preview_v2_480p.mp4 OUT/proof/contact_sheet_v2.jpg

For the master, use `RES=1920,1080`, `OUT/master_media` and `OUT/master/ox_master_v1_1080p.mp4`;
captions: `tools/make_captions.py` on the word timings cut at `VOICE_CUT` (see
`proof/QA-REPORT-master-v1.md`), written to `publish/ox_captions_en.srt`.
Render outputs (`OUT/`, `*.mp4`) and the derived soundtrack WAVs are not committed. Proof v1 was
built from the v1 scenes (commit 683ea85) with `make_soundtrack.py` on `original_mix.m4a`
directly.
