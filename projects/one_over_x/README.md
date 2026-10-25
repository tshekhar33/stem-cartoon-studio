# Why the Integral of 1/x Is ln x (re-upload of "Why Does Calculus Break on an Area That Clearly Exists")

Rework, 2026-10-25. The owner's live video (3:50) held viewers well (AVD 1:55, 50.0%; 69% at
0:30) but failed on click-through. They asked for significant changes so they can re-upload it
and make the current upload private or unlisted, without losing retention, with a black theme.

Diagnosis, title options, thumbnails, chapters and the upload checklist:
`/mnt/project-files/one_over_x/ANALYSIS.md` (owner-facing).

**Status:** 480p proof v1 delivered 2026-10-25:
`/mnt/project-files/one_over_x/renders/ox_preview_v1_480p.mp4` (3:45). Every QA gate passes
(`proof/QA-REPORT-v1.md`). Waiting on the owner's review before the 1080p master. Not published.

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
  (`design/VISUAL-SYSTEM.md`). Frame 0 is the thumbnail's picture: the curve, the area from 1 to
  2 marked "?", and the power-rule card.
- **Soft synthesised sound effects** from the trig-table film, mixed under the original voice and
  music.

## Files

| Item | Where |
|---|---|
| The live upload (unmodified source) | `/mnt/project-files/one_over_x/source/original_upload.mp4` |
| Its audio track (stream copy, voice + music) | `public/audio/original_mix.m4a` |
| Transcript and word timings (pocketsphinx forced alignment) | `analysis/transcript_v1.txt`, `analysis/word_timings_v1.json` |
| Design contract | `design/VISUAL-SYSTEM.md` |
| Theme, plot, chapter clock, scenes S01–S12 | `src/` |
| Thumbnail mocks A, B, C and the feed check | `plan/thumb_mock.py`, `plan/export_mock.py`; exported to `/mnt/project-files/one_over_x/plan/` |
| Proof v1: QA report, tool output, contact sheet | `proof/` |

## Build the proof (from this folder)

    ~/.venv-align/bin/python tools/align_voiceover.py public/audio/original_mix.m4a analysis/transcript_v1.txt analysis/word_timings_v1.json
    ~/.venv-manim/bin/python tools/make_soundtrack.py public/audio/original_mix.m4a public/audio/narration_cut_v1.wav
    RES=854,480 JOBS=4 tools/render_chapters.sh OUT/media
    ~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/media public/audio/narration_cut_v1.wav OUT/proof/ox_preview_v1_480p.mp4
    ~/.venv-manim/bin/python tools/qa_preview.py OUT/proof/ox_preview_v1_480p.mp4 OUT/proof/contact_sheet_v1.jpg

For the master, use `RES=1920,1080`, `OUT/master_media` and `OUT/master/ox_master_v1_1080p.mp4`.
Render outputs (`OUT/`, `*.mp4`) and the derived soundtrack WAV are not committed.
