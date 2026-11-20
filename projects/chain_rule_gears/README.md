# The Chain Rule Is Way Weirder Than You Think

Film 3 on the Studio route (`STUDIO-PLAYBOOK.md` section 0): the owner ran the Studio prompt chain for "The Hidden
Geometry of the Chain Rule" and chose package 3, hook version 2 and its outline. **Status (20 Nov 2026): built** on the owner's ElevenLabs
recording (Joseff Novak, "Calm and Professional", 2:56), 3:14 with the end screen. **Not published**; see
`FINAL-QA-REPORT.md`.

| File | What it is |
|---|---|
| `script_source.py` | Studio's voice-over, word for word (432 words), in 5 acts with visual cue tags |
| `research/studio_voiceover.txt` | Studio's text as pasted, for the word-for-word check |
| `research/STUDIO-AI-REVIEW.md` | what changed off the voice, the lines to query with their smallest fixes, the gates |
| `audio/ELEVENLABS-SCRIPT.md` | the recording script (Eleven v3, voice Joseff Novak), five blocks |
| `gears.py` | the gear train, the elliptical pair and the two-path differential behind every number |
| `tools/verify_math.py` | 35 checks on every number on screen and on the covers, plus NOTE lines for the voice |
| `design/STORYBOARD.md` | Studio's beats with planned times and Pip's job in each |
| `covers.py` | covers A and B → `renders/chain_rule_gears_v1/covers/` |
| `PACKAGING.md` | title, covers, planned chapters |
| `works.py` | the Gear Works kit: meshing spur gears, elliptical gears, rulers, the rubber sheet, the differential, the curling grid |
| `film.py`, `sh_hook.py`, `sh_linear.py`, `sh_gearbox.py`, `sh_climax.py`, `sh_close.py` | the film and its five shots |
| `audio/` | alignment (`timing.forced.json`), the payoff silences (`pause_edits.json`), measured `timing.json`; the MP3 and WAVs are git-ignored |
| `captions.srt` | 52 cues from the measured word times; du/dx shown as written |
| kit (`kit.py`, `film_base.py`, `hk.py`, `board.py`, `fair.py`) and `tools/` | shared with the signed-area film |

## Commands

```
python3 projects/chain_rule_gears/tools/build_script.py         # planned timing, script_timing.md
python3 projects/chain_rule_gears/tools/verify_math.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/chain_rule_gears/audio/timing.planned.json
python3 courses/calculus_visual_intuition/tools/structure_lint.py projects/chain_rule_gears/audio/timing.planned.json
python3 projects/chain_rule_gears/tools/export_elevenlabs.py
python3 projects/chain_rule_gears/tools/check_elevenlabs.py
PYTHONPATH=src .venv/bin/python projects/chain_rule_gears/covers.py
```
