# Linear geometry recording: analysis and film plan

Recording: `public/audio/voiceover_elevenlabs_liam_v1.mp3` (ElevenLabs "Liam", 3:06.5, uploaded
2026-10-24). No script text came with it, so the words were transcribed from the audio
(`script_v1_transcript.txt`, 3,037 characters).

## What the recording teaches

A printer with two arrow commands. Any point it reaches is a recipe: stretch or reverse each
move, then join them tip to tail. The film builds its ideas in this order, each one shown
before it is named (times are film times, after the added pauses):

| Time | Idea | Shown by |
|---|---|---|
| 0:00 | hook | two arrows print a flower; turn one, the flower flattens onto a line |
| 0:10 | a direction is missing | a target off the line; the head passes under it both ways, the gap stays |
| 0:30 | recap | stretch, reverse, tip to tail, endpoint |
| 0:37 | dependent | v = 2u: one v lands where two u land; every recipe rewrites as (a + 2b)u |
| 1:12 | span | everything reachable is one whole line, running past the window |
| 1:19 | independent | a tilted v reaches any target: scale v to the height, slide along u |
| 1:48 | redundant | a third arrow w = u + v; remove it and every point is still reachable |
| 2:25 | basis | the smallest complete set; next film: coordinates |
| 2:42 | final prediction | reverse v: (-1)(-v) = v, so the plane comes back unchanged |

All of it is correct as stated (checks in `FACT-CHECK.md`).

## What works

- The hook is visual and fast: the collapse happens at 0:03, before any words of theory.
- Three predictions (0:37, 1:20, 2:43) each get a real thinking pause in the film and a visible
  answer right after.
- Every term (span, linearly dependent, independent, redundant, basis) is named after the viewer
  has already seen it happen. That is the concept-explainer format your subscribers come for.
- It opens a new topic for the channel: first-year linear algebra, next to the calculus films.

## Risks I could not fix in the edit

1. **Length.** 3:06 of voice, 3:26 with the pauses and the 12 s end screen. The other long films
   ran about 5 minutes, so watch time per view will be lower even if retention is high.
2. **The ending is signalled at 2:28.** "Next, we'll turn it into a coordinate system...
   Subscribe" comes 46 s before the voice ends. Some viewers will leave there. The film keeps
   moving straight through it (the amount slider, the window, the final prediction). If you ever
   re-record, put the subscribe line last.
3. **"Printer" is first said at 2:35.** Until then the script says commands, moves and arrows.
   The film shows the printer head from the first frame so the word has something to point at.
4. **"Linear geometry" is not a search term.** People search "span", "linear independence",
   "basis" and "linear algebra". The title and tags should use those words (not made yet).

## Film as built

Same series look as the radians, integration-by-parts, Riemann and product-rule films: mint
substrate, IBM Plex, Delta in the lane, every cue locked to a spoken word. The plane is a light
"printer sheet" on the left; the commands panel and the equations sit in the right lane.
Colours: u teal, v amber, w red, targets and predictions purple, everything reachable green.
Twelve chapters; the table is in `README.md`.

7.8 s of silence was added at 12 quiet points (the three predictions get 1.2 s each); the voice
itself is untouched.

## Words checked against the audio

These were hard for the recogniser; each was settled by an acoustic check, but please paste
the exact script text if you have it, so the captions are word-for-word (film times):

- 0:27 "The gap stays." (not "stays huge")
- 0:37 and 2:43 "Make your prediction." / "Final prediction."
- 3:12 "however long or fast" (not "far")
