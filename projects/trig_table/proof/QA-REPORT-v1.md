# QA report: proof v1 (480p)

File: `/mnt/project-files/trig_table/renders/tt_preview_v1_480p.mp4`
Local render SHA-256 `bf49a0ac6b5da5c93992f9fd9f0432c93f347bd229bb3690b8cfa616b80563c9`, 20,770,336
bytes; video stream MD5 `01218e0f38dd91a84afaa0a340b9ca4a`, audio stream MD5
`74979f773c91a9a87381061d6d12bafd`. The audio MD5 and the whole-file stream hash are the same on the
local render and the shared copy. Full tool output: `qa_preview_output_v1.txt`,
`assemble_output_v1.txt`; stills every 8 s: `contact_sheet_v1.jpg`.

Voice: the owner's ElevenLabs "Puja" recording of `script_v2.txt`. It was uploaded on 2026-10-25 at
10:05 UTC as `ElevenLabs_2026-10-25T10_01_02_Puja Voice_ivc_sp100_s50_sb75_v4.mp3`. The recording
is 321.31 s long, with SHA-256
`8d1b8e003d089835c52686023b93c67dbf7da8e6e6afae6b7dd3cc404c5cf0c8`. `tools/insert_pauses.py` adds
9.4 s of silence: 1.4 s for the opening guess, 5.0 s for the try-it countdown, and 0.3 to 0.5 s at
seven breaths after the reveals. The paused voice is 330.71 s. The film is 342.70 s (5:43),
including the 12 s end-screen tail.

This is the first film with sound effects. `tools/sfx.py` synthesises them from the scenes' cue
logs. There are 315 cues: marimba plucks, wood and glass ticks, bells, chimes, soft whooshes, pops,
thuds and the countdown. The effects track measures -34.3 LUFS on its own, about 18 LU under the
voice.

## Commands

```
~/.venv-align/bin/python tools/align_voiceover.py public/audio/voiceover_elevenlabs_puja_v1.mp3 script_v2.txt analysis/voiceover_raw_word_timings.json
python3 tools/insert_pauses.py public/audio/voiceover_elevenlabs_puja_v1.mp3 public/audio/voiceover_elevenlabs_puja_v1_paused.wav
python3 tools/insert_pauses.py --timings analysis/voiceover_raw_word_timings.json analysis/voiceover_v1_word_timings.json
RES=854,480 JOBS=4 tools/render_chapters.sh OUT/media
~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/media public/audio/voiceover_elevenlabs_puja_v1_paused.wav OUT/proof/tt_preview_v1_480p.mp4
~/.venv-manim/bin/python tools/qa_preview.py OUT/proof/tt_preview_v1_480p.mp4 OUT/proof/contact_sheet_v1.jpg
```

Add `--no-sfx` to `assemble_preview.py` to mix the voice alone. To audition every effect once,
run `~/.venv-manim/bin/python tools/sfx.py OUT/media /tmp/sfx.wav --demo /tmp/sfx_demo.wav`.

The render takes about 4 minutes with 4 jobs at 480p. S18 is the longest scene, at about 143 s.

## Automated gates

| Gate | Result |
|---|---|
| Container | 854×480, 30 fps H.264; AAC 48 kHz stereo; 342.700 s |
| Frames decoded vs film clock | 10,281 = 10,281 |
| Per-chapter frames vs clock | 18/18 exact |
| CUE-OVERRUN (late by more than one frame) | none |
| Chapter cuts, whole-frame change vs neighbours | 17/17 ok |
| Chapter cuts, busiest 8×8 block | 17/17 ok |
| Holds ≥ 2.5 s with only the ambient layer moving | 0 |
| Loudness | -15.8 LUFS integrated, true peak -2.1 dBTP, LRA 2.5 LU (voice gain +7.9 dB) |

The largest frame-to-frame changes (238.8 to 239.1 s) happen when the first board question docks
into its card. That move is intended.

## Problems found and fixed during the proof

1. **Cue overruns.** The first render, a 360p test on the real voice, had overruns in most
   scenes. Two causes:
   - A phrase lookup found an earlier copy of the same words. "This side" matched "so this side",
     "one." matched "one half", "One." in S12 matched "one over three", and "Five quarters"
     matched "so five quarters". Each lookup now uses `after=` to start from the right sentence.
   - Some sequences were packed too tight. They got shorter run times and merged moves, and were
     re-cued on later words, such as "equal", "shadows.", "comes from" and "so its". The S16
     ending was compressed.
2. **Layout collisions.**
   - The question "sin 30° = ?" collided with the table. It now sits in the lane, and the side PB
     shows "?" and then "½".
   - S06's "centre = 2×30° = 60°" now builds in parts, so the "= 60°" fades in.
   - The S12 tan equation overlapped the lane row. The equation moved up to y 0.22 and the row
     down.
   - The "equilateral" chip overlapped the result box. It now fades on "And the third".
   - A lone "cos θ =" stayed on screen in S05. It now fades on "itself".
3. **Over-compressed voice.** The first audio chain had the compressor after the gain. The gain
   loop chased up to +17.9 dB and still landed at -16.5 LUFS, and the voice sounded squashed. The
   compressor now runs before the gain (2:1 above -16 dBFS, 5 ms attack). The loop converges at
   +7.9 dB.
4. **Four holds of 2.5 s or more.** They were at 234.8 s (4.9 s), 227.9 s (3.2 s), 133.3 s
   (2.7 s) and 164.7 s (2.5 s). The fixes:
   - The board questions in S13 and S15 now arrive large in mid-frame. Each spoken term gets a
     highlighter box with a soft riffle, then the card docks (`TT.ask_terms`).
   - S09 brings back faint ghosts of the opening's risers and chords on "like the opening".
   - In S10, θ moves through the quarter marks as the simplified values appear.

   S09, S10, S13 and S15 were re-rendered and the film reassembled. QA then reported 0 holds.

## Checked by eye

Stills at 134.6, 163.7, 231.5, 237.2, 238.6 and 269.0 s confirm the fixes: the S09 callback, the
S10 θ sync, the term boxes in S13 and S15, and the S15 countdown. The contact sheet shows the
table filling in order, the mini instrument under the table for the board questions, and the
return home for the π chapters.

## Not done

- The 1080p master and captions wait for the owner's approval of this proof.
- The chapter times in `publish/PACKAGING.md` were estimated before the recording. They need
  updating from the real timings when the master is made.
