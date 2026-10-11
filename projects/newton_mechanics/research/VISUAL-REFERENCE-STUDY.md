# Reference study: user-supplied Newtonian mechanics explainer

**Purpose.** Learn how a well-made stick-figure explainer turns narration into pictures, and above all how its characters move like people. We then build our own film with that grammar. The film uses an original script, original examples, an original palette and original characters and layouts. This is a study of principles. No reference frames, drawings or script text are stored in this repository.

## Source and method

**Source.** A user-supplied file of a Vietnamese explainer on Newtonian mechanics:
- 1280×714, 60 fps, 25:39.8, with audio;
- 13 numbered parts plus an outro.

The narration content comes from the transcript the user pasted. The transcript is not stored here.

**Tools.** These ran in the session scratchpad and are not committed:
- **Motion:** a motion-density pass over every frame (mean absolute grey difference at 160×90), with still-run and burst detection per chapter.
- **Contact sheets:** labelled sheets every 10 s across the film and every 0.5 s across the hook.
- **Crop grids for motion study:** native-resolution crops of one character at 0.1–0.25 s steps. Studied actions:
  - walk;
  - walk-and-stop;
  - pick-up;
  - throw-up-and-catch;
  - box push;
  - heavy-wardrobe push;
  - elevator squash;
  - sitting and walking inside a train;
  - run, jump and skydive.
- **Palette:** k-means over saturated pixels.
- **Audio:**
  - a VAD-style phrase map (frame energy above floor + 9 dB);
  - spectral-flux onsets for SFX density;
  - `ebur128` loudness.

## Measured fingerprint

| Measure | Value |
|---|---|
| Hard cuts | **0** in 25:40. Every change is a camera move, a dissolve, a wipe or a character walking. |
| Frames with visible motion | **32.4 %** overall. Teaching chapters run at 13–30 %. Character-driven chapters (circular motion, frames, Newton I) run at 53–56 %. |
| Visual beats per minute | 15–55 (hook 55; teaching chapters 27–40) |
| Longest hold | 4.2 s, in every chapter. A ceiling the editor clearly enforces. |
| Holds ≥ 3 s per chapter | 3–12 |
| Stage | Near-black, `#090909` at the top to `#010101`. A flat grey floor band about 1/5 of frame height. Faint scattered stars. |
| Actors | Blue `#396A8F` (main) and green `#3F8064` (second). Flat, single colour. |
| Props | Flat grey or white silhouettes (wardrobe, table, train car, apple, Earth). Thin white vectors with a colour-coded label. |
| Chapter card | A small letter-spaced "PART N" over a one-line title. About 4 s. The previous scene dims under it. |
| Narration share | Speech in **58.5 %** of the running time. Median phrase 0.76 s, median pause 0.56 s, 143 pauses over 1 s. |
| Music and SFX | Background about **10.8 dB under the voice**. About **21 SFX onsets per minute** (pops, whooshes, soft impacts). Integrated loudness −19 LUFS. |

| Part | Start | Length | Moving | Beats/min | Holds ≥ 3 s |
|---|---|---|---|---|---|
| Hook | 0:00 | 58 s | 34 % | 55 | 0 |
| 1 Position, distance, displacement | 0:58 | 122 s | 13 % | 32 | 12 |
| 2 Velocity | 3:00 | 120 s | 18 % | 41 | 7 |
| 3 Acceleration | 5:00 | 114 s | 20 % | 31 | 9 |
| 4 Free fall | 6:54 | 123 s | 28 % | 27 | 9 |
| 5 Projectiles | 8:57 | 101 s | 19 % | 37 | 8 |
| 6 Circular motion | 10:38 | 120 s | 56 % | 19 | 4 |
| 7 Relativity and frames | 12:38 | 107 s | 53 % | 15 | 4 |
| 8 Newton I | 14:25 | 115 s | 54 % | 22 | 3 |
| 9 Newton II | 16:20 | 160 s | 30 % | 29 | 12 |
| 10 Newton III | 19:00 | 105 s | 29 % | 29 | 10 |
| 11 Weight, normal force, friction | 20:45 | 110 s | 28 % | 25 | 8 |
| 12 Skydiver and floating astronauts | 22:35 | 145 s | 28 % | 40 | 9 |
| Outro | 25:00 | 40 s | 3 % | 73 | 0 |

## The outline (what we keep)

The user asked for a similar hook and outline. The structure we keep is:

1. **A two-part hook.**
   - First, a hands-on falling puzzle that anyone can try.
   - Second, a cosmic question about the Moon.
   - Then the promise that one set of ideas answers both.
2. **Kinematics, built in order.** Each part hands off to the next with a question:
   - position → velocity → acceleration;
   - free fall;
   - projectiles, by splitting the motion into independent horizontal and vertical parts;
   - circular motion.
3. **Frames of reference** as the bridge from describing motion to explaining it.
4. **Newton's three laws**, then the everyday forces (weight, normal force, friction).
5. **A payoff part** that solves real phenomena and closes the hook's Moon question.

Our film keeps this teaching order. It replaces every example, every number, every staging and every line of narration (see `../DIFFERENCE-AUDIT.md`).

## Character construction (measured on a standing frame)

| Part | Reference measurement (714 p frame) | As a fraction of figure height *H* |
|---|---|---|
| Whole figure, standing | 190 px tall, about 27 % of frame height in a medium shot (about 10 % in wide shots) | 1.00 |
| Head | Filled circle, 37 px across | 0.19 |
| Torso | One thick stroke, slightly curved, about 10 px wide | 0.30 long, 0.05 wide |
| Legs | Two segments each (thigh, shin), round caps, no feet | about 0.48 |
| Arms | Two segments each (upper arm, forearm), round caps, no hands | about 0.32 |
| Colour | One flat colour for the whole body. Near and far limbs are not shaded apart. | |

The figure reads as a person because the joints are in the right places. The proportions are human (legs about half the height, arms reaching mid-thigh) and the elbows and knees bend the way real joints bend. The thick, even stroke gives it weight. Strokes have a slightly irregular, hand-made edge.

## Motion principles (from the crop grids)

1. **Pose-to-pose with fast transitions.** Key poses hold. The moves between them take 0.2–0.3 s and use strong ease-in/ease-out. Nothing drifts linearly.
2. **Head leads.** The head turns or tilts first, before the body follows. In a throw, the head tracks the ball up and down.
3. **Weight through the spine.** The torso is a curve, not a rod:
   - it bends into a C under load (elevator squash);
   - it straightens and leans into a push;
   - it rounds forward when bending to pick something up.
4. **Hips go back, knees fold.** To pick up, the figure bends at the hips and the knees together. The head drops lowest last and rises first.
5. **Feet plant.** In walks and pushes, the stance foot does not slide. The swing foot lifts in an arc. Stopping takes a short deceleration step that brings the feet together (about 0.8 s from walk to stand).
6. **Walk.** About 0.5 s per step (a natural human cadence). Arms swing opposite to the legs with slightly bent elbows. The body leans a few degrees forward.
7. **Run.** About 0.4 s per stride cycle:
   - strong forward lean (about 15°);
   - elbows near 90° and pumping;
   - high knee lift and the back foot kicking up behind;
   - a flight phase where both feet are off the floor.

   The camera tracks the runner.
8. **Anticipation and follow-through.**
   - Before a throw: a crouch of about 0.27 s.
   - Release: an explosive extension of about 0.27 s, then a held follow-through with the arm still up.
   - Before a jump: a tuck. Then arms up and spread, and a rotation into a belly-down arch over about 0.5 s.
9. **Effort reads as posture plus a tremble.** A heavy push leans the body 35–40° from vertical:
   - back leg straight and far behind, front knee bent;
   - both elbows bent, head down;
   - the lean builds over about 2 s while the back foot slides back to brace;
   - static friction holds the figure still but trembling, with small sweat drops popping above the head;
   - once the wardrobe slides, the figure takes short planted steps forward.
10. **A held pose is never dead.** It keeps a small breathing bob or tremble. Holds still end by 4.2 s.
11. **Reaction punctuation.** A "?" pops above the head on a question. A small effort mark appears on strain.

## Sound

- The voice-first mix keeps the bed far below speech, about 11 dB here. We use our own `voice_mix` ducking, which keeps more headroom (music −20 dB and SFX −14 dB under speech).
- About 21 soft SFX per minute. Each is tied to a visual event: pop on appear, whoosh on move, thud on land.
- No stingers under narration. Music swells only in pauses and on chapter cards.

## What we take, and what we do not

| We take (principles) | We do not take (expression) |
|---|---|
| A one-world camera with no hard cuts; hold ceiling about 4 s | Its near-black stage with stars and grey floor band. Ours is a deep indigo "night lab" with a dot grid, and the floor is a ruled number line. |
| Lines-and-circles actors with human proportions and real joint mechanics | Its blue and green figures. Ours are original characters (Pip, peach; Nova, lavender) with darker far limbs for depth, which the reference does not use. |
| Pose-to-pose timing, anticipation, follow-through, planted feet, head leading, effort shown in the posture | Its staging of any example (ant on a table, motorbike trip, roundabout car, airplane seat, phone drop, 20 m stone, two marbles, the train coffee cup, crate on ice, bike vs car, wall push, rocket, book on table, elevator, wardrobe, skydiver, ISS cannon) |
| Colour-coded vectors that carry meaning | Its colour assignments and its sweat-drop marks |
| Chapter cards that dim the previous scene | Its "PART N" card layout. Ours is a lap-counter card on the number-line floor. |
| The hook's shape (hands-on puzzle + Moon question) and the teaching order | Its hook content (ball vs flat paper vs crumpled paper; apple vs Moon) and all of its narration and numbers |
