# Fact check: The Moon Is Falling

`tools/verify_math.py` recomputes every spoken number (51 of 51 pass). The table below gives the source or reasoning for the claims that are not plain arithmetic. Constants used: g = 9.81 m/s², Moon surface gravity 1.62 m/s², Earth radius 6,371 km, Earth–Moon distance 384,400 km, sidereal month 27.32 days, GM = 3.986 × 10¹⁴ m³/s².

| Id | Claim as spoken | Check | Source |
|---|---|---|---|
| h1–h5, f7 | A sheet laid flat on top of a book falls with it; dropped side by side, it drifts. | The book leads and clears the air, so the sheet has no drag to resist. Staging note: the sheet must be **smaller than the cover**, or its edges flutter. | Classic classroom demonstration; physics reasoning |
| h6–h7, z19 | The Moon falls about 1.4 mm toward Earth every second. | Orbital acceleration v²/r = 0.00272 m/s². In 1 s, ½at² = 1.36 mm, which rounds to 1.4. | NASA Moon fact sheet (distance, period) |
| h7 | The Moon has been falling for 4.5 billion years. | The Moon formed about 4.46–4.51 billion years ago. | Lunar sample dating (NASA) |
| a5 | Earth carries you around the Sun at about 30 km/s. | 2π × 1 AU ÷ 1 year = 29.8 km/s | NASA Earth fact sheet |
| f1 | g ≈ 9.8 m/s² near the ground | Standard gravity is 9.80665 m/s²; local values range from 9.78 to 9.83. | CGPM 1901; NIST |
| f4–f5 | A 10 m dive takes 1.4 s, enters at 14 m/s (50 km/h). | √(2 × 10 ÷ 9.81) = 1.43 s; 9.81 × 1.43 = 14.0 m/s = 50.4 km/h. Air drag ignored, which is fine for a diver over 10 m. | Arithmetic |
| f8 | A bowling ball and a feather fall together in the largest vacuum chamber on Earth. | NASA's Space Power Facility (Plum Brook, Ohio), filmed for BBC *Human Universe* (2014) | NASA Glenn; BBC |
| f10–f12 | A ball tossed up at 15 m/s stops after about 1.5 s; at the top its velocity is 0 and its acceleration is still g. | 15 ÷ 9.81 = 1.53 s | Arithmetic |
| p4–p5 | A ball rolled off a table and a ball dropped from the same height land together; the rolled ball covers equal horizontal distances between flashes. | Independence of horizontal and vertical motion (no drag). Classic multi-flash photograph. | PSSC Physics (1960) strobe photograph; arithmetic |
| p6–p7 | A ball kicked horizontally off a 5 m wall at 8 m/s falls for about 1 s and lands 8 m out. | √(2 × 5 ÷ 9.81) = 1.01 s; 8 × 1.01 = 8.1 m | Arithmetic |
| c3 | A ball on a string, let go, flies off along the tangent, not outward. | Newton I: no force acts after release. | Physics |
| c9 | Water leaves a spin drum because nothing holds it in, not because it is flung out. | The drum wall supplies the centripetal force to the clothes; the water passes through the holes and keeps going along the tangent. | Physics |
| r1–r2 | A plane cruising at 900 km/h; an attendant walking at 4 km/h moves at 904 km/h relative to the ground. | Typical airliner cruise speed is 850–930 km/h. Galilean addition applies (v ≪ c). | Arithmetic |
| i6 | Voyager 1 has had no engine pushing it forward for more than 40 years and moves away from the Sun at about 17 km/s. | Its trajectory-correction thrusters were last fired on 8 November 1980, and only fired again in 2017 for attitude, not propulsion. Speed about 17.0 km/s. | NASA JPL Voyager mission status; NASA, Dec 2017 |
| i9 | The tablecloth trick works because the pull is too brief. | Friction acts for only a few milliseconds, so it transfers too little momentum to move the dishes. | Physics |
| m13 | An 80 kg astronaut weighs about 785 N on Earth and about 130 N on the Moon. | 80 × 9.81 = 784.8 N; 80 × 1.62 = 129.6 N | NASA Moon fact sheet |
| m14 | On the Moon you could lift a fridge, but kicking one would hurt as much. | A 100 kg fridge weighs 162 N on the Moon (like lifting 16.5 kg on Earth). Its mass, and so its inertia, is unchanged. | Physics |
| n4–n5 | On a bathroom scale, a quick squat makes the reading dip, then jump above your weight; in the air it reads 0. | N = m(g + a): starting the squat a < 0, so N < mg; stopping it a > 0, so N > mg; airborne N = 0. | Physics |
| n9 | Sliding friction is weaker than the strongest static friction. | μk < μs for most material pairs, for example rubber on dry concrete about 0.7 vs 0.9. | Engineering tables |
| n13 | Anti-lock brakes: a rolling tyre uses static friction. You usually stop sooner, and you can still steer. | True on paved roads. ABS can lengthen stops on loose gravel or fresh snow, hence "usually". | NHTSA ABS research |
| z1 | A raindrop falling 2 km with no air would land at about 200 m/s (700 km/h). | √(2 × 9.81 × 2000) = 198 m/s = 713 km/h | Arithmetic |
| z2 | Real raindrops land at about 9 m/s. | Large drops (about 5 mm) reach 9.1–9.2 m/s; small drops are slower. | Gunn & Kinzer (1949) |
| z4 | A belly-down skydiver tops out at about 200 km/h; under a parachute, a few metres per second. | Belly-to-earth terminal speed is about 195 km/h (54 m/s). Canopy descent is about 4–6 m/s. | US Parachute Association; physics |
| z6 | The ISS orbits about 400 km up, where gravity is about 90 % of surface gravity. | (6371 ÷ 6771)² = 0.885. Altitude varies between about 370 and 460 km. | NASA ISS facts |
| z11 | Orbital speed at the station's height is nearly 28,000 km/h. | √(GM ÷ r) = 7.67 km/s = 27,600 km/h | Arithmetic |
| z13–z18 | Newton's Moon test: about 60 Earth radii, so 3,600 times weaker; 4.9 m per minute; v²/r gives the same 0.0027 m/s². | 384,400 ÷ 6,371 = 60.3. g ÷ 3600 = 0.002725 m/s². v = 1.023 km/s, so v²/r = 0.002724 m/s². Newton gives 15 1/12 Paris feet per minute (= 4.90 m). | Newton, *Principia*, Book III, Prop. 4 (1687) |
| z20 | In 1 s the Moon moves 1 km sideways and its path bends down by the same 1.4 mm. | Sagitta d² ÷ 2r = 1023² ÷ (2 × 3.844 × 10⁸) = 1.36 mm, consistent with ½at². | Arithmetic |

## Wording choices

- **"Everything falls with the same acceleration … with air out of the way."** Always qualified by the absence of air.
- **"Gravity is doing the centripetal job."** We avoid "centrifugal force" as a real force. It is named only as a fictitious force in a rotating frame (c10, r8).
- **"Newton's boldest guess"** for universal gravitation. We avoid the apple story as history; only its physics is used.
- **"Weight"** means the gravitational force mg throughout. Apparent weight (the normal force) is named as such in z8.
