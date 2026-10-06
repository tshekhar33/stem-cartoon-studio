# 42 Folds to the Moon — logarithm explainer (build v1)

An original English explainer on logarithms in the "Paper World" style: a warm paper stage, ink lines, two original paper characters (Pleat and Bit), teal for the base, ink for the target, vermilion for the count. It learns its narration-to-visual grammar from a user-supplied reference film (`research/VISUAL-REFERENCE-STUDY.md`), but its script, characters, metaphor, layouts and palette are its own.

| Act | Time | Content |
|---|---|---|
| HOOK | 0:00–0:51 | One sheet, three folds, the bet, the log-zoom ascent to the Moon at fold 42, the honest 12-fold record, `log₂(Moon ÷ sheet) = 42` |
| CH1 | 0:51–2:02 | The backward question: 2×2×2 = 8 built from three folds; the same fold machine reversed; `log₂(8) = 3` assembled from the machine's parts; base, target, answer; a ledger with count tokens; log of 1; cutting to an eighth; the crease ruler |
| CH2 | 2:02–3:02 | Count the zeros; digits minus one; sheet and Moon on an ordinary scale and on a log scale; the Moon in your head (10 folds ≈ 3 zeros); change of base (× 3.3) |
| CH3 | 3:02–4:08 | × turns into +; folds add while layers multiply; product and quotient rules; Napier (1614, no portrait); a long multiplication and one slip; a log-table lookup; Oughtred's slide rule (2 × 3 = 6); pocket and Apollo |
| CH4 | 4:08–5:20 | Four stations: earthquakes (×10 swing, ×32 energy, M7 = 1,024 × M5), decibels (a trillion = 120 dB), pH (×100,000), senses (candles, ratios, octaves) |
| CH5 | 5:20–6:40 | e from compounding (2.00, 2.25, 2.61, 2.71, 2.718…), ln as the reversed machine, 0.693, 69.3/r, the rule of 72 checked, 9 % doubles in 8 years, bacteria, carbon and loans |
| END | 6:40–7:13 | Back to the sheet; jumps melt into a smooth curve; slope = height is eˣ; end screen (12 s) |

## Files

- `script_source.py`: the narration and its word cues. `script.md` is generated from it. `audio/ELEVENLABS-SCRIPT.md` is the recording script.
- `audio/timing.json`: measured word times (forced alignment; `tools/align_anchor.py`). The END block z1–z3 still has planned times, because those lines were not in the recording.
- `film.py` with `film_base.py`, `pw.py` (the paper kit), `puppet.py` (characters) and the scene files `sc_hook.py`, `sc_ch1.py` … `sc_ch5.py`, `sc_end.py`.
- `tools/make_audio.py`: sound design and voice-first mix. `tools/captions_from_timing.py`: writes `captions.srt`. `tools/verify_math.py`: 44 arithmetic checks. `tools/audit_video.py` and `tools/audit_bounds.py`: audits.
- `covers.py`: thumbnails A, B and C. They are exported to `renders/logarithms_42_folds_v1/covers/`.
- `FACT-CHECK.md`, `PROJECT-BRIEF.md`, `PACKAGING.md`, `EDIT-DECISION-LIST.md`, `analysis/RETENTION-PLAN.md`, `design/ART-DIRECTION-BRIEF.md`, `FINAL-QA-REPORT.md`.

## Reproduce

Run from the repository root with `PYTHONPATH=$PWD/src` and the `.venv` (skia-python, numpy, scipy, pocketsphinx, Pillow, ffmpeg):

```bash
P=projects/logarithms_42_folds
# 1. narration: the user's ElevenLabs MP3 -> 48 kHz mono WAV with a 0.3 s lead-in
ffmpeg -i $P/audio/narration_elevenlabs_v1.mp3 -af "adelay=300,aresample=48000" -ac 1 $P/audio/narration_v1.wav
# 2. measure word times (writes audio/timing.forced.json; copy it to audio/timing.json)
.venv/bin/python $P/tools/align_anchor.py $P/audio/narration_v1.wav --exclude END
# 3. sound design + voice-first mix + loudnorm (-16 LUFS / -1.5 dBTP) -> audio/final_mix.wav
.venv/bin/python $P/tools/make_audio.py --voice $P/audio/narration_v1.wav
# 4. captions from the measured timing
.venv/bin/python $P/tools/captions_from_timing.py
# 5. proof (about 10 min on 4 cores), then the master (about 40 min)
.venv/bin/python -m mograph.render --film $P/film.py --scale 0.5 --audio $P/audio/final_mix.wav --out $P/proof/proof_540p.mp4 --crf 23 --preset veryfast
.venv/bin/python -m mograph.render --film $P/film.py --scale 1.0 --audio $P/audio/final_mix.wav --out renders/logarithms_42_folds_v1/log42_upload_master_v1.mp4 --crf 18 --preset medium
```

To record the missing END lines: generate z1–z3 with the same ElevenLabs voice and append them after `n13` with a pause of about 0.9 s. Then re-run steps 1–5. Every visual is keyed to words, so the END re-locks automatically.
