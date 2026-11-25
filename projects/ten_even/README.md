# "Is 10 even?" film (dark reference style, Nu + Tri)

Narration: the owner's recording of script v1 (analysis/transcript_v1.txt), 3:41.8, kept outside git at
/mnt/project-files/ten_even/audio/voiceover_owner_v1.wav (copy it to public/audio/ to build).
Word timings: analysis/word_timings_v1.json (pocketsphinx forced alignment, exact match).

    RES=854,480 JOBS=4 tools/render_chapters.sh /tmp/te480
    ~/.venv-manim/bin/python tools/assemble_preview.py /tmp/te480 public/audio/voiceover_owner_v1.wav OUT.mp4
    ~/.venv-manim/bin/python tools/qa_preview.py OUT.mp4 SHEET.jpg

Needs Gaegu, Cormorant Garamond and Montserrat in ~/.fonts. src/kit.py is a copy of projects/style_kit/src/kit.py.
Chapters: S01Hook S02Pairs S03Count S04Three S05Reveal S06Bases S07Payoff (src/scenes.py); actors in src/actors.py (Actor, Machine, balls).
Look: charcoal, bloom + vignette + grain in post, hand font, colour = meaning (gold balls, green even/pairs, pink odd/leftover, copper = the three-digit civilisation).
Sound: dry voice, synthesised soft cues (tools/sfx.py), no music bed, -14 LUFS.
