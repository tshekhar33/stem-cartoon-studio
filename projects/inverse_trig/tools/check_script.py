#!/usr/bin/env python3
"""Check that script_source.py speaks Studio's voice-over word for word: research/studio_voiceover.txt (as pasted,
LaTeX) is turned into the on-screen notation and compared with the script, token by token.
Run: python3 projects/inverse_trig/tools/check_script.py"""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("script_source", HERE / "script_source.py")
src = importlib.util.module_from_spec(spec)
spec.loader.exec_module(src)

LATEX = [(r"\$\\sin\^\{-1\} x \+ \\cos\^\{-1\} x\$", "sin⁻¹ x + cos⁻¹ x"),
         (r"\$\\sin\^\{-1\}\(\\sin x\)\$", "sin⁻¹(sin x)"),
         (r"\\sin\^\{-1\}", "sin⁻¹"), (r"\\tan\^\{-1\}", "tan⁻¹"), (r"\\cos\^\{-1\}", "cos⁻¹"),
         (r"1/\\sqrt\{1 - x\^2\}", "1/√(1 − x²)"), (r"x\^2", "x²"), (r"\\sin", "sin"),
         (r"\\dots\^\\circ", "…°"), (r"\^\\circ", "°"), (r"3\\pi", "3π"), (r"\\pi", "π"),
         (r"(?<=\$)-(?=\d)", "−"), (r" - ", " − "), (r"\$", "")]


def from_latex(t):
    for a, b in LATEX:
        t = re.sub(a, b, t)
    return t


def tokens(t):
    t = re.sub(r"\[\[[^\]]*\]\]", "", t)
    return t.replace("—", " — ").split()


studio = tokens(from_latex((HERE / "research" / "studio_voiceover.txt").read_text()))
ours = tokens(" ".join(text for _, _, lines in src.ACTS for _, text, _, _ in lines))
if studio == ours:
    print(f"PASS: script_source.py = Studio's voice-over, {len([w for w in ours if w != '—'])} words, token for token")
else:
    for i, (a, b) in enumerate(zip(studio, ours)):
        if a != b:
            print(f"FAIL at token {i}: Studio {a!r} vs script {b!r}\n  Studio: {' '.join(studio[max(0, i - 6):i + 6])}"
                  f"\n  script: {' '.join(ours[max(0, i - 6):i + 6])}")
            break
    else:
        print(f"FAIL: lengths differ, Studio {len(studio)} vs script {len(ours)}")
    raise SystemExit(1)
