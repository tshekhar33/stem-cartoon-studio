# QA report: master v1 (1080p)

The owner approved proof v1 on 2026-10-25 ("good go ahead with hq render"). The master was
rendered from the same source as the proof (commit c1bec47) at 1920×1080. Nothing in the scenes
changed between the two.

| File | Where |
|---|---|
| Master | `/mnt/project-files/trig_table/renders/tt_master_v1_1080p.mp4` |
| Captions (English, 118 cues) | `/mnt/project-files/trig_table/renders/tt_captions_en.srt`, source `publish/tt_captions_en.srt` |
| Upload package with real chapter and card times | `/mnt/project-files/trig_table/publish/PACKAGING.md`, source `publish/PACKAGING.md` |

Local render SHA-256 `d9db64b893939a84d66da763f63fef2c5a3d63e12758c6839c73a28b5b3ea08f`, 41,996,760
bytes. Video stream MD5 `f6b15429bce7d88522e82c04578f7b07`, audio stream MD5
`5f716c8a0032286b5465d62eb99424a5`, both equal on the local render and the shared copy. Full tool
output: `assemble_master_output_v1.txt`, `qa_master_output_v1.txt`; stills every 8 s:
`contact_sheet_master_v1.jpg`.

## Commands

```
RES=1920,1080 JOBS=4 tools/render_chapters.sh OUT/master_media
~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/master_media public/audio/voiceover_elevenlabs_puja_v1_paused.wav OUT/master/tt_master_v1_1080p.mp4
~/.venv-manim/bin/python tools/qa_preview.py OUT/master/tt_master_v1_1080p.mp4 OUT/master/contact_sheet_master_v1.jpg
~/.venv-manim/bin/python tools/make_captions.py analysis/voiceover_v1_word_timings.json publish/tt_captions_en.srt
```

The 1080p render took about 9 minutes with 4 jobs. S18 was the longest scene, at 215 s.

## Automated gates

| Gate | Result |
|---|---|
| Container | 1920×1080, 30 fps H.264; AAC 48 kHz stereo; 342.700 s |
| Frames decoded vs film clock | 10,281 = 10,281 |
| Per-chapter frames vs clock | 18/18 exact |
| CUE-OVERRUN (late by more than one frame) | none |
| Chapter cuts, whole-frame change vs neighbours | 17/17 ok |
| Chapter cuts, busiest 8×8 block | 17/17 ok |
| Holds ≥ 2.5 s with only the ambient layer moving | 0 |
| Loudness | -15.8 LUFS integrated, true peak -2.1 dBTP, LRA 2.5 LU (voice gain +7.9 dB) |
| Sound effects | 315 cues, effects track -34.3 LUFS on its own |
| Captions | 118 cues, none overlapping, no line over 42 characters, last cue ends 330.83 s |

The loudness results match the proof exactly, because the audio is built from the same cue logs
and the same voice. The largest frame-to-frame changes (238.8 to 239.1 s) are the board question
docking into its card, as in the proof.

## Checked by eye

The contact sheet matches the approved proof still for still. A full-size frame at 4:12 shows
sharp text in the table, the working and the question card.

## Chapter and card times

These were estimated before the recording. They now come from the scene cuts in `src/chapter.py`:

- Chapters: 0:00, 0:38, 1:10, 1:45, 2:12, 2:57, 3:40, 4:25, 4:45.
- Cards: the Thales Short at 0:50, which is when the voice says "Thales' theorem, from my Short".
  The other cards are at 1:45 and 4:25.
