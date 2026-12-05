# Two pre-launch Shorts cut from the hub film

Both Shorts are built from the hub's own recording and measured word times. No new narration was needed. They go up
before the hub (series/map_of_maths/OUTLIER-PLAN.md, launch week), and each one's related video is the hub.

| | Short 1 | Short 2 |
|---|---|---|
| Publish | Tue 15 Dec | Thu 17 Dec |
| Title (Shorts: 50 characters or fewer) | **In This City, π Is Exactly 4** (vidIQ 83; "In this city π = 4" scored 74) | **Two random numbers, and π falls out** (vidIQ 81; "Pick Two Random Numbers and π Appears" also 81) |
| Module | `short_city.py` | `short_chance.py` |
| Hub sentences | g7 (cold open), g1–g6, g8–g9 | p1–p3, p7 |
| Hub seconds | 86.25–89.65, 58.85–86.25, 90.20–100.65 | 324.90–347.90, 371.80–379.00 |
| Length | 41.25 s | 30.20 s |
| Related video | the hub film | the hub film |

## How they are made

- **Staged natively for 9:16, not cropped.** Each Short calls the hub shot's own drawing functions:
  - Short 1 uses the city, flags, taxi route, across line and Pip from `sh_geo.py`.
  - Short 2 uses the hats, balls and the seeded tally data from `sh_chance.py`.
  - Both draw these under their own transforms and redraw the panels as a column for the tall frame.
  - A camera settles the hero object once the panel needs the room: the city for Short 1, the hats and Pip for
    Short 2.
- **Time.** Short time maps to hub time through the segments (`short_base.Timeline`). Every value on screen is still a
  function of the measured word times, and the effects in the hub's mix stay in sync.
- **Joins.** Each join dissolves for 0.3 s. In the last 0.5 s the picture dissolves into the opening frame, so the
  Short loops.
- **Short 1 opens on its payoff.**
  - The cold open is "Thirty-two divided by eight is four", with the counters, the route and π = 4.00000.
  - Then it builds the city from empty, then "this isn't the staircase trick".
  - It ends on a silent second on π = 4.00000, in the natural pause before g10.
- **Short 2 shows the result and leaves the why to the hub.**
  - It shows the hats, three pairs, and the 61 % tally.
  - Then it goes straight to "the chance is 6/π²" and holds a silent second on it.
  - The why (the sieve over the primes and the calculus tower) needs the hub's calculus chapter, so it stays in the
    hub film, the related video.
- **Captions.** Captions are burned in from the measured words, at most 5 words a chunk, with the current word in
  yellow. They sit above the Shorts UI (baseline y = 1440). Numbers show as figures, and pi as π: "32 ÷ 8 = 4",
  "61%", "6/π²".
- **Audio** (`tools/make_short_audio.py`):
  - the hub's balanced mix before make-up (`final_mix_raw.wav`), cut at the same seconds;
  - 40 ms equal-power crossfades at quiet points between sentences;
  - a 0.5 s fade at the loop;
  - −14 LUFS, true peak at or below −1 dBTP.

## Upload sheet

**Short 1, description:**
```
In a city where you can only walk the streets, a circle comes out as a diamond, and π comes out as exactly 4. Not the staircase trick: the rule for distance changed.

The whole map of maths, with π in every branch: [hub link]
#math
```

**Short 2, description:**
```
Draw two whole numbers at random. The chance they share no factor is 6/π², about 61%. Why π turns up in pure luck is in the full video.

The whole map of maths, with π in every branch: [hub link]
#math
```

- **Hashtags:** one only, #math. Never #shorts or #vedicmath.
- **Related video:** the hub film (set it once the hub is scheduled; until then, leave it empty).
- **Pinned comment:**
  - Short 1: "What would π be in your city?"
  - Short 2: "Guess before you watch the full video: why does π turn up here?"
- **Do not** add a thumbnail: Shorts use a frame. The first frame of each Short is its payoff: Short 1's counters and
  π = 4.00000, Short 2's two hats and the title.

## Rebuild

```
.venv/bin/python projects/all_of_math/tools/make_short_audio.py short_city
.venv/bin/python projects/all_of_math/tools/make_short_audio.py short_chance
PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/all_of_math/short_city.py --scale 1.0 --crf 18 \
    --audio projects/all_of_math/audio/short_city_mix.wav --out renders/all_of_math_v1/shorts/short_city_master_v1.mp4
PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/all_of_math/short_chance.py --scale 1.0 --crf 18 \
    --audio projects/all_of_math/audio/short_chance_mix.wav --out renders/all_of_math_v1/shorts/short_chance_master_v1.mp4
```

## QA (masters, 5 Dec 2026)

| Gate | Short 1 (`short_city_master_v1.mp4`) | Short 2 (`short_chance_master_v1.mp4`) |
|---|---|---|
| Spec | 1080×1920, 30 fps, H.264 CRF 18, AAC; 41.27 s; 14.4 MB | 1080×1920, 30 fps, H.264 CRF 18, AAC; 30.20 s; 10.5 MB |
| Loudness | −14.0 LUFS, 2.4 LU range, −4.0 dBTP | −14.0 LUFS, 3.1 LU range, −3.5 dBTP |
| Black frames / freezes / low-motion runs of 1 s or more | 0 / 0 / 0 | 0 / 0 / 0 |
| SHA-256 | `22ee0dd9bfde721677dd2d66b4495b4c9223bab431523deb955bda4bfa3fb6e2` | `faedd3c2d095ec6f5ed1abd514e76f979e6369f38c607a2f6f50c574d77386ae` |

- The audit's cue-latency line reads the hub's cue times, so it does not apply to a Short. It is left out here.
- Byte-identical rebuilds are not expected: x264 runs threaded, and the grain is seeded per frame.
- Both masters are in git, as the earlier Short's was (`renders/logarithms_42_folds_v1/short/`). The 540×960 proofs
  are git-ignored.
- **Not published.** Both wait for the owner's review.
