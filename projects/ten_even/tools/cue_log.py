"""List every narration-locked cue in the scenes, in film order.

    ~/.venv-manim/bin/python tools/cue_log.py > analysis/cue_log_v1.tsv

One row per `self.go`, `self.at` or `self.snap` whose time is a phrase lookup: the resolved
film time, chapter, phrase, kind (cue = animation starts on the phrase, hold-to = the chapter
waits for it, swap = an instant change) and the first line of the operation as written.
"""
import pathlib
import re
import sys

SRC = pathlib.Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(SRC))
from chapter import BOUNDS  # noqa: E402
from timeline import w as lookup  # noqa: E402

CUE = re.compile(r'w\("([^"]+)"(?:,\s*after=([\d.]+))?\)')


def main():
    rows = []
    for f in ("scenes_a.py", "scenes_b.py", "scenes_c.py"):
        chapter = None
        for line in (SRC / f).read_text().splitlines():
            m = re.match(r"class (S\d\d\w+)\((?:Chapter|Film|TT)\)", line)
            if m:
                chapter = m.group(1)
                continue
            kinds = [k for k, s in (("cue", "self.go("), ("hold-to", "self.at("), ("swap", "self.snap(")) if s in line]
            m = CUE.search(line)
            if chapter is None or not kinds or not m:
                continue
            phrase, after = m.group(1), m.group(2)
            t = lookup(phrase, float(after) if after else BOUNDS[chapter][0] - 0.3)
            op = re.sub(r"\s+", " ", line.split(m.group(0), 1)[1]).strip().lstrip(",").strip()
            rows.append((t, chapter, phrase, kinds[0], op))
    print("time_s\tchapter\tphrase\tkind\toperation")
    for t, c, p, k, op in sorted(rows):
        print(f"{t:.2f}\t{c}\t{p}\t{k}\t{op}")


if __name__ == "__main__":
    main()
