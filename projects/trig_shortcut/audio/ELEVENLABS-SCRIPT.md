# ElevenLabs script: The Trig Shortcut That Feels Like Cheating

Paste one block per generation, in order: six blocks, one per act. Each block is under v3's 3,000-character limit.
Export MP3 at 192 kbps or higher (or WAV) and name the files `act1_hook` … `act6_close`. Sending one joined file
also works. Do not add gaps between acts: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags) |
| Voice | **Liam**, the voice of the hyperbolic functions and three-slopes films |
| Stability | **Natural**. "Creative" overacts the tags; "Robust" ignores them. |
| Speed | **0.88** if your model shows the Speed slider; otherwise leave the default |

**Why slower.** Your last three films ran at 168–183 words a minute; this script is planned for about 140, with a
silence after each result (`STUDIO-PLAYBOOK.md` section 10). The edit inserts those silences at sentence boundaries
even if the voice runs on, so the pause tags help but are not critical.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**If a line comes out wrong:** regenerate that block. Never speed-edit numbers. If a word changes, tell Claude: the
captions and the alignment come from this text.

**For Multilingual v2, Turbo or Flash** (no v3): delete the mood tags (`[curious]` …), and replace `[pause]` with
`<break time="0.8s" />` and `[long pause]` with `<break time="1.2s" />`.

`tools/check_elevenlabs.py` checks that these blocks speak exactly the words of `script_source.py`.

## Act 1: Hook (the table fits in one line)

```
Every sine and cosine on this table, you were told to memorize.
You never had to. All of it fits in one line.
Write the five famous angles. Under them, the square roots of zero to four, all over two.
Simplify, and that's every sine on the sheet.
Read it backwards, and that's every cosine.
[long pause]
But the angles step unevenly: thirty, then fifteen, fifteen, thirty. And the roots still count up in perfect order.
[curious] Why should uneven angles count so neatly?
By the end, you'll see the reason hiding in one circle, and you won't need the table again.
```

## Act 2: Shadows (the two shadows)

```
Here's the circle. Radius one.
Walk a point around it, and it casts two shadows.
Its shadow on the floor is the cosine. Its height is the sine.
The radius never changes, so Pythagoras holds at every angle: cosine squared plus sine squared is one.
[long pause]
The point at a hundred and fifty mirrors the point at thirty: same height, same sine, but its shadow falls left, so the cosine is negative.
Every sign rule, in every quadrant, is which side the shadow falls on.
[long pause]
[curious] That settles the signs. But why is the sine of thirty exactly one half?
```

## Act 3: Numbers (where the numbers come from)

```
Fit six equal triangles around the centre: a hexagon.
Each has two sides of length one and a sixty-degree corner, so its third side is one too.
The point at thirty is the top of an upright side, and the floor cuts that side in half. Height: one half.
[long pause]
Pythagoras gives its floor shadow: root three over two.
Flip the picture across the forty-five degree line, and the two shadows swap: that's sixty.
At forty-five, the point sits on the mirror, so its shadows are equal. Two equal squares make one, so each shadow is root two over two.
Every number on the sheet, from a hexagon, a mirror and Pythagoras.
[long pause]
The table's last column is tangent, and tangent lives outside the circle.
```

## Act 4: Tangent (tangent on the wall)

```
Stand a wall against the circle, touching it at one point. Tangent means touching.
Extend the radius to the wall. The height where it hits is the tangent.
The small triangle and the big one have the same shape, and the big one's floor is one, so the tangent is sine over cosine.
Divide the line by its reverse, and the tangent row writes itself.
[long pause]
[serious] At ninety, that's root four over root zero. Division by zero.
At eighty-nine degrees, the ray hits the wall about fifty-seven up. At eighty-nine point nine, about five hundred and seventy-three.
At ninety, the ray runs parallel to the wall, and they never meet. That's division by zero, as a picture.
[long pause]
One degree further, the line through the centre hits the wall below the floor: the tangent jumps from huge and positive to huge and negative.
[curious] Sine, cosine, tangent, all from one circle. But why does the line count so neatly?
```

## Act 5: Count (where the counting comes from)

```
Square the sines, and they climb in even quarters.
Now double each angle, and drop each doubled point to the floor.
The shadows land in four equal steps, because sixty degrees is the hexagon's corner.
[long pause]
From the far end of the floor, each doubled point is seen at the original angle, so the line from the near end is two sines long, and its shadow is two sines times a sine.
That's the double-angle formula from your syllabus, drawn as a length.
Halve each step, and you get the squares of the sines.
The hexagon cuts the floor into four equal steps, and the cheat line reads them off.
[long pause]
[warm] No table. One circle.
```

## Act 6: Close (handoff)

```
Now flip one sign in the circle's equation, and it opens into a hyperbola. The same two shadows become hyperbolic cosine and sine.
[curious] But on a hyperbola there's no angle to turn. So what are they measured by?
```
