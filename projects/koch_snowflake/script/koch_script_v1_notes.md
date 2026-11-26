# Koch snowflake film: script v1 notes and fact check

**Title (final):** This Shape Has an Infinite Perimeter but Finite Area

Why not "This Shape Has an Impossible Perimeter": the perimeter is not impossible, it is infinite (in the limit). "Infinite perimeter finite area" is also the exact phrase people search for this topic.

**Thumbnail:** `plan/koch_thumb_A_v1_2560x1440.jpg` (upload file, 0.8 MB, under YouTube's 2 MB limit), `koch_thumb_A_v1_2560x1440.png` (lossless master), `koch_thumb_feed_check_v1.png` (home feed and suggested sizes, next to the 1/x and hyperbolic photo thumbnails).

Built on your template's layout: blue studio backdrop, pinching hand with "1 cm" and a yellow arrow on the left, wooden chalkboard on an easel on the right, two-line chalk headline with one word in yellow, a drawing with a brace and a value under it. Changes from the template:

- The presenter's face and body, the TuronBank and Yoshlar Ishlari logos and the "Save" button are left out. The face and logos come from another channel's sponsored thumbnail, so they are not safe to publish on yours. Only the hand is reused.
- A tiny glowing snowflake sits in the pinch, so "1 cm" points at a real object.
- Board: "INFINITE" (yellow) / "EDGE?", a round-4 snowflake with its starting triangle dashed inside, and a brace to "∞ cm". So the story reads: 1 cm across, ∞ cm around.

**Script:** `koch_script_v1.txt`, 4,960 characters, 885 words, about 5:40 at the usual pace. Your hook is kept word for word; only the "- the perimeter? - the area? - or both?" list was turned into three spoken questions.

## Every claim, checked

Checked by building the actual polygon in code (`projects/koch_snowflake/analysis/verify_math.py`, rounds 0 to 7): perimeter and area from the polygon match the formulas to 9 decimals.

| Script says | Check |
|---|---|
| One piece becomes four, each a third as long, so the border is multiplied by four thirds each round | Perimeter = 3s·(4/3)^n, matches the polygon every round |
| 1 cm triangle: border starts at 3 cm, about 53 cm after 10 rounds | 3·(4/3)^10 = 53.27 cm |
| More than a kilometre after 37 rounds | 1.259 km at round 37 (0.944 km at round 36) |
| Wraps around the Earth after 74 rounds | 52,790 km at round 74 vs 40,075 km equator (39,600 km at round 73) |
| Finished snowflake fits between two fingers | Built on a 1 cm triangle it is 1.00 cm across the flats and 1.15 cm tip to tip |
| By round 20 each edge is smaller than an atom | 1/3^20 cm = 0.0029 nm; the smallest atoms are about 0.06 nm across |
| Corners plus first spike tips make a hexagon that contains every later spike | Regular hexagon, all 6 points at the circumradius; round-6 polygon tested inside it |
| Hexagon is exactly twice the triangle; each cap is a third of the triangle | Cap area = √3 s²/12 = A₀/3; hexagon = 2A₀ |
| Round one adds three triangles of one ninth each, one third in total | 3 · A₀/9 = A₀/3 |
| Round two: twelve edges, twelve triangles, each one ninth of a round-one triangle, so four ninths of the last round | 12 · A₀/81 = 4A₀/27 = (4/9)·(A₀/3) |
| One third, four twenty-sevenths, sixteen two hundred forty-thirds | 1/3, 4/27, 16/243 (ratio 4/9 each time) |
| They add to exactly three fifths; snowflake = 1.6 triangles; fills 80% of the hexagon | (1/3)/(1 − 4/9) = 3/5; 8/5 = 1.6; 1.6/2 = 0.8 |
| Over 96% of the final area after three rounds | 1.5473/1.6 = 96.7% |
| The area never stops growing but never passes 1.6 | Each round adds a positive amount; partial sums are 1.6 minus a positive remainder |
| Length scales by a third, area by a ninth | Similar figures: area scales with the square of the length ratio |
| Walking half the remaining way: infinitely many steps, total one | 1/2 + 1/4 + 1/8 + … = 1 |
| "Fractal" coined by Mandelbrot in 1975 | Les objets fractals, 1975 |
| Dimension about 1.26, between a line and a surface | log 4 / log 3 = 1.2619 |
| A coastline measured with a shorter ruler comes out longer | Richardson's measurements, made famous by Mandelbrot's 1967 coastline paper |
| Koch published the curve in 1904 | His 1904 paper describes the open curve. The closed snowflake is **not** in his 1904 or 1906 papers, so the script says "its edge is a curve Koch published in 1904", not "Koch described the snowflake in 1904". Sources: [Wikipedia, Koch snowflake](https://en.wikipedia.org/wiki/Koch_snowflake); [Demichel, "Who invented von Koch's snowflake curve?"](https://ar5iv.labs.arxiv.org/html/2308.15093) |

## Wording I avoided on purpose

- "Impossible perimeter": it is infinite, not impossible.
- "The area stops growing": it keeps growing every round, it just never passes 1.6. Your hook says the area "should also keep growing forever". That part is actually true, so the script settles it later with "The area never actually stops growing…".
- "Koch drew the snowflake in 1904": the snowflake shape is not in his papers (see above).
- "A coastline is infinitely long": real coastlines run out of wiggles. The script only says the measured length grows as the ruler shrinks.
- "Most people would say…" is your hook's wording. It is a framing line, not a statistic, so I left it as it is.
