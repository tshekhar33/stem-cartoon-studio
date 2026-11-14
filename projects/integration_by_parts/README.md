# Integration by Parts in One Picture

Long-form 16:9 concept film for Neutron & Numbers, 5:30.7, locked to the owner's ElevenLabs
recording (voice "Liam") of `script_v2.txt`. It is drawn in the radians film's series style at
the owner's request, with the studio's guide Delta. Every animation cue is an absolute time
taken from the word-level alignment of that recording.

**Status, 2026-10-20:** the owner approved the 480p proof, and the 1080p upload master and English
captions are rendered and checked. Nothing has been published.

| Item | Where |
|---|---|
| Master (1080p30, H.264 + AAC) | `/mnt/project-files/integration_by_parts/renders/ibp_master_v1_1080p.mp4`, video stream MD5 `9bb3b9fe4d1deaae63147cfccacfe2a4` (see `proof/QA-REPORT-v1.md`) |
| Captions (English, 125 cues) | `packaging/ibp_captions_en.srt`, copy beside the master |
| Proof (480p30, H.264 + AAC) | `/mnt/project-files/integration_by_parts/renders/ibp_preview_v1_480p.mp4`, SHA-256 `20c3595eacc2ddf23b46d7f243ac52d7099b6af52b16e6363c99a50351aeeb6c` (render outputs are not committed) |
| Script (4,741 characters, 18 paragraphs) | `script_v2.txt` |
| Voiceover as delivered | `public/audio/voiceover_elevenlabs_liam_v1.mp3` (315.951 s, mono 44.1 kHz, MD5 `d00e40e746f8d2ebf68f26b3ae99202f`) |
| Voiceover used in the film | `public/audio/voiceover_liam_v1_paused.wav` (318.751 s, rebuilt by `tools/insert_pauses.py`, not committed) |
| Word timings | `analysis/voiceover_v1_word_timings.json` (aligned on the paused voice) |
| Scenes | `src/scenes_a.py` (S01–S04), `src/scenes_b.py` (S05–S08), `src/scenes_c.py` (S09–S12) |
| Chapter clock, theme, shared parts | `src/chapter.py`, `src/timeline.py`, `src/theme.py`, `src/components.py`, `src/film.py` |
| Visual system | `design/VISUAL-SYSTEM.md` |
| Proof QA | `proof/QA-REPORT-v1.md`, `proof/qa_preview_output_v1.txt`, `proof/contact_sheet_v1.jpg` |
| Fact check | `FACT-CHECK.md` |

## Chapters

| Chapter | Starts | Narration |
|---|---|---|
| S01Hook | 0:00.0 | the red area under log x, the bet (½, 1 or 2?), the reveal read off one rectangle |
| S02Promise | 0:25.7 | the formula describes this picture; three promises and the integral that comes back |
| S03Grow | 0:46.5 | a growing rectangle: two strips and a vanishing corner, the product rule |
| S04Sum | 1:24.5 | keep growing: the strips fill the big rectangle minus the small one |
| S05Formula | 1:41.5 | move one strip across: the formula and its minus sign; Brook Taylor, 1715 |
| S06Picture | 2:00.9 | the whole picture at once, traced by Delta; strips count as negative when u or v shrinks |
| S07Log | 2:20.7 | u = log x, v = x: red = e − (e − 1) = 1, then the integral of log x for any range |
| S08Mirror | 2:54.6 | second bet: the integral of x eˣ from 0 to 1, the mirror image of the log x region |
| S09Trade | 3:18.4 | every use is a trade; a good and a bad choice of u; LIATE as a rule of thumb |
| S10Table | 3:57.1 | x² eˣ: repeated trades with alternating signs become the D-I table |
| S11Loop | 4:30.2 | eˣ sin x comes back; call it I and solve |
| S12Next | 5:10.4 | product rule backwards, chain rule backwards; 12 s end-screen tail with Delta waving |

## Rebuild on Linux

Dependencies as in `projects/radians_long/README.md` (Manim Community 0.21.0 in
`~/.venv-manim`, pocketsphinx 5.1.1 in `~/.venv-align`, ffmpeg, TeX Live, IBM Plex fonts).

From `projects/integration_by_parts/`:

```bash
# 1. the voice with the guess pauses (lossless; the delivered MP3 is never modified)
python3 tools/insert_pauses.py public/audio/voiceover_elevenlabs_liam_v1.mp3 \
    public/audio/voiceover_liam_v1_paused.wav

# 2. word timings (only when the recording or script changes)
~/.venv-align/bin/python tools/align_voiceover.py public/audio/voiceover_liam_v1_paused.wav \
    script_v2.txt analysis/voiceover_v1_word_timings.json

# 3. render the twelve chapters, four at a time (about 2 minutes at 480p)
RES=854,480 JOBS=4 tools/render_chapters.sh OUT/media

# 4. join them, master the voice to -16 LUFS / true peak <= -1.5 dBTP and mux
#    (absolute paths: ffmpeg's concat list resolves relative paths against its temp folder)
~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/media \
    $PWD/public/audio/voiceover_liam_v1_paused.wav $PWD/OUT/ibp_preview_v1_480p.mp4

# 5. automated QA and a contact sheet every 8 s
~/.venv-manim/bin/python tools/qa_preview.py $PWD/OUT/ibp_preview_v1_480p.mp4 $PWD/OUT/contact_sheet.png
```

For the upload master, run step 3 with `RES=1920,1080` into a new directory, then steps 4 and 5
with a new output name. `tools/stills.py MEDIA_DIR OUT.png t1 t2 ...` grabs stills at absolute
film times straight from the chapter clips.

## Gates (RIGOROUS_STEM_VIDEO_SYSTEM.md)

| Gate | Status | Evidence or gap |
|---|---|---|
| 0 Intake | Pass | plan approved by the owner on 2026-10-20 (plan artifact linked in the project thread); final script `script_v2.txt` |
| 1 Audio forensics | Partial | alignment reproduces every script word (`tools/align_voiceover.py` stops otherwise); pauses and loudness are documented here and in `proof/QA-REPORT-v1.md`; no separate voiceover analysis file |
| 2 Concept and fact check | Pass | `FACT-CHECK.md`; every result shown on screen was re-derived in this session |
| 2 Retention pass | Partial | the script carries a bet at 0:10 and 2:55 and a payoff about every 30–45 s; no written retention plan and no independent viewer review |
| 3 Reference study | Not done | series style reused from the radians film by the owner's request |
| 4 Word-level score | Partial | every cue in `src/` is a word-timing lookup; no separate score document |
| 5 Object lifecycle | Partial | each chapter retires its objects before the next (`Film.retire_all`) or continues from a rebuilt end state; no lifecycle document |
| 6 Visual system | Pass | `design/VISUAL-SYSTEM.md`, with the two documented exceptions |
| 7 Resolved keyframes | Not done | layouts were checked on rendered stills, not drawn first |
| 8 Implementation | Pass | all 12 chapters render with exact frame counts and zero cue overruns |
| 9 Proof QA | Pass, items open | `proof/QA-REPORT-v1.md`. Open: audience comprehension is unverified; three holds of 2.6–3.0 s |
| 10 Master | Pass | `proof/QA-REPORT-v1.md` (master section); one layout change from the proof, recorded there |
| 11 Postmortem | Not started | after publication |

## Known limits

- Delta walks the loop in S11 radians-style, feet on the rim, so he is upside down on its lower
  half.
- The end-screen tail (5:18.8–5:30.7) shows only Delta waving at the lower left, leaving room for
  YouTube end-screen elements.
