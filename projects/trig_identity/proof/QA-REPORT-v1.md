# QA report: proof v1 (480p)

File: `/mnt/project-files/trig_identity/renders/ti_preview_v1_480p.mp4`
Local render SHA-256 `29c9ae306a6ab1013e8373d7e3084d842a079f2b8e65fba55d0d899d0974e196`, 13,651,637
bytes; video stream MD5 `61fd768b5693f69506387eb15cc0e310`, audio stream MD5
`becabc52563728a43a0e0fc437e3da4c` (equal on the local render and the shared copy).
Full tool output: `qa_preview_output_v1.txt`, `assemble_output_v1.txt`; stills every 8 s:
`contact_sheet_v1.jpg`.

Voice: the owner's ElevenLabs "Liam" recording of `script_v2.txt` (uploaded 2026-10-24 19:04 UTC,
343.48 s, SHA-256 `d46fe8f4525a1b9512e2f8b3faa62bf0f2cb9f95c63c6333c1b088615806ea9c`), plus 7.3 s
of added silence (`tools/insert_pauses.py`: 5.0 s for the try-it countdown, 0.4–0.6 s at five
breaths). Film 362.77 s (6:03) including the 12 s end-screen tail.

## Commands

```
~/.venv-align/bin/python tools/align_voiceover.py public/audio/voiceover_elevenlabs_liam_v1.mp3 script_v2.txt analysis/voiceover_raw_word_timings.json
python3 tools/insert_pauses.py public/audio/voiceover_elevenlabs_liam_v1.mp3 public/audio/voiceover_elevenlabs_liam_v1_paused.wav
python3 tools/insert_pauses.py --timings analysis/voiceover_raw_word_timings.json analysis/voiceover_v1_word_timings.json
RES=854,480 JOBS=8 tools/render_chapters.sh OUT/media
~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/media public/audio/voiceover_elevenlabs_liam_v1_paused.wav OUT/proof/ti_preview_v1_480p.mp4
~/.venv-manim/bin/python tools/qa_preview.py OUT/proof/ti_preview_v1_480p.mp4 OUT/proof/contact_sheet_v1.jpg
```

`assemble_preview.py` needs an absolute media path: the concat list is written to a temporary
directory, so relative clip paths fail (ffmpeg exit 254).

## Automated gates

| Gate | Result |
|---|---|
| Container | 854×480, 30 fps H.264; AAC 48 kHz stereo; 362.767 s |
| Frames decoded vs film clock | 10,883 = 10,883 |
| Per-chapter frames vs clock | 16/16 exact |
| CUE-OVERRUN (late by more than one frame) | none |
| Chapter cuts, whole-frame change vs neighbours | 15/15 ok |
| Chapter cuts, busiest 8×8 block | 15/15 ok |
| Holds ≥ 2.5 s with only the ambient layer moving | 0 |
| Loudness | -15.9 LUFS integrated, true peak -1.8 dBTP, LRA 2.5 LU (voice gain +7.1 dB) |

The coarse "true freezes ≥ 1 s" list in the tool output is informational, as in the earlier
films; the largest frame-to-frame changes (255.2 s, 282.6 s) are question cards docking.

## Problems found and fixed during the proof

1. Alignment drift at 263–277 s: ElevenLabs said "cosecant … cotangent" for "cosec … cot" in
   paragraph 13 (and in other places), which the decoder had forced onto the short words.
   `align_voiceover.py` now carries the expanded forms as alternative pronunciations and marks
   each token where one was used (`"said": "expanded"`); all sentence ends then sit within
   0.25 s of a detected silence except "side." at 299.8 s (0.34 s, inside a pause, harmless).
   `tools/realign_span.py` re-aligns one stretch on its own if this recurs.
2. Cue overruns in S01, S02, S04 and S13 on the real voice: the S01 angle sweep and the S04
   square-to-L move now take the time the voice leaves; S13 strikes, collapses and boxes on
   "and the bracket", "cancels" and "the bottom.".
3. Two cuts jumped: the "1" in the rectangle moved between S05 and S06 (S05 now ends with it
   centred at S06's size), and Delta's pose changed between S12 and S13 (Delta now returns to
   neutral on "Pause").
4. 33 holds ≥ 2.5 s (longest 9.9 s, mostly while a board question was read out). Board
   questions in S08, S10, S12 and S14 now arrive large in mid-frame, are read with a
   highlighter that follows the voice, then dock into their card slot (`Film.ask`); S07 and S09
   get the highlighter in place (`Film.read_along`). The other holds got pulses on the term
   being spoken, read-along bands on spoken working, and Delta pointing at the move.
5. S15's first table check showed "= √3" on the first "root three" instead of the spoken
   "Root three."; the cue is now pinned to "Root three. And cot".

## Not done

- Original question-paper screenshots: the network policy blocks cbse.gov.in and
  cbseacademic.nic.in, so they could not be fetched; the owner was asked to upload them. The
  typed question cards stand in until then.
