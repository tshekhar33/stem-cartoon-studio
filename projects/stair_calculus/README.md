# Stair calculus: "How to Add a Million Blocks With One Subtraction" (working title)

Remake of the beats of Sohil Rathi's "The Missing Half of Calculus" (owner's ask: same hook and timeline) in our
own words and art. Plan doc: https://claude.ai/artifact/QczYPGGHicNZJnzsStSNtP
Voice-over: script v5 (`script/stair_script_v5_studio.txt`) = the owner's Studio rewrite word for word with two
maths fixes; the owner recorded it in ElevenLabs (voice "Dan"), `public/audio/voiceover_owner_v1.mp3`, 305.16 s.

## Maths (all checked)
- 2^0 + ... + 2^19 = 1,048,575 (top 1,048,576 is the very next stair).
- Fibonacci F1..F29 (up to 514,229) = 1,346,268 (F31 = 1,346,269, two stairs past the end).
- Copy two back (1,1,1,2,3,4,6,9,...) 36 terms up to 395,033 = 1,243,523 (a(39) = 1,243,524, three past the end).
- Copy k back: x^(k+1) = x^k + 1 gives 2, 1.618, 1.4656, 1.3803, 1.3247 (plastic), 1.2852, 1.2554; 100 back 1.0343.
- 4 + 8 + 16 + 32 = 64 − 4 = 60. (1 + 1/n)^n: 2, 2.25, 2.44 (n = 4), 2.59 (n = 10), → e.

## Colour = meaning
Cyan a stair (a value), amber a step (how much a stair grows over the one before it), pink failure (e^x
overshooting), green the top / finish and checked answers, coral the bottom / start, violet bases and ratios.
The three hook sums dock top-left and each row turns green with a tick when it is paid off.

## Beat sheet (13 chapters, cut at paragraph gaps, src/chapter.py)
| Chapter | Film time | What moves |
|---|---|---|
| S01Hook | 0:00–0:17 | three sums ticker in, 5 s countdown ring, Nu scribbles, 10-minute timer, calculator counts 85 numbers, "?" card flips to a staircase, sums collapse into "□ − □" |
| S02Area | 0:17–0:33 | area sweep with slices 5 → 80, derivative arrow turns backwards, area becomes a bar F(b) − F(a), Nu walks up F |
| S03Graphics | 0:33–1:01 | graphics menu ULTRA → LOW, the area pixelates into bars, tangent becomes a riser (the step), bars snap into a staircase Nu climbs |
| S04SuperE | 1:01–1:25 | e^x superstar with a live height = slope readout, curve turns into stairs, copy overshoots in pink, badge cracks |
| S05Doubling | 1:25–1:51 | Nu builds 1, 2, 4, 8, 16 by copying the stair it stands on, x2 arcs, stairs = steps rows, e^x ↔ 2^x |
| S06Limit | 1:51–2:11 | (1 + 1/n)^n staircases n = 1, 2, 4, 10, 40 melt into e^x, gauge 2 → 2.25 → 2.44 → 2.59 → e |
| S07Fibonacci | 2:11–2:47 | fake ending (letterbox, credits) glitches, rule card "copy the stair one behind you", Fibonacci built by copies |
| S08Climb | 2:47–3:22 | 4 + 8 + 16 + 32 bars fly in as risers while Nu climbs, top green / bottom coral, 64 − 4 = 60, rule card |
| S09SumOne | 3:22–3:39 | 20 powers of two on a treadmill with a live 2^k counter, last term → next stair, 1,048,576 − 1 |
| S10SumTwo | 3:39–3:58 | Fibonacci steps slide back onto earlier stairs, schematic climb lands two past the end, 1,346,269 − 1 |
| S11Golden | 3:58–4:15 | 2^x and Fibonacci side by side, live ratio readout settles on 1.618 |
| S12Narayana | 4:15–4:41 | live demos of copy 0 back and copy 1 back, blueprint of the copy-two-back staircase, built stair by stair, 1,243,524 − 1, supergolden 1.4656 |
| S13Family | 4:41–5:14 | copy 3 and 4 back (plastic), base gauge sliding toward 1, six mini staircases with their bases, all sums → TOP − 1, finish − start, 8 s end-screen tail |

## Build
```
cd projects/stair_calculus
~/.venv-manim/bin/python tools/align_voiceover.py      # pocketsphinx word timings (decimals spoken digit by digit)
~/.venv-manim/bin/python tools/edit_voice.py           # +1.0 s after "stop right here." -> *_edit_v1.wav (gitignored)
RES=854,480 JOBS=4 tools/render_chapters.sh /tmp/p480
~/.venv-manim/bin/python tools/assemble_preview.py /tmp/p480 public/audio/voiceover_owner_v1_edit_v1.wav OUT.mp4
~/.venv-manim/bin/python tools/qa_preview.py OUT.mp4 SHEET.jpg
python3 tools/make_captions.py analysis/word_timings_v1_edit.json captions.srt
```
Scenes live in src/part1.py (S01–S03), src/part2.py (S04–S07), src/part3.py (S08–S13); src/scenes.py re-homes them
so manim can render one chapter per call. Shared pieces: src/film.py (dock, host), src/stairs.py (stairs, props).

## Proof v1 and master v1
- 480p proof v1 (2026-12-05): /mnt/project-files/stair_calculus/renders/stair_preview_v1_480p.mp4. Owner: "thats good..
  build hq".
- 1080p master v1 (2026-12-06): `RES=1920,1080 JOBS=4 tools/render_chapters.sh /tmp/p1080`, assembled as above.
  QA: 9425 frames = film clock, 0 freezes, 0 still stretches, all 12 cuts clean, -14.9 LUFS, -1.1 dBTP, 270 SFX.
  The 1080p QA caught the docked sums fading at the end of S08 (a LaggedStart over the dock rows had wrapped them in
  a new top-level Group); film.py `clear_out` now re-adds kept objects first. CRF 16 ran to 635 MB (the moving grain),
  so the master was re-encoded at CRF 18 capped at 9 Mbps; assemble_preview.py now does that for any 1080p run.
- Captions: `python3 tools/make_captions.py analysis/word_timings_v1_edit.json stair_captions_en.srt` (98 cues).
