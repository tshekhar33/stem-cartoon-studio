# 4D power rule: "Why ∫xⁿ dx Divides by n+1 (It's 4D Geometry)"

Long version of the owner's Short "But Why The Integration of t^2 Is t^3/3?" (82.8k views, +485 subs in 28 days).
Plan from the owner's YouTube Studio prompt chain (idea #1, package 1, opening version 1), fact-checked here.

- Script v1: `script/pr4d_script_v1.txt` (577 words, about 3:50, no stage directions). Notes doc with the
  fact-check and beat sheet: https://claude.ai/artifact/3SycK7hWxGtx88KZY7CCCL
- Thumbnails: `plan/pr4d_thumb_owner_v1.png` (owner's AI image), `plan/pr4d_thumb_A2_v1.png` (accurate redraw,
  `src/thumbs.py`, `manim -s -r 3840,2160 --disable_caching thumbs.py ThumbA2`). Font: Anton (OFL), installed to
  ~/.local/share/fonts from github.com/google/fonts.

## Maths notes
- The cube [0,t]^(n+1) splits into n+1 congruent pyramids {x_k is the biggest coordinate}. They share the tip
  (the origin corner) and the long diagonal; each rests on one of the n+1 cells at the far corner. Slicing the
  "last coordinate biggest" pyramid at height x gives an n-cube of side x, so ∫₀ᵗ xⁿ dx = t^(n+1)/(n+1).
- Cones from the centre would give 2(n+1) pieces (8 for the tesseract), so the thumbnail circle is on the corner.
- Script v1 cut the Studio outline's 1/x climax (a 0-dimensional cube has "volume" 1, not 0). The owner asked for
  Studio's own script (v2, `script/pr4d_script_v2_studio.txt`): Studio's words, only maths fixed. The recorded
  1/x paragraph says the rule needs n + 1 = 0 pieces, which is the honest version of the break.
- The picture covers whole-number powers only; the script says "for any whole number n".
- Ending: (x+dx)^4 − x^4 = 4x³dx + 6x²dx² + 4x dx³ + dx⁴ (4 slabs, 6 plates, 4 rods, 1 corner).

## Film build (480p proof v1, 2026-12-02)
- Voice: the owner's ElevenLabs recording of script v2 (voice "Dan"), `public/audio/voiceover_owner_v1.mp3`,
  194.85 s; it matches `analysis/script_as_recorded.txt` word for word (local Whisper check).
- `tools/edit_voice.py` adds 1.0 s of silence after "...four-dimensional cube?" and "...past zero?" (the two bridge
  questions), writes `public/audio/voiceover_owner_v1_edit_v1.wav` (196.85 s, gitignored) and shifts the pocketsphinx
  word timings into `analysis/word_timings_v1_edit.json`. The delivered MP3 is never modified.
- Chapters (src/chapter.py, src/scenes.py): S01Hook, S02Square, S03Cube, S04Ladder, S05Tesseract, S06Carve,
  S07General, S08OneOverX, S09Peel, plus an 8 s tail. 3D/4D drawing is a hand-rolled projection (src/geo.py):
  piece k = {x_k is the biggest coordinate}, tip at the origin corner; the tesseract is a Schlegel-style view with
  the w = 1 cell as the inner cube. Dark reference style, host Nu (src/actors.py), soft SFX (tools/sfx.py).

```
cd projects/power_rule_4d
~/.venv-manim/bin/python tools/edit_voice.py
RES=854,480 JOBS=4 tools/render_chapters.sh /tmp/p480
~/.venv-manim/bin/python tools/assemble_preview.py /tmp/p480 public/audio/voiceover_owner_v1_edit_v1.wav OUT.mp4
~/.venv-manim/bin/python tools/qa_preview.py OUT.mp4 SHEET.jpg
```
QA v1: 6145 frames = film clock, 0 freezes, 0 holds >= 2.5 s, all 8 cuts clean, -14.8 LUFS, -1.1 dBTP, 100 SFX cues.
Delivered: /mnt/project-files/power_rule_4d/renders/pr4d_preview_v1_480p.mp4 (+ contact sheet).
