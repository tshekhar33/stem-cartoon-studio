"""Narration for film 1 of the map-of-maths series: "Walk a Circle in This City and pi Comes Out as 4" (Rules).

Drafted by Claude on 5 Dec 2026 to the series brief (series/map_of_maths/SERIES-PLAN.md, film 1), after the owner
asked for the next film. The hub film already shows the grid city in one minute, so this film goes deeper: pi depends
on the rule for distance; blocks give 4, a king's moves give 4, a city of triangle streets gives 3, and Golab proved in
1932 that every such rule gives a pi between 3 and 4; ordinary distance is the only rule that is the same in every
direction, which is why its pi is the one maths keeps finding.

The maths, checked in verify_city.py:
  blocks (taxicab): the circle is a diamond; radius 4: around 32, across 8, pi = 4
  king moves (chessboard): the circle is a square; around 32, across 8, pi = 4
  triangle streets (three directions, 60 degrees apart): the circle is a hexagon; six steps round, two across, pi = 3
  Golab (1932): every rule of this kind (a norm) gives pi between 3 and 4; 3.14159 sits just above the bottom
  only ordinary distance is the same in every direction (a diamond repeats after a quarter turn, a hexagon a sixth)

SPELL gives how the voice says names (the captions keep the spelling). Fields: (id, text, pause_before_seconds, kind).
[[tag]] marks the spoken word that triggers a visual. Tags never equal a sentence id.
"""
import re

TAIL_END_SCREEN = 12.0
FILM_TARGET = 210.0          # 3:30 (series plan); the edit's beats fill to it

SPELL = [("Gołąb", "Go-womp")]
SAY = dict(SPELL)
TTS_SPELL = tuple(k for k, _ in SPELL)


def spell(text):
    parts = re.split(r"(\[\[[a-z0-9_]+\]\])", text)
    for i in range(0, len(parts), 2):
        for k, v in SPELL:
            parts[i] = parts[i].replace(k, v)
    return "".join(parts)


ACTS = [
    ("HOOK", "pi comes out as four (0:00)", [
        ("h1", "Pip walks a perfect [[walk]]circle around a fountain, and pi comes out [[wrong]]wrong.", 0.3, "hook"),
        ("h2", "Not three point one four. It comes out as exactly [[four]]four.", 0.8, "hook"),
        ("h3", "Same definition. No [[trick]]trick, and no mistake.", 0.6, "hook"),
        ("h4", "So why [[why4]]four?", 0.8, "hook"),
        ("h5", "Because pi comes from a [[rule]]rule you never chose.", 0.6, "promise"),
        ("h6", "By the end, a [[theorem]]theorem from nineteen thirty-two will tell you every value pi can "
               "[[every]]take, and why ours is the only [[round]]round one.", 0.6, "promise"),
        ("h7", "And keep an eye on the [[map]]map: it turns a little every episode.", 0.5, "promise"),
    ]),
    ("CITY", "a circle is a rule (0:30)", [
        ("c1", "A circle is a rule: every point the same [[distance]]distance from a centre.", 2.4, "build"),
        ("c2", "But distance is a rule [[too]]too, and you chose yours without noticing.", 1.1, "build"),
        ("c3", "In this city you can only walk the [[streets]]streets, so distance is counted in blocks.", 1.1,
         "build"),
        ("c4", "Four blocks east. Or three east and one north. Or [[twotwo]]two and two. Every route of four "
               "blocks ends on the same slanted line.", 1.1, "build"),
        ("c4b", "Mark every corner exactly [[fourb]]four blocks from the fountain, and the circle comes out as a "
                "[[diamond]]diamond.", 1.1, "build"),
        ("c5", "Around it, [[around]]thirty-two blocks. Across, [[across]]eight. Thirty-two divided by eight is "
               "[[is4]]four.", 1.1, "payoff"),
        ("c6", "The famous [[staircase]]staircase trick claims your ordinary pi is four, and that's a mistake.", 1.6,
         "objection"),
        ("c7", "Here nothing is wrong: we changed the [[changed]]rule, and pi changed with it.", 1.6, "payoff"),
    ]),
    ("RULES", "every rule gives a pi between 3 and 4 (1:20)", [
        ("r1", "So change the rule again. A [[king]]king on a chessboard steps one square any way, diagonals too.",
         2.4, "build"),
        ("r2", "Everywhere a king can reach in four moves makes a [[square]]square.", 1.1, "build"),
        ("r3", "Measured the king's way, around is thirty-two, across is eight. Pi is [[four2]]four again.", 1.1,
         "payoff"),
        ("r3b", "Now slide [[slide]]smoothly from blocks to straight lines to a king's moves, and pi falls from "
                "four to three point one four one five nine, then [[climbs]]climbs back to four.", 1.6, "payoff"),
        ("r4", "Then build a city whose streets run three ways, like a [[triangle]]triangle grid. Its circles are "
               "[[hexagons]]hexagons.", 1.6, "build"),
        ("r5", "Around a hexagon, six steps. Across, two. Pi is exactly [[three]]three.", 1.1, "payoff"),
        ("r6", "In nineteen thirty-two, [[golab]]Gołąb proved that every rule like these gives a pi between three "
               "and four: never [[below]]below three, never above four.", 1.6, "payoff"),
        ("r7", "Blocks give the most. Triangle streets give the least. And ours, three point one four one five "
               "nine, sits just above the [[bottom]]bottom.", 1.6, "payoff"),
    ]),
    ("ROUND", "the only round one (2:30)", [
        ("o1", "So what makes ours special? [[turnit]]Turn the city.", 2.4, "build"),
        ("o2", "A diamond only matches itself after a [[quarter]]quarter turn. A hexagon, after a sixth.", 1.1,
         "build"),
        ("o3", "The round circle matches itself however far you [[anyturn]]turn it.", 1.1, "payoff"),
        ("o3b", "Space has no favourite [[direction]]direction, so neither does ordinary distance.", 1.6, "build"),
        ("o4", "Ordinary distance is the only rule that doesn't care which way you [[face]]face, and that's the "
               "pi that keeps turning up in waves, in wheels and in chance.", 1.1, "payoff"),
        ("o5", "The block rule is real too: robots on warehouse [[grids]]grids, and the wiring inside a chip, are "
               "measured in blocks.", 1.6, "footnote"),
    ]),
    ("NEXT", "can you write it down? (3:10)", [
        ("x1", "But even the round pi has a catch: can you ever [[write]]write it down exactly?", 2.4, "close"),
        ("x2", "Next week, the [[fraction]]fraction that fakes it to six decimal places. And tell me: what would pi "
               "be in your [[yourcity]]city?", 1.1, "close"),
    ]),
]

ALL_ACTS = ACTS
