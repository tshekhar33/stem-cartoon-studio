#!/usr/bin/env python3
"""Check every claim the voice makes and every number the screen will show for "1/2 = 3 (And It's Not A Trick)".
Clock arithmetic on an n-hour clock is arithmetic mod n. NOTE lines mark voice lines that are loose or wrong as
worded; research/STUDIO-AI-REVIEW.md gives the smallest fix for each, for the owner to decide.
Run: python3 projects/half_is_three/tools/verify_math.py"""
from math import gcd

checks, notes = [], []


def check(name, ok):
    checks.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}")


def note(sid, text):
    notes.append(sid)
    print(f"NOTE {sid:4s} {text}")


def inv(a, n):
    """the partner of a on an n-hour clock (a * x = 1), or None"""
    s = [x for x in range(n) if (a * x) % n == 1 % n]
    return s[0] if len(s) == 1 else (None if not s else s)


# ---- the hook
check("h1: 1 / 2 = 0.5 in ordinary arithmetic", 1 / 2 == 0.5)
check("h2/screen: on a 5-hour dial the reading for 1/2 is 3 (the only x with 2x = 1)", inv(2, 5) == 3)
note("h2", "'half balances exactly with three whole units': a metaphor; the screen shows a 5-mark dial reading 3, "
           "not a two-pan balance (3 does not weigh the same as 0.5)")
note("h5", "'doesn't make things smaller': a clock has no 'smaller'; the hook's tease, resolved by p1")

# ---- chapter 1
check("k2: 10 + 5 = 15, which a 12-hour clock shows as 3", (10 + 5) % 12 == 3)
check("k4: the 5-hour dial has the positions 0, 1, 2, 3, 4", list(range(5)) == [0, 1, 2, 3, 4])
check("k5/k6: 3 steps then 3 more = 6 steps, which lands on 1", (3 + 3) == 6 and 6 % 5 == 1)
check("k7: two groups of three land on 1", (2 * 3) % 5 == 1)
check("k8/k9: 2 x 3 = 6 = 1 on the dial", (2 * 3) % 5 == 1)
note("k10", "'return back to your starting point': multiplying 2 by 3 lands on 1 (the number that changes nothing "
            "when you multiply), not on the dial's start, 0; the screen says 'back to 1'")
note("k3", "'everyday' is spelled as one word in Studio's text; spoken the same, captions show 'every day'")

# ---- chapter 2
check("d1: a / b is the number x with x * b = a (1 / 2 = 0.5 because 0.5 x 2 = 1)", 0.5 * 2 == 1)
note("d2", "'half of something ... what times two equals one': that is half of one; the screen says 'half of 1'")
check("d4-d6: the dial has only whole positions 0-4; 0.5 is not one of them", 0.5 not in range(5))
check("d7-d9: the whole number x with 2x = 1 on the dial is 3 (6 wraps to 1)", inv(2, 5) == 3 and 6 - 5 == 1)
check("d11/d12: so 1 / 2 = 3 on a 5-hour clock, and 3 x 2 = 1 checks it", inv(2, 5) == 3 and (3 * 2) % 5 == 1)
note("d12", "'Half is literally three' (a banned filler word; the owner may keep it); true on the 5-hour dial only")
check("screen: Pip hopping by 2 from 0 visits 2, 4, 1 (three hops reach 1)",
      [(2 * k) % 5 for k in (1, 2, 3)] == [2, 4, 1])

# ---- chapter 3
six = [(2 * k) % 6 for k in (1, 2, 3, 4, 5, 6)]
check("s3: 2 x 1..6 on a 6-hour clock = two, four, zero, two, four, zero", six == [2, 4, 0, 2, 4, 0])
check("s4/s5/s8: no x on the 6-hour clock has 2x = 1 (half does not exist)", inv(2, 6) is None)
check("s7: 3 is not half on the 6-hour clock (2 x 3 = 0)", (2 * 3) % 6 == 0)
check("screen: Pip hopping by 2 on the 6-dial cycles 2, 4, 0 for ever", [(2 * k) % 6 for k in range(1, 10)]
      == [2, 4, 0] * 3)
note("s6/s9", "'division completely breaks', 'Division is physically impossible here': only division by 2, 3 and 4 "
              "breaks; 1 and 5 still have partners (5 x 5 = 25 = 1); the screen says '÷ 2: impossible'")
check("s6 note: on the 6-hour clock 1 and 5 have partners, 2, 3, 4 do not",
      [a for a in range(1, 6) if inv(a, 6) is not None] == [1, 5])

# ---- the climax
check("p2: dividing by b means multiplying by b's partner (on 5: 1/2 = 1 x 3 = 3)", (1 * inv(2, 5)) % 5 == 3)
odd_composite = [n for n in range(3, 40) if n % 2 and any(n % p == 0 for p in range(2, n))]
check("p3 counterexample: on a 9-hour clock half exists (2 x 5 = 10 = 1)", inv(2, 9) == 5 and 9 in odd_composite)
note("p3", "WRONG as worded: 'that partner only exists when the clock size is a prime number'. Half exists on every "
           "odd clock (9: 1/2 = 5). What needs a prime is a partner for EVERY number: fix 'that partner exists for "
           "every number only when the clock size is a prime number'")
check("p3 as fixed: every nonzero number has a partner exactly when n is prime (n = 2..60)",
      all((all(gcd(a, n) == 1 for a in range(1, n))) == all(n % p for p in range(2, n)) for n in range(2, 61)))
check("p3 fixed, the general rule: a has a partner on an n-hour clock exactly when gcd(a, n) = 1 (n = 2..40)",
      all((inv(a, n) is not None) == (gcd(a, n) == 1) for n in range(2, 41) for a in range(1, n)))
check("screen: half on the prime dials 3, 5, 7 is 2, 3, 4", [inv(2, n) for n in (3, 5, 7)] == [2, 3, 4])
check("screen: no half on the dials 4, 6, 8", all(inv(2, n) is None for n in (4, 6, 8)))
check("screen: the numbers with no partner on 4, 6, 8 are {2}, {2, 3, 4}, {2, 4, 6}",
      [[a for a in range(1, n) if inv(a, n) is None] for n in (4, 6, 8)] == [[2], [2, 3, 4], [2, 4, 6]])
check("p4: on a prime clock (5) every fraction a / b with b != 0 is one whole position",
      all(sum(1 for x in range(5) if (x * b) % 5 == a) == 1 for a in range(5) for b in range(1, 5)))
note("p4", "'primes turn fractions into integers': on a prime clock every fraction with a nonzero bottom is a whole "
           "position; 'integers' is loose (they are clock positions)")

# ---- the next video
check("x3: on a 5-hour clock -1 = 4, and exactly two positions square to it: 2 and 3",
      (-1) % 5 == 4 and [x for x in range(5) if (x * x) % 5 == 4] == [2, 3])
note("x3", "'two perfectly real square roots': 'real' has a technical meaning (real numbers); they are whole positions "
           "on the dial. The screen must not reveal 2 and 3: the next video's open problem")

n_ok = sum(ok for _, ok in checks)
print(f"\n{n_ok} / {len(checks)} computed checks pass; {len(notes)} NOTE lines")
raise SystemExit(0 if n_ok == len(checks) else 1)
