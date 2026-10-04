# Radians follow-up Short: "Where does 57 come from?"

A 34-second 9:16 Short for Neutron & Numbers that sends viewers to the long film
`projects/radians_long` ("Your Calculator Has a Setting That Breaks a Calculus Rule"). It shows
the calculator test and why the 57 breaks d/dx sin x = cos x in degrees, then stops on the open
question "Where does 57 come from?" and points at YouTube's Related video link.

**Status, 2026-10-04:** preview and 1080×1920 master rendered; every automated gate passes on
both (`proof/QA-REPORT-v1.md`). Waiting for the owner's review. Nothing has been published.

| Item | Where |
|---|---|
| Upload master (1080×1920, 60 fps, H.264 + AAC) | `/mnt/project-files/radians_long/short/radians_short_master_v1_1080x1920.mp4`; the stored copy carries an extra content-credentials box, so identify it by its stream MD5s in `proof/QA-REPORT-v1.md` (render outputs are not committed) |
| Title, description, cover, Related video steps | `packaging/PACKAGING-SHORT.md` |
| Captions (English, 14 cues) | `packaging/radians_short_captions_en.srt` |
| Voice | ten phrases of the owner's recording `../radians_long/public/audio/voiceover_elevenlabs_adam_v1.mp3`, never modified; the edit is `src/short_timeline.py` |
| Scene | `src/short_scene.py` (`RadiansShort`) |
| QA | `proof/QA-REPORT-v1.md` |

## How it is built

Everything on screen is a keyframed layer, the way a motion designer works in After Effects,
but evaluated in Python on Manim's Cairo renderer:

- `src/engine.py`: easing curves, `Track` keyframes, and `Node` layers (position, scale,
  rotation, opacity, tint and stroke per layer, parented into a tree). The whole tree is
  evaluated once per frame from an absolute clock, so preview and master match frame for frame.
  `FXCamera` adds radial-gradient glows and skips hidden layers.
- `src/fx.py`: the effect vocabulary: shock rings, bursts, sparks, shards, trim paths, light
  sweeps, whip-pan streaks, full-frame light hits, per-glyph kinetic type and slam-in stamps.
- `src/hero_calc.py`: the film's calculator as a rig (mode switch, keys that press, LCD that
  types and decodes, countdown ring).
- `src/short_scene.py`: the camera (zoom, pan, shake, parallax) and the seven beats, every cue
  a lookup of a spoken word in `src/short_timeline.py`. An assertion fails the render if any
  cue phrase matches out of spoken order.
- `tools/build_audio.py`: places the voice, synthesizes every sound effect with numpy (nothing
  licensed), and masters to -14 LUFS, true peak <= -1.5 dBTP.
- `tools/finish.py`: glow, a lens vignette and a chromatic split on six hits, then H.264 High
  CRF 16 with the AAC soundtrack copied and the index at the front.

## Rebuild on Linux

Dependencies are the long film's (see `../radians_long/README.md`): Manim Community 0.21.0 in
`~/.venv-manim` with LaTeX, dvisvgm and IBM Plex fonts, plus scipy (1.17.1 here) for the audio.
From `projects/radians_short/`:

```bash
# 1. soundtrack (voice.wav, sfx.wav, mix.wav, mix_master.m4a)
~/.venv-manim/bin/python tools/build_audio.py OUT/audio

# 2. preview at 540x960 (about 40 s to render, 40 s to finish)
~/.venv-manim/bin/manim -r 540,960 --fps 60 --disable_caching --media_dir OUT/media \
    -o radians_short_raw_540.mp4 src/short_scene.py RadiansShort
~/.venv-manim/bin/python tools/finish.py OUT/media/videos/short_scene/960p60/radians_short_raw_540.mp4 \
    OUT/audio/mix_master.m4a OUT/radians_short_preview_540x960.mp4

# 3. master at 1080x1920 (about 1 min to render, 2 min to finish)
~/.venv-manim/bin/manim -r 1080,1920 --fps 60 --disable_caching --media_dir OUT/media \
    -o radians_short_raw_1080.mp4 src/short_scene.py RadiansShort
~/.venv-manim/bin/python tools/finish.py OUT/media/videos/short_scene/1920p60/radians_short_raw_1080.mp4 \
    OUT/audio/mix_master.m4a OUT/radians_short_master_v1_1080x1920.mp4

# 4. QA: container, frame count, decode, black frames, loudness, motion, contact sheets
~/.venv-manim/bin/python tools/qa_short.py OUT/radians_short_master_v1_1080x1920.mp4 OUT/qa \
    --ref /mnt/project-files/radians_long/renders/radians_master_v1_1080p.mp4

# 5. captions
~/.venv-manim/bin/python tools/make_captions.py packaging/radians_short_captions_en.srt
```

While iterating: `tools/qa_stills.py OUT.jpg 0,2.7,18.97 --res 540x960` renders single frames
with the Shorts UI zones shaded (use an even size such as 270x480 or 540x960).
`SHORT_RANGE=t0,t1` renders only that stretch of the Short.

The end card shows the long film's thumbnail A (`../radians_long/packaging/thumbnail_A_v1.png`,
`THUMB` in `src/short_scene.py`). If the long film goes out with thumbnail B or C, point `THUMB`
at it and re-render so the card matches what viewers will click.

## Safe zones

YouTube draws its own interface over a Short. In frame units (8 × 14.22, origin at the centre)
nothing that must be read sits above y = 6.0 (header), right of x = 2.9 between y = -5.5 and
2.6 (buttons) or below y = -3.5 (title, channel and the Related video link), except the final
arrow, which points into that bottom band on purpose.
