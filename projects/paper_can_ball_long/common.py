"""Shared timeline, style and a small 2.5D surface renderer for 'Why Paper Can Wrap a Can, but Never a Ball'.

Surfaces are drawn in the house cartoon style: flat two-tone shading, ink silhouette, painter's sort,
orthographic camera. Every bending used on paper is an exact isometry (cylinder, cone, pizza curl/droop);
the ball drape maps sheet polar coordinates to geodesic polar coordinates (radial lines exact) and shows
the circumferential excess as pleats whose size is the true excess fraction 1 - sin(rho/R)/(rho/R).
"""
from manim import *
import json
import sys
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'src'))
from characters.delta import DeltaCharacter  # noqa: E402

config.frame_width=16; config.frame_height=9
BG='#F7F3E8'; INK='#16243A'; TEAL='#18A6A6'; YELLOW='#F4C542'; CORAL='#EF6A67'; GOLD='#D9A21B'; PAPER='#FFFDF6'
CAN='#C8E6E3'
TL=json.loads((HERE/'audio'/'timeline.json').read_text())
LINES={l['id']:l for l in TL['lines']}
_ons=HERE/'audio'/'word_onsets.json'
ONS=json.loads(_ons.read_text()) if _ons.exists() else {}
MFPS=60
def q(t): return round(t*MFPS)/MFPS
CHIDS=[c['id'] for c in TL['chapters']]
BOUND=[q(c['start']) for c in TL['chapters']]+[q(TL['lines'][-1]['end']+.95)]
END=BOUND[-1]
HY=3.62; HX=.6; FLOOR_Y=-3.95
# LONGFORM_PLAYBOOK.md: long videos use their own tempo and sound, separate from the Shorts rules.
PROFILE='long'
MIN_RT=.6   # long-form: no text or object change faster than this


def cue(lid,word=None,nth=1):
    l=LINES[lid]
    if word is None: return l['start']
    i=-1
    for _ in range(nth): i=l['text'].index(word,i+1)
    return l['start']+(l['end']-l['start'])*i/len(l['text'])


def on(lid,k): return ONS[lid][k]
def tex(s,size=72,color=INK): return MathTex(s,font_size=size,color=color)
def head(s,size=90,color=INK): return MathTex(r'\text{'+s+'}',font_size=size,color=color)
def fit(m,w=11.5):
    if m.width>w: m.scale_to_fit_width(w)
    return m
def hl(*parts,buff=.28,w=10.6,y=HY,minor=False):
    """Headline. minor=True marks an echo of the narration: in long-form it never reaches the screen, the key
    headline before it simply stays up (Mayer's redundancy principle; LONGFORM_PLAYBOOK.md rule 4)."""
    g=fit(VGroup(*parts).arrange(RIGHT,buff=buff),w).move_to([HX,y,0]); g.minor=minor; return g
def unit(v):
    n=np.linalg.norm(v); return v/n if n>1e-12 else v
class Handoff(Animation):
    """A minor headline silently takes over the key headline on screen (same look), so later swaps and fades still work."""
    def __init__(self,old,new,**kw):
        self.old=old; super().__init__(new,**kw)
    def _setup_scene(self,scene):
        super()._setup_scene(scene)
        fam=set(self.old.get_family())
        parts=[m for m in scene.mobjects if m is self.old or (m.submobjects and set(m.get_family()[1:])<=fam)]   # itself, or the slices it entered in
        if parts:
            self.mobject.become(self.old.copy()); scene.remove(*parts); scene.add(self.mobject)
        else:  # the key headline is already gone: stay blank
            self.mobject.become(VGroup())
    def interpolate_mobject(self,alpha): pass


def swap(old,new,mode='shift'):
    if PROFILE=='long' and getattr(new,'minor',False): return Handoff(old,new)
    if PROFILE=='long':  # calm text change: fade out, then fade in in place (no pop, no scale burst)
        return Succession(FadeOut(old,run_time=.28),FadeIn(new,shift=UP*.12,run_time=.42))
    kw=dict(shift=UP*.3) if mode=='shift' else dict(scale=1.35)
    return Succession(FadeOut(old,shift=UP*.3,run_time=.14),FadeIn(new,run_time=.22,**kw))
def spring(t): return 1-np.exp(-6.5*t)*np.cos(10.5*t) if t<1 else 1.


# ---------------------------------------------------------------- camera + surfaces
def sph(lat,lon):
    la,lo=np.radians(lat),np.radians(lon)
    return np.array([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)])


class Cam:
    """Orthographic camera looking from direction (el, az); world z is up."""
    def __init__(s,el=20.,az=-60.,scale=1.,cx=0.,cy=0.):
        s.el=ValueTracker(el); s.az=ValueTracker(az); s.k=ValueTracker(scale); s.cx=ValueTracker(cx); s.cy=ValueTracker(cy)
    def basis(s):
        v=sph(s.el.get_value(),s.az.get_value()); r=unit(np.cross([0,0,1.],v)); u=np.cross(v,r); return v,r,u
    def P(s,p,b=None):
        v,r,u=b or s.basis(); k=s.k.get_value()
        return np.array([s.cx.get_value()+k*np.dot(p,r),s.cy.get_value()+k*np.dot(p,u),0.])
    def depth(s,p,b=None):
        v,_,_=b or s.basis(); return np.dot(p,v)


LIGHT=unit(np.array([-.45,.35,.82]))
BUCKETS=14
_CCACHE={}
def _shades(col):
    if col not in _CCACHE:
        c=ManimColor(col); _CCACHE[col]=[interpolate_color(c,ManimColor(BLACK),.22*(1-l/9)) for l in range(10)]
    return _CCACHE[col]


def _merged(items):
    """items sorted back-to-front: ('poly', key, pts) / ('line', key, (p0,p1)). Consecutive items with the same key
    are merged into one VMobject (painter's order is kept)."""
    out=VGroup(); cur=None; buf=[]
    def flush():
        if not buf: return
        kind,key=cur
        m=VMobject()
        for pts in buf:
            if kind=='poly': m.start_new_path(pts[0]); m.add_points_as_corners(list(pts[1:])+[pts[0]])
            else: m.start_new_path(pts[0]); m.add_points_as_corners([pts[1]])
        if kind=='poly':
            col,op=key; m.set_fill(col,op); m.set_stroke(col,.8,op)
        else:
            col,w,op=key; m.set_stroke(col,w,op); m.set_fill(opacity=0)
        out.add(m)
    for kind,key,pts in items:
        if (kind,key)!=cur:
            flush(); buf=[]; cur=(kind,key)
        buf.append(pts)
    flush()
    return out


def draw_mesh(cam,P,colors,back=None,grid=None,grid_color=INK,grid_w=1.6,grid_op=.55,outline_w=4.,cull=None,opacity=1.,extra=()):
    """P: (nu+1, nv+1, 3); colors: hex or callable(i,j)->hex; grid: (every_i, every_j) or None.
    cull(p)->True hides a quad. Painter's sort, quantised two-tone shading, ink boundary + silhouette."""
    b=cam.basis(); v,r,u=b; k=cam.k.get_value(); c0=np.array([cam.cx.get_value(),cam.cy.get_value(),0.])
    nu,nv=P.shape[0]-1,P.shape[1]-1
    S=c0+k*(np.einsum('ijk,k->ij',P,r)[...,None]*np.array([1,0,0])+np.einsum('ijk,k->ij',P,u)[...,None]*np.array([0,1,0]))
    D=np.einsum('ijk,k->ij',P,v)
    A,B_,C,Dd=P[:-1,:-1],P[1:,:-1],P[1:,1:],P[:-1,1:]
    N=np.cross(C-A,Dd-B_)
    nn=np.linalg.norm(N,axis=-1)+1e-12
    F=np.einsum('ijk,k->ij',N,v)
    lam=np.abs(np.einsum('ijk,k->ij',N,LIGHT))/nn
    lev=np.clip((lam*9).round().astype(int),0,9)
    dep=(D[:-1,:-1]+D[1:,:-1]+D[1:,1:]+D[:-1,1:])/4
    hidden=np.zeros((nu,nv),bool)
    if cull is not None:
        for i in range(nu):
            for j in range(nv):
                if cull((A[i,j]+C[i,j])/2): hidden[i,j]=True
    face=np.where(F>=0,1,-1)
    items=[]
    for i in range(nu):
        for j in range(nv):
            if hidden[i,j]: continue
            base=colors(i,j) if callable(colors) else colors
            col=_shades(base if face[i,j]>0 else (back or base))[lev[i,j]]
            items.append((dep[i,j],'poly',(col,opacity),(S[i,j],S[i+1,j],S[i+1,j+1],S[i,j+1])))
    eps=1e-3
    gkey=(grid_color,grid_w,grid_op*opacity); okey=(INK,outline_w,opacity)
    if grid:
        gi,gj=grid
        for i in range(0,nu+1,gi):
            for j in range(nv):
                ii=min(i,nu-1)
                if hidden[ii,j]: continue
                fr=face[ii,j]>0 or (i>0 and face[i-1,j]>0)
                items.append(((D[i,j]+D[i,j+1])/2+eps,'fline' if fr else 'line',gkey,(S[i,j],S[i,j+1])))
        for j in range(0,nv+1,gj):
            for i in range(nu):
                jj=min(j,nv-1)
                if hidden[i,jj]: continue
                fr=face[i,jj]>0 or (j>0 and face[i,j-1]>0)
                items.append(((D[i,j]+D[i+1,j])/2+eps,'fline' if fr else 'line',gkey,(S[i,j],S[i+1,j])))
    for i in range(nu):
        for j,jj in ((0,0),(nv,nv-1)):
            if not hidden[i,jj]: items.append(((D[i,j]+D[i+1,j])/2+2*eps,'fline' if face[i,jj]>0 else 'line',okey,(S[i,j],S[i+1,j])))
    for j in range(nv):
        for i,ii in ((0,0),(nu,nu-1)):
            if not hidden[ii,j]: items.append(((D[i,j]+D[i,j+1])/2+2*eps,'fline' if face[ii,j]>0 else 'line',okey,(S[i,j],S[i,j+1])))
    fl=(face[:,:-1]!=face[:,1:])&~hidden[:,:-1]&~hidden[:,1:]
    for i,j in zip(*np.nonzero(fl)):
        items.append(((D[i,j+1]+D[i+1,j+1])/2+2*eps,'fline',okey,(S[i,j+1],S[i+1,j+1])))
    fl=(face[:-1,:]!=face[1:,:])&~hidden[:-1,:]&~hidden[1:,:]
    for i,j in zip(*np.nonzero(fl)):
        items.append(((D[i+1,j]+D[i+1,j+1])/2+2*eps,'fline',okey,(S[i+1,j],S[i+1,j+1])))
    items.extend((d,'mob',None,m) for d,m in extra)
    items.sort(key=lambda t: t[0])
    # depth buckets: inside a bucket, polygons merged by colour, then lines merged by style (few mobjects per frame)
    front={}
    keep=[]
    for it in items:
        if it[1]=='fline': front.setdefault(it[2],[]).append(it[3])
        else: keep.append(it)
    items=keep
    nb=max(1,min(BUCKETS,len(items)//40)); out=VGroup()
    edges=np.array_split(np.arange(len(items)),nb)
    for idx in edges:
        polys={}; lines={}; mobs=[]
        for t in idx:
            d,kind,key,pts=items[t]
            if kind=='poly': polys.setdefault(key,[]).append(pts)
            elif kind=='line': lines.setdefault(key,[]).append(pts)
            else: mobs.append(pts)
        for (col,op),L in polys.items():
            m=VMobject()
            for pts in L: m.start_new_path(pts[0]); m.add_points_as_corners(list(pts[1:])+[pts[0]])
            m.set_fill(col,op); m.set_stroke(col,.8,op); out.add(m)
        for (col,w,op),L in lines.items():
            m=VMobject()
            for p0,p1 in L: m.start_new_path(p0); m.add_points_as_corners([p1])
            m.set_stroke(col,w,op); m.set_fill(opacity=0); out.add(m)
        out.add(*mobs)
    for (col,w,op),L in front.items():            # lines on camera-facing quads go on top
        m=VMobject()
        for p0,p1 in L: m.start_new_path(p0); m.add_points_as_corners([p1])
        m.set_stroke(col,w,op); m.set_fill(opacity=0); out.add(m)
    return out


# ---------------------------------------------------------------- exact paper bendings
def sheet_grid(w,h,nu,nv):
    u=np.linspace(-w/2,w/2,nu+1); v=np.linspace(-h/2,h/2,nv+1)
    return np.stack(np.meshgrid(u,v,indexing='ij'),-1)          # (nu+1,nv+1,2)


def roll(UV,k,R):
    """Isometric roll of the flat sheet (x along u) round a cylinder of radius R (axis vertical, behind the sheet).
    k=0 flat, k=1 closed (needs width 2 pi R). Curvature k/R."""
    u,v=UV[...,0],UV[...,1]
    if k<1e-4: return np.stack([u,np.zeros_like(u),v],-1)
    kap=k/R
    return np.stack([np.sin(kap*u)/kap,(1-np.cos(kap*u))/kap,v],-1)


def cone_roll(RA,c,s_len):
    """Sector coords (rho in [0,s], alpha in [0,theta]) -> cone with sin(half apex)=c (c=1 flat). Isometric for all c."""
    rho,al=RA[...,0],RA[...,1]
    x=rho*c*np.cos(al/c); y=rho*c*np.sin(al/c); z=-rho*np.sqrt(max(0.,1-c*c))
    return np.stack([x,y,z+s_len*np.sqrt(max(0.,1-c*c))],-1)


def bend_along(XY,kap):
    """Bend a flat (x,y) patch round the y axis with curvature kap (x arc length preserved): droop."""
    x,y=XY[...,0],XY[...,1]
    if abs(kap)<1e-5: return np.stack([x,y,np.zeros_like(x)],-1)
    return np.stack([np.sin(kap*x)/kap,y,-(1-np.cos(kap*x))/kap],-1)


def curl_across(XY,kap):
    """Curl the patch round the x axis (y arc length preserved); straight along x."""
    x,y=XY[...,0],XY[...,1]
    if abs(kap)<1e-5: return np.stack([x,y,np.zeros_like(x)],-1)
    return np.stack([x,np.sin(kap*y)/kap,(1-np.cos(kap*y))/kap],-1)


def drape(UV,Rs,press,pleat=1.,N=14):
    """Sheet polar (rho,phi) -> sphere point at geodesic distance rho from the top (radial lines exact).
    press in [0,1] blends from flat-above to pressed; pleats show the true circumferential excess."""
    u,v=UV[...,0],UV[...,1]; rho=np.hypot(u,v)+1e-9; phi=np.arctan2(v,u)
    th=np.minimum(rho/Rs,np.pi*.95)
    sinc=np.where(th>1e-6,np.sin(np.maximum(th,1e-6))/np.maximum(th,1e-6),1.)
    excess=1-sinc                                       # fraction of paper edge with no room
    w=pleat*excess*Rs*.55*(.5+.5*np.sin(N*phi))           # pleat height, outward
    rr=Rs+w
    pz=np.stack([rr*np.sin(th)*np.cos(phi),rr*np.sin(th)*np.sin(phi),rr*np.cos(th)],-1)
    flat=np.stack([u,v,np.full_like(u,Rs+.02)],-1)
    return flat*(1-press)+pz*press


# ---------------------------------------------------------------- 2D bits
def ball_disc(cam,Rs,col=CAN,grid=True,center=np.zeros(3),op=1.):
    """The ball as the house globe: filled disc + faint lat/lon lines (front half only)."""
    b=cam.basis(); v=b[0]; c=cam.P(center,b); k=cam.k.get_value()
    g=VGroup(Circle(radius=Rs*k,stroke_color=INK,stroke_width=6,stroke_opacity=op,fill_color=col,fill_opacity=op).move_to(c))
    if grid:
        def curve(pts):
            seg=[]; out=VGroup()
            for p in pts:
                if np.dot(p,v)>=0: seg.append(cam.P(center+Rs*p,b))
                else:
                    if len(seg)>1: out.add(VMobject(stroke_color=TEAL,stroke_width=2,stroke_opacity=.45*op).set_points_as_corners(seg))
                    seg=[]
            if len(seg)>1: out.add(VMobject(stroke_color=TEAL,stroke_width=2,stroke_opacity=.45*op).set_points_as_corners(seg))
            return out
        for lon in range(0,360,30): g.add(curve([sph(la,lon) for la in np.linspace(-90,90,37)]))
        for lat in (-60,-30,0,30,60): g.add(curve([sph(lat,lo) for lo in np.linspace(0,360,73)]))
    return g


def ant(scale=1.):
    body=VGroup(*[Ellipse(width=w,height=h,color=INK,fill_opacity=1,stroke_width=0).move_to([x,0,0]) for x,w,h in ((-.22,.2,.15),(0,.14,.11),(.18,.22,.17))])
    legs=VGroup(*[Line([x,0,0],[x+dx,dy,0],color=INK,stroke_width=2) for x in (-.05,0,.05) for dx,dy in ((-.08,.14),(-.08,-.14))])
    return VGroup(legs,body).scale(scale)


class Chapter(Scene):
    CH='open'

    def setup_chapter(self):
        self.camera.background_color=BG
        self.sfx=[]; self.drift=[]
        i=CHIDS.index(self.CH); self.T0=BOUND[i]; self.T1=BOUND[i+1]
        self.clk=ValueTracker(self.T0)
        drv=Mobject(); drv.add_updater(lambda m,dt: self.clk.increment_value(dt)); self.add(drv)
        self.floor=Line([-7.75,FLOOR_Y,0],[-6.25,FLOOR_Y,0],color=INK,stroke_width=20)
        d=DeltaCharacter().scale(.82); d.move_to([-7.0,0,0]); d.shift(UP*(FLOOR_Y+.11-d.get_bottom()[1]))
        eyes_h=[e.height for e in d.eyes]
        def blink(m):
            t=self.clk.get_value()%3.3
            for e,h in zip(m,eyes_h): e.stretch_to_fit_height(h*(.15 if 3.14<t<3.26 else 1.))
        d.eyes.add_updater(blink)
        self.delta=d
        self.add(self.floor,d)

    @property
    def t(self): return self.renderer.time+self.T0
    def hit(self,k,t=None): self.sfx.append((self.t if t is None else t,k))   # Shorts-style hit: muted in the long profile
    def reveal(self,k='chime',t=None): self.sfx.append((self.t if t is None else t,'R:'+k))   # a payoff: sounds in both profiles
    def play(self,*anims,fast=False,**kw):
        if PROFILE=='long':
            if anims and all(isinstance(a,Handoff) for a in anims): kw['run_time']=1/MFPS   # nothing changes on screen
            elif not fast and kw.get('run_time') is not None and kw['run_time']<MIN_RT: kw['run_time']=MIN_RT
            rt=kw.get('run_time')
            if rt is not None and self.t+rt>self.T1-1e-3: kw['run_time']=max(1/MFPS,self.T1-self.t)   # never run past the chapter end
        super().play(*anims,**kw)
    def riser(self,d,t=None): self.sfx.append((self.t if t is None else t,f'riser:{d}'))
    def at(self,t):
        dt=t-self.t
        if dt>1e-3: self.wait(dt)
        elif dt<-.06: self.drift.append((round(t,3),round(-dt,3)))
    def finish(self):
        self.at(self.T1)
        (HERE/'audio'/f'sfx_{self.CH}.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'start':self.T0,'end':self.t}))
    def wave(self,dy=.7,dx=.3):
        self.play(self.delta.arm_to(self.delta.get_top()+UP*dy+RIGHT*dx),run_time=.22)
        self.play(self.delta.arm_rest(),run_time=.22)


# ---------------------------------------------------------------- exact geodesic circle on a saddle z=(x^2-y^2)/(2a)
def saddle_z(x,y,a): return (x*x-y*y)/(2*a)


def saddle_geodesic_circle(a,r,n=160,steps=400):
    """Points at surface distance r from the saddle point, by shooting unit-speed geodesics (RK4 on the Monge patch).
    Returns (pts3d, circumference)."""
    def acc(x,y,vx,vy):
        fx,fy=x/a,-y/a; fxx,fyy=1/a,-1/a
        Q=(fxx*vx*vx+fyy*vy*vy)/(1+fx*fx+fy*fy)
        return -fx*Q,-fy*Q
    pts=[]
    h=r/steps
    for th in np.linspace(0,2*np.pi,n,endpoint=False):
        x,y,vx,vy=0.,0.,np.cos(th),np.sin(th)
        for _ in range(steps):
            def f(s): return np.array([s[2],s[3],*acc(*s)])
            s=np.array([x,y,vx,vy])
            k1=f(s); k2=f(s+h/2*k1); k3=f(s+h/2*k2); k4=f(s+h*k3)
            s=s+h/6*(k1+2*k2+2*k3+k4)
            x,y,vx,vy=s
            # renormalise to unit speed in the surface metric
            fx,fy=x/a,-y/a; E=1+fx*fx; F=fx*fy; G=1+fy*fy
            sp=np.sqrt(E*vx*vx+2*F*vx*vy+G*vy*vy); vx/=sp; vy/=sp
        pts.append(np.array([x,y,saddle_z(x,y,a)]))
    P=np.array(pts); C=np.sum(np.linalg.norm(np.roll(P,-1,0)-P,axis=1))
    return P,C
