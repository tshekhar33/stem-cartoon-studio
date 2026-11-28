#!/usr/bin/env python3
"""Check that script_source.py speaks Studio's voice-over word for word: research/studio_voiceover.txt (as pasted;
lines starting with # are notes) is compared with the script, token by token (curly apostrophes count as straight).
Run: python3 projects/half_is_three/tools/check_script.py"""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("script_source", HERE / "script_source.py")
src = importlib.util.module_from_spec(spec)
spec.loader.exec_module(src)


def tokens(t):
    t = re.sub(r"\[\[[^\]]*\]\]", "", t).replace("’", "'")
    return t.replace("—", " — ").split()


pasted = "\n".join(l for l in (HERE / "research" / "studio_voiceover.txt").read_text().splitlines()
                   if not l.startswith("#"))
studio = tokens(pasted)
ours = tokens(" ".join(text for _, _, lines in getattr(src, "ALL_ACTS", src.ACTS) for _, text, _, _ in lines))
if studio == ours:
    print(f"PASS: script_source.py = Studio's voice-over, {len([w for w in ours if w != chr(0x2014)])} words, token for token")
else:
    for i, (a, b) in enumerate(zip(studio, ours)):
        if a != b:
            print(f"FAIL at token {i}: Studio {a!r} vs script {b!r}\n  Studio: {' '.join(studio[max(0, i - 6):i + 6])}"
                  f"\n  script: {' '.join(ours[max(0, i - 6):i + 6])}")
            break
    else:
        print(f"FAIL: lengths differ, Studio {len(studio)} vs script {len(ours)}")
    raise SystemExit(1)
