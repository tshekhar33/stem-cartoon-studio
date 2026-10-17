"""Measure voiced-segment onsets inside chosen narration lines (for rhythmic stamps).

Writes audio/word_onsets.json: {line_id: [onset seconds, ...]} — segments separated by >=80 ms gaps.
"""
import json, sys
from pathlib import Path
import numpy as np, soundfile as sf
A=Path(__file__).resolve().parent.parent/'audio'
x,sr=sf.read(A/'narration.wav'); tl=json.loads((A/'timeline.json').read_text())
L={l['id']:l for l in tl['lines']}; out={}
for lid in sys.argv[1:]:
    a,b=L[lid]['start'],L[lid]['end']; seg=x[int(a*sr):int(b*sr)]; h=int(.01*sr)
    env=np.array([np.sqrt(np.mean(seg[i:i+h]**2)) for i in range(0,len(seg)-h,h)])
    ons=[];gap=99
    for i,v in enumerate(env>0.02):
        if v and gap>=8: ons.append(round(a+i*.01,3))
        gap=0 if v else gap+1
    out[lid]=ons
(A/'word_onsets.json').write_text(json.dumps(out)); print(out)
