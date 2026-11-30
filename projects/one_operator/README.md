# One operator (e^x − ln y): "Your Calculator Only Needs Two Buttons"

Built from the owner's own recording (no script text supplied). Dark reference style, the Nu stick host runs
a docked 36-key calculator (the paper's Table 1) and unlocks keys level by level.

Source paper: A. Odrzywołek, "All elementary functions from a single operator", arXiv:2603.21852 (2026).

## Audio
- `public/audio/voiceover_owner_v1.wav`: the delivered recording (gitignored; copy in
  /mnt/project-files/one_operator/audio/).
- `tools/edit_voice.py` builds `voiceover_owner_v1_edit_v1.wav`: cuts the read-aloud stage direction
  "Pause for five seconds." (13.22–15.24 s) and pads 3.0 s after "Take three seconds." (orig 107.20 s).
- Transcript: `analysis/transcript_v1.txt` (local Whisper small.en via sherpa-onnx, hand-checked);
  word timings `analysis/word_timings_v1.json` (pocketsphinx forced alignment, tools/align_voiceover.py).

## Renders
- 480p proof v1 (2026-11-29): `eml_preview_v1_480p.mp4`, opened on the owner's first thumbnail.
- 1080p master v1 (2026-11-30): `eml_master_v1_1080p.mp4`. The hook now opens on the owner's yellow
  "2-BUTTON CALCULATOR" thumbnail (two ? keys); at "Thirty-four keys deleted" the 34 keys launch in a staggered
  burst (speed lines, debris, shake) while the LCD counts 36 → 2, then the ? keys flip to 1 and e^x − ln y.
  QA: 8471 frames exact, 0 freezes, 0 still stretches, all 8 cuts clean, -13.7 LUFS, true peak -1.4 dBFS.
  Assembled at crf 16 (563 MB) and re-encoded at crf 21 slow for delivery.
  Three cue landings are 0.07 to 0.13 s late (18.08 s, 70.99 s, 138.47 s): under 4 frames, left as they are.
- Captions: `publish/eml_captions_en.srt` (79 cues, on the edited voice).
- The hook title uses Montserrat Black (OFL), installed to ~/.local/share/fonts; Manim name "Montserrat", weight HEAVY.

## Sound
130 soft cues. Recorded CC0 samples from Kenney "Interface Sounds" in `public/sfx/kenney/` (see SOURCE.md,
LICENSE.txt) mixed with the synthesised kinds; levels in `tools/sfx.py` LEVEL.

## Build (run in this folder)
```
RES=854,480 JOBS=4 tools/render_chapters.sh /tmp/e480
~/.venv-manim/bin/python tools/assemble_preview.py /tmp/e480 public/audio/voiceover_owner_v1_edit_v1.wav OUT.mp4
~/.venv-manim/bin/python tools/qa_preview.py OUT.mp4 SHEET.jpg
~/.venv-manim/bin/manim -s -r 3840,2160 --disable_caching src/thumbs.py ThumbB     # thumbnail B
```
Cue phrases are checked against the word timings: a phrase said twice in one chapter needs `after=`.

## Fact notes (narration vs screen)
- "seventeen operators": the paper's count is 17 symbols in the shortest form found; the screen says so.
- "standard floats trap log of zero": Python raises; C and NumPy return −inf (which EML relies on). Screen says so.
- "divide out minus i": the screen shows iπ ÷ i = π (the principal log gives ln(−1) = iπ).
- "hidden physics equations": the paper's tests recover exact formulas from data with trees up to depth 4.
- Ternary T(x,y,z) = e^x/ln x · ln z/e^y with T(x,x,x) = 1 is shown as a candidate, not proven.
