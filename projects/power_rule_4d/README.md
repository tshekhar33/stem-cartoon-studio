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

## Master v1 (1080p, 2026-12-03), after the owner's proof v1 notes
Owner on proof v1: "the hook visuals are very static, first 30 second must be fully engaging ... use solid colors
in tesseract", then "fix this and render HQ". Changes:
- Solid bodies everywhere (src/geo.py `solid`): convex hull in camera space, back faces culled, flat shading from
  one light, edges of visible faces in a lighter tint. Separate bodies are ordered by a separating face plane
  (`_before`, `stack`), not by centroid depth (centroids drew the inner cube over the top frustum).
- Tesseract: base cells are drawn solid (they never overlap in the Schlegel view), rays to the tip, cyan wire on
  top (`T4.assembled`). New 4D camera YAW4, PITCH4 = 0.25, 0.45 so all four colours show at once.
- Hook (S01) moves the whole time: four pieces drop and spin in a parade, "=" signs, "4 PIECES" slam, pieces morph
  into their slots (`T4.piece_pts(k, morph)` swaps coordinate k with w so the parade pieces look identical), "= 1/4",
  rotating ring on the shared tip; rule written with a link arrow, textbook drops and is stamped MEMORIZE IT, a
  blade knocks it away, pieces fly out and back, x → 2, x² → 3, x³ → 4, then n+1 collapses and 1/x ? slams in.
- 3D cube pieces are solid too (`solid_pyr3`), with a far-corner view that shows all three colours.

```
RES=1920,1080 JOBS=4 tools/render_chapters.sh /tmp/p1080
~/.venv-manim/bin/python tools/assemble_preview.py /tmp/p1080 public/audio/voiceover_owner_v1_edit_v1.wav RAW.mp4
python3 tools/make_captions.py analysis/word_timings_v1_edit.json pr4d_captions_en.srt
```
