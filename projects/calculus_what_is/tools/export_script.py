"""Write script.md (the recording script) from script_source.py: tags stripped, lines numbered by id, one line per
sentence group, with the act headers and a timing estimate at 140 words per minute.
Run: python3 projects/calculus_what_is/tools/export_script.py
"""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("script_source", HERE / "script_source.py")
src = importlib.util.module_from_spec(spec)
spec.loader.exec_module(src)

HEADER = """# Recording script: What Is Calculus, Really?

Read this aloud in your own voice. The line ids (h1, z2 …) match `script_source.py`, so every visual locks to your words after forced alignment.

**Before you record**
- **Pace.** Talk at your normal, calm pace, about 140 words a minute. That makes the whole read about 9½ minutes; the film adds silent beats, so it lands near 11.
- **Pauses.** Leave a breath between lines. Leave a clear pause where a line says *(pause)*: the picture needs that second to land.
- **Numbers.** Read them exactly as written ("twenty point zero two five"), and say the units every time.
- **Retakes.** Please record each act as its own file (`act1_hook.wav`, `act2_strange.wav`, …). That makes a retake cheap.
- **Format.** WAV or high-bitrate MP3 is fine. No music: the film adds its own bed under your voice.
- **Corrections.** If you change a word, keep the meaning and tell me. The captions and the alignment are rebuilt from your final text.

"""


def main():
    out = [HEADER]
    total_w = 0
    for i, (name, desc, items) in enumerate(src.ACTS, 1):
        words = sum(len(re.sub(r"\[\[[^\]]*\]\]", "", t).split()) for _, t, _, _ in items)
        secs = words / 140 * 60 + sum(it[2] for it in items)
        total_w += words
        out.append(f"## Act {i}: {name.title()} — {desc} (about {secs / 60:.1f} min)\n")
        for sid, text, pause, kind in items:
            clean = re.sub(r"\[\[[^\]]*\]\]", "", text)
            note = " *(pause)*" if kind in ("check", "payoff") and pause >= 0.6 else ""
            out.append(f"**{sid}** {clean}{note}\n")
        out.append("")
    out.append(f"---\n{total_w} words in total.\n")
    (HERE / "script.md").write_text("\n".join(out))
    print("wrote", HERE / "script.md", total_w, "words")


if __name__ == "__main__":
    main()
