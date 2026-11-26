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
