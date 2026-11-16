# The Calculus Secret That Drains Your Area

The second film planned before recording from the owner's Studio prompt chain (16 Nov 2026): idea 5 ("What
Happens When Area Goes Negative?"), package 1, hook option 2, the outline, reviewed and corrected
(`research/STUDIO-AI-REVIEW.md`). It answers a viewer's question on the channel's biggest video: what if the tank
drains?

**Status:** script, recording script, storyboard, maths check and covers are ready. **Waiting for the owner's
ElevenLabs recording** (`audio/ELEVENLABS-SCRIPT.md`). Nothing is rendered or published.

| File | What it is |
|---|---|
| `script_source.py` | 6 acts, 31 sentences, 469 words, `[[cue]]` tags for every visual |
| `audio/ELEVENLABS-SCRIPT.md` | What to paste into ElevenLabs |
| `audio/timing.planned.json`, `script_timing.md`, `captions.planned.srt` | Planned timing: 3:09 of voice, 3:24 with the end screen |
| `curve.py` | The film's one curve: a hump of area 5, a dip of area 8, joined smoothly |
| `design/STORYBOARD.md` | Every beat: screen, Pip's job, interrupt, sound |
| `research/STUDIO-AI-REVIEW.md` | What was kept from Studio's answers, what changed, the errors found |
| `tools/verify_math.py` | 38 checks of every number and claim |
| `covers.py`, `PACKAGING.md` | Covers A and B on the exact curve; title, description, pinned comment, end screen |

## Gates (planned timing)

| Gate | Result |
|---|---|
| `tools/verify_math.py` | 38 / 38 pass |
| `hook_lint.py` | PASS (A1 "What's the integral under this curve?", A2, A3 at 0:29, B1 8 s) |
| `structure_lint.py` | WARN S3: 149 words a minute, planned at the voice's real speed (target 130–140). PASS S1, S2 (question at 0:00), S4 (14 pauses), S7 (handoff at 3:07). |
| `tools/check_elevenlabs.py` | PASS: six blocks speak exactly the script's words |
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
