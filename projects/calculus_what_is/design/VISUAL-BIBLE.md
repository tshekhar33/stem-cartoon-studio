# Visual bible: What Is Calculus, Really?

The goal is to beat the reference (research/REFERENCE-STUDY.md) on four counts:
1. **Character motion:** more real, smoother, better acted.
2. **The world:** one railway at dusk, not a black void.
3. **Original maths–world transforms.**
4. **Finish:** colour, light, type and sound.

Everything below is ours. We use none of the reference's sequences (study §6).

## 1. The world: "Dusk Railway"

| Layer | Look |
|---|---|
| Sky / background | Vertical gradient from navy `#0E1A2C` (top) to `#16243A`, with a low teal horizon glow (`#18A6A6` at 10 %). A sparse star field in the top third. |
| Line art | Cream `#F7F3E8`, 2.5 px at 1080p for world objects and 2 px for axes. **The world and the maths share one line language**, which is what lets one turn into the other. |
| Railway kit | Rails and sleepers; platform edge with a yellow safety line; overhead catenary (contact wire, droppers, masts); kilometre posts; one suburban EMU (three coaches, flat front, cab window). |
| Floor | A soft cream floor glow under the action (`#F7F3E8` at 6 %), so the characters stand *on* something. |

**Colour roles.** The same colour means the same idea everywhere in the film:

| Colour | Hex | Meaning |
|---|---|---|
| Cream | `#F7F3E8` | Structure: axes, world line art, labels |
| Teal | `#18A6A6` | Slope: secant, tangent, the derivative, the speedometer |
| Green | `#56B881` | Accumulation: strips, area, the integral, the odometer |
| Yellow | `#F4C542` | **Now**: the frozen instant, the needle tip, the lantern, accent numbers |
| Coral | `#EF6A67` | Trouble: 0 ÷ 0, over-estimates, the error band |
| Slate | `#5B6B82` | Secondary: grid, faded history |

## 2. Typography

- **Labels and kickers:** Inter Display; Medium for labels, Light for kickers.
- **Variables (t, s, v, h):** IBM Plex Serif Italic.
- **Numbers:** tabular figures, so converging tables stay aligned digit under digit. A number that settles gets one yellow underline and nothing else: no circles, no ellipses.
- **Text minimum:** 30 px at 1080p wherever text must be read. Any formula leaves the screen within 2 s of being spoken unless the next line builds on it.

## 3. The character: Pip, loco pilot

Pip is the series lead (Newton film). In this episode Pip drives the train.

**Body.**
- Coral `#FF9E69`; the far arm and far leg are darker (×0.72).
- **Tapered limbs:** thigh and upper arm 0.055 H wide, tapering to 0.035 H at ankle and wrist.
- **Feet:** short feet (0.075 H) with heel–toe roll.
- **Hands:** small round ends.
- **Head:** diameter 0.20 H.

**Identity and facing.** A pilot cap: a navy crown, a yellow band and a short brim. The brim always points where Pip faces. The reference figure's facing mark is a dot; ours is a costume.

**Light.**
- A thin rim light (cream at 35 %) on the edge facing the scene's key light.
- A soft contact shadow.
- Subframe motion blur (5 samples).

**Screen time.** About 12–15 %, only where a body adds meaning (shot list): freezing time, laying sleepers, carrying the lantern, crouching at the wheel sensor, and unfreezing the world.

## 4. Motion rules (rig v3, `src/mograph/stickrig3.py`)

1. **Normative gait, not sine waves.** Hip, knee and ankle angles follow a person's measured gait cycle:
   - knee flexes about 15° at loading and about 60° in swing;
   - hip runs from about 30° flexion to about 10° extension;
   - ankle plantarflexes about 15° at push-off.

   Feet are solved from these angles, and the stance foot is locked to the ground (no sliding).
2. **Real cadence.**
   - Walk at 100–120 steps a minute, with step length about 0.41 of height.
   - Run at 160–180 steps a minute.
   - A walk's duration comes from its distance and cadence; it is not squeezed to fit a cue. If a cue is too short, Pip walks briskly or the shot starts earlier.
3. **Pelvis and head.** The pelvis rises and falls twice per stride (about 0.025 H) and sways forward on push-off. The head stays steadier than the pelvis, as real heads do.
4. **Arms.** They swing opposite the legs (shoulder about ±18°), the elbow bends 20–35°, and the forearm trails the upper arm by about 0.06 s.
5. **Starts and stops.**
   - Start: about 0.15 s of weight shift onto the stance leg before the first step.
   - Stop: the pelvis overshoots about 0.01 H and settles within 0.3 s, and the arms settle with it.
6. **Holds are never dead.** Breathing at about 0.25 Hz, a weight shift every 4–6 s, and small head re-aims toward whatever the narration names.
7. **Overlap.** On a turn, the head leads, then the torso, then the hands. On a gesture, the hand drags into a curved path, never a straight line.
8. **Drawn on ones.** A new pose every frame at 30 fps. Nothing holds still unless the story freezes it.

## 5. Camera and editing

- **One world, few cuts.** Travel by moving the camera: ease-in-out pans and push-ins, with ±6 px of handheld drift so holds never freeze.
- **Change scene by transforming:**
  - the rails lay themselves flat to become the **time axis**;
  - kilometre posts become **tick marks**;
  - the train's speed record unrolls as a paper tape that becomes the **speed graph**;
  - sleepers under the speed curve become the **strips**.
- **Insets.** A magnifier ring (a teal circle with a soft vignette) for the zoom, tied to the point it magnifies with a thin line. It never floats as an unattached picture-in-picture.
- **Pacing.** Every number table lands one row per spoken number. After each convergence, hold 1 s of silence with the settled number underlined in yellow.

## 6. Effects

- **The freeze.**
  - Over 0.4 s the scene desaturates 60 % and cools.
  - Motion-blur streaks snap crisp.
  - Dust and catenary sparks hang in the air.
  - A thin yellow ring ripples out from the speedometer.
  - Only Pip keeps moving.
- **Glow.** Bloom only on yellow ("now") elements. Light film grain at 3 %.
- **Unfreeze (close).** Colour floods back from the needle outward, and the train pulls away, with the motion blur returning.

## 7. Sound

- **The owner's voice comes first.** The voice is never compressed, with a static trim only.
- Effects, ducked 10 dB under the voice:
  - the freeze: a low "whoomp" and a tick;
  - the unfreeze: a reverse swell;
  - rail clacks timed to sleepers;
  - a soft tick per lantern step;
  - a bell each time a table converges.
- A soft music bed at −28 LUFS, only if the recording is dry.
- **Loudness:** about −14 LUFS integrated, true peak ≤ −1 dBTP. The reference peaks at +0.4 dBFS.

## 8. Packaging (draft)

**Titles** (all to be linted with `title_lint.py`):
- **What Is Calculus, Really? One Train, Two Impossible Dials** (lead)
- What Calculus Actually Is (Two Dials on Every Train)
- How Does a Speedometer Divide Zero by Zero?

**Thumbnail** (series template, scheme decided by the colour test):
- Kicker: WHAT CALCULUS / REALLY IS.
- Hero: a speedometer whose needle sits on 72, with "0 ÷ 0" in coral on the dial face, beside an odometer.
- A variant with the hero "0 m ÷ 0 s = 72?" carries the coral as its accent.
