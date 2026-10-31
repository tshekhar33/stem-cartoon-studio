"""Build the atlas outputs from curriculum/atlas_source.py and the three research CSVs.

    python curriculum/build_atlas.py            (run from neutron-numbers-math-playbook/)

Writes:
  curriculum/curriculum_matrix.csv             one row per micro-concept, every field plus resolved alignments
  curriculum/coverage_report.md                which official objectives are, and are not, covered by a concept
  06_PRIORITIZED_CONCEPT_BACKLOG.csv           scored and prioritised (also copied to roadmap/prioritized_backlog.csv)
  06_RANKED_EDITORIAL_REPORT.md                the ranked report
  01_CURRICULUM_ATLAS.md is hand-written; it embeds the tables printed by this script (python ... --tables)

Research status per concept:
  verified    every code it cites exists in the research CSVs with official text (T1-mirror / T1-via-search)
  partial     some codes are verified, others are not yet in the research CSVs
  unresolved  no code is verified (or the concept is enrichment with no curriculum code)
"""
import csv
import shutil
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'curriculum'))
from atlas_source import C  # noqa: E402

W = (20, 25, 20, 15, 10, 5, 5)
CRIT = ('curiosity', 'compression', 'learning', 'us_uk_relevance', 'accuracy_in_short', 'feasibility', 'series')
OK = {'T1-mirror', 'T1-via-search', 'T1-direct'}


def read(p):
    p = ROOT/p
    return list(csv.DictReader(open(p, newline=''))) if p.exists() else []


US = {r['code']: r for r in read('curriculum/us/us_objectives.csv')}
UK = {r['dfe_ref']: r for r in read('curriculum/uk/uk_objectives.csv')}
NC = {r['section_no']: r for r in read('curriculum/ncert/ncert_objectives.csv')}


def us_key(code):
    """'G-C.A.2' -> 'HSG-C.A.2'; grade codes ('8.G.B.6') unchanged."""
    if code[0].isdigit(): return code
    return 'HS' + code[0] + code[1:]


# Traditional-pathway course by CCSS cluster (CCSS Appendix A, from studio knowledge; flagged as such).
COURSE = {'HSN-RN': 'Algebra I / Algebra II', 'HSN-Q': 'Algebra I', 'HSN-CN': 'Algebra II', 'HSA-SSE': 'Algebra I / Algebra II',
          'HSA-APR': 'Algebra I / Algebra II', 'HSA-CED': 'Algebra I / Algebra II', 'HSA-REI': 'Algebra I / Algebra II',
          'HSF-IF': 'Algebra I / Algebra II', 'HSF-BF': 'Algebra I / Algebra II', 'HSF-LE': 'Algebra I / Algebra II',
          'HSF-TF': 'Algebra II', 'HSG-CO': 'Geometry', 'HSG-SRT': 'Geometry', 'HSG-C': 'Geometry', 'HSG-GPE': 'Geometry',
          'HSG-GMD': 'Geometry', 'HSG-MG': 'Geometry', 'HSS-ID': 'Algebra I / Algebra II', 'HSS-IC': 'Algebra II', 'HSS-CP': 'Geometry / Algebra II'}


def course(code):
    k = us_key(code)
    if k[0].isdigit(): return f'Grade {k.split(".")[0]} (prerequisite)'
    row = US.get(k)
    if row and row.get('typical_course') not in (None, '', 'unclear'): return row['typical_course']
    return COURSE.get(k.split('.')[0], 'unclear') + '*'


def us_related(key):
    """The research-CSV codes a cited code covers: itself, its lettered sub-items (B.3 -> B.3a), and its parent (B.4b -> B.4)."""
    out = [key] if key in US else []
    out += [kk for kk in US if kk.startswith(key) and len(kk) == len(key) + 1 and kk[-1].isalpha()]
    if key[-1].isalpha() and key[:-1] in US: out.append(key[:-1])
    return out


def us_status(code):
    rel = us_related(us_key(code))
    if not rel: return 'missing'
    return 'ok' if all(US[r]['text_status'] in OK for r in rel) else US[rel[0]]['text_status']


def uk_tier(ref):
    r = UK.get(ref)
    if not r: return 'not in research CSV'
    t = r['tier']
    return t if len(t) < 60 else 'mixed (see uk_objectives.csv)'


def nc_status(sec):
    r = NC.get(sec)
    return (r['section_title'] + ' [' + r['rationalised_status'] + ']') if r else 'not in research CSV'


def score(s): return round(sum(w*x for w, x in zip(W, s))/5, 1)


def priority(k, sc):
    if k['dur'] == 0 or k['s'][4] <= 2: return 'Alternative format'
    if sc >= 84 and k['s'][4] >= 4: return 'A'
    if sc >= 74: return 'B'
    return 'C'


def research_status(k):
    st = [us_status(c) == 'ok' for c in k['us']] + [k2 in UK and UK[k2]['text_status'] in OK for k2 in k['uk']] + \
         [n in NC and NC[n]['text_status'] in OK for n in k['nc']]
    if not st: return 'unresolved (enrichment: no curriculum code)'
    if all(st): return 'verified'
    return 'partial' if any(st) else 'unresolved'


def alignment_class(k):
    us = any(not c[0].isdigit() for c in k['us']); us8 = any(c[0].isdigit() for c in k['us'])
    uk = bool(k['uk']); nc = bool(k['nc'])
    if (us or us8) and uk: return 'shared US+UK' + (' (+NCERT)' if nc else '')
    if us and nc: return 'US+NCERT'
    if uk and nc: return 'UK+NCERT'
    if us: return 'US-specific'
    if us8: return 'US middle-school prerequisite'
    if uk: return 'UK-specific'
    if nc: return 'NCERT-specific'
    return 'enrichment (no curriculum)'


def main():
    ids = [k['id'] for k in C]
    dup = {i for i in ids if ids.count(i) > 1}
    assert not dup, f'duplicate ids {dup}'
    missing_pre = sorted({p for k in C for p in k['pre'] if p not in ids})
    rows = []
    for k in C:
        sc = score(k['s'])
        rows.append(dict(
            concept_id=k['id'], domain=k['dom'], core_concept=k['core'], micro_concept=k['micro'],
            us_alignment='; '.join(f'{us_key(c)} ({course(c)}; {us_status(c)})' for c in k['us']),
            uk_alignment='; '.join(f'{r} ({uk_tier(r)})' for r in k['uk']),
            ncert_alignment='; '.join(f'{n} {nc_status(n)}' for n in k['nc']),
            alignment_class=alignment_class(k), prerequisites=' '.join(k['pre']), core_misconception=k['misc'],
            visual_representation=k['vis'], mathematical_proof=k['proof'], visual_difficulty=k['vd'],
            learning_payoff=k['pay'], research_status=research_status(k),
            working_title=k['title'], hook_seed=k['hook'], est_duration_s=k['dur'], content_family=k['fam'],
            **{f'score_{c}': x for c, x in zip(CRIT, k['s'])}, weighted_score=sc, priority=priority(k, sc),
            math_gate='PASS (script stage; pilot review)' if k['id'] in PILOT_PASS else 'not yet reviewed'))
    cols = list(rows[0])
    with open(ROOT/'curriculum/curriculum_matrix.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    back = sorted(rows, key=lambda r: (-r['weighted_score'], r['concept_id']))
    bcols = ['rank', 'concept_id', 'priority', 'weighted_score', 'math_gate', 'working_title', 'core_misconception', 'hook_seed',
             'visual_representation', 'learning_payoff', 'est_duration_s', 'visual_difficulty', 'alignment_class', 'us_alignment',
             'uk_alignment', 'ncert_alignment', 'content_family', *[f'score_{c}' for c in CRIT], 'research_status']
    with open(ROOT/'06_PRIORITIZED_CONCEPT_BACKLOG.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=bcols); w.writeheader()
        for i, r in enumerate(back, 1): w.writerow({'rank': i, **{c: r[c] for c in bcols[1:]}})
    shutil.copy(ROOT/'06_PRIORITIZED_CONCEPT_BACKLOG.csv', ROOT/'roadmap/prioritized_backlog.csv')

    # ---- coverage: every official objective should map to at least one concept ----
    cov_us, cov_uk, cov_nc = defaultdict(list), defaultdict(list), defaultdict(list)
    for k in C:
        for c in k['us']:
            rel = us_related(us_key(c))
            for code in rel: cov_us[code].append(k['id'])
            if not rel: cov_us[us_key(c)].append(k['id'])
        for r in k['uk']: cov_uk[r].append(k['id'])
        for n in k['nc']: cov_nc[n].append(k['id'])
    lines = ['# Coverage report (generated by curriculum/build_atlas.py)', '',
             'Every learning objective in the research CSVs should be covered by at least one atlas concept. '
             'Objectives listed as "not covered" are gaps to close in atlas_source.py, or are deliberate exclusions noted in 01_CURRICULUM_ATLAS.md.', '']
    for name, table, cov, label in (('United States (CCSS)', US, cov_us, 'code'), ('United Kingdom (DfE GCSE)', UK, cov_uk, 'ref'),
                                    ('India (NCERT Class 10, rationalised)', NC, cov_nc, 'section')):
        dele = [k for k in table if name.startswith('India') and not table[k]['rationalised_status'].startswith('retained')]
        objs = [k for k in table if k not in dele and not (name.startswith('India') and (table[k]['section_title'].lower() in ('introduction', 'summary')))]
        covered = [o for o in objs if cov.get(o)]
        lines += [f'## {name}', '', f'- Objectives in the research CSV: {len(objs)}', f'- Covered by at least one concept: {len(covered)}',
                  f'- Not covered: {len(objs) - len(covered)}', '']
        unc = [o for o in objs if not cov.get(o)]
        if unc:
            lines += ['| Not covered | Text (truncated) |', '|---|---|']
            for o in unc:
                txt = table[o].get('standard_text') or table[o].get('statement_text') or table[o].get('section_title') or ''
                lines.append(f'| {o} | {txt[:110].replace("|", "/")} |')
            lines.append('')
        if dele:
            lines += ['Rows for content deleted in the rationalisation (or a refuted deletion claim) are not required: ' +
                      '; '.join(f"{k} {table[k]['section_title']} [{table[k]['rationalised_status']}]" for k in dele), '']
        notin = sorted(k for k in cov if k not in table)
        if notin:
            lines += [f'Codes cited by concepts but absent from the research CSV (unverified): {", ".join(notin)}', '']
    lines += ['## Atlas integrity', '', f'- Concepts: {len(C)}', f'- Missing prerequisite IDs: {", ".join(missing_pre) or "none"}', '']
    st = defaultdict(int)
    for r in rows: st[r['research_status'].split(' ')[0]] += 1
    lines += ['- Research status: ' + ', '.join(f'{k} {v}' for k, v in sorted(st.items())), '']
    (ROOT/'curriculum/coverage_report.md').write_text('\n'.join(lines))
    pr = defaultdict(int)
    for r in rows: pr[r['priority']] += 1
    print(f'concepts {len(C)}; priorities {dict(pr)}; status {dict(st)}; missing prereqs {missing_pre}')
    if '--tables' in sys.argv: tables(rows)
    report(back)


def top_split(s, sep='; '):
    """Split on sep only outside parentheses: '7.NS.A.2 (Grade 7 (prerequisite); missing); N2' -> two items."""
    out, depth, cur, i = [], 0, '', 0
    while i < len(s):
        if s.startswith(sep, i) and depth == 0:
            out.append(cur); cur = ''; i += len(sep); continue
        depth += (s[i] == '(') - (s[i] == ')'); cur += s[i]; i += 1
    return out + [cur] if cur else out


def tables(rows):
    by = defaultdict(list)
    for r in rows: by[r['domain']].append(r)
    for d, rs in by.items():
        print(f'\n### {d}\n\n| ID | Micro-concept | US | UK | NCERT 10 | Class | Status |\n|---|---|---|---|---|---|---|')
        for r in rs:
            us = ', '.join(x.split(' (')[0] for x in top_split(r['us_alignment']) if x) or '—'
            uk = ', '.join(x.split(' (')[0] for x in top_split(r['uk_alignment']) if x) or '—'
            nc = ', '.join(x.split(' ')[0] for x in r['ncert_alignment'].split('; ') if x) or '—'
            print(f"| {r['concept_id']} | {r['micro_concept']} | {us} | {uk} | {nc} | {r['alignment_class']} | {r['research_status'].split(' ')[0]} |")


def report(back):
    L = ['# 06: Ranked editorial report (generated by curriculum/build_atlas.py)', '',
         'The weights are editorial starting preferences, not validated predictors: curiosity/hook 20, compression 25, learning 20, '
         'US/UK relevance 15, accuracy in a Short 10, feasibility 5, series 5. Each criterion is scored 1–5, and the weighted '
         'score is out of 100.', '',
         '**Priority:**',
         '- **A:** score ≥ 84 and accuracy-in-a-Short ≥ 4.',
         '- **B:** 74–84.',
         '- **C:** < 74.',
         '- **Alternative format:** long-form or multi-part (duration 0, or accuracy ≤ 2).', '',
         'Every concept must still pass the mathematical gate (05) before production, whatever its score.',
         'Built Shorts are marked "Built" in the hook seed.', '']
    for p in ('A', 'B', 'C', 'Alternative format'):
        rs = [r for r in back if r['priority'] == p]
        L += [f'## Priority {p} ({len(rs)})', '', '| Rank | ID | Score | Working title | Puzzle / misconception | Visual object | Payoff | Fit |', '|---|---|---|---|---|---|---|---|']
        for r in rs:
            rank = back.index(r) + 1
            L.append(f"| {rank} | {r['concept_id']} | {r['weighted_score']} | {r['working_title']} | {r['core_misconception']} | "
                     f"{r['visual_representation'][:90]} | {r['learning_payoff']} | {r['alignment_class']} |")
        L.append('')
    L += ['## Important curriculum concepts with low hook potential (kept, not discarded)', '',
          'These score low on curiosity but carry high learning value (4–5) and core US/UK relevance (4–5). Plan them as follow-ups '
          'inside a family, or bundle them into long-form lessons.', '']
    for r in back:
        if r['score_curiosity'] <= 3 and r['score_learning'] >= 4 and r['score_us_uk_relevance'] >= 4:
            L.append(f"- {r['concept_id']}: {r['working_title']} (score {r['weighted_score']}, {r['priority']})")
    (ROOT/'06_RANKED_EDITORIAL_REPORT.md').write_text('\n'.join(L) + '\n')


PILOT_PASS = set()          # filled by the pilot reviews in 07_FIRST_15_SHORTS (concept IDs with a PASS record)
try:
    PILOT_PASS = set((ROOT/'07_FIRST_15_SHORTS'/'PASSED.txt').read_text().split())
except FileNotFoundError:
    pass

if __name__ == '__main__':
    main()
