# Art direction: Night Lab

The aim: stick figures built from lines and circles that move like real people, in a calm, readable lab world that is clearly not the reference's.

## World

- **Stage:**
  - deep indigo, `#151B30` at the top to `#0D1122`;
  - a faint lab-notebook dot grid (`#2A3356`, 48 px) that scrolls with the camera.
- **Floor:** a ruled number line (a chalk line with minor ticks every 60 px and major ticks every 300 px) over a darker band `#0A0D19`. In P1 the floor *is* the number line Pip walks on, with labels. Elsewhere the ticks stay quiet.
- **Camera:**
  - one continuous world with no hard cuts;
  - moves are pans, push-ins and character-led reframes;
  - the camera tracks runners and fallers;
  - holds never exceed about 4 s without a motion beat (breathing idle, a vector growing, a glance).
- **Props:** chalk outlines (`#ECE9E2`, 3 px) over a dark fill `#1C2340`, such as a crate with an X-brace, a chair, a skateboard, a ledge with windows, a lift cab and a carousel. They are simple, readable at phone size, and never photographic.

## Characters

| | Pip | Nova |
|---|---|---|
| Colour | peach `#FF9F68` | lavender `#A78BFA` |
| Role | the doer: walks, pushes, throws, forgets the keys | the second actor: partner in pairs (skateboards), the astronaut, the sceptic |

**Build.** This is rig v2, `src/mograph/stickrig.py`. Proportions are in units of the figure height H; on screen H is about 300 px, about 28 % of the frame height.

| Part | Spec |
|---|---|
| Head | filled circle, 0.19 H across |
| Torso | one quadratic-curve stroke, 0.32 H long and 0.058 H wide |
| Legs | two bones of 0.235 H each |
| Arms | two bones of 0.168 H + 0.162 H |
| Limbs | stroke 0.047 H, round caps and joins, no hands or feet |
| Far limbs | 0.78× the body colour |
| Contact shadow | soft, under the feet; fades when airborne |

**Motion rules.** These come from the reference study; each is implemented in the rig:
- **Pose to pose.** Moves take 0.2–0.4 s and use in-out easing with a small anticipation dip and overshoot (`io_back`).
- **Head leads.** It arrives early in every blend. Arms trail slightly behind.
- **Feet plant.** Locomotion is planned in body distance, so the stance foot is exactly still. Walks start and stop feet-together, with a deceleration step.
- **Walk.** About 0.5 s per step. Arms swing opposite to the legs, the pelvis bobs, and the body leans into acceleration and back when braking.
- **Run.** About 0.47 s per cycle, with a flight phase, high knees, pumping elbows at about 90° and a 17° lean.
- **Look-at.** The head tilts toward a world point (up to tilt back, down to nod), so the head can track a thrown ball.
- **Effort.** Lean builds over about 1 s, the back foot braces, a tremble runs, and strain ticks pop by the head.
- **Holds breathe.** A 3.4 s breath cycle, slow lean and head drift. Nothing is ever frozen.
- **Grip.** Hands pin to props (ball, crate face, partner's hands) and props follow hands.

## Colour carries meaning

| Colour | Hex | Job |
|---|---|---|
| Cyan | `#4CC9F0` | velocity |
| Lime | `#A3E635` | acceleration; also friction in the effort scenes |
| Red | `#F25F5C` | force |
| Gold | `#FFD166` | the answer, the result, the Moon payoff |
| Chalk | `#ECE9E2` | content and props |
| Grey | `#8D93A6` | labels and context |

Actor colours are never used for vectors.

## Type

- **Prose labels:** IBM Plex Sans SemiBold.
- **Eyebrows:** IBM Plex Sans Condensed, letter-spaced and upper case.
- **Numbers on rulers:** IBM Plex Mono.
- **Maths:** STIX italic for variables (F = ma, v²/r, ½gt²).
- **Size:** at least 28 px at 1080p for anything that must be read.
- **Placement:** keep the bottom 12 % free for captions.

## Chapter card

The camera dips to the number-line floor. A gold lap marker slides along the ticks to the chapter number (01 … 12) while the previous scene dims to 25 %. The chapter question appears above it in Plex SemiBold, for example "Where is it?" or "Who is moving?". A character then walks into the new set. Length about 3.5 s.
