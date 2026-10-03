# Why Calculus Needs Radians Instead of Degrees

Long-form 16:9 explainer for Neutron & Numbers, 5:14.5, locked to the owner's ElevenLabs
recording of `script_v3.txt`. Every animation cue is an absolute time taken from the word-level
alignment of that recording.

**Status, 2026-10-03:** the 480p proof is rendered and has passed the automated and visual
checks below. It is waiting for the owner's review. The 1080p upload master has not been
rendered, and nothing has been published.

| Item | Where |
|---|---|
| Proof (480p30, H.264 + AAC) | `/mnt/project-files/radians_long/renders/radians_preview_v1_480p.mp4`, SHA-256 `218375533e7b2d3c92518e1125374c842900ca41aaa725b0ffa618af716e0160` as assembled; the stored copy also carries a content-credentials box, so identify it by its stream MD5s in `proof/QA-REPORT-v1.md` (render outputs are not committed) |
| Script (4,766 characters, 17 paragraphs) | `script_v3.txt` |
| Voiceover as delivered | `public/audio/voiceover_elevenlabs_adam_v1.mp3` |
| Word timings | `analysis/voiceover_v1_word_timings.json` |
| Scenes | `src/scenes_a.py` (S01–S03), `src/scenes_b.py` (S04–S07), `src/scenes_c.py` (S08–S12) |
| Chapter clock, theme, shared constructors | `src/chapter.py`, `src/theme.py`, `src/timeline.py`, `src/components.py` |
| Proof QA | `proof/QA-REPORT-v1.md`, `proof/contact_sheet_v1.jpg` |

## Rebuild on Linux

Dependencies (Ubuntu 24.04, Python 3.11, ffmpeg already present):

```bash
apt-get install -y libpango1.0-dev pkg-config texlive-latex-base texlive-latex-extra \
    texlive-fonts-recommended dvisvgm fonts-ibm-plex
python3 -m venv ~/.venv-manim && ~/.venv-manim/bin/pip install --upgrade pip setuptools wheel \
    && ~/.venv-manim/bin/pip install manim            # Manim Community 0.21.0
python3 -m venv ~/.venv-align && ~/.venv-align/bin/pip install pocketsphinx   # 5.1.1
```

From `projects/radians_long/`:

```bash
# 1. word timings (only when the recording or script changes; reproduces the committed file exactly)
~/.venv-align/bin/python tools/align_voiceover.py public/audio/voiceover_elevenlabs_adam_v1.mp3 \
    script_v3.txt analysis/voiceover_v1_word_timings.json

# 2. render the twelve chapters, four at a time, each in its own media dir (about 2 minutes at 480p)
RES=854,480 JOBS=4 tools/render_chapters.sh OUT/media

# 3. join them, master the voice to -16 LUFS / true peak <= -1.5 dBTP and mux
~/.venv-manim/bin/python tools/assemble_preview.py OUT/media \
    public/audio/voiceover_elevenlabs_adam_v1.mp3 OUT/radians_preview_v1_480p.mp4

# 4. automated QA and a contact sheet every 8 s
~/.venv-manim/bin/python tools/qa_preview.py OUT/radians_preview_v1_480p.mp4 OUT/contact_sheet.png
```

For the upload master, run step 2 with `RES=1920,1080` into a new directory, then steps 3 and 4
on it with a new output name. The chapter clock is frame-exact at 30 fps for any resolution:
`render_chapters.sh` prints `CHAPTER-FRAMES` and any `CUE-OVERRUN` per chapter, and
`assemble_preview.py` refuses to mux if a chapter's frame count differs from the clock.
`tools/sheet.py CLIP START OUT.png t1 t2 ...` grabs stills at absolute film times.

## Gates (RIGOROUS_STEM_VIDEO_SYSTEM.md)

| Gate | Status | Evidence or gap |
|---|---|---|
| 0 Intake | Pass | `PROJECT-BRIEF.md` |
| 1 Audio forensics | Pass | `analysis/VOICEOVER-ANALYSIS.md`, word timings reproduced by `tools/align_voiceover.py` |
| 2 Concept and fact check | Pass | `FACT-CHECK.md`. The study figure was checked against the paper during topic research; it was not re-fetched in the production session |
| 2 Retention pass | Partial | `analysis/RETENTION-PLAN.md`; the silent phone-size review is a self-review, not an independent viewer |
| 3 Reference study | Partial | `research/VISUAL-REFERENCE-STUDY.md` states principles; no frame-level study of specific reference videos was made for this film |
| 4 Word-level score | Pass (self-assessed) | `analysis/WORD-LEVEL-VISUAL-SCORE.md`; every cue in `src/` is a word-timing lookup |
| 5 Object lifecycle | Pass | `analysis/OBJECT-LIFECYCLE.md` |
| 6 Visual system | Pass | `design/VISUAL-SYSTEM.md`, including the last-three-projects similarity check |
| 7 Resolved keyframes | Partial | `design/RESOLVED-KEYFRAMES.md` was checked on production renders, not drawn before animation |
| 8 Implementation | Pass | all 12 chapters render end to end with exact frame counts and zero cue overruns |
| 9 Proof QA | Pass, two items open | `proof/QA-REPORT-v1.md`. Open: no accepted film of this format exists in the repo for the motion-density comparison; audience comprehension is unverified |
| 10 Master | Not started | waits for the owner's approval of the proof |
| 11 Postmortem | Partial | `POSTMORTEM.md`; YouTube Studio data does not exist before publication |

## Known limits of this proof

- It runs 5:14, shorter than the 6:47 planned for the script draft and the 6–10 minutes in
  `RETENTION_PLAYBOOK.md`, because the recording is brisker (168 words a minute) than the plan assumed.
- The film ends 0.5 s after the last word. A YouTube end screen pointing to the i^i video needs
  5–20 s of extra picture; that tail is not in this proof.
- Six stretches of 2.5–3.4 s change nothing on screen except the background ripples
  (the longest at 4:52.5). None reaches the 5 s limit that requires inspection.
- The 1° slice and the zoom insets are small on a phone screen.
- The mix measures -15.9 LUFS integrated, true peak -2.0 dBTP, LRA 3.8 LU (the recording: -22.5
  LUFS, -1.0 dBTP, 4.1 LU). Reaching that needs +3.8 dB and a limiter, which reduces 1.6% of
  10 ms speech windows by more than 1 dB and none by more than 5.1 dB.
- No captions file yet; it belongs to the master step.
