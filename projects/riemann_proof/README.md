# Riemann proof film: "Is the Riemann hypothesis solved?" (owner's Dan recording, 2026-12-06)

The owner uploaded an ElevenLabs "Dan - Friendly, Relaxed, Real" recording (266.45 s) with no script.
Transcript: local Whisper small.en (sherpa-onnx), hand-checked, then pocketsphinx forced alignment against
`script/script_as_recorded.txt` (numbers spelled as spoken by `tools/align_voiceover.py`). Unclear spot: Whisper heard
"1, 0, 1 wave"; a second pass on the clip gives "One zero," so the line is taken as "One zero, one wave."

## Facts checked (2026-12-06)
- 20 Nov 2026 Levent Alpöge (Anthropic) posted a four-page note: "I believe I have, working with Claude, discovered a
  proof of the Riemann Hypothesis." Lean library 175,187 files, ~17 million lines (Lean community blog, Rubinstein's
  check page). 21 Nov: Lean FRO + Mathlib Initiative: "We have full confidence that Alpöge's proof of the Riemann
  Hypothesis is correct." 25 Nov: Sernau et al. rewrite, ~76,000 lines (compact edition). Covers GRH for Dirichlet
  L-functions too (Rubinstein page). Note quote: "Claude far outpaced me near the finish line".
- The Atlantic quote ("No human, not even Alpöge, understands the proof today") was NOT confirmed by search: flagged.
- Maths: li(10^6) = 78,627.5; pi(10^6) = 78,498; R(10^6) = 78,527.4 (miss 29); zeros 14.1347, 21.0220, 25.0109;
  Platt-Trudgian 2021: first ~12.36 trillion zeros on the line; Schoenfeld: |pi(x) - li(x)| < sqrt(x) ln x / (8 pi)
  for x >= 2657 under RH, = 549.7 at 10^6; primes < 10^6 ending 1/3/7/9: 19,617 / 19,665 / 19,621 / 19,593.
  The recording has no maths errors.

## Pictures (colour = meaning, src/rh.py)
Gold primes / staircase, teal Gauss li(x), violet Riemann R(x), cyan zeros + their waves, pink off-line zero / failure,
green ceiling / checked, coral a miss. The arrow chain is eta(1/2 + i t) = 1 - 2^-s + 3^-s - ... (same zeros as zeta in
the strip); its tip passes through the start at every zero. The waves are Riemann's explicit formula,
pi(x) ~ R(x) - sum 2 Re R(x^rho) - 1/ln x + arctan(pi/ln x)/pi, precomputed by `tools/precompute.py` (100 zeros).

## Chapters
S01Hook (news, 17M lines, Lean ticks, the one sentence, dots on the line) · S02Primes (grid, gaps, staircase, Gauss, test at
a million) · S03Waves (Riemann's 29, 1859, add waves -> staircase, one zero one wave) · S04Zero (arrow chain lands on 0 at
14.13, 21.02, 25.01; 12 trillion) · S05OffLine (a zero off the line: louder wave drowns the pattern) · S06Ceiling
(li - pi under sqrt(x) ln x / 8 pi; 550 vs 130) · S07Lanes (prime race by last digit, proved ceiling) · S08Lean (steps,
logic rules, 21 Nov statement, "outpaced", 17M -> 76k) · S09Order (belief unchanged, certificate before understanding,
peer review pending, Atlantic quote) · S10Prize ($1M, three conditions, end-screen slot, 12 s tail).

## Pacing v2 (owner, 2026-12-07: "pacing too fast for long form, animations too abrupt; soft music bed, natural pauses, HQ")
- `tools/pace_voice.py`: lossless silence at the quietest 10 ms of each gap so that sentence gaps are 0.62 s (0.50 s in
  the first 32 s), question gaps 0.80 s, paragraph gaps 1.40 s and 14 hand-picked "aha" gaps 1.2-1.8 s
  (266.45 s -> 304.56 s, 67 pauses). Writes the paced WAV and analysis/word_timings_v2_paced.json (with "pads").
- `src/timeline.py o(t)` maps a proof-v1 film time to the paced clock, so every `after=o(...)` cue stays on its word.
- `Chapter.soft`: a move of 1 s or less without its own rate_func runs up to 1.6x longer when the voice leaves room
  (ends 0.35 s before the next word and never past the next cue seen on the last render: analysis/cues/*.json, written
  by `finish()`; render twice after changing cue times). Chapter changes fade over at least 0.6 s.
- `tools/music.py`: original synthesised bed (detuned pads Dmaj9 / Bm7add11 / Gmaj7 / Asus2, 9.6 s per chord, low-passed,
  3 s hall), -15 dB, ducked a further 9 dB under the voice with a look-ahead envelope; it rises in pauses of about 1 s
  or more and swells on the end screen. Royalty free by construction (no samples). `--no-music` turns it off.

## Build
```
cd projects/riemann_proof
~/.venv-manim/bin/python tools/precompute.py           # analysis/rdata.json (2.5 min)
~/.venv-manim/bin/python tools/align_voiceover.py public/audio/voiceover_owner_v1.mp3 script/script_as_recorded.txt analysis/word_timings_v1.json
~/.venv-manim/bin/python tools/edit_voice.py           # proof v1 pauses (only used for the o() map now)
~/.venv-manim/bin/python tools/pace_voice.py           # v2 natural pauses -> *_paced_v2.wav + word_timings_v2_paced.json
RES=854,480 JOBS=4 tools/render_chapters.sh /tmp/p480
~/.venv-manim/bin/python tools/assemble_preview.py /tmp/p480 public/audio/voiceover_owner_v1_paced_v2.wav OUT.mp4
~/.venv-manim/bin/python tools/qa_preview.py OUT.mp4 SHEET.jpg
RES=1920,1080 JOBS=4 tools/render_chapters.sh /tmp/p1080   # master, then the same assemble + QA
python3 tools/make_captions.py analysis/word_timings_v2_paced.json packaging/rp_captions_en.srt
```
