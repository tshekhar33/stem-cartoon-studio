# Postmortem: 0.999… = 1 Short

## What failed during production

- **Scale.** The first proof reused 16:9 font and character scale in a 9:16 frame. Rule
  for vertical work: set the character and the ledger type size from phone-scale frames
  before scheduling any beats.
- **`Scene.play(run_time=…)`** silently overrides per-animation run_times. Never mix the
  two in one call. Use `Succession` for same-slot swaps.
- **`FadeOut` on an already-removed mobject re-adds it at full opacity.** Retire
  dependents once, and keep a list of what is still on screen.
- **Contact-sheet globs.** A shell `case 4*)` pattern sent the 41 s audit crops to the
  wrong zone. Build audit crop lists from scene-zone constants, not hand patterns.

## Environment

- **Blocked hosts.** YouTube, Hugging Face, Google and Reddit were blocked (HTTP 403).
  GitHub release assets and PyPI were reachable, which is why Kokoro ONNX was used for
  TTS.
- **Repo layout.** The repo had no `renders/`, no `audio/narration.aiff` and no `src/`
  tree. Shared components were created under `src/`, and the root-level derivative files
  were left untouched.

## After publishing (fill in from YouTube Studio)

| Metric | Value |
|---|---|
| Viewed vs swiped away | |
| Average percentage viewed / average view duration | |
| Retention at 3 s / 15 s / 30 s | |
| First big dip (time and the beat on screen) | |
| Subscribers per 1,000 views (target ≥ 3) | |
| Related-video click-through | |
