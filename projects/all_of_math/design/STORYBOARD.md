# Storyboard (as built): All of Math Explained in 8 Minutes With One Number

Narration: the owner's ElevenLabs recording (Dan, Friendly Relaxed, 4 Dec 2026, 6:59) of `script_source.py`, aligned
word by word (73 of 73 sentences forced) and given chapter and payoff beats by `tools/insert_pauses.py` (30.8 s, fitted
to a 7:42 film). Every visual change is keyed to a spoken word (`C(tag)`, `C.word_time`).

**The world: the Atlas.** A map of maths, a hexagon of six regions round a glowing pi, in the thumbnails' palette (one
muted colour per region, yellow only on pi). The map is thumbnail B, the six tiles thumbnail A, the six counters
thumbnail C: all three are on screen in the first 3 s. At every chapter break the map grows from the corner, turns
one sixth, lights the next region and shrinks back (`atlas.overlay`); after six stops it has made one full turn, which
the "why" chapter pays off (six sixths: 2 pi).

## Chapters (YouTube, measured)

```
0:00 Six experiments, one number
0:32 The map of math in 30 seconds
0:57 Geometry: the city where π = 4
1:59 Number theory: the fraction that fakes π
2:52 Algebra: the clock where 2 × 2 = −1
3:47 Shapes: wheels that aren't round
4:37 Calculus: the infinite tower of squares
5:23 Probability: π in pure luck
6:28 Why the same number keeps coming back
7:11 Which one surprised you?
```

## Shots

| Shot | Time | What happens (cue) | Pip's job |
|---|---|---|---|
| HOOK `sh_hook.py` | 0:00–0:32 | Map (thumbnail B) → six tiles fly out (A) with live counters (C), each a real approximation of its experiment; five stop on 3.14159 at "pi", the city's on 4.00000 at "four"; a yellow pi pops in every tile at "hiding"; tiles drift apart at "split them up" and fly back into the map at "one map"; regions light in turn at "each"; "π = 4 ?" at "really four"; an arrow circles the map at "turns" | host at the left: points, gasps at the 4, "?" at the question, cheers at the map |
| MAP `sh_map.py` | 0:32–0:58 | each region lights on its name with its one question beside it; the questions shiver at "nothing in common"; the geometry question glows at "how far" | points at each region in turn |
| GEOMETRY `sh_geo.py` | 0:57–1:59 | city of blocks at a tilt, fountain; streets glow; flags on the 16 corners 4 blocks away ("3 + 1 = 4 blocks"); the diamond; "π = around ÷ across"; a taxi drives the 32 blocks round it (counter), 8 across light up; 32 ÷ 8 = 4 → pi counter 4.00000; the staircase picture crossed out ("a mistake"), "here: nothing is wrong"; the rule card blocks → straight line; diamond rounds into a circle, counter slides to 3.14159; five small region counters agree; the digits run on | walks three blocks out and back, points, reacts |
| NUMBERS `sh_num.py` | 1:59–2:52 | the fraction machine: 3, 22/7, 333/106, 355/113 in its window; the board lines each one's decimals under pi's (1, 3, 5, 7 digits right); Zu Chongzhi's card; the race through 103993/33102 … 1146408/364913, each still short; NO stamp; Lambert's card (1761) and IRRATIONAL; pi's digits stream past, "repeat? no"; NASA's 15 decimals ride a spacecraft; the cut-up disc becomes one turning arrow | cranks the machine (one turn per fraction), cheers, shrugs |
| ALGEBRA `sh_alg.py` | 2:52–3:47 | the 1/2 = 3 pond (callback card); "× 2"; hops 1 → 2 → 4 → 8 (wraps to 3) → 6 (wraps to 1), counted; "× 2 × 2 = × 4"; "+1" from pad 4 to 0, "4 = −1"; 2 × 2 = −1 and "√−1 = 2 (and 3)"; the number line: the arrow turns half way (× −1), a quarter turn is i; the circle of radius 1: the arc counter reads the half turn: 3.14159, "half a turn = π"; a wheel rolls in with a three-cornered shape behind it | hops the pads; then walks the half turn on the circle (his walk is the arc) |
| SHAPES `sh_shape.py` | 3:47–4:37 | side view: plank over round logs (they roll at half the plank's speed); logs → three-cornered rollers of the same width; the roller's centre traces a wave, the plank a dead-level line; the big roller between two turning bars ("width w"), "Reuleaux triangle"; one full turn beside a round log: distance ÷ width = 3.14159, "π × width"; the three arcs; Barbier's card (1860) and the 5-sided, 7-sided and arc-free rollers, "around = π × width"; a seven-sided 50p rolls in a coin machine's jaws; the edge glows, pi inside; "1 + 1/4 + 1/9 + 1/16 + …" | pushes the plank, hops on and rides it; then the host beside the big roller |
| CALCULUS `sh_calc.py` | 4:37–5:23 | tiles 1, 1/4, 1/9, 1/16 fly from Pip to the tower, then many more drop in; total-area counter; the running total's plot flattens under 1.65; Euler's card (1734); the sine wave with crossings π, 2π, 3π, 4π; "1/π² + 1/(2π)² + … = 1/6" (counter to 0.16667); "× π²" → "1 + 1/4 + 1/9 + … = π²/6"; √(6 × total) → 3.14159; "the total: remember it" 1.64493 | stacks the tiles; hops crossing to crossing on "pi, two pi, three pi" |
| CHANCE `sh_chance.py` | 5:23–6:28 | two hats on a table; pairs rise out: 6 & 10 share 2, 9 & 15 share 3, 7 & 10 share nothing; a tally of 1,200 seeded draws fills dot by dot, share settles near 61 %; the sieve bar: both even (3/4 survive), both multiples of 3 (8/9), 5, 7, 11 … every prime; "3/4 × 8/9 × 24/25 × 48/49 × … = 1 ÷ 1.64493", the calculus tower turns upside down; "chance = 6/π² ≈ 0.6079"; six region cards, all 3.14159, "?" | draws from the hats, cheers, hand on heart for "my favourite", shrugs at "why" |
| WHY `sh_why.py` | 6:28–7:11 | the map returns big; each region lights with the turn it hid (the walk around, the half turn, the rolling turn, the wave's half turns), an arrow carries 6/π² from the wave to the dice; the fractions chase pi; a half-turn arc round the map, "half a turn = π"; all regions pulse; the map replays its six turns, 1/6 … 6/6, "one full turn = 2π"; at "turning" the map spins once | points at each turn; spins with the map |
| NEXT `sh_next.py` | 7:11–7:42 | six region cards light on their words; "Which surprised you most? One word in the comments"; two end-screen slots (kept clear): the next film (the city, "π = 4") and the series map; "If a city can change π, which π did your school teach you?" | hosts the end screen, points at the next film, waves |

## Sound (`tools/make_audio.py`)

A four-chord loop per chapter (96 BPM), ducked under the voice; 24 plucked motifs in the long pauses; a riser into each
chapter's first word; effects keyed to the cues (counter ticks and chimes in the hook, a whoosh and a ratchet at every
map turn, footsteps, the taxi's block ticks, the crank's ratchet, plops on the pads, the rolling whirr, the tiles'
thuds, the tally's ticks, the six clacks of the replayed turns). −14.0 LUFS, −3.2 dBTP.
