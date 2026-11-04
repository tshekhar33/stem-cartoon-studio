# Three slopes at the same height

A long video built on 4 Nov 2026 on the owner's ElevenLabs narration (`audio/narration_v1.mp3`, voice "Liam", 4:22
of voice, 4:34 with the end screen). Sine, eˣ and ln x read at the same height have slopes 0, 1 and 1/e; the film
shows why with three kinds of motion: rotation, proportional growth, and growth read backward.

**Status:** film v1 is rendered and audited (master: 0 black, 0 freezes, 0 low-motion runs; −14.4 LUFS). See `FINAL-QA-REPORT.md`. **Nothing is published.** It is waiting for the owner's review.

## This film's improvement: Pip takes part

The owner asked that viewers engage with our stick figure the way Median's figure holds attention
(`research/STICKMAN-ENGAGEMENT-STUDY.md`: his figure is on screen 38 % of the time as stagehand, typesetter, counter,
climber and reactor). Pip has a job in every beat:
- carries his **slope plank** (its tilt is the slope, a spirit level shows the value) and lays it on each curve;
- **rides** the moving point: the gondola on the wheel, the cart on the eˣ coaster (and rolls back on "reverse");
- **swings** the radius arrow a quarter turn and carries the copy to the point: the velocity;
- **measures** with a tape and a stopwatch, **hoists** a flag to read the clock backward;
- **typesets** the decisive piece of each derivative: throws cos θ, the minus sign, the "e" and the 1/x into their
  slots on the spoken word;
- **flips** the board across y = x into the ln hill, and flips the fraction cards (reciprocals);
- **walks** the ln hill as it flattens and the height-one **tightrope** in the close;
- **reacts** ("!", "?") and **hosts** the end screen. Close-ups at the cold open, the ride and "Can you find their
  slopes?".

## Files

| File | What it is |
|---|---|
| `audio/TRANSCRIPT-NOTES.md` | How the transcript was rebuilt (no script came with the audio) and the words still uncertain |
| `script_source.py`, `audio/timing.json` | The narration as recorded, 5 acts, 79 sentences, `[[tags]]`; forced-aligned word times |
| `research/STICKMAN-ENGAGEMENT-STUDY.md` | The reference figure's roles, timing, camera grammar; rules adopted for Pip |
| `design/VISUAL-BIBLE.md`, `design/SHOT-LIST.md` | The Pier Fair world, Pip's props, colour roles; every cue mapped; chapters |
| `fair.py` | The Pier Fair kit: plank, wheel and gondola, track and cart, flying and flipping cards, tape, flag, booth, marks |
| `sh_hook.py`, `sh_sine.py`, `sh_exp.py` (eˣ and ln), `sh_close.py`; `film.py` | The shots and their assembly |
| `tools/verify_math.py` | 65 checks of every claim and number (all pass) |
| `tools/make_audio.py` | Voice chain, pad, Pier Fair SFX (whirr, clacks, thunks, card throws, flips, ticks, rope creaks) |
| `captions.srt` | 86 cues from the measured word times |
| `covers.py`, `PACKAGING.md` | Four cover/title pairs |

## Commands

```
export PYTHONPATH=src
python3 projects/three_slopes/tools/verify_math.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/three_slopes/audio/timing.json
.venv/bin/python projects/three_slopes/tools/make_audio.py
.venv/bin/python projects/three_slopes/tools/captions_from_timing.py
.venv/bin/python -m mograph.render --film projects/three_slopes/film.py --scale 0.5 --crf 23 --preset veryfast --workers 4 \
    --audio projects/three_slopes/audio/final_mix.wav --out renders/three_slopes_v1/three_slopes_proof_540p_v1.mp4
.venv/bin/python -m mograph.render --film projects/three_slopes/film.py --scale 1.0 --crf 18 --preset medium --workers 4 \
    --audio projects/three_slopes/audio/final_mix.wav --out renders/three_slopes_v1/three_slopes_upload_master_v1.mp4
.venv/bin/python projects/three_slopes/tools/audit_video.py renders/three_slopes_v1/three_slopes_upload_master_v1.mp4 \
    renders/three_slopes_v1/audit_master
.venv/bin/python projects/three_slopes/covers.py
```
