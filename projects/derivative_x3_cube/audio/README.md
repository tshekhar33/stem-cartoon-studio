# Narration handoff

The channel's locked narration voice is generated in the user's local pipeline and is **not available** in this environment (CLAUDE.md: preserve voice continuity; do not substitute macOS `say` or another engine in an upload artifact).

1. Synthesize `script.md` with the locked voice (one file, natural pauses; the script marks the intentional silences: after h2 "…add?", after b5 "…accounted for", after c1, after o1, after d5).
2. `python tools/retime_from_audio.py narration.wav` → writes `audio/timing.measured.json` (sentence boundaries measured; word cues proportional).
3. `cp audio/timing.measured.json audio/timing.json`, re-run `tools/make_audio.py`, then re-render proof and master. Every visual cue re-locks to the recording.
4. Mix: `bed.wav` and `sfx.wav` are separate stems; duck the bed 6–8 dB and the SFX 2–3 dB under the voice; target -16 LUFS integrated, true peak <= -1.5 dBTP.

`guide_vo.wav` / `proof_mix.wav` use an `espeak-ng` placeholder for sync review only.
