# QA report: 480p proof v1 (2026-10-25)

Delivered: `/mnt/project-files/minus_one_pi/renders/mop_preview_v1_480p.mp4` (3:07.93), with
`mop_contact_sheet_v1.jpg`. The stream MD5s of the shared copy match the local file (video
`f0df1e05…`, audio `42337212…`).

## Build (from `projects/minus_one_pi`)

    ~/.venv-align/bin/python tools/align_voiceover.py public/audio/voiceover_elevenlabs_puja_v1.mp3 analysis/transcript_v1.txt analysis/word_timings_v1.json
    ~/.venv-manim/bin/python tools/edit_voice.py public/audio/voiceover_elevenlabs_puja_v1.mp3 public/audio/narration_edit_v1.wav
    ~/.venv-manim/bin/python tools/edit_voice.py --timings analysis/word_timings_v1.json analysis/word_timings_edit_v1.json
    python3 tools/make_captions.py analysis/word_timings_edit_v1.json publish/mop_captions_en.srt
    RES=854,480 JOBS=4 tools/render_chapters.sh OUT/media
    ~/.venv-manim/bin/python tools/assemble_preview.py $PWD/OUT/media public/audio/narration_edit_v1.wav OUT/proof/mop_preview_v1_480p.mp4
    ~/.venv-manim/bin/python tools/qa_preview.py OUT/proof/mop_preview_v1_480p.mp4 proof/contact_sheet_v1.jpg

Tool output: `render_output_v1.txt` (first full render; S02 and S04 to S08 were re-rendered after
the hold fixes below), `assemble_output_v1.txt` and `qa_preview_output_v1.txt`.

## Narration

- Delivered recording: `public/audio/voiceover_elevenlabs_puja_v1.mp3`, unmodified (SHA-256
  `69f482a5…`, 182.05 s, −25.9 LUFS).
- No script text came with it. `analysis/transcript_v1.txt` was transcribed from the audio
  (pocketsphinx free decode, then candidate wordings scored against the audio). The forced
  alignment placed all 556 tokens.
- The maths in one line is wrong. After "becomes e to the power of pi times i pi", the voice says
  "equals e to the power of minus pi squared times e to the power of pi times zero, which
  simplifies to e to the power of minus pi squared times cosine zero plus i sine zero". The right
  step is e^{π·iπ} = e^{iπ²} = cos π² + i sin π², while e^{−π²}(cos 0 + i sin 0) is the real
  number 0.0000517. The scoring confirmed that the voice says "minus pi squared".
- `tools/edit_voice.py` cut that span (110.310 to 121.515 s of the recording, 36 words, at
  −67.5 and −76.5 dBFS points between words, with 4 ms fades). It put 3.0 s of silence in its
  place, which leaves a 3.3 s gap before "Numerically". It also added four pauses: 0.6 s, 0.6 s,
  0.5 s and 0.4 s. A free decode of the edited seam reads "…times i pi [silence] numerically…".
  The edited track is 175.94 s.
- The proof shows the right step on screen during the silence.

## Gates

| Gate | Result |
|---|---|
| Frames per chapter vs the narration clock (9 chapters) | 5,638 = 5,638, every chapter exact; ok |
| CUE-OVERRUN / CHAPTER-OVERRUN in the render logs | none |
| True freezes ≥ 1 s | 0 |
| Stretches ≥ 2.5 s with only the ripples moving | 0 (first assembly: 15, then 2, then 1; see below) |
| Chapter cuts, whole frame (8 cuts) | 8/8 ok (0.11 to 0.24 vs 0.05 to 0.07 around) |
| Chapter cuts, busiest 8×8 block (8 cuts) | 8/8 ok |
| Loudness | −15.8 LUFS integrated, true peak −2.0 dBTP, LRA 3.7 LU |
| Container | H.264 854×480 30 fps, AAC 48 kHz stereo, 187.933 s |
| Stills of every chapter at 360p and in the proof contact sheet | checked; two label clashes fixed (below) |

## Fixes made before delivery

- **15 still stretches at the first assembly**, the longest 7.7 s (1:14) and 6.6 s (2:35). Each
  got a beat locked to the word it illustrates. Examples: the definition's two sides light as the
  voice reads them, the non-positive half of the real line flashes on "non-positive real", the
  real line flashes on "settle on one real answer", and the k in the formula lights on "two k pi".
  The second and third assemblies left two holds and then one. The fourth has none.
- **Duplicate "−1" labels.** The value for k = −1 was labelled "−1" next to the point −1. Labels
  now read k=0, k=1, k=−1, k=2 and k=−2. The k=1 label sits inside the circle, which keeps it
  above the safe bottom and off the imaginary axis.
- **"Re" under Delta.** Delta stands on the rim at 1 for the first 1:50, so the Re label moved
  below the end of the axis.
- **Timing overruns in the negative-base chapter (0:26).** That chapter was retimed. The S02 rule
  fade was shortened to land before "hold".

## Sound effects

There are 72 cues on the D-major pentatonic, synthesised by `tools/sfx.py` with the 1/x master's
calibrated levels (`film.FX_*`). There is no music bed. Measured against the soundtrack in the
0.3 s after each onset (median per kind):

| Kind | Cues | Median |
|---|---|---|
| Marimba pluck (rows) | 28 | −14.8 dB |
| Glass tick (values of k) | 17 | −21.0 dB |
| Chime (checks) | 4 | −14.6 dB |
| Swish (moves) | 8 | −27.5 dB |
| Thud (breaks) | 3 | −20.8 dB |

The bells (3), the wood ticks on the walk (6) and the pop (1) land in pauses, so this ratio does
not describe them.

Against the median speaking level of the voice, the bells sit 9.5 dB under and the plucks 14 dB
under. The effects track is −39.9 LUFS, against −38.5 for the 1/x master. That is about as loud as
the 1/x master, and quieter than the trig-table proof the owner approved. With no bed in this film,
the effects are easier to hear than they were in the 1/x master.

## Open for the owner

- Approve the cut, or re-record one line, for example "equals e to the i pi squared, which is cos
  pi squared plus i sin pi squared". The line would go into the 3.3 s gap.
- The narration ends on a 15 s call to action, and the live 1/x video lost viewers at its
  sign-off. The proof keeps the call to action because it is the owner's audio. It runs over the
  values filling the circle, with two new facts on screen. Cutting it is a one-line change.
- After approval: the 1080p master and captions (`publish/mop_captions_en.srt` is already built
  from the edited timings, 47 cues).
