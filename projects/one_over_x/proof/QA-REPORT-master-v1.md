# QA report: 1080p master v1

File: `/mnt/project-files/one_over_x/renders/ox_master_v1_1080p.mp4` (3:45, 1920×1080), with
captions `/mnt/project-files/one_over_x/renders/ox_captions_en.srt` (67 cues, the sign-off
removed) and stills every 8 s in `ox_contact_sheet_master_v1.jpg`. Video stream MD5
`e01479c65b27ecb03208d512b4e2fe6f`, audio stream MD5 `e014a5f1f105b14c106678f8ef95d117`, the same
on the local render and the shared copy. Full tool output: `render_output_master_v1.txt`,
`assemble_output_master_v1.txt`, `qa_output_master_v1.txt`.

## What the owner asked

After proof v2 (2026-10-25 19:23 UTC): "the sfx completely vanished, include soft and most
relevant and professional SFXs and render it in hq". The picture is proof v2's; the master
changes only the effects. No separate 480p proof was made for the effects: the owner asked for
the master directly, and the frames are unchanged from the proof they reviewed.

## The effects (v3)

v2 had 12 cues at −10 dB under the trig-table film's levels. v3 has 88, one per meaningful event,
on four levels (`src/film.py`, `FX_*`), all pitched on the D-major pentatonic so none clashes
with the music bed (G and D major, ending in A major). See `design/VISUAL-SYSTEM.md`, Sound.

Each kind was set against the two versions the owner had judged, measuring the effect against the
soundtrack (voice and bed, after the mix gain) in the 0.3 s after each onset, median per kind:

| Kind | v1 ("too loud") | v2 ("vanished") | Master |
|---|---|---|---|
| bell (results) | −16.3 dB | −23.0 dB | −17.0 dB |
| chime (rules) | −20.2 dB | −28.6 dB | −22.6 dB |
| marimba pluck (rows) | −15.5 dB | −20.8 dB | −19.0 dB |
| wood tick (counts) | −26.6 dB | none | −28.6 dB |
| glass tick (marks) | −25.6 dB | none | −30.8 dB |
| swish / whoosh (moves) | −29.5 / −33.9 dB | none | −31.9 / −33.2 dB |
| thud (breaks) | −21.3 dB | none | −24.5 dB |
| pop | −20.4 dB | none | not used |

v1 also had 116 cues and the old, louder bed; the master has 88 cues and the bed is 8.6 dB lower
in the pauses. A first master at `FX_TICK` −10 and `FX_MOVE` −11 put ticks and moves 4 to 8 dB
under v1 (likely lost under the voice); they were raised by 2 and 5 dB and the master rebuilt.

## Commands

```
RES=1920,1080 JOBS=6 tools/render_chapters.sh OUT/master_media          # 2 min 11 s
~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/master_media public/audio/narration_cut_v2.wav OUT/master/ox_master_v1_1080p.mp4
~/.venv-manim/bin/python tools/qa_preview.py OUT/master/ox_master_v1_1080p.mp4 OUT/master/contact_sheet_master_v1.jpg
python3 tools/make_captions.py <word timings up to VOICE_CUT> publish/ox_captions_en.srt
```

The caption input is `analysis/word_timings_v1.json` with every word ending after 212.79 s
(the cut sign-off) dropped. `narration_cut_v2.wav` is built as in `QA-REPORT-v2.md`.

## Automated gates

| Gate | Result |
|---|---|
| Container | 1920×1080, 30 fps H.264; AAC 48 kHz stereo; 225.067 s |
| Frames decoded vs film clock | 6,752 = 6,752 |
| Per-chapter frames vs clock | 12/12 exact |
| CUE-OVERRUN | none |
| Chapter cuts, whole-frame and busiest 8×8 block | 11/11 and 11/11 ok |
| True freezes ≥ 1 s; holds ≥ 2.5 s | 0; 0 |
| Loudness | −16.0 LUFS integrated, true peak −3.0 dBTP, LRA 2.1 LU; effects track −38.5 LUFS, peak −25.2 dBTP |

## Not checked

Nobody has listened to the mix; every level above is measured. The captions come from the
reconstructed transcript (`analysis/transcript_v1.txt`), not a script the owner supplied.

## Not done

- Thumbnail A needs the owner's face shot; their current thumbnail and CTR figure have not
  arrived. Frame 0 is now the first power-rule row, not mock A's picture.
- Not published. The owner uploads it and sets the old video private or unlisted.
