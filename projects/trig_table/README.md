# Why sin 30° = ½: The Whole Trig Table From One Circle

Plan stage, 2026-10-25. The owner picked this topic by decision card ("WHY ½? trig table") after
rejecting four other ideas that day. Owner-facing plan (Claude Doc):
https://claude.ai/artifact/3KgZh8E4xTRTP9r14ioXDH

**Status:** plan, thumbnail mocks and script v1 delivered 2026-10-25. Waiting for the owner's
approval and a Liam recording of script v1.

## Decisions

- Topic evidence: the owner's vidIQ exam-season paste of 24 Oct ("trigonometry class 10",
  262,607 searches a month, 80.6% India; "how to learn trigonometry table" +80.48%) and YouTube
  suggestions on 25 Oct ("why sin 30 is 1/2").
- Picture: a circle with diameter AB = 1 and P on it, angle PAB = θ. Thales gives AP = cos θ and
  PB = sin θ. Dropping P to F on AB splits the diameter into AF = cos²θ and FB = sin²θ. The
  quarter marks AF = 1, ¾, ½, ¼, 0 are exactly θ = 0°, 30°, 45°, 60°, 90°, so the whole table is
  four equal parts of one line. tan²θ = FB / AF.
- Why ½: angle PAB = 30° makes the central angle POB = 60°, so triangle POB is equilateral and
  PB = radius = ½ (a hexagon's side equals its radius).
- Board payoff: NCERT Ex 8.2 Q1(v) = 67/12 with no square roots. Ending: the hexagon of ½ chords
  gives π > 3, then Archimedes' 96-gon (3.14103; 3 10/71 < π < 3 1/7).
- Thumbnail: the owner's "WHY ___?" structure. Mock A ("WHY ½?") recommended because it reads at
  168 px; mock B ("WHY sin 30° = ½?") for Test & Compare.

## Files

| Item | Where |
|---|---|
| Script v1 (4,915 characters, 18 paragraphs, about 5:21 at 15.3 chars/s) | `script_v1.txt`, copied to `/mnt/project-files/trig_table/script/trig_table_script_v1.txt` |
| Thumbnail mocks A and B, transparent layers, feed check | `plan/thumb_mock.py`, `plan/export_mock.py`; exported to `/mnt/project-files/trig_table/plan/tt_thumb_*_v1*.png` |

Render the mocks:

    cd projects/trig_table/plan
    ~/.venv-manim/bin/manim -s -r 2560,1440 --disable_caching --media_dir /tmp/tt_thumbs thumb_mock.py MockA MockB
    ~/.venv-manim/bin/manim -s -t -r 2560,1440 --disable_caching --media_dir /tmp/tt_thumbs thumb_mock.py LayerA LayerB
    ~/.venv-manim/bin/python export_mock.py /tmp/tt_thumbs /mnt/project-files/trig_table/plan
