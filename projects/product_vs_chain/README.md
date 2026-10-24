# The Product Rule Throws Away a Term. The Chain Rule Doesn't.

Long-form 16:9 concept film for Neutron & Numbers, 5:02.6, locked to the owner's ElevenLabs
recording (voice "Liam") of `script_v2.txt`. It is drawn in the radians, integration-by-parts and
Riemann series style with the studio's guide Delta. Every animation cue is an absolute time taken
from the word-level alignment of that recording.

**Status, 2026-10-24:** the owner approved the 480p proof ("go ahead with hq render"), and the
1080p upload master and English captions are rendered and checked. Nothing has been published.

The shared folder re-muxes MP4 containers after a copy, so a file's SHA-256 there differs from the
local render; the stream MD5s below are the stable identity (checked equal on both copies).

| Item | Where |
|---|---|
| Master (1080p30, H.264 + AAC) | `/mnt/project-files/product_vs_chain/renders/pvc_master_v1_1080p.mp4`, video stream MD5 `d2717e589e3f94f6d51a2b39811be3bf`, audio stream MD5 `25d7df62ea507892afa81af44a25c826` |
| Captions (English, 106 cues) | `packaging/pvc_captions_en.srt`, copy beside the master |
| Proof (480p30, H.264 + AAC) | `/mnt/project-files/product_vs_chain/renders/pvc_preview_v1_480p.mp4`, video stream MD5 `e3652f3122817b87b62fa9118b0a62d4` (render outputs are not committed) |
| Script (4,379 characters, 15 paragraphs) | `script_v2.txt`; `script_v1.txt` is superseded (its opening was obvious to this audience) |
| Review and stronger version of the GPT package | https://claude.ai/artifact/2RRFvcNMGh1f8XdReErVZK |
| Voiceover as delivered | `public/audio/voiceover_elevenlabs_liam_v2.mp3` (285.309 s, mono 44.1 kHz, -26.0 LUFS, MD5 `32bc481474846e4742b8141331c6ae55`) |
| Voiceover used in the film | `public/audio/voiceover_liam_v2_paused.wav` (290.609 s, rebuilt by `tools/insert_pauses.py`, not committed) |
| Word timings | `analysis/voiceover_v2_word_timings.json` (832 words, aligned on the paused voice) |
| Scenes | `src/scenes_a.py` (S01–S04), `src/scenes_b.py` (S05–S07), `src/scenes_c.py` (S08–S10), `src/scenes_d.py` (S11–S13) |
| Chapter clock, theme, shared parts | `src/chapter.py`, `src/timeline.py`, `src/theme.py`, `src/components.py`, `src/film.py` |
| Visual system | `design/VISUAL-SYSTEM.md` |
| Proof and master QA | `proof/QA-REPORT-v1.md`, `proof/qa_preview_output_v1.txt`, `proof/qa_master_output_v1.txt`, `proof/contact_sheet_v1.jpg`, `proof/contact_sheet_master_v1.jpg` |
| Fact check | `FACT-CHECK.md` |
| Thumbnails (plan stage) | `packaging/` (A–E; D recommended with the title above) |

## Chapters

| Chapter | Starts | Narration |
|---|---|---|
| S01Third | 0:00.0 | the familiar rule on screen at frame 0; the dropped third term; the exact change, term by term |
| S02Check | 0:17.8 | "multiplying the derivatives"; x² · x³ at x = 1, step 0.1: 2.1 + 3.31 + 0.6951 = 6.1051, the true slope |
| S03Shrink | 0:40.3 | steps 0.01 and 0.001; the third term falls tenfold; → 0 gives 5; inside it, 2 × 3 = 6 × Δx → 0 |
| S04Thesis | 1:05.9 | product form with its third term against the chain's exact form with an empty slot |
| S05Rect | 1:14.2 | the rectangle: strips g·Δf and f·Δg, corner Δf·Δg; integration-by-parts callback; the corner is the third term |
| S06Dies | 1:38.5 | Δf ≈ f′Δx; corner f′g′Δx²; divide by Δx once: strips survive, corner dies; (fg)′ = f′g + fg′ |
| S07Second | 1:58.5 | the corner returns in the second derivative: (fg)″ = f″g + 2f′g′ + fg″; x² · x³ at 1: 20 = 2 + 12 + 6 |
| S08Chain | 2:25.9 | x → u → y on three number lines; one nudge handed down; Δy/Δx = Δy/Δu · Δu/Δx, exact while Δu ≠ 0 |
| S09Stretch | 2:54.2 | ratios become slopes (outer at u(x), inner); stretched twice; in a product the overlap corner dies |
| S10Squares | 3:14.5 | square of side f + g minus square of side f − g leaves four f × g rectangles |
| S11Expand | 3:32.0 | two chain rules give fg′ + gf′; the sums inside the squares split into four pieces, two cancel, two are the strips |
| S12Logs | 4:07.0 | ln(fg) = ln f + ln g; growth rates add; price +2 %, sales +3 %, revenue ≈ +5 % (the 0.06 % is the corner) |
| S13Quotient | 4:36.2 | logs need f, g > 0, the rectangle does not; ln(f/g) gives the quotient rule's minus sign; 12 s end-screen tail with Delta waving |

## Rebuild on Linux

Dependencies as in `projects/radians_long/README.md` (Manim Community 0.21.0 in
`~/.venv-manim`, pocketsphinx 5.1.1 in `~/.venv-align`, ffmpeg, TeX Live, IBM Plex fonts).

From `projects/product_vs_chain/`:

```bash
# 1. the voice with the reveal pauses (lossless; the delivered MP3 is never modified)
python3 tools/insert_pauses.py public/audio/voiceover_elevenlabs_liam_v2.mp3 \
    public/audio/voiceover_liam_v2_paused.wav

# 2. word timings (only when the recording or script changes)
~/.venv-align/bin/python tools/align_voiceover.py public/audio/voiceover_liam_v2_paused.wav \
    script_v2.txt analysis/voiceover_v2_word_timings.json

# 3. render the thirteen chapters, four at a time (about 1.5 minutes at 480p)
RES=854,480 JOBS=4 tools/render_chapters.sh OUT/media

# 4. join them, master the voice to -16 LUFS / true peak <= -1.5 dBTP and mux
#    (absolute paths: ffmpeg's concat list resolves relative paths against its temp folder)
~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/media \
    $PWD/public/audio/voiceover_liam_v2_paused.wav $PWD/OUT/pvc_preview_v1_480p.mp4

# 5. automated QA and a contact sheet every 8 s
~/.venv-manim/bin/python tools/qa_preview.py $PWD/OUT/pvc_preview_v1_480p.mp4 $PWD/OUT/contact_sheet.png

# master: RES=1920,1080 JOBS=4 tools/render_chapters.sh OUT/media1080 (about 6 minutes),
# then steps 4-5 on OUT/media1080 with a pvc_master_v1_1080p.mp4 name, and the captions:
python3 tools/make_captions.py analysis/voiceover_v2_word_timings.json packaging/pvc_captions_en.srt
```

`tools/stills.py MEDIA OUT.png t1 t2 ...` pulls stills at film times from the chapter clips.

## Gates (proof v1 and master v1)

| Gate | Result |
|---|---|
| Frames per chapter equal the narration clock | pass, 13/13, total 9,078 = 302.600 s (proof and master) |
| Cues late by more than one frame | none |
| Chapter cuts (whole frame and busiest 8×8 block) | 12/12 clean |
| Holds of 2.5 s or more with only the ambient layer moving | 0 |
| Loudness | -15.9 LUFS integrated, true peak -1.9 dBTP, LRA 2.9 LU |
| Container | proof 854×480, master 1920×1080; 30 fps H.264, AAC 48 kHz stereo, 302.600 s |
| Bottom 12 % (platform UI) | only Delta and the ambient corners |
| Maths on screen checked by computation | pass (`FACT-CHECK.md`) |
| Owner review of the proof | approved 2026-10-24 |

## Known limits

- The rectangle's growth (Δf, Δg) is drawn exaggerated so the strips and corner can be seen; the
  labels carry the algebra, not the proportions.
- The table rounds to four decimals (0.0609 is 0.060905; 5.1010 is 5.101005).
- In S12 the 0.06 % note ("the corner, 2 % × 3 %") is on screen but not narrated.
- The thumbnails in `packaging/` are from the plan stage; redraw from film frames if wanted.
