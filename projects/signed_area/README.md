# The Calculus Secret That Drains Your Area

The second film planned before recording from the owner's Studio prompt chain (16 Nov 2026): idea 5 ("What
Happens When Area Goes Negative?"), package 1, hook option 2 and its outline. **The voice-over is Studio's script
word for word, as the owner chose it**; the lines Claude would query are listed in `research/STUDIO-AI-REVIEW.md` for
the owner to decide. It answers a viewer's question on the channel's biggest video: what if the tank drains?

**Status:** film v1 is rendered and audited from the owner's recording (Joseff Novak, 3:41 of voice; 4:00 with the
payoff silences and the end screen). See `FINAL-QA-REPORT.md`. **Nothing is published.** It is waiting for the
owner's review.

| File | What it is |
|---|---|
| `script_source.py` | Studio's script: 6 acts, 42 sentences, 613 words, `[[cue]]` tags for every visual |
| `audio/ELEVENLABS-SCRIPT.md` | What to paste into ElevenLabs |
| `audio/timing.planned.json`, `script_timing.md`, `captions.planned.srt` | Planned timing: 4:13 of voice, 4:28 with the end screen |
| `curve.py` | The film's one curve: a hill of area 3, a valley of area 5 (Studio's numbers), joined smoothly |
| `design/STORYBOARD.md` | Studio's outline beats with planned times and Pip's job in each |
| `research/STUDIO-AI-REVIEW.md` | What changed (only off the voice-over) and the lines to query |
| `tools/verify_math.py` | 23 checks of every number in the script and covers |
| `audio/timing.forced.json`, `audio/timing.json`, `audio/pause_edits.json` | Measured word times; the same after the payoff silences |
| `ledger.py`, `sh_hook.py`, `sh_slice.py`, `sh_two.py`, `sh_car.py`, `sh_meter.py`, `sh_close.py`, `film.py` | The Ledger Line kit, the six shots on Studio's beats, and their assembly |
| `tools/make_audio.py`, `captions.srt` | The mix (voice chain, pad, cue-keyed SFX); 65 captions from the measured times |
| `covers.py`, `PACKAGING.md` | Covers A and B on the exact curve (+3 and −5); title, description, pinned comment, end screen |

## Gates (the recording)

All master gates pass: 0 black, 0 freezes, 0 low-motion runs, −14.9 LUFS, −4.9 dBTP. Hook lint FAIL B8 ("simple",
recorded as written) and WARN A3; structure lint WARN S3 (163 words a minute). Details in `FINAL-QA-REPORT.md`.

## Commands

```
python3 projects/signed_area/tools/verify_math.py
python3 projects/signed_area/tools/build_script.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/signed_area/audio/timing.planned.json
python3 courses/calculus_visual_intuition/tools/structure_lint.py projects/signed_area/audio/timing.planned.json
python3 projects/signed_area/tools/export_elevenlabs.py && python3 projects/signed_area/tools/check_elevenlabs.py
PYTHONPATH=src .venv/bin/python projects/signed_area/covers.py
```
