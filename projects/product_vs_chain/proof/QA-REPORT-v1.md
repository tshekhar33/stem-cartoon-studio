# QA report: proof v1 (480p)

File: `/mnt/project-files/product_vs_chain/renders/pvc_preview_v1_480p.mp4`
SHA-256 `9119b252540f9aa1f6f1213e94c84f4e30944bde3b577bca3833b946917c4cbc`, 11,266,384 bytes.
Full tool output: `qa_preview_output_v1.txt`; stills every 8 s: `contact_sheet_v1.jpg`.

## Automated gates

| Gate | Result |
|---|---|
| Container | 854×480, 30 fps H.264; AAC 48 kHz stereo; 302.600 s |
| Frames decoded vs film clock | 9,078 = 9,078 |
| Per-chapter frames vs clock | 13/13 exact |
| CUE-OVERRUN (late by more than one frame) | none |
| Chapter cuts, whole-frame change vs neighbours | 12/12 ok |
| Chapter cuts, busiest 8×8 block | 12/12 ok |
| Holds ≥ 2.5 s with only the ambient layer moving | 0 |
| Loudness | -15.9 LUFS integrated, true peak -1.9 dBTP, LRA 2.9 LU (voice gain +7.5 dB) |

## Problems found and fixed during the proof

1. Four chapter cuts jumped (S02→S03, S05→S06, S06→S07, S08→S09). Cause: `Film.retire_all(keep=...)`
   compared only top-level objects, so parts of a kept group that had been animated in one by one,
   or wrapped by a pulse, faded at the chapter end while the next chapter opened with them.
   Fix: `retire_all` now keeps every family member of a kept object and opens up wrapper groups.
   Worth porting to the other films' `film.py` if they are re-rendered.
2. Six holds of 2.5–3 s with nothing moving; each now has a narrated cue (an empty red slot
   before "third" at 0:00.4, pulses on "never", "the log of f times g", "build the product rule",
   "f prime plus g prime", and Delta following the equation in S08).
3. Phrase lookups that matched an earlier occurrence ("Six" at 47.3 s, "log of f" at 250.3 s,
   "f plus g, times" at 215.5 s) were pinned with `after=`.
4. Layout: lane derivation in S06 ran off the right edge and into Delta (smaller type, purple
   denominator instead of a separate "÷Δx" label); S09 slope labels overlapped; S10 cut-out labels
   overlapped; the fg label sat behind the rectangle's fill.

## Master v1 (1080p)

The owner approved the proof on 2026-10-24 ("go ahead with hq render"). The master is the same
source rendered at 1920×1080 with no changes.

| Gate | Result |
|---|---|
| Container | 1920×1080, 30 fps H.264; AAC 48 kHz stereo; 302.600 s |
| Frames decoded vs film clock | 9,078 = 9,078; 13/13 chapters exact; no CUE-OVERRUN |
| Chapter cuts (whole frame and busiest 8×8 block) | 12/12 ok |
| Holds ≥ 2.5 s with only the ambient layer moving | 0 |
| Loudness | -15.9 LUFS integrated, true peak -1.9 dBTP, LRA 2.9 LU |
| Stream identity | video MD5 `d2717e589e3f94f6d51a2b39811be3bf`, audio MD5 `25d7df62ea507892afa81af44a25c826`, equal on the local render and the shared copy |

Full output: `qa_master_output_v1.txt`; stills: `contact_sheet_master_v1.jpg`. Captions:
`packaging/pvc_captions_en.srt` (106 cues, from the word timings of the recording).
