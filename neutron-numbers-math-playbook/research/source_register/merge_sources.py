"""Merge the five source registers into all_sources.csv and print counts for 10_RESEARCH_SOURCE_REGISTER.md.

Run: python3 research/source_register/merge_sources.py
"""
import csv, collections, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
REG = ['us', 'uk', 'ncert', 'video', 'learning']
rows = []
for r in REG:
    for x in csv.DictReader(open(HERE/f'{r}_sources.csv')):
        x = {k: (v or '').strip() for k, v in x.items()}; x['register'] = r; rows.append(x)
cols = ['register'] + [c for c in rows[0] if c != 'register']
with open(HERE/'all_sources.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)


def tier(t):
    """Normalise each register's tier label to T1-T5 (registers were written by different research passes)."""
    t = t.strip().lower()
    if t == 'secondary-site': return 'T3'
    if t == 'unreachable': return 'unreachable'
    m = re.match(r't?([1-5])', t)
    return f'T{m.group(1)}' if m else (t or 'blank')


def quality(e):
    """Bucket the free-text evidence_quality into: verified/high, partly/medium, low, not accessed."""
    e = e.strip().lower()
    if e.startswith('not accessed') or 'not read' in e and 'high' not in e: return 'not accessed'
    if e.startswith(('partly', 'a; partly', 'b; partly', 'c; partly')) or 'partly verified' in e: return 'partly verified / medium'
    if e.startswith(('high', 'good', 't1-via-search')) or re.search(r'(^|; )verified', e): return 'verified / high'
    if e.startswith(('medium', 'low-medium')) or 'medium' in e[:20]: return 'partly verified / medium'
    if e.startswith('low'): return 'low'
    if 'unverified' in e or 'model-knowledge' in e: return 'unverified'
    return 'other'


print('total', len(rows))
for r in REG:
    rs = [x for x in rows if x['register'] == r]
    print(r, len(rs), dict(collections.Counter(tier(x['tier']) for x in rs)), dict(collections.Counter(quality(x['evidence_quality']) for x in rs)))
dup = collections.Counter(x['source_id'] for x in rows)
print('duplicate ids', [k for k, v in dup.items() if v > 1])
