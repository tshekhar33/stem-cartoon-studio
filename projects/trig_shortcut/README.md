# The Trig Shortcut That Feels Like Cheating

The first film planned **before** recording, from the owner's YouTube Studio prompt chain (16 Nov 2026): idea 5,
package 1, hook and outline, reviewed and corrected (`research/STUDIO-AI-REVIEW.md`), written to the structure
blueprint (`STUDIO-PLAYBOOK.md` section 10), then recorded by the owner in ElevenLabs (voice Joseff Novak, 3:52) and
built into a 4:12 film.

**Status:** film v1 is rendered and audited. See `FINAL-QA-REPORT.md`. **Nothing is published.** It is waiting for
the owner's review.

## The film

The whole trig table fits in one line: the sines of 0°, 30°, 45°, 60°, 90° are √0/2 … √4/2; read it backwards for
the cosines, divide it by its reverse for the tangents. Then the reason, from one circle:
- **Two shadows** (0:38): cosine is the floor shadow, sine the height; Pythagoras; every quadrant is a mirror.
- **The numbers** (1:15): a hexagon gives ½, Pythagoras √3/2, the 45° mirror √2/2.
- **Tangent on the wall** (2:00): the touching line; sin/cos by similar triangles; 57 at 89°, 573 at 89.9°, parallel
  at 90°, negative past it.
- **Why the line counts** (3:00): double the angles and their shadows cut the floor into four equal steps; the
  double-angle formula is a length; halve the steps and you get the squares.
- **Handoff** (3:43): flip one sign and the circle becomes a hyperbola; there is no angle to turn, so what measures
  it? End screen: the hyperbolic functions film.

Pip slams the cover's X, throws each root into the line, runs it backwards, paces the uneven angle steps, rides the
point on a cart, throws the hexagon tiles, flips the board across 45°, climbs the tangent wall and slides into the
negatives, saws the steps in half, caps his marker and hosts the end screen.

## Files

| File | What it is |
|---|---|
| `script_source.py` | 6 acts, 42 sentences, 627 words, `[[cue]]` tags for every visual |
| `audio/ELEVENLABS-SCRIPT.md` | What the owner pasted into ElevenLabs |
| `audio/timing.forced.json` | Measured word times of the recording (aligned to the known script) |
| `audio/timing.json`, `audio/pause_edits.json` | The same after `tools/insert_pauses.py` added the payoff silences |
| `audio/timing.planned.json`, `script_timing.md` | The plan made before recording |
| `design/STORYBOARD.md` | Every beat: screen, Pip's job, interrupt, sound |
| `research/STUDIO-AI-REVIEW.md` | What was kept from Studio's answers, what changed, the errors found |
| `board.py`, `sh_hook.py`, `sh_shadows.py`, `sh_numbers.py`, `sh_tangent.py`, `sh_count.py`, `sh_close.py`, `film.py` | The Night Blackboard kit, the six shots and their assembly |
| `tools/verify_math.py` | 162 checks of every number and claim, including the cover's table |
| `tools/make_audio.py` | Voice chain, pad, sound effects keyed to the cues |
| `tools/pip_presence.py` | Pip's screen time from a render (hue mask) |
| `captions.srt` | 58 cues from the measured word times |
| `covers.py`, `PACKAGING.md` | Cover A (the owner's choice, corrected) and cover B; title, description, pinned comment |

## Commands

```
export PYTHONPATH=src
python3 projects/trig_shortcut/tools/verify_math.py
.venv/bin/python projects/trig_shortcut/tools/align_anchor.py projects/trig_shortcut/audio/narration_16k.wav
.venv/bin/python projects/trig_shortcut/tools/insert_pauses.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/trig_shortcut/audio/timing.json
python3 courses/calculus_visual_intuition/tools/structure_lint.py projects/trig_shortcut/audio/timing.json
.venv/bin/python projects/trig_shortcut/tools/make_audio.py
.venv/bin/python projects/trig_shortcut/tools/captions_from_timing.py
.venv/bin/python -m mograph.render --film projects/trig_shortcut/film.py --scale 1.0 --crf 18 --preset medium --workers 4 \
    --audio projects/trig_shortcut/audio/final_mix.wav --out renders/trig_shortcut_v1/trig_shortcut_upload_master_v1.mp4
.venv/bin/python projects/trig_shortcut/tools/audit_video.py renders/trig_shortcut_v1/trig_shortcut_upload_master_v1.mp4 \
    renders/trig_shortcut_v1/audit_master
.venv/bin/python projects/trig_shortcut/covers.py
```
