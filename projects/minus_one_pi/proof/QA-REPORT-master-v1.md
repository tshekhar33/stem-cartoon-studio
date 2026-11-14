# QA report: 1080p master v1 (2026-10-26)

The owner approved proof v1 on 2026-10-26 at 15:15 UTC ("yeah good render it in hq"). The master
is the proof at 1920×1080, built from the same source (commit b41048d) and the same edited voice:
the wrong-maths line is cut, and the call to action is kept.

Delivered to `/mnt/project-files/minus_one_pi/renders/`:

- `mop_master_v1_1080p.mp4` (3:07.93). The shared copy's stream MD5s match the local file: video
  `9e1cb767…`, audio `42337212…`.
- `mop_captions_en.srt` (47 cues), identical to `publish/mop_captions_en.srt`.
- `mop_contact_sheet_master_v1.jpg`.

## Build (from `projects/minus_one_pi`)

    RES=1920,1080 JOBS=4 tools/render_chapters.sh OUT/master_media
    ~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/master_media public/audio/narration_edit_v1.wav OUT/master/mop_master_v1_1080p.mp4
    ~/.venv-manim/bin/python tools/qa_preview.py OUT/master/mop_master_v1_1080p.mp4 proof/contact_sheet_master_v1.jpg

`public/audio/narration_edit_v1.wav` is rebuilt as in `QA-REPORT-v1.md`. Tool output:
`render_output_master_v1.txt`, `assemble_output_master_v1.txt` and `qa_output_master_v1.txt`.

## Gates

| Gate | Result |
|---|---|
| Frames per chapter vs the narration clock (9 chapters) | 5,638 = 5,638, every chapter exact; ok |
| CUE-OVERRUN / CHAPTER-OVERRUN in the render logs | none |
| True freezes ≥ 1 s | 0 |
| Stretches ≥ 2.5 s with only the ripples moving | 0 |
| Chapter cuts, whole frame and busiest 8×8 block (8 cuts each) | 16/16 ok |
| Loudness | −15.8 LUFS integrated, true peak −2.0 dBTP, LRA 3.7 LU |
| Container | H.264 1920×1080 30 fps, AAC 48 kHz stereo, 187.933 s |
| Contact sheet vs the approved proof | same frames, no new overlap |

The audio stream is bit-identical to the approved proof's, with the same 72 effect cues and the
same mix gain.

Not published. A title is set, but no packaging (description, chapters, tags) and no final
thumbnail have been made.
