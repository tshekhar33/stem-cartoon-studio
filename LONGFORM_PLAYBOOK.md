# Long-form playbook: pace, sound and on-screen text (2026-10-18)

This file applies to **long videos only** (16:9, 2 minutes and longer). Shorts keep their own rules in `RETENTION_PLAYBOOK.md`: the Shorts hook rules, the sound hit on frame 0, the fast text swaps and the dense SFX. Those Shorts rules are working. Do not change them because of this file. Do not copy them into long videos.

`RETENTION_PLAYBOOK.md` still governs the story structure of long videos: the opening contract, the micro-payoff, the earned re-hooks and the owner tactics. This file governs only tempo and sound.

## Why a separate rule set

- **Owner review, 2026-10-18.** The first two long videos ("7 Geometry Rules", "Paper, Can, Ball") used the Shorts pace and Shorts sound effects. The owner flagged this as a risk to long-form performance.
- **What the paper/can/ball v1 measured:**
  - 41.7 SFX per minute, about one every 1.4 s.
  - A headline change every 2.4 s.
  - 206 words per minute while speaking.
  - A mean pause of 0.46 s between lines.
- **Research basis:**
  - **Sound.** Moreno & Mayer (2000, *J. Educational Psychology* 92:117–125) added background music and sound effects to narrated science animations. The extra audio lowered retention and transfer. In Mayer's account, narration, music and SFX compete for the same auditory working memory.
  - **Seductive details.** Rey (2012) is a meta-analysis of 36 experiments. Interesting but non-essential additions lowered retention.
  - **Fast speech is not the problem.** Guo, Kim & Rubin (2014) studied 6.9M edX video sessions. Faster-speaking instructors held viewers longer than slow ones (correlational). So long-form keeps a brisk voice. Breathing room comes from **pauses at the right moments**, not from slow speech.
  - **Editing guides** (creator and industry guides, not studies) agree on one point. Long-form wants smoother transitions and narrative-driven pacing; heavy "retention editing" with constant swooshes and pops can overload older viewers.
- **What is still unverified.** These rules are hypotheses until the Studio retention curves of the long videos are compared. Record that comparison in each long video's postmortem.

## Rules

### 1. Voice
- House voice `af_heart`, speed **1.00** for long-form. Shorts stay at 1.08.
- Pauses between lines:
  - **0.6 s** by default.
  - **1.0 s** after a question to the viewer, and after a payoff line, so the picture can land.
  - **1.6 s** at a chapter turn, so the music breathes.
- The hook keeps the owner's gate: the hard question starts before 10 s. The two hook lines before it therefore keep 0.5 s pauses.

### 2. Sound effects
- Use SFX **only on real payoffs**: the moments listed in the video's payoff ladder. Aim for about 2–4 per minute and no more than 1 every 10 s.
- Use soft tonal sounds (a low chime, a soft tick), mixed well under the voice.
- No SFX on:
  - text changes
  - camera moves
  - objects appearing
  - list items
- No whoosh, swipe, pop or stamp under narration.

### 3. Music
- Soft pad only. No kick and no hi-hats.
- Slow chord changes (about 8 s per chord).
- Duck the music deeply under the voice (about −24 dB).
- Let it rise in chapter-turn pauses, the intro and the outro.

### 4. On-screen text
- The picture carries the explanation. Text is for:
  - the key claim
  - a number
  - a name the viewer must remember
  - the open question
- **Never print the sentence that is being spoken** (Mayer's redundancy principle).
- Aim for no more than one headline change per 6 s on average. A key headline stays up until the next key headline replaces it; nothing changes in between.

### 5. Motion
- Text fades take at least 0.6 s. Object entrances take at least 0.6 s.
- Camera moves take at least 1 s, eased.
- One idea moves at a time.
- A **fully static** frame may hold up to 4 s while the voice explains it. The Shorts gate is 2.5 s. Over 4 s, add slow ambient motion (a turning globe, a drifting camera).

### 6. QA gates for long-form
| Gate | Long-form | Shorts (unchanged) |
|---|---|---|
| SFX density | ≤ 4 per minute, payoffs only | as designed |
| Headline changes | ≤ 1 per 6 s on average | as designed |
| Pause between lines | ≥ 0.6 s; ≥ 1.0 s after questions and payoffs | as designed |
| Static hold | < 4 s (`freezedetect n=0.00003 d=4`) | < 2.5 s |
| Loudness | −14 LUFS, true peak ≤ −1.5 dBFS | same |
| Hook | hard question starts < 10 s | first 3 words carry the tension |
| Thumbnail match | every thumbnail's promise appears in the hook; the aha is visible with sound off | same |

## Tools
- `projects/paper_can_ball_long/tools/sound_design.py` carries a `PROFILE` switch:
  - `long` (sparse SFX, pad-only bed, deep ducking)
  - `short` (the earlier dense mix)
- A scene marks a payoff with `self.reveal(t)`. In the long profile, only these marks make a sound. Every other `self.hit()` is ignored.
- In `common.py`, `hl(..., minor=True)` marks a headline as an echo of the narration. In long-form the previous key headline simply stays on screen, so nothing changes.
