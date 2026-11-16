# The Trig Shortcut That Feels Like Cheating

The first film planned **before** recording, from the owner's YouTube Studio prompt chain (16 Nov 2026): idea 5,
package 1, hook and outline, reviewed and corrected (`research/STUDIO-AI-REVIEW.md`), then written to the structure
blueprint (`STUDIO-PLAYBOOK.md` section 10).

**Status:** the script, recording script, storyboard, maths check and covers are ready. **Waiting for the owner's
ElevenLabs recording** (`audio/ELEVENLABS-SCRIPT.md`). Nothing is rendered or published.

| File | What it is |
|---|---|
| `script_source.py` | 6 acts, 42 sentences, 627 words, `[[cue]]` tags for every visual |
| `audio/ELEVENLABS-SCRIPT.md` | What to paste into ElevenLabs: settings, six blocks, pause tags |
| `audio/timing.planned.json`, `script_timing.md`, `captions.planned.srt` | Planned timing (Liam at Speed 0.88 plus payoff silences): 4:26 of voice, 4:41 with the end screen |
| `design/STORYBOARD.md` | Every beat: what is on screen, Pip's job, the interrupt and the sound |
| `research/STUDIO-AI-REVIEW.md` | What was kept from Studio's answers, what changed, the errors found (including the AI cover's wrong table) |
| `tools/verify_math.py` | 162 checks of every number and claim, including the cover's table |
| `covers.py`, `PACKAGING.md` | Cover A (the owner's choice, corrected) and cover B; title, description, pinned comment, end screen |

## Gates (planned timing)

| Gate | Result |
|---|---|
| `tools/verify_math.py` | 162 / 162 pass |
| `hook_lint.py` | WARN B1: 17 s of spoken numbers in the first minute (the angles and the roots; they are the shortcut). A1, A2, A3 pass. |
| `structure_lint.py` | PASS: the problem by 0:20, the question at 0:32, 141 wpm, 12 pauses, handoff at 4:20 |
| `tools/check_elevenlabs.py` | PASS: the six blocks speak exactly the script's words |
| `title_lint.py` | A: WARN (repeats "trig"); B: PASS |

## Commands

```
python3 projects/trig_shortcut/tools/verify_math.py
python3 projects/trig_shortcut/tools/build_script.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/trig_shortcut/audio/timing.planned.json
python3 courses/calculus_visual_intuition/tools/structure_lint.py projects/trig_shortcut/audio/timing.planned.json
python3 projects/trig_shortcut/tools/export_elevenlabs.py && python3 projects/trig_shortcut/tools/check_elevenlabs.py
PYTHONPATH=src .venv/bin/python projects/trig_shortcut/covers.py
```

## After the recording

Forced-align the recording to `script_source.py` (the text is known, so no transcript reconstruction), insert the
payoff silences at the sentence boundaries marked 1.4 s or more, then build, proof, audit and master as in
`STUDIO-PLAYBOOK.md` sections 5–8.
