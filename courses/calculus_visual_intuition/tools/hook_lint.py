#!/usr/bin/env python3
"""Flag the opening of a long video against LONGFORM_RULES.md (the adopt/ban list).

This is a heuristic flagger, not a retention predictor. Its word lists were seeded from the five transcripts in
data/transcripts/ (two failures, one moderate, two successes, as labelled by the channel owner), so agreement on
those five is in-sample and proves nothing about a new video. It will miss new phrasings of below-floor content and
cannot judge whether a question has an obvious answer. The manual 30-second test in LONGFORM_RULES.md stays the
gate; this tool only makes the common failures impossible to miss.

Checks (rule ids refer to LONGFORM_RULES.md):
  A1  first sentence names an above-floor object or states a tension          WARN if not
  A2  an above-floor object (Tier 1 or 2), or a why-question, by 0:15        WARN by 0:30, FAIL after
  A3  an explicit promise ("by the end ...") by 0:45                          WARN if not (check the thesis by hand)
  B1  below-floor (Tier 0) content in the first 60 s                          FAIL if the video opens on it for more
                                                                              than 5 s or it fills more than 20 s;
                                                                              WARN above 10 s
  B2  topic agenda in the first 30 s ("we can build", "we'll learn")        FAIL; a greeting is a WARN; an agenda
                                                                              line that asks a why-question counts
                                                                              as a promise (MEDIAN_TEARDOWN.md)
  B3  "let's start smaller / with the basics / a quick refresher"             FAIL in the first 60 s, WARN later
  B6  three or more definition sentences in a row in the first 90 s           WARN
  B8  talk-down words (easy, simple, obviously, basic, trivial ...)           FAIL in the first 60 s, INFO later
  B9  basic-sounding chapter titles ("What is ...", "basics")                 WARN
  B5  above-floor terms first heard in the last 20 % of the runtime           INFO (payoff, or a buried hook?)

Inputs (format is detected):
  - a YouTube transcript export (.txt), either "0:00" lines followed by caption text, or "0:000 secondsText";
    lines starting with "# " are metadata (title, outcome, owner_note)
  - a pipeline timing file (timing.json / timing.forced.json: sentences with start, text and word times)
  - a project script_source.py (ACTS list); times are estimated at --wpm plus the scripted pauses
  - a plain-text script (.txt/.md without timestamps); times estimated at --wpm

Usage:
  python3 hook_lint.py FILE [FILE ...] [--wpm 140]
  python3 hook_lint.py --calibrate            # the five labelled transcripts, compared with their outcomes
"""
import ast
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIXTURES = HERE.parent / "data" / "transcripts"

# Tier 1 (rules the audience memorised) and Tier 2 (the payload). Naming one of these is what A1/A2 look for.
ADVANCED = [
    r"\bintegra(?:l|ls|te|tes|ted|ting|tion)\b", r"\bderivatives?\b", r"\bdifferentiat\w*", r"\bcalculus\b",
    r"\bin the limit\b|\blimits?\b(?= as| of)|\blimits\b", r"\blog(?:arithms?)?\b", r"\bln\b", r"\bexponentials?\b", r"\beuler", r"\bpower rule",
    r"\bchain rule", r"\bproduct rule", r"\btangent", r"\bdivergence\b", r"\bgradient\b", r"\bcurl\b", r"\bflux\b",
    r"\btheorem", r"\bvectors?\b", r"\bmatri(?:x|ces)\b", r"\bdeterminants?\b", r"\beigen\w*", r"\bspan\b",
    r"\bbasis\b", r"\blinear algebra", r"\bcomplex numbers?", r"\bimaginary\b", r"\bsine\b", r"\bcosine\b",
    r"\bradians?\b", r"\bseries\b", r"\btaylor\b", r"\bconverg\w*", r"\borbits?\b",
    r"\bgravity\b", r"\bgravitation\w*", r"\binverse[- ]square", r"\bacceleration\b", r"\bmomentum\b",
    r"\bfourier\b", r"\bprobabilit\w*", r"1/x", r"\b[xn][²³⁴⁵⁶⁷⁸⁹ⁿ⁻]", r"\bf of x\b", r"\bf\(x\)", r"\bd[xt]\b",
]
TENSION = [
    r"\bexcept\b", r"\bcannot\b", r"\bcan'?t\b", r"\bnever\b", r"\bnot really\b", r"\bisn'?t\b", r"\bdoesn'?t\b",
    r"\bbreaks?\b", r"\bbroke\b", r"\bfails?\b", r"\bimpossible\b", r"\byet\b", r"\bparadox", r"\bwrong\b",
    r"\bstop\b", r"\bmystery\b", r"\bwhy\b", r"\bcontradict\w*", r"\binfinit(?:e|y|ely)\b",
]
PROMISE = [
    r"\bby the end\b", r"\byou(?:'ll| will) (?:see|find|use|know|be able|work out|understand)\b",
    r"\bwe(?:'ll| will) (?:find|prove|see|work out|answer)\b", r"\bthis video (?:will )?(?:explain|answer|show)\b",
]
AGENDA = [  # topic agendas only: a list of things to learn, not a question to answer
    r"\bwe can build\b", r"\bwe(?:'ll| will) (?:cover|learn|explore|look at|discuss|talk about)\b",
    r"\b(?:today|in this video),? we(?:'re going to|'ll| will| are going to) (?:learn|cover|explore|look at|discuss|talk about)\b",
    r"\bwe(?:'re| are) going to (?:learn|cover|explore|look at|discuss|talk about)\b", r"\blet'?s learn\b",
    r"\bthis video (?:covers|is about)\b",
]
GREETING = [r"\bhello\b", r"\bwelcome\b", r"\bhi (?:everyone|friends|all)\b"]
WHY_QUESTION = re.compile(r"\bwhy\b|\?", re.I)
START_SMALLER = [
    r"\blet'?s start (?:smaller|small|simple|simpler|with (?:the )?basics?|from (?:the )?basics?)\b",
    r"\bstart(?:ing)? with the basics\b", r"\brefresher\b", r"\bbefore we (?:begin|start|get to|dive)\b",
    r"\bfirst,? let'?s (?:recall|review|remember|revise)\b", r"\blet'?s (?:recall|review|revise)\b",
    r"\bback to basics\b",
]
TALK_DOWN = [
    r"\beasy\b", r"\beasily\b", r"\bsimple\b", r"\bsimply\b", r"\bobvious(?:ly)?\b", r"\bbasic\b",
    r"\btrivial(?:ly)?\b", r"\beven a child\b", r"\beveryone knows\b", r"\bof course\b",
]
SIGN_OFF = re.compile(r"complex, simple|neutron (?:and|&) numbers", re.I)
# Voicing the viewer's belief before breaking it ("That feels obvious.") is a hook device, not talk-down.
VOICED_BELIEF = re.compile(r"\b(?:feels?|seems?|looks?|sounds?)(?: like)?(?: \w+)? (?:obvious|simple|easy)\b", re.I)
# Tier 0: below the floor (a Class-10 pass student can already do it). Seeded from the two failed openings.
TIER0_MARKERS = [
    r"pythagor", r"square root of \w+ squared plus", r"\bdistance travel", r"\bdistance (?:and|vs\.?|versus) displacement",
    r"\brise (?:over|to) run\b", r"\bslope compares\b", r"\brate (?:multiplied by|times) time\b",
    r"\bspeed (?:is|equals) distance\b", r"\bwe write it \w+ to the power\b", r"\b(?:two|2),? times (?:two|2)\b",
    r"\bnet (?:half|one|two|zero)\b", r"\bhalf plus half\b", r"\bunits? (?:enters?|leaves?|must be added)\b",
]
NUMBER_WORDS = (r"zero|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|"
                r"seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundreds?|half|"
                r"halves|quarter")
NUM_TOKEN = re.compile(rf"(?<![\w^])\d+(?:[.,/]\d+)*(?![\w²³])|\b(?:{NUMBER_WORDS})(?:-(?:{NUMBER_WORDS}))?\b", re.I)
VARIABLE = re.compile(r"(?<![\w'’])(?![aAI](?![\w'’]))[A-Za-z](?![\w'’])|[²³⁴⁵⁶⁷⁸⁹⁰¹⁻ⁿ]")
BIG = re.compile(r"\b(?:thousand|million|billion)\b", re.I)
OPERATOR = re.compile(r"\b(?:plus|minus|times|divided by|multiplied by|over)\b|[+×÷=]", re.I)
DEFINITION = re.compile(r"\b(?:is called|are called|is defined|means\b|tells (?:you|us|the|it)|represents?\b|"
                        r"is the (?:\w+ )?(?:vector|number|rate|function|slope|area)\b)", re.I)
BASIC_CHAPTER = re.compile(r"^\s*(?:chapter \d+:\s*)?what is\b|\bbasics\b|\bintroduction\b|\boverview\b|\bdefinitions?\b", re.I)

LEVELS = ["PASS", "INFO", "WARN", "FAIL"]


def any_re(pats, text):
    for p in pats:
        m = re.search(p, text, re.I)
        if m:
            return m.group(0)
    return None


def mmss(t):
    return f"{int(t // 60)}:{int(t % 60):02d}"


# ---------------------------------------------------------------- parsing into (time, word) tokens

TS_ONLY = re.compile(r"^\s*(\d+):(\d{2})\s*$")
TS_INLINE = re.compile(r"^(\d+):(\d{2})(\d+ (?:hour|minute|second)s?(?:, \d+ (?:minute|second)s?)*)(.*)$")


def parse_youtube(lines):
    """Return (meta, chapters, chunks) where chunks are (t, text)."""
    meta, chapters, chunks = {}, [], []
    inline = any(TS_INLINE.match(l) for l in lines)
    expecting_text = False
    for raw in lines:
        line = raw.rstrip("\n")
        if line.startswith("# ") and ":" in line:
            k, v = line[2:].split(":", 1)
            meta[k.strip()] = v.strip()
            continue
        if not line.strip():
            continue
        if inline:
            m = TS_INLINE.match(line)
            if m:
                chunks.append((int(m.group(1)) * 60 + int(m.group(2)), m.group(4).strip()))
            else:
                chapters.append(((chunks[-1][0] if chunks else 0.0), line.strip()))
            continue
        m = TS_ONLY.match(line)
        if m:
            chunks.append([int(m.group(1)) * 60 + int(m.group(2)), ""])
            expecting_text = True
        elif expecting_text:
            chunks[-1][1] = line.strip()
            expecting_text = False
        else:
            chapters.append(((chunks[-1][0] if chunks else 0.0), line.strip()))
    chunks = [(t, s) for t, s in chunks if s]
    tokens = []
    for i, (t, s) in enumerate(chunks):
        ws = s.split()
        t1 = chunks[i + 1][0] if i + 1 < len(chunks) else t + 0.42 * len(ws)
        if t1 <= t:  # equal stamps: give the chunk a nominal spoken length
            t1 = t + 0.42 * len(ws)
        for j, w in enumerate(ws):
            tokens.append((t + (t1 - t) * j / len(ws), w))
    return meta, chapters, tokens


def parse_timing_json(path):
    d = json.loads(Path(path).read_text())
    tokens = []
    for s in d["sentences"]:
        ws = s.get("words") or []
        if ws:
            tokens += [(w["t0"], w["w"]) for w in ws]
        else:
            words = s["text"].split()
            dur = max(s["end"] - s["start"], 0.1)
            tokens += [(s["start"] + dur * j / len(words), w) for j, w in enumerate(words)]
    return {}, [], tokens


def estimate(sentences, wpm):
    """sentences: list of (pause_before, text). Spoken times are estimated at wpm."""
    tokens, t, step = [], 0.0, 60.0 / wpm
    for pause, text in sentences:
        t += pause
        for w in text.split():
            tokens.append((t, w))
            t += step
    return tokens


def parse_script_source(path, wpm):
    tree = ast.parse(Path(path).read_text())
    acts = None
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "ACTS" for t in node.targets):
            acts = ast.literal_eval(node.value)
    if acts is None:
        raise SystemExit(f"{path}: no ACTS list found")
    sents = []
    for act in acts:
        for item in act[2]:
            text = re.sub(r"\[\[[^\]]*\]\]", "", item[1])
            pause = item[2] if len(item) > 2 and isinstance(item[2], (int, float)) else 0.4
            sents.append((pause, text))
    return {}, [], estimate(sents, wpm)


def parse_plain(lines, wpm):
    meta, body = {}, []
    for l in lines:
        if l.startswith("# ") and ":" in l:
            k, v = l[2:].split(":", 1)
            meta[k.strip()] = v.strip()
        elif l.strip() and not l.lstrip().startswith(("#", "|", "```")):
            body.append(re.sub(r"[*_`>]", "", l.strip()))
    return meta, [], estimate([(0.3, " ".join(body))], wpm)


def load(path, wpm):
    p = Path(path)
    if p.suffix == ".json":
        return parse_timing_json(p)
    if p.suffix == ".py":
        return parse_script_source(p, wpm)
    lines = p.read_text().splitlines()
    if any(TS_ONLY.match(l) or TS_INLINE.match(l) for l in lines):
        return parse_youtube(lines)
    return parse_plain(lines, wpm)


def sentences_from(tokens):
    out, cur = [], []
    for t, w in tokens:
        cur.append((t, w))
        if re.search(r"[.?!]$", w.rstrip("\"'”’)")):
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    sents = []
    for i, ws in enumerate(out):
        start = ws[0][0]
        end = out[i + 1][0][0] if i + 1 < len(out) else ws[-1][0] + 0.45
        sents.append({"start": start, "end": end, "text": " ".join(w for _, w in ws)})
    return sents


# ---------------------------------------------------------------- checks

def is_tier0(text):
    marker = any_re(TIER0_MARKERS, text)
    if marker:
        return marker
    if any_re(ADVANCED, text) or BIG.search(text):
        return None
    nums = NUM_TOKEN.findall(text)
    if len(nums) < 2:
        return None
    if VARIABLE.search(text) and not OPERATOR.search(text):  # algebra, not a sum
        return None
    return f"numbers {', '.join(nums)}"


def lint(path, wpm=140):
    meta, chapters, tokens = load(path, wpm)
    sents = sentences_from(tokens)
    if not sents:
        raise SystemExit(f"{path}: no narration found")
    runtime = sents[-1]["end"]
    results = []

    def add(rule, level, msg):
        results.append((rule, level, msg))

    # A1
    first = sents[0]["text"]
    if any_re(ADVANCED, first) or any_re(TENSION, first):
        add("A1", "PASS", f'first sentence: "{first}"')
    else:
        add("A1", "WARN", f'first sentence has no above-floor object or tension: "{first}"')

    # A2
    t_adv, adv_word = None, None
    for s in sents:
        w = any_re(ADVANCED, s["text"])
        if w:
            t_adv, adv_word = s["start"], w
            break
    # A Tier-2 stake can also be a why-question about a familiar object (MEDIAN_TEARDOWN.md: tiers classify
    # sentences, not topics). Count the first such question like a named object.
    t_why = next((s["start"] for s in sents if re.search(r"\bwhy\b", s["text"], re.I) and "?" in s["text"]), None)
    if t_why is not None and (t_adv is None or t_why < t_adv):
        t_adv, adv_word = t_why, "why-question"
    what = "a why-question (Tier-2 stake)" if adv_word == "why-question" else f'above-floor object "{adv_word}"'
    if t_adv is not None and t_adv <= 15:
        add("A2", "PASS", f"{what} at {mmss(t_adv)}")
    elif t_adv is not None and t_adv <= 30:
        add("A2", "WARN", f"{what} only at {mmss(t_adv)} (target 0:15)")
    else:
        where = f'at {mmss(t_adv)} ("{adv_word}")' if t_adv is not None else "never"
        add("A2", "FAIL", f"no above-floor object by 0:30; first named {where}")

    # A3
    prom = next((s for s in sents if s["start"] <= 45 and (any_re(PROMISE, s["text"]) or
                 (any_re(AGENDA, s["text"]) and WHY_QUESTION.search(s["text"])))), None)
    if prom:
        add("A3", "PASS", f'promise at {mmss(prom["start"])}: "{prom["text"][:90]}"')
    else:
        add("A3", "WARN", "no explicit promise by 0:45 (acceptable only if the first line states the thesis "
                          "that the ending resolves; check by hand)")

    # B1
    t0_before, t0_total, hits = 0.0, 0.0, []
    limit_adv = t_adv if t_adv is not None else 1e9
    for s in sents:
        if s["start"] >= 60:
            break
        why = is_tier0(s["text"])
        if why:
            d = min(s["end"], 60) - s["start"]
            d = min(max(d, 0.0), 8.0)
            t0_total += d
            if s["start"] < limit_adv:
                t0_before += d
            hits.append(f'{mmss(s["start"])} [{why}] "{s["text"][:70]}"')
    detail = f"{t0_total:.0f} s in the first minute ({t0_before:.0f} s before any above-floor object)"
    if t0_before > 5 or t0_total > 20:
        add("B1", "FAIL", "below-floor content: " + detail)
    elif t0_total > 10:
        add("B1", "WARN", "below-floor content: " + detail)
    else:
        add("B1", "PASS", "below-floor content: " + detail)
    for h in hits:
        add("B1", "INFO", "  " + h)

    # B2, B3, B8
    for s in sents:
        txt, t = s["text"], s["start"]
        if t < 30:
            w = any_re(AGENDA, txt)
            if w and not WHY_QUESTION.search(txt):
                add("B2", "FAIL", f'topic agenda at {mmss(t)}: "{w}" in "{txt[:80]}"')
            g = any_re(GREETING, txt)
            if g:
                add("B2", "WARN", f'greeting at {mmss(t)}: "{g}" (costs seconds; the held belief must follow at once)')
        w = any_re(START_SMALLER, txt)
        if w:
            add("B3", "FAIL" if t < 60 else "WARN", f'"{w}" at {mmss(t)}: "{txt[:80]}"')
        w = any_re(TALK_DOWN, txt)
        if w and not SIGN_OFF.search(txt) and not VOICED_BELIEF.search(txt):
            add("B8", "FAIL" if t < 60 else "INFO", f'talk-down word "{w}" at {mmss(t)}: "{txt[:80]}"')

    # B6
    run, run_start, worst = 0, None, (0, None)
    for s in sents:
        if s["start"] >= 90:
            break
        if DEFINITION.search(s["text"]):
            run += 1
            run_start = run_start if run > 1 else s["start"]
            if run > worst[0]:
                worst = (run, run_start)
        else:
            run, run_start = 0, None
    if worst[0] >= 3:
        add("B6", "WARN", f"{worst[0]} definition sentences in a row from {mmss(worst[1])}")

    # B9
    for t, title in chapters:
        if BASIC_CHAPTER.search(title) or any_re(TIER0_MARKERS, title):
            add("B9", "WARN", f'basic-sounding chapter title near {mmss(t)}: "{title}"')

    # B5 (late first mentions)
    seen = set()
    for s in sents:
        for key, p in enumerate(ADVANCED):
            for m in re.finditer(p, s["text"], re.I):
                if key not in seen:
                    seen.add(key)
                    if s["start"] >= 0.8 * runtime and runtime > 90:
                        add("B5", "INFO", f'"{m.group(0)}" first heard at {mmss(s["start"])} of {mmss(runtime)}: '
                                          "payoff, or a buried hook?")

    verdict = max((lvl for _, lvl, _ in results if lvl != "INFO"), key=LEVELS.index, default="PASS")
    return meta, results, verdict


def report(path, wpm):
    meta, results, verdict = lint(path, wpm)
    print(f"== {path}")
    if meta.get("title"):
        print(f"   title: {meta['title']}   owner outcome: {meta.get('outcome', '?')}")
    for rule, lvl, msg in results:
        print(f"   {lvl:4s} {rule:3s} {msg}")
    print(f"   VERDICT: {verdict}\n")
    return meta, verdict


def calibrate(wpm):
    files = sorted(FIXTURES.glob("*.txt"))
    rows, agree = [], 0
    for f in files:
        meta, verdict = report(f, wpm)
        outcome = meta.get("outcome", "?")
        ok = (outcome == "fail" and verdict == "FAIL") or (outcome == "success" and verdict != "FAIL") or \
             outcome == "moderate"
        agree += ok
        rows.append((f.stem, outcome, verdict, "agree" if ok else "DISAGREE"))
    print("Calibration (in-sample: the word lists were seeded from these same files)")
    for r in rows:
        print(f"   {r[0]:36s} owner={r[1]:8s} lint={r[2]:4s} {r[3]}")
    print(f"   {agree}/{len(rows)} agree. Rule: a failed video must FAIL, a successful one must not; moderate is free.")
    return agree == len(rows)


if __name__ == "__main__":
    args = sys.argv[1:]
    wpm = 140
    if "--wpm" in args:
        i = args.index("--wpm")
        wpm = float(args[i + 1])
        del args[i:i + 2]
    if not args or args == ["--calibrate"]:
        sys.exit(0 if calibrate(wpm) else 1)
    worst = "PASS"
    for a in args:
        _, v = report(a, wpm)
        worst = max(worst, v, key=LEVELS.index)
    sys.exit(1 if worst == "FAIL" else 0)
