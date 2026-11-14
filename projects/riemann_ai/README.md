# AI Proved Part of the Riemann Hypothesis: What It Means

Long-form 16:9 concept film for Neutron & Numbers, 5:09.2, locked to the owner's ElevenLabs
recording (voice "Liam") of `script_v1.txt`. It is drawn in the radians and integration-by-parts
series style with the studio's guide Delta. Every animation cue is an absolute time taken from
the word-level alignment of that recording.

**Status, 2026-10-22:** the owner approved the 480p proof ("thats great go ahead with hq"), and the
1080p upload master and English captions are rendered and checked. Nothing has been published.

| Item | Where |
|---|---|
| Master (1080p30, H.264 + AAC) | `/mnt/project-files/riemann_ai/renders/riemann_master_v1_1080p.mp4`, SHA-256 `a23cd5c962af0ecdb94aba4e6656d22b8b5b046824df67e3d4be0c86269fe1ee`, video stream MD5 `58202cc5262a4308914b714fde55affa` (see `proof/QA-REPORT-v1.md`) |
| Captions (English, 104 cues) | `packaging/riemann_captions_en.srt`, copy beside the master |
| Proof (480p30, H.264 + AAC) | `/mnt/project-files/riemann_ai/renders/riemann_preview_v1_480p.mp4`, SHA-256 `4b95c8a68c19340f41d82f43214e055b6b044430f6417bbd3a935293c24f2f16` (render outputs are not committed) |
| Plan (approved 2026-10-21) | https://claude.ai/artifact/NNp7W2TdXMiP7JSd99jUyf |
| Script (4,782 characters, 24 paragraphs) | `script_v1.txt` |
| Voiceover as delivered | `public/audio/voiceover_elevenlabs_liam_v1.mp3` (292.989 s, mono 44.1 kHz, -25.6 LUFS, MD5 `1f55b74ee40370b5c9c0e201235e3f2f`) |
| Voiceover used in the film | `public/audio/voiceover_liam_v1_paused.wav` (297.189 s, rebuilt by `tools/insert_pauses.py`, not committed) |
| Word timings | `analysis/voiceover_v1_word_timings.json` (aligned on the paused voice) |
| Computed data (zeros, waves, η partial sums, li) | `analysis/riemann_data.json`, written by `tools/compute_data.py` |
| Scenes | `src/scenes_a.py` (S01–S05), `src/scenes_b.py` (S06–S09), `src/scenes_c.py` (S10–S13), `src/scenes_d.py` (S14–S17) |
| Chapter clock, theme, shared parts | `src/chapter.py`, `src/timeline.py`, `src/theme.py`, `src/components.py`, `src/film.py` |
| Visual system | `design/VISUAL-SYSTEM.md` |
| Proof and master QA | `proof/QA-REPORT-v1.md`, `proof/qa_preview_output_v1.txt`, `proof/qa_master_output_v1.txt`, `proof/contact_sheet_v1.jpg`, `proof/contact_sheet_master_v1.jpg` |
| Fact check | `FACT-CHECK.md` |

## Chapters

| Chapter | Starts | Narration |
|---|---|---|
| S01Hook | 0:00.0 | 78,498 primes up to a million; bet 1 (how far off is Gauss's guess?); the answer, 130; luck or pattern |
| S02Promise | 0:28.9 | two promises: waves that make the steps, and the wall |
| S03Euler | 0:36.6 | 1 + 1/4 + 1/9 + … settles on π²/6 |
| S04Product | 0:51.4 | the same sum rebuilt from primes alone (Euler product) |
| S05Smooth | 1:11.6 | the sum is smooth, the primes jump |
| S06Arrows | 1:17.3 | complex s: each term is an arrow with a size and a turn (i^i callback) |
| S07Spiral | 1:40.4 | the arrow chain curls into the first zero, ½ + 14.13i |
| S08Zeros | 1:56.8 | the next zeros, 21.02 and 25.01 |
| S09Line | 2:02.6 | bet 2: scattered or lined up; more than 12 trillion checked, all on the line; what if one is off? |
| S10Waves | 2:20.2 | each zero adds a wave; 10 waves wobble, 100 snap into steps at the primes |
| S11Growth | 2:35.8 | the real part sets how fast a wave grows: √x against x^0.9 |
| S12Strip | 2:57.1 | how far off the line? the strip, 1896, no straight wall since |
| S13Papers | 3:17.9 | 722 machine-written papers; a narrower prison; "a surprising synthesis of well-known ideas" |
| S14TwoWalls | 3:39.2 | two papers: 1/8–7/8 (199 pages, Lean-checked) and 1/12–11/12 (49 pages, not checked) |
| S15Buys | 4:10.9 | what a 7/8 wall buys: the error stays under x^(7/8); Radziwiłł's line |
| S16Limits | 4:27.5 | not peer reviewed; "horribly written"; Sarnak waits for every detail; "I thought it was solved" |
| S17Gap | 4:42.0 | not RH; a new wall from old ideas; the gap from 7/8 to ½; 12 s end-screen tail with Delta waving |

## Rebuild on Linux

Dependencies as in `projects/radians_long/README.md` (Manim Community 0.21.0 in
`~/.venv-manim`, pocketsphinx 5.1.1 in `~/.venv-align`, ffmpeg, TeX Live, IBM Plex fonts), plus
mpmath in `~/.venv-math` for the data step.

From `projects/riemann_ai/`:

```bash
# 1. the voice with the guess pauses (lossless; the delivered MP3 is never modified)
python3 tools/insert_pauses.py public/audio/voiceover_elevenlabs_liam_v1.mp3 \
    public/audio/voiceover_liam_v1_paused.wav

# 2. word timings (only when the recording or script changes)
~/.venv-align/bin/python tools/align_voiceover.py public/audio/voiceover_liam_v1_paused.wav \
    script_v1.txt analysis/voiceover_v1_word_timings.json

# 3. computed data (only when the maths changes; a few minutes)
~/.venv-math/bin/python tools/compute_data.py analysis/riemann_data.json

# 4. render the seventeen chapters, four at a time (about 2 minutes at 480p)
RES=854,480 JOBS=4 tools/render_chapters.sh OUT/media

# 5. join them, master the voice to -16 LUFS / true peak <= -1.5 dBTP and mux
#    (absolute paths: ffmpeg's concat list resolves relative paths against its temp folder)
~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/media \
    $PWD/public/audio/voiceover_liam_v1_paused.wav $PWD/OUT/riemann_preview_v1_480p.mp4

# 6. automated QA and a contact sheet every 8 s
~/.venv-manim/bin/python tools/qa_preview.py $PWD/OUT/riemann_preview_v1_480p.mp4 $PWD/OUT/contact_sheet.png
```

For the upload master, run step 4 with `RES=1920,1080` into a new directory, then steps 5 and 6
with a new output name (`OUT/media_1080`, `riemann_master_v1_1080p.mp4`; about 7 minutes with four
jobs). Captions: `python3 tools/make_captions.py analysis/voiceover_v1_word_timings.json
packaging/riemann_captions_en.srt`. `tools/stills.py MEDIA_DIR OUT.png t1 t2 ...` grabs stills at absolute
film times straight from the chapter clips. Test renders use `RES=426,240` (libx264 needs an even
width).

## Gates (RIGOROUS_STEM_VIDEO_SYSTEM.md)

| Gate | Status | Evidence or gap |
|---|---|---|
| 0 Intake | Pass | plan approved by the owner on 2026-10-21; script `script_v1.txt` recorded by the owner |
| 1 Audio forensics | Partial | alignment reproduces every script word (`tools/align_voiceover.py` stops otherwise); a free decode with pocketsphinx's default language model matched 78% of words with every paragraph present (no Whisper: its model host is blocked here); pauses and loudness documented in `proof/QA-REPORT-v1.md` |
| 2 Concept and fact check | Pass, one note | `FACT-CHECK.md`; quotes re-checked against Quanta on 2026-10-21. Note: Quanta gives both 722 papers and 377 results for the 6 October release |
| 2 Retention pass | Partial | bets at 0:10 and 2:05, a "but" turn about every 60 s; no independent viewer review |
| 3 Reference study | Not done | series style reused by the owner's earlier request |
| 4 Word-level score | Partial | every cue in `src/` is a word-timing lookup; no separate score document |
| 5 Object lifecycle | Partial | each chapter retires its objects (`Film.retire_all`, Delta kept) or continues from a rebuilt end state; the QA cut check finds no jumps; no lifecycle document |
| 6 Visual system | Pass | `design/VISUAL-SYSTEM.md` |
| 7 Resolved keyframes | Not done | layouts were checked on rendered stills, not drawn first |
| 8 Implementation | Pass | all 17 chapters render with exact frame counts and zero cue overruns |
| 9 Proof QA | Pass, items open | `proof/QA-REPORT-v1.md`. Open: audience comprehension unverified; two holds of 2.5–2.7 s |
| 10 Master | Pass | `proof/QA-REPORT-v1.md` (master section); one Delta pose fix at the S08→S09 cut since the proof |
| 11 Postmortem | Not started | after publication |

## Known limits

- The zero-free slivers of 1896 (S12 on) are schematic: width 0.16 / ln(t + 2.8), the right shape
  (narrowing like 1/log t) but not the proven constant.
- The narration says each zero adds a wave to "Gauss's curve"; the curve drawn in S10 is Riemann's
  refined smooth curve (sum over n ≤ 3 of μ(n)/n · li-type terms), labelled "smooth guess", because
  that is the curve the waves actually correct.
- The S14 zoom panel magnifies real parts ¾ to 1 and heights 36 to 60 of the strip so the 7/8 and
  11/12 walls can be told apart; the sliver is left out of the zoom.
- Delta does not ride the arrow chain in S07; it points from the lane.
- The end-screen tail (4:57.4–5:09.2) shows only Delta waving at the lower left, leaving room for
  YouTube end-screen elements.
