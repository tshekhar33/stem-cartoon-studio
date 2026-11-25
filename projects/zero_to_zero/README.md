# 0^0 long film (dark reference style, host Nu)

Narration: the owner's recording of script v2 (analysis/transcript_v2.txt), 5:23.9, kept outside git at
/mnt/project-files/zero_to_zero/audio/voiceover_owner_v2.wav (copy it to public/audio/ to build).
Word timings: analysis/word_timings_v1.json (pocketsphinx forced alignment, exact match).

    RES=854,480 JOBS=4 tools/render_chapters.sh /tmp/zz480
    ~/.venv-manim/bin/python tools/assemble_preview.py /tmp/zz480 public/audio/voiceover_owner_v2.wav OUT.mp4
    ~/.venv-manim/bin/python tools/qa_preview.py OUT.mp4 SHEET.jpg

Needs Gaegu, Cormorant Garamond and Montserrat in ~/.fonts. src/kit.py is a copy of projects/style_kit/src/kit.py.
Chapters: S01Hook S02One S03Zero S04Map S05Bend S06Count S07Series S08Close (src/scenes.py).
Look: charcoal, bloom + vignette + grain in post, hand font, colour = meaning (green 1, pink 0 / break, gold e).
Sound: dry voice, synthesised soft cues (tools/sfx.py), no music bed, -14 LUFS.
