# The Whole Trig Table From One Line (Why sin 30° = ½)

Production, 2026-10-25. The owner picked this topic by decision card ("WHY ½? trig table") after
rejecting four other ideas that day. Owner-facing plan (Claude Doc):
https://claude.ai/artifact/3KgZh8E4xTRTP9r14ioXDH

**Status:** the owner recorded script v2 with the ElevenLabs voice "Puja" (uploaded 2026-10-25,
10:05 UTC) and asked for the radians style, smooth motion and soft, pleasing sound effects. 480p
proof v1 delivered and approved the same day ("good go ahead with hq render"). 1080p master v1,
captions and real chapter times delivered on 2026-10-25:
`/mnt/project-files/trig_table/renders/tt_master_v1_1080p.mp4` (5:43) and `tt_captions_en.srt`.
Every QA gate passes (`proof/QA-REPORT-v1.md`, `proof/QA-REPORT-master-v1.md`). Not published.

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
  168 px; mock B ("WHY sin 30° = ½?") and mock C (vidIQ's dark "TRIG TABLE / ONE LINE" concept,
  drawn from the opening frame, no face) for Test & Compare.
- vidIQ review (25 Oct), taken into v2: payoff named in the first sentence, a memorisation "enemy"
  line, the finger trick planted at 0:13 and paid at 2:32, the hexagon loop named ("comes back to
  trap pi"), and the NCERT question framed as saving marks. Not taken: a recap-and-question ending
  (signals the end; moved to the pinned comment), "unit circle explained" in the voiceover (the
  circle has diameter 1), padding to 6 minutes, a sine wave on the thumbnail, a cream thumbnail,
  and a Short cut.
- Title: "The Whole Trig Table From One Line (Why sin 30° = ½)". vidIQ's #1 ("You Can Rebuild the
  Entire Trig Table From One Line") copies "You Can Rebuild All of Trig From This One Circle"
  (27 Sep, 3,657 views on 25 Oct), which vidIQ wrongly called a winner. The real long-form winner
  is "This Visualization Makes Calculus Click 😱" (18 Jul, 245,721 views).

## Files

| Item | Where |
|---|---|
| Script v1 (4,915 characters, 18 paragraphs, about 5:21 at 15.3 chars/s) | `script_v1.txt`, copied to `/mnt/project-files/trig_table/script/trig_table_script_v1.txt` |
| Script v2 (4,944 characters, 18 paragraphs, about 5:23), the one to record | `script_v2.txt`, copied to `/mnt/project-files/trig_table/script/trig_table_script_v2.txt` |
| Upload package (title, description, chapters, tags, pinned comment, cards) | `publish/PACKAGING.md`, copied to `/mnt/project-files/trig_table/publish/PACKAGING.md` |
| Thumbnail mocks A, B and C, transparent layers, feed checks v1 (A, B) and v2 (A, B, C) | `plan/thumb_mock.py`, `plan/export_mock.py`; exported to `/mnt/project-files/trig_table/plan/tt_thumb_*_v1*.png` |

Render the mocks:

    cd projects/trig_table/plan
    ~/.venv-manim/bin/manim -s -r 2560,1440 --disable_caching --media_dir /tmp/tt_thumbs thumb_mock.py MockA MockB MockC
    ~/.venv-manim/bin/manim -s -t -r 2560,1440 --disable_caching --media_dir /tmp/tt_thumbs thumb_mock.py LayerA LayerB LayerC
    ~/.venv-manim/bin/python export_mock.py /tmp/tt_thumbs /mnt/project-files/trig_table/plan C tt_thumb_feed_check_v2.png

The export never overwrites a file that already exists.

## Production

| Item | Where |
|---|---|
| Delivered recording (unmodified) | `public/audio/voiceover_elevenlabs_puja_v1.mp3`, also at `/mnt/project-files/trig_table/audio/` |
| Word timings (pocketsphinx), raw and with the added pauses | `analysis/voiceover_raw_word_timings.json`, `analysis/voiceover_v1_word_timings.json` |
| Design contract: frame, rig, colour code, motion and sound rules | `design/VISUAL-SYSTEM.md` |
| Scenes S01–S18, rig, docked table, chapter clock | `src/` |
| Sound effects (synthesised, placed from the scenes' cue logs) | `tools/sfx.py` |
| Proof v1 and master v1: QA reports, tool output, contact sheets | `proof/` |
| Captions (118 cues) and the upload package | `publish/tt_captions_en.srt`, `publish/PACKAGING.md` |

Build the proof (from this folder):

    ~/.venv-align/bin/python tools/align_voiceover.py public/audio/voiceover_elevenlabs_puja_v1.mp3 script_v2.txt analysis/voiceover_raw_word_timings.json
    python3 tools/insert_pauses.py public/audio/voiceover_elevenlabs_puja_v1.mp3 public/audio/voiceover_elevenlabs_puja_v1_paused.wav
    python3 tools/insert_pauses.py --timings analysis/voiceover_raw_word_timings.json analysis/voiceover_v1_word_timings.json
    RES=854,480 JOBS=4 tools/render_chapters.sh OUT/media
    ~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/media public/audio/voiceover_elevenlabs_puja_v1_paused.wav OUT/proof/tt_preview_v1_480p.mp4
    ~/.venv-manim/bin/python tools/qa_preview.py OUT/proof/tt_preview_v1_480p.mp4 OUT/proof/contact_sheet_v1.jpg

For the master, use `RES=1920,1080`, `OUT/master_media` and `OUT/master/tt_master_v1_1080p.mp4`
(see `proof/QA-REPORT-master-v1.md`). Render outputs (`OUT/`, `*.mp4`) and the paused WAV are not
committed.
