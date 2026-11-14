# QA report: 480p proof v1

File: `/mnt/project-files/integration_by_parts/renders/ibp_preview_v1_480p.mp4`

- SHA-256 `20c3595eacc2ddf23b46d7f243ac52d7099b6af52b16e6363c99a50351aeeb6c`
- Stream MD5s (`ffmpeg -i FILE -map 0:v -c copy -f md5 -`): video `e51c42ae04445631f3b26a695ec39d9a`,
  audio `7aaee31276c717c36ceb95a8e6eb3d9a`

Contact sheet, one still every 8 s: `proof/contact_sheet_v1.jpg` (also beside the proof as
`ibp_preview_v1_contact_sheet.png`). Full output of `tools/qa_preview.py`:
`proof/qa_preview_output_v1.txt`.

## Automated checks

| Check | Result |
|---|---|
| Container | H.264 854×480 30 fps, AAC 48 kHz stereo, 330.733 s |
| Frame count | 9,922 decoded = 9,922 on the film clock |
| Chapter renders | all 12 match their clock frame counts; zero CUE-OVERRUN lines |
| True freezes of 1 s or more | 0 |
| Holds of 2.5 s or more with only the ambient layer moving | 3: 0:30.0 (2.8 s), 0:42.4 (2.6 s), 5:02.9 (3.0 s); none reaches the 5 s inspection limit |
| Chapter cuts, whole frame | all 11 within the change of the surrounding frames |
| Chapter cuts, busiest 8×8 block | all 11 ok (an earlier build flagged S03, where Delta popped in at the cut; Delta now fades in) |
| Loudness | -15.9 LUFS integrated, true peak -1.9 dBTP, LRA 2.9 LU. The voice as used: -25.5 LUFS, -2.3 dBTP, LRA 3.1 LU; +7.0 dB static gain plus a look-ahead limiter |

## Audio edits

ElevenLabs read the two guess prompts without stopping, so `tools/insert_pauses.py` adds digital
silence inside existing gaps (floor about -86 dBFS RMS): 1.20 s after "Lock in a guess.", 0.60 s
after "...the big rectangle and the small one. Exactly." and 1.00 s after "Same answer as log x,
or different? Guess." The voice samples are untouched. 315.951 s delivered, 318.751 s used; the
film adds a 12 s end-screen tail.

## Visual review

Stills were checked chapter by chapter at the cue times (`tools/stills.py`). Fixed during the
review: lane labels overlapping equations, tick labels too small, the loop card's integral
running past its panel, the formula line running off the right edge in S05 and S07, the D-I
signs sitting on the column separator, the S07 rows touching the "ln x" label, and four phrase
lookups that matched an earlier occurrence of the same word ("Exactly", "Red,", "again and",
"times sine").

## Open items

- Audience comprehension is unverified (self-review only).
- Recheck thin strokes and small labels at 1080p (done, see the master section).
- Captions are not made yet (done with the master).

# QA report: 1080p master v1

File: `/mnt/project-files/integration_by_parts/renders/ibp_master_v1_1080p.mp4` (approved by the
owner from the 480p proof on 2026-10-20), with captions beside it as `ibp_captions_en.srt`.

- SHA-256 as assembled `c24771f7c2b445e81885b6a4ec504550bff84a9e45f9f9fd38d9aebd143fe5b8`. Project
  files may add a content-credentials box to stored copies (the 480p proof's stored copy grew by
  5,875 bytes), so identify copies by their stream MD5s.
- Stream MD5s: video `9bb3b9fe4d1deaae63147cfccacfe2a4`, audio `7aaee31276c717c36ceb95a8e6eb3d9a`
  (the audio stream is bit-identical to the proof's).

Full output of `tools/qa_preview.py`: `proof/qa_master_output_v1.txt`; contact sheet:
`proof/contact_sheet_master_v1.jpg`.

| Check | Result |
|---|---|
| Container | H.264 1920×1080 30 fps, AAC 48 kHz stereo, 330.733 s |
| Frame count | 9,922 decoded = 9,922 on the film clock; all 12 chapters exact, zero CUE-OVERRUN lines |
| True freezes of 1 s or more | 0 |
| Holds of 2.5 s or more with only the ambient layer moving | 3: 0:30.0 (2.9 s), 0:42.4 (2.6 s), 5:02.9 (3.0 s) |
| Chapter cuts | all 11 ok, whole frame and busiest block |
| Loudness | -15.9 LUFS integrated, true peak -1.9 dBTP, LRA 2.9 LU |
| Captions | 125 cues, at most 42 characters a line, two lines and 6 s a cue |

One change from the approved proof: at 1080p the grey row in S07 ("= ∫v du = ∫₁ᵉ dx = e − 1",
2:38–2:44) ended 0.2 units from the right edge, so the S07 lane equations were set at size 40
from x = 1.75 (were 42 from 1.9). Nothing else differs. The thin strokes flagged for a 1080p
recheck (the D-I table's arrows, the 24-strip stacks) read cleanly.
