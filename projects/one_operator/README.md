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
