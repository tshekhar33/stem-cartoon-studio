"""Narration for film 2 of the map-of-maths series: "This Fraction Fakes π to 6 Decimal Places" (Numbers).

Drafted by Claude on 6 Dec 2026 to the series brief (series/map_of_maths/SERIES-PLAN.md, film 2), after film 1 was
built and the owner asked for the next film. The hub's number-theory stop already lists the fractions, Zu Chongzhi,
Lambert and NASA's fifteen decimals in a minute, so this film goes deeper: the fraction machine is a measuring game
(measure pi with a stick, the stick with the leftover, and so on: 3, 7, 15, 1, then 292), the 292 is why 355/113 is so
good, a fraction's game always ends, the square's game never does (two, two, two: the diagonal is not a fraction of
the side), and Lambert proved pi's never ends either.

Studio's 28-day read (6 Dec 2026, CHANNEL_GROWTH_PLAYBOOK.md section 11) is applied: the comment question comes
mid-film as a guess before the proof (p1), and the last line is the pitch for film 3, with nothing after it.

The maths, checked in verify_fraction.py:
  the game on pi: 3, 7, 15, 1, 292, 1, 1, 1, 2 ...; stopping gives 3, 22/7, 333/106, 355/113 (digits right: 1, 3, 5, 7)
  355/113 is off by 0.000000267, about 1 / (113 x 113 x 292); round the Earth that is 3.40 m
  the first fraction closer than 355/113 is 52163/16604 (a bottom number over sixteen thousand)
  a fraction's game ends (Euclid): 355/113 gives 3, 7, 16 and stops
  the square's game: 1, 2, 2, 2, ...; each leftover is the same shape again

SPELL gives how the voice says names (the captions keep the spelling). Fields: (id, text, pause_before_seconds, kind).
[[tag]] marks the spoken word that triggers a visual. Tags never equal a sentence id.
"""
import re

TAIL_END_SCREEN = 12.0
FILM_TARGET = None           # natural rhythm: 3:20 (the recording ran short; stretching to 3:30 would pad dead air)

SPELL = [("Zu Chongzhi", "Zoo Chong-jur")]
SAY = dict(SPELL)
TTS_SPELL = tuple(k for k, _ in SPELL)


def spell(text):
    parts = re.split(r"(\[\[[a-z0-9_]+\]\])", text)
    for i in range(0, len(parts), 2):
        for k, v in SPELL:
            parts[i] = parts[i].replace(k, v)
    return "".join(parts)


ACTS = [
    ("HOOK", "a fraction that fakes pi (0:00)", [
        ("h1", "This [[fraction]]fraction fakes pi to six decimal places, yet no fraction can ever [[equal]]equal "
               "pi.", 0.3, "hook"),
        ("h2", "Pip's machine builds fractions that [[converge]]converge on pi, each one [[closer]]closer than the "
               "last.", 0.8, "hook"),
        ("h3", "Then it finds [[c355]]this one, seven digits right, and [[jams]]jams.", 0.6, "hook"),
        ("h4", "So why is this one so [[good]]good, and why can no fraction ever hit pi [[exactly]]exactly?", 0.8,
         "hook"),
        ("h5", "By the end you'll see the hidden [[hidden]]number that makes it so good, and a [[game]]game that "
               "never ends.", 0.6, "promise"),
        ("h6", "And watch the [[map]]map: it has turned again.", 0.5, "promise"),
    ]),
    ("GAME", "a measuring game (0:30)", [
        ("g1", "The machine plays a measuring [[measure]]game.", 2.4, "build"),
        ("g2", "Measure pi with a [[stick]]stick: it fits three times, with a little [[piece]]piece left over.", 1.1,
         "build"),
        ("g3", "Now measure the stick with that piece. It fits [[seven]]seven times, and stopping there gives "
               "twenty-two over [[stop7]]seven.", 1.1, "payoff"),
        ("g4", "Measure that piece with the next, smaller leftover: it fits [[fifteen]]fifteen times, and the "
               "fraction gets closer.", 1.1, "build"),
        ("g5", "Then just [[once]]once, and out comes [[ours]]our fraction, seven digits right.", 1.1, "payoff"),
        ("g6", "And the next piece fits [[n292]]two hundred and ninety-two times.", 1.6, "payoff"),
        ("g7", "A piece that fits two hundred and ninety-two times is [[tiny]]tiny, so stopping just before it leaves "
               "almost [[nothing]]nothing over. That's its secret.", 1.1, "payoff"),
        ("g8", "Mathematicians call this game a [[continued]]continued fraction.", 1.1, "footnote"),
    ]),
    ("CLOSE", "how close is close? (1:20)", [
        ("z1", "Zu Chongzhi found it in [[china]]China fifteen hundred years ago, and called it the close ratio.",
         2.4, "build"),
        ("z2", "How close? Build a fence around the whole [[earth]]Earth using it instead of pi, and you'd be off by "
               "less than three and a half [[metres]]metres.", 1.1, "payoff"),
        ("z3", "To beat it, the machine needs a bottom number over sixteen [[thousand]]thousand. That's the jam.", 1.6,
         "payoff"),
    ]),
    ("NEVER", "a game no fraction can win (1:50)", [
        ("p1", "So could the game ever [[end]]end, with nothing left over? Put your guess in the [[comments]]comments, "
               "then watch.", 2.4, "question"),
        ("p2", "For a real fraction, it always does: every piece is made of whole [[steps]]steps, and whole steps "
               "can't shrink forever.", 1.1, "build"),
        ("p2b", "Try it on three fifty-five over one thirteen: three, seven, [[sixteen]]sixteen, and it stops "
                "dead.", 1.1, "build"),
        ("p3", "Now play it on a [[square]]square: measure the diagonal with the side. It fits [[once2]]once.", 1.6,
         "build"),
        ("p4", "Measure the side with what's left: it fits [[twice]]twice, and the leftover makes a smaller "
               "[[copy]]copy of the very same square.", 1.1, "payoff"),
        ("p5", "So the game repeats [[forever]]forever: two, two, two. The diagonal of a square is never a fraction "
               "of its side.", 1.6, "payoff"),
        ("l1", "In seventeen sixty-one, [[lambert]]Lambert proved that pi's game never ends either.", 1.6, "payoff"),
        ("l2", "No fraction will ever equal pi. And unlike the square's twos, pi's numbers have no known "
               "[[pattern]]pattern: seven, fifteen, one, two hundred ninety-two, one, one, one, two.", 1.1, "payoff"),
    ]),
    ("NEXT", "a size or a move? (3:00)", [
        ("x1", "So pi can't be written down as a [[size]]size. Maybe it's better as a [[move]]move.", 2.4, "close"),
        ("x2", "Next week, a five-hour [[clock]]clock shows it: there, two is the square root of minus one, and pi "
               "turns out to be half a [[turn]]turn.", 1.1, "close"),
    ]),
]

ALL_ACTS = ACTS
