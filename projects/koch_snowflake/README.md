# Koch snowflake film ("This Shape Has an Infinite Perimeter but Finite Area")

- `analysis/verify_math.py`: builds the real Koch polygon (rounds 0-7) and checks every number the script says
  (perimeter x4/3, area series 1/3, 4/27, 16/243 -> 8/5, hexagon bound = 2 triangles, 1 cm perimeter milestones).
- `script/koch_script_v1.txt`: narration to record (owner's hook kept word for word); `koch_script_v1_notes.md`: fact table.
- `publish/thumb/`: thumbnail on the owner's template layout.
  - `hand_matte.py TEMPLATE.png hand.png`: cuts only the pinching hand out of the template (no face, torso or logos).
  - `compose.py hand.png out.png`: draws backdrop, board, chalk lettering (Cabin Sketch Bold, Google Fonts), snowflakes.
  - `export.py OUT NAME=PNG=DUR ...`: feed-size check.
  - Needs `pip install opencv-python-headless` and `~/.fonts/CabinSketch.ttf`.

Delivered files live in `/mnt/project-files/koch_snowflake/` (plan/ thumbnails, script/).

## Film (dark reference style, Nu does every step)

The owner's recording (`Generated Audio November 27 2026 - 2_24AM.wav`, 340.31 s, 24 kHz mono) is kept as delivered at
`/mnt/project-files/koch_snowflake/audio/voiceover_owner_v1.wav`; copy it to `public/audio/voiceover_owner_v1.wav`
(git-ignored) before building. It follows `script/koch_script_v1.txt` word for word.

- `analysis/word_timings_v1.json`: pocketsphinx forced alignment (`tools/align_voiceover.py`, extra pronunciations for
  Koch, Helge, Mandelbrot, crinkled ...). `src/timeline.py` reads it; every cue in `src/scenes.py` is a spoken word.
- `src/scenes.py`: seven chapters cut at sentence gaps (`src/chapter.py`): S01Hook, S02Build, S03Border, S04Inside,
  S05Count, S06Why, S07Wall. Colour = meaning: gold border, teal inside, green finite/exact, pink the wrong guess.
- `src/koch.py`: exact Koch geometry (each edge a -> b becomes a, p, tip, q; flat-tip morph for growing spikes) and
  drawn glyphs the hand font lacks (infinity, times, divide, triangle, arrow).
- `src/actors.py`: Nu (`Actor.to/walk/jump/hop/hand`; `walk` and `jump` take `extra=` animations).
- Numbers on screen: 1 cm triangle -> about 53 cm after 10 rounds, > 1 km after 37, > 40,075 km after 74; edge at
  round 20 = 0.000000003 mm vs an atom about 0.0000001 mm; area 1 + 1/3 + 4/27 + 16/243 ... = 1.6; 80 % of the
  hexagon; 96.7 % after 3 rounds; dimension log 4 / log 3 = 1.2619; coastline drawn by midpoint displacement
  (seed 11), measured with dividers: 5 x 120 km = 600 km vs 50 x 20 km = 1,000 km.

Build the 480p proof (about 2 min with 4 jobs):

    RES=854,480 JOBS=4 tools/render_chapters.sh /tmp/k480
    grep -hE "CUE-OVERRUN|CHAPTER" /tmp/k480/*.log | sort -u          # must show only CHAPTER-FRAMES lines
    ~/.venv-manim/bin/python tools/assemble_preview.py /tmp/k480 public/audio/voiceover_owner_v1.wav OUT.mp4
    ~/.venv-manim/bin/python tools/qa_preview.py OUT.mp4 SHEET.jpg
    ~/.venv-manim/bin/python tools/stills.py /tmp/k480 STILLS.png 100.6 214.2 ...   # stills at film times

Proof v1 (2026-11-26): `/mnt/project-files/koch_snowflake/renders/koch_preview_v1_480p.mp4` (5:48, 375 soft SFX,
-14.6 LUFS, peak -1.3 dBFS, no freezes, no still stretches >= 2.5 s, all 6 chapter cuts ok).

1080p master v1 (2026-11-27, owner approved the proof): `RES=1920,1080 JOBS=4 tools/render_chapters.sh /tmp/k1080`
(about 90 s per chapter), the same `assemble_preview.py` (crf 16, 688 MB because of the grain), then
`ffmpeg -i IN -map 0:v -map 0:a -c:v libx264 -crf 21 -preset slow -pix_fmt yuv420p -r 30 -c:a copy -movflags +faststart OUT`
-> `/mnt/project-files/koch_snowflake/renders/koch_master_v1_1080p.mp4` (86 MB, 10,449 frames, -14.6 LUFS, peak
-1.3 dBFS, QA clean). Captions: `python3 tools/make_captions.py analysis/word_timings_v1.json OUT.srt`, then put the
script's em dash back in cue 3 ("What grows faster — the") -> `publish/koch_captions_en.srt` (116 cues).
