# The Calculus Secret That Drains Your Area

The second film planned before recording from the owner's Studio prompt chain (16 Nov 2026): idea 5 ("What
Happens When Area Goes Negative?"), package 1, hook option 2 and its outline. **The voice-over is Studio's script
word for word, as the owner chose it**; the lines Claude would query are listed in `research/STUDIO-AI-REVIEW.md` for
the owner to decide. It answers a viewer's question on the channel's biggest video: what if the tank drains?

**Status:** script, recording script, storyboard, maths check and covers are ready. **Waiting for the owner's
ElevenLabs recording** (`audio/ELEVENLABS-SCRIPT.md`). Nothing is rendered or published.

| File | What it is |
|---|---|
| `script_source.py` | Studio's script: 6 acts, 42 sentences, 613 words, `[[cue]]` tags for every visual |
| `audio/ELEVENLABS-SCRIPT.md` | What to paste into ElevenLabs |
| `audio/timing.planned.json`, `script_timing.md`, `captions.planned.srt` | Planned timing: 4:13 of voice, 4:28 with the end screen |
| `curve.py` | The film's one curve: a hill of area 3, a valley of area 5 (Studio's numbers), joined smoothly |
| `design/STORYBOARD.md` | Studio's outline beats with planned times and Pip's job in each |
| `research/STUDIO-AI-REVIEW.md` | What changed (only off the voice-over) and the lines to query |
| `tools/verify_math.py` | 23 checks of every number in the script and covers |
| `covers.py`, `PACKAGING.md` | Covers A and B on the exact curve (+3 and −5); title, description, pinned comment, end screen |

## Gates (planned timing, Studio's text)

| Gate | Result |
|---|---|
| `tools/verify_math.py` | 23 / 23 pass |
| `hook_lint.py` | **FAIL** B8 ("simple" at 0:53); **WARN** A3 (no "by the end" promise by 0:45). PASS A1, A2, B1. |
| `structure_lint.py` | **WARN** S3: 146 words a minute (target 130–140). PASS S1, S2, S4, S7. |
| `tools/check_elevenlabs.py` | PASS: the six blocks speak exactly the script's words |
| `title_lint.py` | A: WARN (repeats "area"); B: PASS |

## Commands

```
python3 projects/signed_area/tools/verify_math.py
python3 projects/signed_area/tools/build_script.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/signed_area/audio/timing.planned.json
python3 courses/calculus_visual_intuition/tools/structure_lint.py projects/signed_area/audio/timing.planned.json
python3 projects/signed_area/tools/export_elevenlabs.py && python3 projects/signed_area/tools/check_elevenlabs.py
PYTHONPATH=src .venv/bin/python projects/signed_area/covers.py
```
