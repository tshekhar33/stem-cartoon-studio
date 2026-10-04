# Word-level visual score

One spoken claim creates one visible obligation. Times are the planned cue times from `audio/timing.json`; the film reads cue tags, so a measured recording re-locks everything. Response starts within 0.20 s of the cue unless marked *anticipated* (visual begins up to 0.3 s early on purpose, as a camera or light move preparing the beat).

Object ids are stable layer names in the scene (`cube.top/left/right`, `slab.x/y/z`, `rod.xy/yz/xz`, `speck`, `dim.*`, `readout.*`, `lens`, `bar.*`, `calc.*`, `eq.*`, `table.*`, `graph.*`, `fac.*`, `rect.*`).

| Time | Cue / spoken trigger | Visual obligation | Object action | Exit state |
|---:|---|---|---|---|
| 0.0 | (title object on screen) | the cube is visible at frame 0 | light sweep resolves its shading | resolved cube, grid, readout lane empty |
| 0.94 | `side` "two units on each side" | the side is measured | `dim.side` bracket draws on the bottom edge, "2" pops | bracket + 2 |
| 2.95 | `vol` "Volume: eight" | volume appears as a number | `readout.volume` digit rolls 0 → 8 | V = 8 |
| 4.17 | `push` "Push its far faces out" | the three far faces visibly move | `slab.x/y/z` extrude 0 → 0.01 with overshoot, glow flare | thin glowing shells on three faces |
| 6.16 | `hund` "one hundredth" | the push is sized | `dim.nudge` "+0.01" with leader at `slab.x` | label on slab |
| 7.6 | "How much volume does that add?" | an open quantity | `readout.delta` "ΔV = ?" with breathing "?" | ΔV = ? |
| 9.3–10.4 | *silent hold* | prediction time | orbit drift, "?" breathes | — |
| 11.77 | `count` "eight point one two …" | the new volume, digit by digit | each digit lands on its spoken word (word times) | V = 8.120601 |
| 14.6 | `pt12` "point one two of that gain" | the leading part of the gain | `readout.delta` becomes 0.12 in accent beside the gain | 0.12 highlighted |
| 17.2 | `slabs3` "three thin slabs" | the three slabs, singled out | spotlight: everything else to 35%; staggered slab pulses 0.12 s apart | slabs lit |
| 19.3 | `not6` "not six" | the six-face count is rejected | x-ray flash shows the 3 hidden faces ghosted; "3" accent, "6" struck through | 3 vs ~~6~~ |
| 20.2 | `why` "derivative of x cubed … three x squared" | the promise, built from the slabs | `eq.title` tokens d/dx, x³, =, 3x² build per spoken word; slab light-trails converge into 3x² | title equation parked top-right at 55% |
| 26.0 | `two1`, `two2` "two by two" | slab face dimensions | `dim.slab_a`, `dim.slab_b` brackets draw on the slab edges with "2", "2" | brackets |
| 27.4 | `thick` "one hundredth thick" | thickness is real | `lens` iris opens at the slab edge showing 25× macro with `dim.thick` "0.01" | lens open |
| 29.0 | `four` "four times point oh one" | one slab's volume | dimension labels fly into `calc.slab` = `2 × 2 × 0.01 = 0.04` | one calculation line |
| 32.4 | `three` "three slabs" | three equal slabs | two clones fan out: `0.04 + 0.04 + 0.04` | sum row |
| 33.3 | `sum12` "point one two" | the sum | `= 0.12` lands in accent, flare | 0.12 resolved |
| 34.7–41.9 | first-person line | human beat, quiet | slow orbit, slab breathing | — |
| 47.1 | `miss` "point oh oh oh six oh one is missing" | the leftover | `bar.accounting` shows slabs 99.5% + sliver, leader to "0.000601" in a magnifier | sliver magnified |
| 51.1 | `zoom` "Zoom in on the corner" | camera falls into the corner | macro dolly ×25 to the (x,y,z) corner, 1.3 s ease-in-out | corner macro: slabs thick, rods and speck visible |
| 56.0 | `rod` "a thin rod" | one rod | `rod.xy` lights; labels 2, 0.01, 0.01; `calc.rod` = 0.0002 | one rod lit |
| 59.8 | `rods3` "three rods" | all three rods | `rod.yz`, `rod.xz` light in stagger; `= 3 × 0.0002 = 0.0006`; bar segment 2 | three rods lit |
| 64.4 | `speck` "a speck" | the speck | camera pushes ×3 to the corner; `speck` lit; `calc.speck` = 0.01³ = 0.000001; bar segment 3 | speck lit |
| 69.6 | `close` "add them up … accounted for" | the sum closes exactly | camera pulls back; three bar segments merge into 0.120601 = total; lock flash | accounting bar closed, 1.2 s silent hold |
| 76.1 | `shrink` "shrink the nudge" | the nudge decreases | `dial.nudge` log slider 0.01 → 0.001 → 0.0001; true-scale slabs thin out | table header "nudge | gain ÷ nudge" |
| 80.1 | `r1` "a hundredth: twelve point oh six oh one" | first ratio | `table.ratio` row 1; digits after "12" dim | 0.01 → 12.0601 |
| 83.5 | `r2` "a thousandth" | second ratio | row 2 | 0.001 → 12.006001 |
| 87.6 | `tenth` "shrink ten times … slabs shrink ten times" | components scale | macro inset: slab thickness /10, label ×1/10 | slab ×1/10 |
| 92.1 | `rodsh` "the rods, a hundred" | rods shrink faster | rod cross-section /100 | rod ×1/100 |
| 94.1 | `speckh` "the speck, a thousand" | speck shrinks fastest | speck /1000 | speck ×1/1000 |
| 96.3 | `twelve` "what survives is twelve" | the limit | `table.ratio` final row → 12; `3 × 2² = 12` forms from slab labels | 12 in accent |
| 104.3 | "derivative of x cubed at two" | the name for the number | `calc.deriv` "d/dx x³ at x = 2 → 12" | resolved |
| 109.6 | `obj` "a cube has six faces" | the objection | cube turns translucent; all six faces outlined; "6 faces" | x-ray cube |
| 115.9 | `six` "six faces each move half as far" | centered growth | `ghost.cube` centered; six slabs at 0.005; arrows "½ × 0.01" | six slabs |
| 123.1 | `same12` "same twelve" | same total | `6 × 2×2×0.005 = 0.12` docks beside 0.12 with equal sign | equal totals |
| 124.6 | `sx` "let the side be x" | numbers become a variable | dimension "2" glyphs roll into "x" in place; "not to scale" tag | x labels |
| 130.5 | `t1` "three x squared dx" | slabs → term | slabs peel off the cube in 3D, lie flat as three squares x × x × dx; tokens 3, x², dx lift off | `3x²dx` in the ledger |
| 137.1 | `t2` "three x dx squared" | rods → term | rods peel, line up; token `3x dx²` ghost-coloured | second term |
| 140.1 | `t3` "the speck: dx cubed" | speck → term | speck drops into a third slot; `dx³` ghost | third term |
| 142.4 | `div` "divide by dx" | each term loses one dx | fraction bar sweeps; one dx per term strikes through | `3x² + 3x dx + dx²` |
| 148.9 | `gone` "they vanish" | ghost terms dissolve | dust dissolve of `3x dx`, `dx²`; slider dx → 0 | `3x²` alone |
| 150.6 | `only` "only three x squared survives" | result is the three faces' area | slabs reassemble on the cube; `3x²` token flies into `eq.title` | title equation glows, 1.0 s hold |
| 159.1 | `plot` "plot volume against the side" | cube → graph | cube slides left; graph panel wipes in; V = x³ draws on (trim path) | axes + curve |
| 161.7 | `slope2` "at two, climbs twelve" | slope at 2 | point at (2, 8); extended tangent; triangle run 1, rise 12 | slope = 12 |
| 167.6 | `same` "same three slabs" | the link | leader from graph "12" to the cube's `3 × 4` | linked |
| 169.3 | `at3` "at three … twenty-seven" | slope follows the slabs | side slider 2 → 3; point travels; tangent rotates; slope and slab area counters both reach 27 together | 27 = 27 |
| 177.7 | `x4` "x to the fourth … count" | cube leaves the stage for boxes | graph retires; boxes `fac.1–3` "x · x · x" enter | three boxes |
| 183.6 | `three_fac` | the nudge goes to one factor | `+dx` sliver attaches to box 1, 2, 3 in turn; the other two highlight, "x²" appears | three choices |
| 191.6 | `choices` "three choices, each leaving x squared" | count | `3 × x²` | 3x² |
| 194.6 | `four_fac` "x to the fourth" | four boxes | `fac.4` enters; four choices cycle; `4x³` | 4x³ |
| 200.0 | `nfac` "any whole power n" | n boxes | boxes become "n boxes" with ellipsis; `n · xⁿ⁻¹` | general rule |
| 207–213 | honest limit | whole numbers only | small tag "whole n only"; ghost "√x, x^π" | limit stated |
| 213.9 | `rect` "two different lengths grow at once" | bridge | boxes merge into a rectangle u × v; both sides nudged du, dv; strips glow alternately | rectangle breathing through the 9 s end hold |

Coverage: every cue above has an object action; filler words carry no visual. Hook word-level: state change at least every 3 s (0.9, 2.9, 4.2, 6.2, 7.6, 11.8, 14.6, 17.2, 19.3, 20.2).
