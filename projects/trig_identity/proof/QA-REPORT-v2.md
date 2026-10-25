# QA report: v2 (480p check and 1080p master)

The owner rated proof v1 below the radians film and asked for a self-evaluation, improvements and
an HQ render (2026-10-25). The gaps found and what changed are in `design/VISUAL-SYSTEM.md`.

| File | Video stream MD5 | Audio stream MD5 |
|---|---|---|
| `/mnt/project-files/trig_identity/renders/ti_master_v1_1080p.mp4` (35,099,694 bytes, local SHA-256 `84b6e1505c7f638876466f2d8ccc87612b0beaad1f4a9bd5a386b274d6980612`) | `89b02857a8b6dfccd7cdc5e243409dba` | `becabc52563728a43a0e0fc437e3da4c` |
| `/mnt/project-files/trig_identity/renders/ti_preview_v2_480p.mp4` (local SHA-256 `94db5ed6e4fa3b3f5378b10c79eeba52376560d7fa9496ff6d45aa09a0977cfd`) | `aa470ba129ee33267c46b427f4b3d40a` | `becabc52563728a43a0e0fc437e3da4c` |
| `/mnt/project-files/trig_identity/renders/ti_captions_en.srt` (121 cues) | identical to `packaging/ti_captions_en.srt` | |

Stream MD5s are equal on the local renders and the shared copies. `ti_preview_v1_480p.mp4` is
untouched. The master differs from the 480p check in one detail found while checking master
frames: in S07, S10 and S13 the flying rectangle now passes under the formula text (z = −1), so
the 1 it lands on stays readable during the flight.

Full tool output: `qa_preview_output_v2.txt`, `assemble_output_v2.txt`, `qa_master_output_v1.txt`,
`assemble_master_output_v1.txt`; stills every 8 s: `contact_sheet_v2.jpg`,
`contact_sheet_master_v1.jpg`.

## Commands

```
RES=854,480 JOBS=8 tools/render_chapters.sh OUT/v2_480
~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/v2_480 public/audio/voiceover_elevenlabs_liam_v1_paused.wav OUT/proof/ti_preview_v2_480p.mp4
~/.venv-manim/bin/python tools/qa_preview.py OUT/proof/ti_preview_v2_480p.mp4 OUT/proof/contact_sheet_v2.jpg
RES=1920,1080 JOBS=4 tools/render_chapters.sh OUT/master
~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/master public/audio/voiceover_elevenlabs_liam_v1_paused.wav OUT/proof/ti_master_v1_1080p.mp4
~/.venv-manim/bin/python tools/qa_preview.py OUT/proof/ti_master_v1_1080p.mp4 OUT/proof/contact_sheet_master_v1.jpg
python3 tools/make_captions.py analysis/voiceover_v1_word_timings.json packaging/ti_captions_en.srt
```

## Automated gates (both files)

| Gate | 480p check v2 | 1080p master |
|---|---|---|
| Container | 854×480, 30 fps H.264; AAC 48 kHz stereo | 1920×1080, 30 fps H.264; AAC 48 kHz stereo; 362.767 s |
| Frames decoded vs film clock | 10,883 = 10,883 | 10,883 = 10,883 |
| Per-chapter frames vs clock | 16/16 exact | 16/16 exact |
| CUE-OVERRUN | none | none |
| Chapter cuts, whole frame / busiest 8×8 block | 15/15 ok, 15/15 ok | 15/15 ok, 15/15 ok |
| Holds ≥ 2.5 s with only the background moving | 0 | 0 |
| True freezes ≥ 1 s | 0 | 0 |
| Loudness | −15.9 LUFS, TP −1.8 dBTP, LRA 2.5 LU | −15.9 LUFS, TP −1.8 dBTP, LRA 2.5 LU |

## Problems found and fixed during v2

1. S07 overran a cue by 0.07 s after the two-step flip was added; the two steps now take 0.55 s
   and 0.5 s.
2. Dimming the "÷ cos A" and "÷ sin A" chips with `set_color` turned them into grey blocks; they
   now fade to 35 % opacity instead.
3. The S09 sec rectangle's right label touched the frame edge; the rectangle moved 0.55 units left.
4. The S16 recap row ran off the left edge after it was enlarged; it now fits a 11.6-unit width.
5. The flying rectangle covered the 1 it lands on for a few frames (see above).

## Not done

- Original question-paper screenshots: cbse.gov.in and cbseacademic.nic.in are blocked by the
  network policy; the typed question cards stand in until the owner uploads them.
