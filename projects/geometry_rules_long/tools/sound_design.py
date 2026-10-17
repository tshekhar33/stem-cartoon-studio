"""Original, procedurally synthesized SFX + music bed (no samples => no third-party copyright).

Reads audio/narration.wav + audio/sfx_<chapter>.json (global times), writes audio/mix_premaster.wav (48 kHz stereo).
Bed: 100 BPM soft pulse (sub kick, filtered pad on Am-F-C-G, airy hats) ducked under the voice.
"""
import json
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import lfilter
from scipy.ndimage import uniform_filter1d

A=Path(__file__).resolve().parent.parent/'audio'; SR=48000
rng=np.random.default_rng(11)
T=lambda d: np.arange(int(d*SR))/SR


def lp(x,a):  # one-pole low-pass, a in (0,1]
    return lfilter([a],[1,-(1-a)],x)


def env(d,att,dec):
    t=T(d); return np.minimum(t/att,1)*np.exp(-np.maximum(t-att,0)/dec)


def whoosh():
    d=.55; t=T(d); n=rng.standard_normal(len(t))
    sweep=np.sin(np.pi*t/d)**2
    hi=n-lp(n,.08); body=lp(n,.25)
    return .55*(hi*.6+body*.5)*sweep


def swipe():
    d=.22; t=T(d); n=rng.standard_normal(len(t))
    return .35*(n-lp(n,.3))*np.sin(np.pi*t/d)**1.5


def click():
    d=.05; t=T(d)
    return .45*(np.sin(2*np.pi*3200*t)*.6+rng.standard_normal(len(t))*.4)*np.exp(-t/.006)


def tick():
    d=.035; t=T(d)
    return .22*np.sin(2*np.pi*2200*t)*np.exp(-t/.008)


def pop():
    d=.14; t=T(d); f=380+900*np.exp(-t/.02)
    return .5*np.sin(2*np.pi*np.cumsum(f)/SR)*env(d,.002,.045)


def stamp():
    d=.35; t=T(d); f=55+90*np.exp(-t/.03)
    sub=np.sin(2*np.pi*np.cumsum(f)/SR)*env(d,.002,.12)
    return .8*sub+.25*(rng.standard_normal(len(t))*np.exp(-t/.01))


def ding():
    d=1.2; t=T(d)
    s=sum(a*np.sin(2*np.pi*f*t) for f,a in ((1046.5,1),(1568,.5),(2093,.25),(3136,.1)))
    return .16*s*env(d,.003,.35)


def riser(d):
    t=T(d); n=rng.standard_normal(len(t)); k=(t/d)**2
    tone=np.sin(2*np.pi*np.cumsum(300+1200*k)/SR)
    return .25*((n-lp(n,.15))*.6+tone*.3)*k


def tear():
    d=.32; out=np.zeros(int(d*SR))
    for k in range(14):  # crackle grains
        g=int(.012*SR); i=int(rng.uniform(0,d-.015)*SR); n=rng.standard_normal(g)
        out[i:i+g]+=(n-lp(n,.35))*np.exp(-np.arange(g)/SR/.004)*rng.uniform(.3,1)
    return .5*out*np.linspace(1,.4,len(out))


BANK=dict(tear=tear,whoosh=whoosh,swipe=swipe,click=click,tick=tick,pop=pop,stamp=stamp,ding=ding)


def bed(dur):
    bpm=100; beat=60/bpm; t=T(dur); out=np.zeros(len(t))
    chords=[(220,261.6,329.6),(174.6,220,261.6),(130.8,164.8,196),(196,246.9,293.7)]  # Am F C G
    bar=4*beat
    for i in range(int(dur/bar)+1):
        a=int(i*bar*SR); seg=T(bar); f=chords[i%4]
        pad=sum(np.sin(2*np.pi*fr*seg)+.3*np.sin(2*np.pi*2*fr*seg+.3) for fr in f)
        pad*=np.minimum(seg/.4,1)*np.minimum((bar-seg)/.4,1)
        b=min(len(out),a+len(seg)); out[a:b]+=.05*pad[:b-a]
    for k in range(int(dur/beat)+1):  # soft kick on beats, hats on off-beats
        a=int(k*beat*SR); kk=np.sin(2*np.pi*np.cumsum(45+70*np.exp(-T(.25)/.03))/SR)*env(.25,.002,.08)
        b=min(len(out),a+len(kk)); out[a:b]+=.35*kk[:b-a]
        h=int((k+.5)*beat*SR); hn=rng.standard_normal(int(.04*SR)); hn=(hn-lp(hn,.4))*np.exp(-T(.04)/.008)
        b=min(len(out),h+len(hn));
        if h<len(out): out[h:b]+=.06*hn[:b-h]
    return lp(out,.5)


CHAPTERS=['open','rule1','rule2','rule3','rule4','rule5','rule6','rule7','finale']


def main():
    v,vsr=sf.read(A/'narration.wav')
    if vsr!=SR: v=np.interp(np.arange(int(len(v)*SR/vsr))*vsr/SR,np.arange(len(v)),v)
    events=[]; end=0.
    for c in CHAPTERS:
        ev=json.loads((A/f'sfx_{c}.json').read_text()); events+=ev['events']; end=max(end,ev['end'])
    tl=json.loads((A/'timeline.json').read_text())
    dur=round((tl['lines'][-1]['end']+.95)*60)/60   # = video END (frame-quantised, as in common.py)
    N=int(round(dur*SR))
    sfx=np.zeros(N)
    for t0,k in events:
        c=riser(float(k.split(':')[1])) if k.startswith('riser') else BANK[k]()
        i=int(max(0,t0)*SR); j=min(N,i+len(c))
        if i<N: sfx[i:j]+=c[:j-i]
    vv=np.zeros(N); n=min(N,len(v)); vv[:n]=v[:n]
    act=uniform_filter1d((np.abs(vv)>.02).astype(float),int(.15*SR))
    duck=1-.75*np.clip(act*3,0,1)
    music=np.pad(bed(dur+.1),(0,1))[:N]
    fade=np.minimum(1,np.minimum(np.arange(N)/(.8*SR),(N-np.arange(N))/(2.0*SR)))
    mix=vv+.5*sfx*(1-.35*np.clip(act*3,0,1))+.38*music*duck*fade
    mix/=max(1,np.abs(mix).max()/.95)
    L=mix+.04*np.roll(sfx+music,24); R=mix-.04*np.roll(sfx+music,24)
    sf.write(A/'mix_premaster.wav',np.stack([L,R],1),SR)
    print('ok',round(dur,3),len(events))


if __name__=='__main__':
    main()
