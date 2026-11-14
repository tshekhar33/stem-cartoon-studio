# QA report: 480p proof v1 (2026-10-31)

Delivered: `/mnt/project-files/absolute_value/renders/av_preview_v1_480p.mp4` (3:40.30), with
`av_contact_sheet_v1.jpg` and `av_captions_en.srt`. The stream MD5s of the shared copy match the
local file (video `cfd0410b…`, audio `f1075d2f…`).

## Build (from `projects/absolute_value`)

    ~/.venv-align/bin/python tools/align_voiceover.py public/audio/voiceover_elevenlabs_liam_v1.mp3 analysis/transcript_v1.txt analysis/word_timings_v1.json
    ~/.venv-manim/bin/python tools/edit_voice.py public/audio/voiceover_elevenlabs_liam_v1.mp3 public/audio/narration_edit_v1.wav
    ~/.venv-manim/bin/python tools/edit_voice.py --timings analysis/word_timings_v1.json analysis/word_timings_edit_v1.json
    python3 tools/make_captions.py analysis/word_timings_edit_v1.json publish/av_captions_en.srt
    RES=854,480 JOBS=4 tools/render_chapters.sh OUT/media
    ~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/media public/audio/narration_edit_v1.wav OUT/proof/av_preview_v1_480p.mp4
    ~/.venv-manim/bin/python tools/qa_preview.py OUT/proof/av_preview_v1_480p.mp4 proof/contact_sheet_v1.jpg

Tool output: `render_output_v1.txt` (the full render; S03 and S05 were re-rendered after the last
two hold fixes), `assemble_output_v1.txt` and `qa_preview_output_v1.txt`.

## Narration

- The recording is used as delivered: SHA-256 `cb7d7e3e…`, 206.60 s, −25.9 LUFS.
- No script came with it. `analysis/transcript_v1.txt` was decoded from the audio (pocketsphinx
  free decode, then candidate wordings scored against the audio), and all 574 words were
  force-aligned.
- One word is uncertain: the opening "…exactly the same **size**?". The scores were close among
  "size", "sign" and "something". An acoustic comparison rules out "absolute value". The sound
  at 4.3 to 5.2 s is a hummed "Hmm" (steady 130 Hz, nasal) and is kept.
- `tools/edit_voice.py` adds three pauses at points of digital silence: 0.6 s after "…three units
  away from two?", 0.6 s after "What shape would those points make?" and 0.5 s after "…the two
  movements combined?". That gives the viewer a beat to guess. The edited track is 208.30 s.

## Gates

| Gate | Result |
|---|---|
| Frames per chapter vs the narration clock (8 chapters) | 6,609 = 6,609, every chapter exact; ok |
| CUE-OVERRUN / CHAPTER-OVERRUN in the render logs | none |
| True freezes ≥ 1 s | 0 |
| Stretches ≥ 2.5 s with only the ripples moving | 0 (first assembly: 18, then 3; each got a beat locked to its words) |
| Chapter cuts, whole frame (7 cuts) | 7/7 ok |
| Chapter cuts, busiest 8×8 block (7 cuts) | 7/7 ok (the first assembly flagged 0:13: a flash ring showed before its cue; fixed with `Film.flash`) |
| Loudness | −15.8 LUFS integrated, true peak −1.9 dBTP, LRA 3.2 LU |
| Container | H.264 854×480 30 fps, AAC 48 kHz stereo, 220.300 s |
| Stills of every chapter at 360p and in the contact sheet | checked. Fixed: the "\| − 3\|" spacing, the "Im" label under the circle, the leg label "3" over the tick labels, and a duplicate set of vectors in the triangle chapter |

## Sound effects

There are 86 cues from `tools/sfx.py`, at the 1/x master's calibrated levels (`film.FX_*`). There
is no music bed. The effects track is −40.1 LUFS, against −39.9 for the (−1)^π master the owner
approved.
