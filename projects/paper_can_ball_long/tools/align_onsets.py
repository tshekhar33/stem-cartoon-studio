"""Keep word-onset indices stable when the narration is regenerated.

Scenes address words as on(line, k): the k-th voiced segment of a line. A new speed or new pauses can split or merge
segments, which would shift k onto a different word. audio/word_onsets_ref.json holds the reference onsets as fractions
of each line's duration (from the 1.08-speed narration the scenes were scored against). This script scales each reference
onset to the new line, snaps it to the nearest measured onset within 0.2 s, and rewrites audio/word_onsets.json.
Run it after tools/word_onsets.py.
"""
import json
from pathlib import Path
A=Path(__file__).resolve().parent.parent/'audio'
ref=json.loads((A/'word_onsets_ref.json').read_text()); meas=json.loads((A/'word_onsets.json').read_text())
L={l['id']:l for l in json.loads((A/'timeline.json').read_text())['lines']}
out={}
for k,fr in ref.items():
    a,b=L[k]['start'],L[k]['end']; got=meas.get(k,[])
    row=[]
    for f in fr:
        t=a+f*(b-a); near=min(got,key=lambda x: abs(x-t)) if got else t
        row.append(round(near if abs(near-t)<=.2 else t,3))
    out[k]=row
    print(k,[round(x-a,2) for x in row])
(A/'word_onsets.json').write_text(json.dumps(out))
