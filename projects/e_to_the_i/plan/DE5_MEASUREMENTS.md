# DE5 measurements (2026-11-01)

These are measurements of the owner's download of 3Blue1Brown's "e^(iπ) in 3.14 minutes, using dynamics | DE5":
- 4:07.7 long, 640×360, −23 LUFS integrated.
- The file is kept in the session scratchpad only and is not committed: it is not ours.

## How

- Frames: one every 3 s with ffmpeg, as contact sheets.
- Words: pocketsphinx free decode on 16 kHz mono, in 20 s chunks. It is rough, but good enough for timing.
- Levels: 50 ms RMS on 44.1 kHz mono. Pauses are the gaps between recognised words.

## Results

**Pauses.**
- Before 3:46 there are 20 gaps of 0.45 s or more, and 7 of 0.8 s or more.
- The 4 longest (1.8–3.2 s) sit at the chapter changes: 0:55, 1:30, 1:55 and 3:27.
- A 6.7 s picture-only stretch runs from 3:21.8 to 3:28.5.

**Levels.**
- Voice: about −28 dBFS median RMS.
- Music in pauses of 3 s or less: −50 to −58 dBFS, and flat.
- In the 6.7 s stretch the music rises from −45 to −38 dBFS over about 3 s, then falls to −55 in the last second.
- End screen: about −44 dBFS median, rising to −34.
- The music under the voice cannot be measured, because no separation model is available here.

**On-screen clock.** The value reaches −1.00 + 0.00i at 3:03–3:06, with the corner note "π minutes ≈ 3:08".

The plan built on this is the Claude Doc "e^i Film Plan, Learning From 3B1B's DE5".
