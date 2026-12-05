# ElevenLabs script: Walk a Circle in This City and π Comes Out as 4 (map-of-maths film 1)

Paste one block per generation, in order: five blocks (the hook, the city, the rules, the round one, the next
question). Every block is far under the 3,000-character limit. Export MP3 at 192 kbps or higher (or WAV). Sending one
joined file also works. Do not add gaps between blocks: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags) |
| Voice | **Dan, Friendly Relaxed, the same settings as the hub film** (stability 50, similarity 75), so the series keeps one voice |
| Speed | Default |

**Drafted by Claude** to the series brief, 472 words for a film of about 3:30 (`series/map_of_maths/SERIES-PLAN.md`,
film 1). Every number is written as words. One name is spelled the way it should sound: "Go-womp" is Gołąb (the
captions keep the real spelling).

**Listen for:**
- "pi" as "pie", every time;
- "Go-womp" (Gołąb, a Polish name);
- "three point one four one five nine" evenly, like a counter;
- a small lift on the surprises: "It comes out as exactly four", "Pi is exactly three", "climbs back to four".

If one comes out wrong, regenerate that block.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**For Multilingual v2, Turbo or Flash** (no v3): delete the mood tags (`[curious]`, `[amazed]`), and replace
`[pause]` with `<break time="0.8s" />` and `[long pause]` with `<break time="1.2s" />`.

`tools/check_elevenlabs.py` checks that these blocks speak exactly the words of `script_source.py`.

## Act 1: Hook (pi comes out as four (0:00))

```
Pip walks a perfect circle around a fountain, and pi comes out wrong.
[pause]
[amazed] Not three point one four. It comes out as exactly four.
Same definition. No trick, and no mistake.
[pause]
[curious] So why four?
Because pi comes from a rule you never chose.
By the end, a theorem from nineteen thirty-two will tell you every value pi can take, and why ours is the only round one.
And keep an eye on the map: it turns a little every episode.
```

## Act 2: City (a circle is a rule (0:30))

```
A circle is a rule: every point the same distance from a centre.
[pause]
But distance is a rule too, and you chose yours without noticing.
[pause]
In this city you can only walk the streets, so distance is counted in blocks.
[pause]
Four blocks east. Or three east and one north. Or two and two. Every route of four blocks ends on the same slanted line.
[pause]
Mark every corner exactly four blocks from the fountain, and the circle comes out as a diamond.
[pause]
[amazed] Around it, thirty-two blocks. Across, eight. Thirty-two divided by eight is four.
[long pause]
The famous staircase trick claims your ordinary pi is four, and that's a mistake.
[long pause]
Here nothing is wrong: we changed the rule, and pi changed with it.
```

## Act 3: Rules (every rule gives a pi between 3 and 4 (1:20))

```
So change the rule again. A king on a chessboard steps one square any way, diagonals too.
[pause]
Everywhere a king can reach in four moves makes a square.
[pause]
Measured the king's way, around is thirty-two, across is eight. Pi is four again.
[long pause]
[amazed] Now slide smoothly from blocks to straight lines to a king's moves, and pi falls from four to three point one four one five nine, then climbs back to four.
[long pause]
Then build a city whose streets run three ways, like a triangle grid. Its circles are hexagons.
[pause]
[amazed] Around a hexagon, six steps. Across, two. Pi is exactly three.
[long pause]
In nineteen thirty-two, Go-womp proved that every rule like these gives a pi between three and four: never below three, never above four.
[long pause]
Blocks give the most. Triangle streets give the least. And ours, three point one four one five nine, sits just above the bottom.
```

## Act 4: Round (the only round one (2:30))

```
[curious] So what makes ours special? Turn the city.
[pause]
A diamond only matches itself after a quarter turn. A hexagon, after a sixth.
[pause]
The round circle matches itself however far you turn it.
[long pause]
Space has no favourite direction, so neither does ordinary distance.
[pause]
Ordinary distance is the only rule that doesn't care which way you face, and that's the pi that keeps turning up in waves, in wheels and in chance.
[long pause]
The block rule is real too: robots on warehouse grids, and the wiring inside a chip, are measured in blocks.
```

## Act 5: Next (can you write it down? (3:10))

```
[curious] But even the round pi has a catch: can you ever write it down exactly?
[pause]
Next week, the fraction that fakes it to six decimal places. And tell me: what would pi be in your city?
```
