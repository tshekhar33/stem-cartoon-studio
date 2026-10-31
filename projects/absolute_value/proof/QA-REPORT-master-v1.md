# QA report: 1080p master v1 (2026-10-31)

The owner approved proof v1 on 2026-10-31 at 12:47 UTC ("render it in HQ"). The master is the
proof at 1920×1080, built from the same source (commit 3444ee5) and the same edited voice. The
opening word "size" was not confirmed or corrected, so the narration is unchanged.

Delivered to `/mnt/project-files/absolute_value/renders/`:

- `av_master_v1_1080p.mp4` (3:40.30). The shared copy's stream MD5s match the local file: video
  `b91f1260…`, audio `f1075d2f…`. The audio stream is bit-identical to the approved proof's.
- `av_captions_en.srt` (67 cues), identical to `publish/av_captions_en.srt` (already delivered
  with the proof).
- `av_contact_sheet_master_v1.jpg`.

## Build (from `projects/absolute_value`)

    RES=1920,1080 JOBS=4 tools/render_chapters.sh OUT/master_media
    ~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/master_media public/audio/narration_edit_v1.wav OUT/master/av_master_v1_1080p.mp4
    ~/.venv-manim/bin/python tools/qa_preview.py OUT/master/av_master_v1_1080p.mp4 proof/contact_sheet_master_v1.jpg

`public/audio/narration_edit_v1.wav` is rebuilt as in `QA-REPORT-v1.md`. Tool output:
`render_output_master_v1.txt`, `assemble_output_master_v1.txt` and `qa_output_master_v1.txt`.
The 8 chapters rendered in 38 to 80 s each, 4 at a time.

## Gates

| Gate | Result |
|---|---|
| Frames per chapter vs the narration clock (8 chapters) | 6,609 = 6,609, every chapter exact; ok |
| CUE-OVERRUN / CHAPTER-OVERRUN / errors in the render logs | none |
| True freezes ≥ 1 s | 0 |
| Stretches ≥ 2.5 s with only the ripples moving | 0 |
| Chapter cuts, whole frame (7 cuts) | 7/7 ok |
| Chapter cuts, busiest 8×8 block at full size (7 cuts) | 7/7 ok |
| Loudness | −15.8 LUFS integrated, true peak −1.9 dBTP, LRA 3.2 LU |
| Sound effects | 86 cues, effects track −40.2 LUFS |
| Container | H.264 1920×1080 30 fps, AAC 48 kHz stereo, 220.300 s |
| Contact sheet (28 stills) | checked; matches the approved proof frame for frame |

Nothing is published.
