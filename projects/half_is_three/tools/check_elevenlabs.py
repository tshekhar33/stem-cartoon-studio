"""Check that audio/ELEVENLABS-SCRIPT.md speaks exactly the words of script_source.py (tags and punctuation aside),
and that every block fits Eleven v3's 3,000-character limit.
Run: python3 projects/calculus_what_is/tools/check_elevenlabs.py
"""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("script_source", HERE / "script_source.py")
src = importlib.util.module_from_spec(spec)
spec.loader.exec_module(src)
ALL = getattr(src, "ALL_ACTS", src.ACTS)


def words(text):
    text = re.sub(r"\[\[[^\]]*\]\]", "", text)          # visual cue tags in script_source
    text = re.sub(r"\[[^\]]*\]", " ", text)              # ElevenLabs audio tags
    text = re.sub(r"<[^>]*>", " ", text)                 # break tags (v2 variant)
    return [w.lower() for w in re.findall(r"[A-Za-z0-9'\u00c0-\u017f]+", text)]


md = (HERE / "audio" / "ELEVENLABS-SCRIPT.md").read_text()
blocks = re.findall(r"```\n(.*?)```", md, flags=re.S)
ok = True
if len(blocks) != len(ALL):
    print(f"FAIL: {len(blocks)} blocks, {len(ALL)} acts")
    ok = False
def spelled(t):
    for k in getattr(src, "TTS_SPELL", ()):
        t = t.replace(k, src.SAY[k])
    return t


for (name, _, items), block in zip(ALL, blocks):
    want = words(spelled(" ".join(t for _, t, _, _ in items)))
    got = words(block)
    n = len(block)
    same = want == got
    ok &= same and n <= 3000
    print(f"{'PASS' if same and n <= 3000 else 'FAIL'} {name:10s} {len(got):4d} words  {n:5d} chars")
    if not same:
        for i, (a, b) in enumerate(zip(want, got)):
            if a != b:
                print(f"   first difference at word {i}: script '{a}' vs ElevenLabs '{b}'")
                break
        else:
            print(f"   length differs: script {len(want)}, ElevenLabs {len(got)}")
raise SystemExit(0 if ok else 1)
