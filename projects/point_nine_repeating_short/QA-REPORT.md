# QA report: upload master v1

- **Master:** `../../renders/point_nine_equals_one_short_v1_1080x1920.mp4`
- **SHA-256:** `947a8996aeba85dcddf7a645f047401be2bcad59a7b5fd8ba8f6f258a95abc68` (`output/upload-master.sha256`)

## Technical (measured on the exact muxed master)

| Gate | Result |
|---|---|
| Container / codecs | MP4, H.264 High yuv420p + AAC-LC 48 kHz stereo, `+faststart` |
| Resolution / fps / frames | 1080×1920, 30 fps, 2027 frames, 67.567 s (audio 67.553 s) |
| Decode | `ffmpeg -v error -f null`: 0 errors |
| Loudness | −14.2 LUFS integrated, LRA 1.9 LU, true peak −1.4 dBFS (`ebur128=peak=true`) |
| Subtitle streams | 0. Captions ship as sidecar `captions.srt` |
| A/V schedule drift | One cue 0.069 s late (r1). All others on time (`audio/sfx_events.json`) |
| Static runs | Longest is 2.43 s (`freezedetect n=0.00003`), under the 3 s focal-change rule |

## Visual review

Inputs:

- 3 half-resolution proofs (contact sheets at semantic onsets).
- The master: a whole-film sheet every 2.5 s, plus full-resolution crops at every same-slot swap.

Defects found and fixed before the master:

1. **v1: composition too small for 9:16.** Delta, the road and the ledger only filled the
   top half. All of them were scaled up and the layout re-zoned.
2. **v2: overlaps and clipping.**
   - "<" touched "…" in ledger row 5.
   - Row `3 × ⅓ = 3 × 0.333…` clipped the right edge. It is now centred, with an assertion.
   - The c1 label hit ℝ.
   - A retired "0.999" label re-appeared during the CTA, because FadeOut re-adds removed
     mobjects.
3. **v2: weak CTA ending.** The CTA ending was top-heavy, so the curve was lowered.
4. **v3: double glyphs.** The hook collapse showed two decimals at once. It is now a
   sequential swap.
5. **v3: CTA labels bent with the road.** They now fade before the morph.
6. **Master v1: `10⁻¹⁰⁰` ghosted under `0` at 30.0 s.** Root cause: `play(run_time=…)`
   overrides each animation's own run_time. Fixed, and all same-slot swaps are now
   `Succession`. The fix was verified frame by frame.

## Mathematics

- The point position, ticks and zoom labels are computed from exact gaps 10⁻ⁿ / 10⁻ᵏ.
- The ⅓ segments are placed at x(1/3), x(2/3) and x(1). The third segment ends exactly on
  the teal point.
- CTA tangent: f(x) = 0.16(x+1.2)² − 0.62, slope f′(0.85) = 0.656, from the analytic
  derivative.
- See `FACT-CHECK.md`.

## Not verified (honest limits)

- **Topic trend data from YouTube.** `yt-dlp` was blocked by the session network policy
  (HTTP 403 for `www.youtube.com`). The topic was chosen from web-search evidence and
  channel lane data instead.
- **Voice continuity.** Narration is Kokoro `af_heart`, not the channel's macOS Samantha.
  No earlier narration recording was in the repo to reuse.
- **Intelligibility and pronunciation.** These were not checked by ASR, because model
  downloads were blocked, and no human listening pass happened in this session. The user
  should listen before upload.
- **Word timings inside a line.** These are estimated in proportion to character position,
  so word-level visual cues can be off by about ±0.3 s.
- **Retention.** Unknown until published (see `analysis/RETENTION-PLAN.md`).
