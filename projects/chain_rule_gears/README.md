# The Chain Rule Is Way Weirder Than You Think

Film 3 on the Studio route (`STUDIO-PLAYBOOK.md` section 0): the owner ran the Studio prompt chain for "The Hidden
Geometry of the Chain Rule" and chose package 3, hook version 2 and its outline. **Status (20 Nov 2026): ready to
record.** The film is built after the owner's ElevenLabs recording arrives.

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
| kit (`kit.py`, `film_base.py`, `hk.py`, `board.py`, `fair.py`) and `tools/` | copied from the signed-area film for the build |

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
