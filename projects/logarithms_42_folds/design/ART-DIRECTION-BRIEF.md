# Art direction — "Paper World"

The subject is folding paper, so the whole world is made of paper:

- a warm sheet for the stage;
- ink for every line and word;
- paper cut-outs for the props and the Moon;
- two original paper figures who fold, cut, carry and slide things;
- one vermilion pencil that always marks **the count**, the part that changes when you multiply once more (course device, rule 6).

## Why this is subject-specific

- **The metaphor is physical.** Folds double, cuts halve, creases mark equal steps.
- **One material serves every chapter.** The same paper becomes the stack, the ruler, the slide rule, the scales and the compounding chart, so the viewer never re-learns the visual language.
- **The hook's ascent is a material change.** The stack leaves the warm desk and rises into a dark night sky, then returns to paper.

## Palette tokens

| Token | Hex | Job |
|---|---|---|
| `PAPER` | `#F3EEE4` | stage; fibre noise at 2 % |
| `PAPER_SHADE` | `#E3DBCC` | back faces of folds, shadow sides |
| `PAPER_EDGE` | `#CBC1B0` | sheet edges and layer lines |
| `INK` | `#1D2433` | every line and word; also the **target** role |
| `INK_DIM` | `INK` at 30 % | context and earlier rows |
| `TEAL` | `#1F8A85` | the **base**: what you multiply by |
| `VERMILION` | `#E4572E` | the **count**: the logarithm, the answer, the pencil |
| `SKY_TOP` / `SKY_LOW` | `#0E1424` / `#26304F` | the hook's night sky only |

Shadows are `INK` at 14–18 %, offset (3, 5) px, blurred 6 px. Light comes from the top left, so paper lifts read as height. Equations are role-coloured everywhere: in `log₂(8) = 3` and in `2³ = 8`, the 2 is teal, the 8 is ink and the 3 is vermilion, which shows that exponent and log are the same triple.

## Typography

- **Words and big numbers:** Bitstream Charter Bold. A book serif suits paper.
- **Eyebrow labels:** IBM Plex Sans Condensed SemiBold, uppercase, 12 % tracking (for example "THE BACKWARD QUESTION", "LOG SCALE", "RULE OF 72").
- **Math variables:** STIX italic.
- Equations appear by **ink-writing**: each glyph's outline is traced with a trim path (0.25–0.4 s per token) and then flooded. Single numbers **stamp** instead: scale 1.08 → 1.0, ink spread, and a paper shadow.

## Characters (original)

Both figures are paper-white with ink outlines and soft shadows. They never wear role colours, so colour stays semantic.

- **Pleat** (lead):
  - a tall folded-paper body: a rounded rectangle with one diagonal crease, the two halves in `PAPER` and `PAPER_SHADE`;
  - a round paper head with a small folded-over flap;
  - two ink-dot eyes and short ink brows (expression);
  - tapered ink-stroke limbs with round caps;
  - small paper-disc hands.
  - Poses: stand, walk cycle, fold, cut, carry overhead, point, think, cheer, shrug, push, slide, sit.
- **Bit** (sidekick, about 5 appearances): a short, round, fan-folded figure with big eyes. It stands in for the audience: it holds the "?" tag at the bet and raises the "you can't fold paper 42 times" objection.

## Motion grammar (our versions of the studied principles)

1. **One continuous world.** The desk is a large paper plane, and the camera pans and zooms between areas. No black chapter cards: a paper **tag on a string** swings in with the chapter name while the camera moves (at most 1.5 s). At most two intentional hard cuts, used as comic beats.
2. **Characters handle the props.** They fold, cut, carry paper number cards, slide the rulers, light candles, squeeze the lemon, press piano keys and stamp the 42.
3. **Beat on the word.** Cues fire on forced-aligned word onsets (−0.05 to +0.10 s). In explanation, a beat lands every 1.2–1.8 s.
4. **Focus by fading into paper.** Non-focus elements drop to 30 %. The named token lifts (scale 1.06 plus a deeper shadow) and a pencil leader connects it to its diagram.
5. **Pencil highlight.** A vermilion hand-drawn ellipse with a little wobble draws on in 0.22 s, holds, then erases with a swipe.
6. **One recurring motif: the crease ruler.**
   - A paper tape with fold creases at equal spacing; every multiplication is one more crease.
   - It is the log axis in chapter 1, the tick scale in chapter 2, the slide rule (two tapes) in chapter 3, and the magnitude, decibel and pH tapes in chapter 4.
   - In chapter 5 the creases melt into a smooth time axis.
7. **Pinned rule, live example.** The current rule sits on a small card pinned at the top. The worked example plays in the centre, and older lines fade to 30 %.
8. **Holds breathe.** Loose paper edges flutter, a light sweep crosses the paper, the camera drifts ±1.5 %, and the characters blink and shift weight. No composition is identical beyond 1.4 s.
9. **Gags as resets**, about every 60–90 s: a fold that refuses, Bit tripping over the ruler, a slide rule that slides too far, the lemon squirting the camera.
10. **Bookend.** A silent return to the sheet and the Moon, followed by one new question.

## Sound design (synthesised, original)

- **Foley palette:**
  - paper crease (band-passed noise plus a transient), and a stack thump that drops in pitch as the stack grows;
  - ink scratch for writing, pencil scribble for highlights, a stamp "thock", a tag flutter and tap;
  - the clock tick at the bet, a whoosh and riser on the ascent, a soft bell when the Moon is touched;
  - ruler slide friction, the candle "fwoomp", piano notes at true pitch (the octave demo must be in tune), a seismograph pen scratch with a low rumble, speaker tones, a lemon squish, coin clinks, bubble pops.
- **Music bed:** a light kalimba and marimba ostinato around 92 BPM in a major pentatonic. It drops out for the bet, the Moon touch and the slide-rule reveal.
- **Mix:** voice first, as the voice-referenced ducking in `make_audio.py --voice` does.

## Difference check

| Dimension | Last three films (pi-314-benchmark · kakeya · Nudge Studio x³) | Reference studied | **This film** |
|---|---|---|---|
| Substrate / mode | light parchment · true-black reels · dark 3D stage | black stage with floor glow | **warm paper, light mode; night sky only in the hook** |
| Hues | indigo/ochre · steel-blue/copper · aubergine/chartreuse | white, blue and green actors, amber | **ink, teal, vermilion on paper** |
| Typography | Baskerville/Helvetica · Avenir/Baskerville · Inter/STIX/Plex Mono | geometric sans for everything | **Charter Bold + Plex Sans Condensed + STIX italic** |
| Background behaviour | static parchment · archive parallax · 3D grid and light sweep | static black | **paper fibre, light sweep, shadows, sky transition** |
| Transition vocabulary | construct/rotate · travelling matte · macro dolly | walk-offs, dissolves, chapter cards | **folds, cuts, tags on strings, log-zoom ascent** |
| Focus device | sector comparison · specularity · spotlight isolation | dim to 25 % plus amber ring | **fade into paper, lift plus shadow, vermilion pencil** |
| Composition | live instrument · documentary · one 3D object | centred minimal line art with stick figures | **a desk world with two paper figures and a pinned-rule card** |

All seven dimensions differ from the last three films (rule: at least three). Against the reference, we share only abstract grammar (a continuous world, actors handling props, focus by dimming); its surfaces and devices are all replaced.
