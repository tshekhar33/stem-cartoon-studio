# Hyperbolic functions

A long video built on 3 Nov 2026 on the owner's ElevenLabs narration (`audio/narration_v1.mp3`, voice "Liam",
8:21 of voice, 8:33 with the end screen). It follows the calculus film's house style and adds what that film's
stills review and audits taught us (`research/EDITING-NOTES.md`).

**Status:** film v1 is rendered and audited (master 0 black, 0 freezes, 0 low-motion runs; −14.7 LUFS). See `FINAL-QA-REPORT.md`. **Nothing is published.** It is waiting for the
owner's review.

## The idea: "Lantern Lake"

One night lake holds the whole film, so the maths becomes the set:
- the x-axis is the waterline (a flip over it is a reflection in the water);
- the y-axis is a glass mirror (a flip over it is a turn in the glass);
- the origin is Pip's lantern, whose beam paints the areas that turn out to be the hyperbolic "angle";
- Pip's elastic, with a bead at its midpoint, traces the even and odd parts of a function.

Shots join by transforms and dissolves inside that one world, with one deliberate hard cut to the chalkboard. Every
animated value is a pure function of time, keyed to measured word times (`audio/timing.json`).

## Files

| File | What it is |
|---|---|
| `audio/TRANSCRIPT-NOTES.md` | How the transcript was reconstructed (no script text came with the audio), and the words still uncertain |
| `script_source.py` | The narration as recorded, in 10 acts, with `[[tags]]` for the visuals |
| `audio/timing.json` | Forced-aligned word times (98 / 98 sentences forced); `alignment_report.txt` beside it |
| `research/EDITING-NOTES.md` | What we keep from the reference, the calculus film's lessons, a web review of editing advice, the pattern-interrupt map |
| `design/VISUAL-BIBLE.md`, `design/SHOT-LIST.md` | World, colour roles, type and motion rules; every cue mapped to a beat; YouTube chapters |
| `hk.py` | The Lantern Lake kit: a Latin Modern formula setter, the lake, mirror, graphs, flips, elastic, beam, coin |
| `sh_open.py` … `sh_complex.py` | The shots, act by act; `film.py` joins them |
| `tools/verify_math.py` | 58 numeric checks of every claim on screen (all pass) |
| `tools/make_audio.py` | The voice chain, the pad and the Lantern Lake sound effects; checks loudness |
| `captions.srt` | 154 cues from the measured word times |
| `covers.py`, `PACKAGING.md` | Four cover and title pairs in the calculus v2 style |

## Commands

```
export PYTHONPATH=src
python3 projects/hyperbolic_functions/tools/verify_math.py
python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/hyperbolic_functions/audio/timing.json
.venv/bin/python projects/hyperbolic_functions/tools/make_audio.py
python3 projects/hyperbolic_functions/tools/captions_from_timing.py
.venv/bin/python -m mograph.render --film projects/hyperbolic_functions/film.py --scale 0.5 --workers 4 \
    --audio projects/hyperbolic_functions/audio/final_mix.wav --out renders/hyperbolic_functions_v1/hyperbolic_proof_540p_v1.mp4
.venv/bin/python -m mograph.render --film projects/hyperbolic_functions/film.py --scale 1.0 --crf 18 --preset medium \
    --workers 4 --audio projects/hyperbolic_functions/audio/final_mix.wav \
    --out renders/hyperbolic_functions_v1/hyperbolic_upload_master_v1.mp4
.venv/bin/python projects/hyperbolic_functions/tools/audit_video.py renders/hyperbolic_functions_v1/hyperbolic_upload_master_v1.mp4 \
    renders/hyperbolic_functions_v1/audit_master
.venv/bin/python projects/hyperbolic_functions/covers.py
```

`make_audio.py` and the audits run from any directory; `make_audio.py` needs ffmpeg.
