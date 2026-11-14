# Chasing π: a Facebook series (plan and house rules)

**Status:** all 7 episodes built and checked; owner review pending. **Nothing posted.**

| Ep | Folder | Master (`renders/`) | Length |
|---|---|---|---|
| 1 | `ep1_every_circle/` | `chasing_pi_ep1_v1_1080x1920_60fps.mp4` | 63.0 s |
| 2 | `ep2_hexagon/` | `chasing_pi_ep2_v1_1080x1920_60fps.mp4` | 62.3 s |
| 3 | `ep3_archimedes/` | `chasing_pi_ep3_v1_1080x1920_60fps.mp4` | 61.9 s |
| 4 | `ep4_peel/` | `chasing_pi_ep4_v1_1080x1920_60fps.mp4` | 61.9 s |
| 5 | `ep5_cone/` | `chasing_pi_ep5_v1_1080x1920_60fps.mp4` | 67.1 s |
| 6 | `ep6_ball/` | `chasing_pi_ep6_v1_1080x1920_60fps.mp4` | 61.5 s |
| 7 | `ep7_tomb/` | `chasing_pi_ep7_v1_1080x1920_60fps.mp4` | 61.5 s |

Each folder has `README.md` (beats, QA), `FACT-CHECK.md`, `PACKAGING.md` (Facebook caption, cover, pinned comment), `captions.srt` and `output/` (contact sheet, cover, first-3-seconds strip, SHA-256). Every voiceover is one ElevenLabs generation; timing was fixed in the edit (pauses, end card), never by regenerating.
**Why a new series:** the circle Shorts are already on YouTube, Facebook and Instagram, so they cannot be reused as challenge episodes.

## The challenge (owner's summary, 2026-11-13)

- Post a series of vertical reels, each at least 60 s long.
- At least 5 reels must reach 10,000 qualified views each, within 15 days.
- Facebook's series rules (owner's screenshot) cover three points:
  - **Sequential narrative:** for non-fiction, an arc that develops across episodes.
  - **Vertical framing.**
  - **Pacing tips:** fast-paced, start with a hook, end on a cliffhanger.
- **Still to confirm** in the full terms:
  - what counts as a "qualified view";
  - whether boosted views count.

## Episodes (one story: how Archimedes cornered π)

| Ep | Hook (first words) | Core idea | Cliffhanger |
|---|---|---|---|
| 1 | "Every circle hides the same number." | Roll any circle one turn: about 3.14 diameters | "Why can't it be just 3?" |
| 2 | "A circle beats a hexagon by 0.14." | The radius fits 6 times around a circle, so π > 3 | "How much more? One man found out, 2,200 years ago." |
| 3 | "He trapped π without a calculator." | Archimedes' 96-sided polygons: 3 10/71 < π < 3 1/7 | "Now he could measure area." |
| 4 | "Peel a circle into a triangle." | Area = πr² | "Now spin it into 3D." |
| 5 | "A cone is exactly ⅓ of its can." | Cone = ⅓ cylinder | "But one shape amazed him more." |
| 6 | "A ball is exactly ⅔ of its can." | Sphere = ⅔ cylinder (volume and surface) | "He asked for it on his grave." |
| 7 | "This is on Archimedes' tomb." | Sphere in cylinder; Cicero finds the tomb; recap | Series end |

History claims are source-checked before each build:
- the 96-gon bounds (*Measurement of a Circle*);
- the sphere and cylinder on the tomb (Plutarch, *Marcellus* 17);
- Cicero finding the tomb in 75 BC (*Tusculan Disputations* V.64–66).

## Facebook rules for every episode

> **Hook rules superseded (2026-11-14).** The reel research (`reports/Reel hooks retention playbook.md`) found that "a visible payoff by 3 s", a headline that states the claim, "Previously" at 3–7 s, "Your turn" after the answer and "Part N tomorrow" close the loop too early. New series follow house rules v2 in `../grid_machine/SERIES_PLAN.md`; the production rules here (borders, safe zones, captions, gates) still apply.

1. **No borders.**
   - Our old safe-zone margins (plain cream in the top 10%, bottom 25% and right 14%) read as a border. `tools/border_check.py` fails the old masters on three edges.
   - Every frame now has full-bleed graph paper (`fbkit.paper()`, vector only). Lines and objects may run off the frame.
   - Gate: `python3 tools/border_check.py <video>` must print PASS.
2. **Safe area for text only.**
   - Headlines, captions and key numbers stay out of the top 10%, the bottom 25% and the right 14%, where Facebook's buttons and text sit.
   - Decorative objects may run into those zones.
3. **The first 3 seconds:**
   - frame 0 is a finished picture: headline, the big object, and motion already running (no title card, no fade-in, no greeting);
   - the spoken claim starts at 0.00 s and is at most 8 words, said in under 2.5 s;
   - a visible payoff by 3 s (Ep 1: 3.14… lands at about 2.5 s);
   - the hook reads with the sound off: the headline states the claim;
   - "Previously…" comes only after the 3-second hook.
4. **Muted viewers:**
   - burned-in word captions from 3 s on, timed from ElevenLabs' exact word times;
   - Facebook's own captions on as well.
5. **Length:** at least 61 s, checked with ffprobe before upload.
6. **Structure:**
   - hook (0–3 s);
   - "Previously" (about 3–7 s);
   - the idea;
   - "Your turn" question (about 10 s; comments drive reach);
   - cliffhanger and "Part N+1 tomorrow".
   - A small "Chasing π · N/7" tag stays on screen.
7. **The other gates still apply:** math verification, freeze check (no still frame ≥ 2.5 s), loudness −14 LUFS, layer-3 contact sheet.

## Voice (ElevenLabs)

- **Tool:** `tools/el_narration.py projects/<ep> --voice <voice_id>`.
  - It reads `lines.json` and writes `narration.wav`, `timeline.json` and `word_times.json` in the existing format.
  - Word times come from ElevenLabs' character alignment.
- **Settings:**
  - model `eleven_multilingual_v2`;
  - stability 0.4, similarity 0.8, style 0.3, speaker boost on, speed 1.03 (used for all 7 episodes);
  - each line is generated with its neighbours as context, so lines join smoothly.
- **Key:** stored as a network secret for `api.elevenlabs.io`; the proxy adds it to each request. The key can do text-to-speech, but it cannot read the voice list, so the owner supplies the voice ID.

## Posting plan

- Ep 1 on day 2–3, then one episode a day; Ep 7 by day 9–10, so the last episodes have about 5 days to collect views.
- Suggested dates (the challenge started about 13 November 2026, so it ends about 28 November): Ep 1 on 14 November, then one a day, Ep 7 on 20 November. That leaves Ep 7 eight days. Every episode ends with "tomorrow", so do not skip a day.
- Use Facebook's "Create a series" so the episodes are linked.
- Same posting time each day.
- Reply to comments in the first hour, and pin the "Your turn" answer after a day.
- Never buy views or join engagement-swap groups.
