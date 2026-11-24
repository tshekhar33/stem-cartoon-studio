# Dark-style test (absolute-value film, 0:00–0:32)

A 32 s test of the reference "dark chalk" style from /mnt/project-files/style_study/STYLE_GUIDE.md,
applied to chapters S01Hook + S02Fold of projects/absolute_value with the owner's original Liam narration.

Changes from projects/absolute_value (only these):
- src/theme.py: charcoal #08080B, palette re-tuned to glow on black, the handwritten font Gaegu for
  labels and maths (`tex()` builds hand-font Text parts instead of MathTex; plain parts only).
- src/chapter.py: no ambient ripple layer (build then rest); only bell, chime and whoosh SFX.
- src/scenes_a.py: formulas write on; S02 would end on an empty canvas.
- tools/assemble_dark_test.py: bloom + vignette in post (in RGB: blending YUV planes tints the frame
  purple), a 0.45 s fade to the empty canvas and a 0.8 s rest, dry voice, -14 LUFS.

    RES=1920,1080 JOBS=2 tools/render_chapters.sh /tmp/dk1080 S01Hook S02Fold
    ~/.venv-manim/bin/python tools/assemble_dark_test.py /tmp/dk1080 public/audio/voiceover_elevenlabs_liam_v1.mp3 OUT.mp4

Needs Gaegu installed (fonts.googleapis.com → ~/.fonts). Outputs: /mnt/project-files/style_study/dark_test/.
