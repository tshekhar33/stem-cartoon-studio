# Fact check: the recorded narration ("Why doesn't the Moon hit us?")

`tools/verify_math.py` recomputes every spoken number (26 of 26 pass).

Constants: g = 9.81 m/s², Earth radius 6,371 km, Earth–Moon distance 384,400 km, sidereal month 27.32 days, GM = 3.986 × 10¹⁴ m³/s².

| Id | Claim as spoken | Check | Source |
|---|---|---|---|
| h1, e4 | Gravity pulls the Moon toward Earth every second; the Moon is falling toward us right now. | Orbital acceleration v²/r = 0.00272 m/s², directed at Earth's centre | Physics; NASA Moon fact sheet |
| h3–h7 | A dropped ball and a ball flicked sideways land together, even at ten times the speed. | Vertical and horizontal motions are independent (no air drag at these speeds and heights) | Physics |
| h11 | One point four millimetres every second, for 4.5 billion years | ½ × 0.00272 × 1² = 1.36 mm. The Moon formed about 4.46–4.51 billion years ago. | NASA; lunar sample dating |
| s3 | Flashes every 0.1 s: 5, 20, 45, 80 cm | ½gt² = 4.9, 19.6, 44.1, 78.5 cm | Arithmetic |
| s6 | B moves 20 cm per flash. | That implies 2 m/s sideways. The film uses exactly 2 m/s. | Arithmetic |
| s10 | Newton's first law: no force, no change in motion | Statement of the first law for the horizontal direction | Newton, *Principia* (1687) |
| s13–s15 | Kick a ball off a 5 m wall at 8 m/s: about 1 s to fall, 8 m out | √(2 × 5 ÷ 9.81) = 1.01 s; 8 × 1.01 = 8.1 m | Arithmetic |
| m3–m7 | A sheet on top of a book falls with it; the book pushes the air aside. | The book leads and clears the air, so the sheet has no drag. Staging: the sheet is drawn smaller than the book. | Classroom demonstration |
| m8–m9 | A bowling ball and a feather hit the floor at the same instant in the world's largest vacuum chamber, on film. | NASA Space Power Facility (Plum Brook, Ohio), filmed for BBC *Human Universe* (2014) | NASA Glenn; BBC |
| m10–m15 | Twice the pull, twice the mass: the twos cancel. | a = F ÷ m = (2mg) ÷ (2m) = g | Physics |
| m16 | About ten metres per second faster every second | g = 9.81 m/s² | Physics |
| o4 | Over 8 km the ground curves down by about 5 m. | Drop below the tangent = d² ÷ 2R = 64 × 10⁶ ÷ (2 × 6.371 × 10⁶) = 5.0 m | Arithmetic |
| o5 | In the first second of falling, anything drops about 5 m. | ½ × 9.81 = 4.9 m | Arithmetic |
| o6–o9 | Throw sideways at 8 km/s with no air: it falls 5 m while the ground curves 5 m away, which is an orbit. | √(gR) = 7.9 km/s, the circular-orbit speed at the surface without air | Newton's cannonball thought experiment (*A Treatise of the System of the World*) |
| o10–o11 | Gravity doesn't speed it up; it pulls at right angles and only turns it. | In a circular orbit, force ⟂ velocity, so no work is done and the speed stays constant. | Physics |
| o12 | The Space Station moves at nearly 8 km every second. | √(GM ÷ (R + 400 km)) = 7.67 km/s | NASA ISS facts |
| o14 | 400 km up, gravity is still about 90 % as strong. | (6371 ÷ 6771)² = 0.885. ISS altitude varies from about 370 to 460 km. | NASA |
| o15–o16 | Astronauts float because the station and everyone in it fall together; nothing pushes on their feet. | Free fall: normal force = 0 | Physics |
| n1 | The Moon moves at only about 1 km every second. | 2π × 384,400 km ÷ 27.32 d = 1.02 km/s | NASA Moon fact sheet |
| n3 | The Moon is about 60 times farther from Earth's centre than you are. | 384,400 ÷ 6,371 = 60.3 | Arithmetic |
| n4–n7 | Newton's inverse-square guess: 60 × 60 = 3,600 times weaker; 4.9 m ÷ 3,600 | 4.9 m ÷ 3,600 = 1.36 mm | Newton, *Principia*, Book III, Prop. 4 (the "Moon test") |
| n10–n13 | In 1 s the Moon moves about 1 km; a 1 km straight line ends about 1.4 mm above the curve; the same 1.4 mm. | Sagitta = d² ÷ 2r = 1.30 mm for 1.000 km, 1.36 mm for the actual 1.023 km. Both are "about 1.4". | Arithmetic |
| n17 | The real orbit is slightly oval; the Moon drifts about 4 cm further away each year. | Eccentricity 0.0549. Lunar laser ranging measures the recession at 3.8 cm per year. | NASA; Apollo laser-ranging retroreflector results |
| e5 | Fall distances 5, 20, 45 grow with the square of the time. | 5 × 1², 5 × 2², 5 × 3² (in cm at 0.1 s steps) | Arithmetic |
| e6 | That's an area under a straight line. | The distance is the area under v = gt, which is ½gt². | Physics |

## Notes

- **The transcript is reconstructed from the audio.** A few function words are uncertain (`audio/TRANSCRIPT-NOTES.md`). None of them changes a number or a claim.
- **Draft checks are archived.** The 22-minute draft (`script_long_draft.py`, not recorded) keeps its own checks in `tools/verify_math_long_draft.py`.
