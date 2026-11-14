# Two Arrows, One Plane: Span, Independence and a Basis

Long-form 16:9 concept film for Neutron & Numbers, 3:26.3, locked to the owner's ElevenLabs
recording (voice "Liam") uploaded on 2026-10-24 as "a video on linear geometry". It is drawn in
the radians, integration-by-parts, Riemann and product-vs-chain series style with the studio's
guide Delta. Every animation cue is an absolute time taken from the word-level alignment of that
recording. The working title above is a placeholder; title and thumbnail are not made yet.

**Status, 2026-10-24:** the owner approved the 480p proof v1 ("excellent, render in hq"); the
1080p master v1 and English captions are rendered, checked and delivered. Nothing has been
published. Title, thumbnails and the description/chapters/tags packaging are not made yet.

The shared folder re-muxes MP4 containers after a copy, so a file's SHA-256 there differs from the
local render; the stream MD5s below are the stable identity (checked equal on both copies).

| Item | Where |
|---|---|
| Master (1080p30, H.264 + AAC) | `/mnt/project-files/linear_geometry/renders/lg_master_v1_1080p.mp4`, video stream MD5 `585a5762e4454104970415c50d0849f2`, audio stream MD5 `833205b21015419002a0f59765d864f9` |
| Captions (English, 73 cues) | `packaging/lg_captions_en.srt`, copied beside the master as `lg_captions_en.srt` |
| Proof (480p30, H.264 + AAC) | `/mnt/project-files/linear_geometry/renders/lg_preview_v1_480p.mp4`, video stream MD5 `4081c9d75ca1c2de0d112e87247f412d`, audio stream MD5 `833205b21015419002a0f59765d864f9` (render outputs are not committed) |
| Analysis of the recording and the plan | `ANALYSIS.md` |
| Words (transcribed from the audio, no script was supplied) | `script_v1_transcript.txt` (3,037 characters, 12 paragraphs = 12 chapters) |
| Voiceover as delivered | `public/audio/voiceover_elevenlabs_liam_v1.mp3` (186.514 s, mono 44.1 kHz, MD5 `3b46d773fed3433d653233c60036ccde`) |
| Voiceover used in the film | `public/audio/voiceover_liam_v1_paused.wav` (194.314 s, rebuilt by `tools/insert_pauses.py`, not committed) |
| Word timings | `analysis/voiceover_v1_word_timings.json` (510 words, aligned on the paused voice); every cue in `analysis/cue_log_v1.tsv` |
| Scenes | `src/scenes_a.py` (S01–S04), `src/scenes_b.py` (S05–S08), `src/scenes_c.py` (S09–S12) |
| Chapter clock, theme, shared parts | `src/chapter.py`, `src/timeline.py`, `src/theme.py`, `src/components.py`, `src/stage.py` (the standing set), `src/film.py` |
| Visual system | `design/VISUAL-SYSTEM.md` |
| Proof and master QA | `proof/QA-REPORT-v1.md`, `proof/qa_preview_output_v1.txt`, `proof/contact_sheet_v1.jpg`, `proof/qa_master_output_v1.txt`, `proof/contact_sheet_master_v1.jpg` |
| Fact check | `FACT-CHECK.md` |

## Chapters

| Chapter | Starts | Narration |
|---|---|---|
| S01Hook | 0:00.0 | two arrows print a flower (on screen from frame 0); v turns onto 2u and every printed point slides onto one line; both commands still work; 2D → 1D? |
| S02Target | 0:10.2 | a target off the line; longer moves only slide; teaser card (three arrows, one adds nothing?); the head passes the target both ways, the closest gap stays 2.0 lengths of u |
| S03Recipe | 0:30.3 | recap card: stretch ×2, reverse ×(−1), tip to tail, the endpoint is the result |
| S04Twice | 0:36.8 | prediction; v = 2u; one v and two u land on the same point; −u + 2v = −u + 2(2u) = 3u; au + bv = (a + 2b)u |
| S05Line | 0:57.1 | longer, shorter, forward, backward: all on the line; no sideways move; the collapse replayed; linearly dependent; the span is the whole line |
| S06Repair | 1:18.9 | v turns back up; prediction (whole surface or wider strip?); scale v to the target's height, slide along u: 1.5u + 2v; the target moves above, below, farther and the construction follows live |
| S07Plane | 1:38.3 | the span fills the plane; linearly independent; v ≠ ku, u ≠ kv; the new direction |
| S08Third | 1:47.7 | the teaser returns; w appears; 2u + 2v and 2w reach one point; one address per point?; w = u + v, the two journeys meet |
| S09Redundant | 2:09.8 | w removed, every target still reachable; recipes per point many → one, span plane → plane; redundant; the rebuild test |
| S10Basis | 2:24.5 | basis; coordinates teaser with addresses; subscribe (Delta waves); the amount slider (any real amount, negatives); the window |
| S11Reverse | 2:42.2 | final prediction; v turns to −v; plane or line?; (−1)(−v) = v; 1.5u + 2v = 1.5u − 2(−v) rebuilds the old target; still independent |
| S12Close | 3:07.0 | the flower reprinted with u and −v; one direction alone sweeps only the line; 12 s end-screen tail with Delta waving |

## Rebuild on Linux

Dependencies as in `projects/radians_long/README.md` (Manim Community 0.21.0 in
`~/.venv-manim`, pocketsphinx 5.1.1 in `~/.venv-align`, ffmpeg, TeX Live, IBM Plex fonts).

From `projects/linear_geometry/`:

```bash
# 1. the voice with the thinking pauses (lossless; the delivered MP3 is never modified)
python3 tools/insert_pauses.py public/audio/voiceover_elevenlabs_liam_v1.mp3 \
    public/audio/voiceover_liam_v1_paused.wav

# 2. word timings (only when the recording or the words change)
~/.venv-align/bin/python tools/align_voiceover.py public/audio/voiceover_liam_v1_paused.wav \
    script_v1_transcript.txt analysis/voiceover_v1_word_timings.json

# 3. render the twelve chapters, four at a time (about 1 minute at 480p)
RES=854,480 JOBS=4 tools/render_chapters.sh OUT/media

# 4. join them, master the voice to -16 LUFS / true peak <= -1.5 dBTP and mux
#    (absolute paths: ffmpeg's concat list resolves relative paths against its temp folder)
~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/media \
    $PWD/public/audio/voiceover_liam_v1_paused.wav $PWD/OUT/lg_preview_v1_480p.mp4

# 5. automated QA and a contact sheet every 8 s
~/.venv-manim/bin/python tools/qa_preview.py $PWD/OUT/lg_preview_v1_480p.mp4 $PWD/OUT/contact_sheet.png

# master (after approval; about 2 minutes for the twelve chapters, four at a time)
RES=1920,1080 JOBS=4 tools/render_chapters.sh OUT/media1080
~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/media1080 \
    $PWD/public/audio/voiceover_liam_v1_paused.wav $PWD/OUT/lg_master_v1_1080p.mp4
~/.venv-manim/bin/python tools/qa_preview.py $PWD/OUT/lg_master_v1_1080p.mp4 $PWD/OUT/contact_sheet_master.png

# captions from the word timings
python3 tools/make_captions.py analysis/voiceover_v1_word_timings.json packaging/lg_captions_en.srt
```

`tools/stills.py MEDIA OUT.png t1 t2 ...` pulls stills at film times from the chapter clips.
Test renders need an even width (`RES=640,360`); 427×240 fails in the encoder.

## Gates (proof v1 and master v1)

The master is the same source rendered at 1920×1080 with no changes; every gate below holds for
both (master details in `proof/QA-REPORT-v1.md`).

| Gate | Result |
|---|---|
| Frames per chapter equal the narration clock | pass, 12/12, total 6,189 = 206.300 s |
| Cues late by more than one frame | none |
| Chapter cuts (whole frame and busiest 8×8 block) | 11/11 clean |
| Holds of 2.5 s or more with only the ambient layer moving | 0 |
| Loudness | -15.9 LUFS integrated, true peak -2.0 dBTP, LRA 3.4 LU (voice gain +6.9 dB) |
| Container | proof 854×480, master 1920×1080; 30 fps H.264, AAC 48 kHz stereo, 206.300 s |
| Bottom 12 % (platform UI) | only Delta and the ambient arrows |
| Maths on screen checked by computation | pass (`FACT-CHECK.md`) |
| Owner review of the proof | approved 2026-10-24 |

## Known limits

- No script text was supplied; the words were transcribed from the recording (pocketsphinx free
  decoding, then grammar and forced-alignment checks). Three spots were settled acoustically
  ("The gap stays.", "prediction", "fast"); captions should be rebuilt from the owner's script
  if it arrives.
- The pattern in S01 and S12 is a hypotrochoid (R = 8, r = 3, d = 5) stored as recipes, so it is
  reprinted exactly with any v; it is decoration, not something the narration names.
- Gap and odometer numbers in S02 are in lengths of u.
- The recording signals its end at 2:28 (coordinates teaser and subscribe), 46 s before the last
  word; see `ANALYSIS.md`.
