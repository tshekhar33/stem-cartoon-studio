# Shorts playbook v2 (owner review, 2026-10-21)

This file applies to **Shorts only**. Long videos follow `LONGFORM_PLAYBOOK.md`. It replaces the look and the outline of the Euclid Shorts. The Shorts hook rules in `RETENTION_PLAYBOOK.md` still apply where this file does not override them.

## Why (evidence)

- **Owner verdict.** The first Short reached about 127K views. No later Short passed 10K except the second one. Stayed-to-watch stayed below 60% on almost all of them, so the owner calls the series a fail.
- **Our numbers point at the first second.**
  - The Euclid Shorts held 83–87% average viewed among viewers who stayed, so the bodies work.
  - But only 51–64.5% stayed to watch. About half of viewers swiped in the first 1–2 s.
  - Best hook: an impossible claim on its object ("This triangle has three right angles", 64.5% on day 1, then 62.2%).
  - Worst hook: an observation ("These five angles look different", 51%).
- **The first impression looked machine-made (owner observation).** Every Short used the same cream/grey palette and LaTeX's default Computer Modern type. Both are common in AI-made math videos, and viewers read them as a bot channel.
- **Content sat under the Shorts UI (pixel audit, `tools/safe_zone_check.py`, 2026-10-21).** Every Euclid Short had content in the right 14% (like/comment/share buttons) in every sampled frame. Most also had headlines in the top 10% and diagrams or Delta in the bottom 25% (title and channel overlay). Several touched the frame edge, as the owner saw.
- **Outside research.** It is practitioner advice, not controlled studies:
  - The swipe decision happens in about 1–2 s.
  - Show the result, not the setup.
  - A concrete promise beats vague curiosity.
  - One concept in 20–45 s.
  - Aim for 70–80% viewed (vs swiped away).

  Sources:
  - [vidIQ hooks](https://vidiq.com/blog/post/viral-video-hooks-youtube-shorts/)
  - [influencers-time](https://www.influencers-time.com/youtube-shorts-discovery-structuring-hook-pacing-and-payoff/)
  - [subscribr](https://subscribr.ai/youtube-strategy/youtube-shorts-analytics-metrics-viral)
  - [reap safe zones](https://reap.video/blog/short-form-video-safe-zones)
  - [socialync safe zones](https://www.socialync.io/tools/safe-zones/youtube-shorts)
- **Still to do.**
  - A competitor hook study with vidIQ, capped by the owner at 50 credits. It is blocked: the connected vidIQ account has 4 credits.
  - A study of the owner's older Shorts that held up to 95% stayed-to-watch. It needs those files or links.

## 1. Look

- **Palette (owner decision, 2026-10-21): "midnight", in the Lexend typeface.**
  - Background #14161B; ink #ECEFF4; muted #8B93A1.
  - Accents: blue #58C4DD, yellow #F9D65C, red #FC6255, teal #5CD0B3.
  - The chalk and blueprint palettes stay in `src/shorts_style.py` only as references; the comparison frames are in `analysis/shorts_v2/style_options.png`.
- **Delta (owner decision, 2026-10-21) appears only at the hook and the payoff:** small, for about 1 s each, inside the safe zone, using `delta_dark()`.
- **No cream background and no default LaTeX type** for words or numbers.
  - Use `T()` (the brand typeface) for all words, numbers and simple equations ("90° + 90° = 180°").
  - Use `MathTex` only for structure that needs TeX: fractions, roots and large operators.
- **Two saturated accents per frame at most.** Yellow is the answer or claim. Red is the moving or attacked part.

**Fonts.** Lexend is bundled in `assets/fonts/lexend/` (SIL OFL 1.1). Install it with `cp assets/fonts/lexend/*.ttf ~/.fonts/ && fc-cache -f` before rendering.

## 2. Safe zone (hard gate)

- **Keep out of these strips:**
  - the right 14% (action buttons);
  - the bottom 25% (title, channel, subscribe);
  - the top 10%;
  - the left 5%.

  Safe box in scene units: x −4.05 … 3.24 and y −4.0 … 6.4. Centre x = −0.41.
- **Fit every text item and every row of items** with `fit_safe()`. `headline()` already does this.
- **Before any preview leaves the studio,** `python tools/safe_zone_check.py <render>` must print PASS.

## 3. Outline (target 30–40 s, one concept)

| Beat | Time | Job |
|---|---|---|
| **Hook** | 0.0–1.5 s | The result, in motion, on frame 0. The object is mid-action, with at most 4 big words stating the surprising claim. The voice starts on frame 0 with the claim, not an instruction. No fade-in from empty. |
| **Lock** | 1.5–4 s | The question the viewer now needs answered ("So why does every textbook say 180?"), on the same object. |
| **B-roll** | one cut at 4–8 s, one more mid-video; at most 1.5 s each | A real-world picture of the same shape: a pizza slice, a carpenter's square, a football pitch, a globe. Royalty-free or self-drawn only. It must show the same geometry, never decoration. It resets attention without changing the subject. |
| **Build** | 8 s to the mid-roll | One move at a time, one sentence per move, with the drawing appearing as it is named. |
| **Mid-roll rehook** | 45–55% of the runtime | A new visual state plus a falsifiable moment. Pick one: a viewer guess ("Guess before I show you: bigger or smaller?"), an attack ("Let's try to break it"), or a twist ("It also works backwards"). |
| **Payoff** | 70–85% | The aha, visible with sound off: one change, the result in big type, one sentence of voice. |
| **Loop** | last 1–2 s | The last line runs into the first line, and the last frame matches frame 0. |

## 4. Hook formulas, ranked by our data

1. **An impossible claim proved by the object on screen.** "This triangle has three right angles." (best, 62–64.5%)
2. **An "always" claim with motion showing it holds.** "Put this point anywhere… always 90°." (54–58%)
3. **Avoid observation and "same?" openers.** "These five angles look different" scored 51%. The "same area?" and "same marks?" openers also tested worst.

Every hook must also pass owner rule 7 (RETENTION_PLAYBOOK.md): the title and thumbnail promise appears in the hook, and the aha is clear with sound off.

## 5. Gates for every new Short

- [ ] `safe_zone_check.py` prints PASS.
- [ ] Frame 0 shows the object in motion and the claim in at most 4 words, in the brand typeface on the dark palette.
- [ ] The hook claim is spoken in the first 3 words.
- [ ] The question is locked by 4 s.
- [ ] There is one B-roll cut between 4 and 8 s.
- [ ] The rehook lands at 45–55%; the payoff at 70–85%; the video loops.
- [ ] Muted review: the claim, the question and the aha can be read without sound.
- [ ] After 48 h, record stayed-to-watch, average viewed and subscribers per 1,000 engaged views in the project's `POSTMORTEM.md`.

## 6. Design lessons (owner rejected the first sin/cos cut, 2026-10-24)

The owner's verdict on `sin_to_cos_short` v1 was "This is not good at all." The v2 rebuild set these rules. `projects/sin_to_cos_short/analysis/RETENTION-PLAN.md` has the before and after.

- **One hero object per beat.** Frame 0 shows one thing in motion, not a full diagram.
  - v1 opened on a circle, two shadows, an arrow, a floor segment, two graphs and Delta.
  - v2 opens on one wave with a ski drawing its slope.
- **One continuous object.**
  - Every new picture grows out of the last one: the wave winds into the circle, the circle feeds the wave, and the payoff returns to the hook's waves.
  - A hard cut is fine when the same object and angle carry across it (the Ferris wheel B-roll).
- **The aha is one physical move that the viewer has already seen rehearsed.** In v2, a ghost spoke turns a quarter turn at 11 s; the whole triangle does the same at 22 s.
- **Type sits on a shared baseline.**
  - Mixed sizes aligned by their bottom edge put "=" low and made words touch.
  - Use the baseline-aware `row()` in `projects/sin_to_cos_short/scene.py`: a word space between parts, a thin space around "=", and "=" at the middle of the x-height.
- **Neon stroke and a vignette.**
  - Strokes get layered halos (`glow()`).
  - The background is `assets/backgrounds/midnight_vignette_1080x1920.png` (gradient plus grain), not a flat fill.
  - Check it with `safe_zone_check.py --bg-image`.
- **Long captions go on two lines** rather than shrinking to fit: "rising speed" over "= blue side".
- **Clock bug (Manim CE 0.21).**
  - A clock that sums `dt` in an updater loses one frame per `play`/`wait`. That added up to about 0.6 s by 19 s, so motion schedules ran late.
  - Drive any time-based schedule from `self.renderer.time`, the timestamp of the frame being drawn.
- **Word times.** `projects/sin_to_cos_short/tools/word_times.py` estimates every word's start without a speech recogniser, from Kokoro prefix and suffix lengths snapped to quiet frames. Cross-check them with the voiced-segment onsets after a sentence break.

## 7. Sound (owner review, 2026-10-24: "sound effects are too hectic and loud")

- **Use only the sounds a moment needs.** List them in the project's `audio/sfx_cues.json` and mix with `tools/shorts_sound.py`. The scene's own `self.hit()` log is not mixed.
  - About one cue per 4 s or fewer: 8–9 per 35 s Short, down from about 30.
  - Cue only these moments: a cut (swish), something landing or closing (tock), the guess pause (two quiet ticks), the answer (chime), and the payoff (reveal, once).
  - No sound on headline swaps, labels or routine moves.
- **The palette is soft and synthesized (no samples),** with a small stereo room reverb.
  - Before the final loudness normalisation, the sounds peak 18–28 dB under the voice's peak.
  - Measured on the final mix, the audio in narration pauses sits 15–23 dB under speech. The old mix sat only about 4 dB under.
- **The bed is a calm pad** (slow chords, low-passed under 1.6 kHz, no drums): 9 dB lower under speech, faded in and out.
- **Gain stays at 1.0 or below.** Never boost a cue to make a moment feel bigger; let the picture carry it.
