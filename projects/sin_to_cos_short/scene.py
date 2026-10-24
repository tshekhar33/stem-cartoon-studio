"""Why sin Turns Into cos (v2 redesign, 2026-10-24).

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py SinCosShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py SinCosShort

One continuous object story, one picture at a time:
  1. Hook (0-4.5 s): a glowing sine wave with a tangent "ski" riding it; under it, the ski's steepness draws the
     cosine wave. The whole claim is on frame 0: "steepness of sin ... = cos".
  2. The reason (4.5-7.9 s): the right half of the same wave winds up into a small circle, and the circle's point
     keeps feeding the wave (height = sin). Hard cut to a Ferris wheel B-roll (same circle, same angle), then a
     hard cut back to the circle, now big.
  3. Build (9.7-13 s): the point's motion arrow is the spoke turned a quarter turn (a ghost spoke swings onto it).
  4. Rehook (13-21 s): "At the very top, how fast is it rising? Guess." Zero: the arrow is flat, so the wave is
     flat at its peak.
  5. Aha (21-28 s): the triangle (spoke, height, base) turns a quarter turn and slides onto the point. Its spoke
     lands on the motion arrow and its blue base stands up: the rising speed is the blue side.
  6. Payoff and loop (28-34.9 s): blue side = cos; back to the two waves, the ski sweeps the whole wave ("Always"),
     then restarts so the last frame is frame 0.
Design: vignette background, glowing strokes, one hero object per beat, Lexend type set on a shared baseline,
every element inside the Shorts safe zone (SHORTS_PLAYBOOK_V2.md). Delta only at the hook and the payoff.
"""
from manim import *
import json
import sys
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'src'))
from shorts_style import PALETTES, CX, SAFE_L, SAFE_R, fit_safe, make_T, delta_dark  # noqa: E402

config.frame_height=16; config.frame_width=9
PAL=PALETTES['midnight']
INK,MUTE,BG=PAL['ink'],PAL['mute'],PAL['bg']
SIN,COS,VEL,HOT='#F9D65C','#58C4DD','#5CD0B3','#FC6255'
T=make_T(PAL)
TL=json.loads((HERE/'audio'/'timeline.json').read_text())
ONS=json.loads((HERE/'audio'/'word_onsets.json').read_text())
TOTAL=TL['duration']+.3
BG_IMG=ROOT/'assets'/'backgrounds'/'midnight_vignette_1080x1920.png'

# ---------------- word cues (s). Measured: audio/word_onsets.json (voiced segments) and audio/word_times.json ----------
W=dict(cosine=ONS['h1'][1], no_coinc=ONS['l1'][0], reason=ONS['l1'][1], circle=5.38,
       height=7.34, point=7.87, motion=10.18, quarter=ONS['c2'][3], turn=11.66, spoke=12.58,
       top=14.17, rising=15.29, guess=ONS['r1'][2], zero=ONS['r2'][0], sideways=ONS['r2'][1], wave=19.7, flat=ONS['r2'][3], peak=20.55,
       now=ONS['p1'][0], quarter2=22.62, its_flat=ONS['p1'][1], stands=24.85, how_fast=ONS['p1'][4], grows=ONS['p1'][6],
       flat2=28.6, cos2=29.45, so=ONS['p2'][2], cos3=31.38, always=ONS['p2'][3], follow=33.17)

# ---------------- layout (safe box: x -4.05 ... 3.24, y -4.0 ... 6.4) ----------------
TOP_Y=5.55; CAP_Y=-3.0                     # headline slot, caption slot
X0,X1=SAFE_L+.35,SAFE_R-.35; SPAN=3*PI; SX=(X1-X0)/SPAN
Y1,A1=2.85,1.15                            # the sine wave
Y2,A2=-1.15,1.15                           # its steepness: the cosine wave
RS=A1; OS=np.array([X1-RS,Y1,0]); XS=OS[0]-RS-.4   # the small circle that feeds the wave; wave head at x = XS
TH0=((XS-X0)/SX)%TAU                       # its starting angle: the fed wave equals the hook's wave on frame one
O=np.array([CX,1.1,0]); R=2.25             # the big circle
FO=np.array([CX,1.45,0]); FR=2.5           # the Ferris wheel (B-roll)
TOP=4*PI+PI/2; AHA=4*PI+.6                 # rehook angle (the very top); aha angle (cos .83, sin .56: legs clearly unequal)


def unit(v): return v/np.linalg.norm(v)
def rot(v,a): return np.array([v[0]*np.cos(a)-v[1]*np.sin(a),v[0]*np.sin(a)+v[1]*np.cos(a),0])
def glow(m,color,w,op=1.):
    """Neon stroke: three soft halos under a crisp core (op scales every layer)."""
    return VGroup(*[m.copy().set_stroke(color,w*k,a*op) for k,a in ((6.,.05),(3.6,.10),(2.1,.22),(1.,1.))])
def gdot(p,color,r=.13,op=1.):
    return VGroup(*[Dot(p,radius=r*s,color=color,fill_opacity=o*op) for s,o in ((3.6,.05),(2.4,.10),(1.6,.24),(1.,1.))])
def line_pts(f,a,b,n=200):
    return VMobject().set_points_smoothly([f(t) for t in np.linspace(a,b,n)])
def wave1(t): return np.array([X0+SX*t,Y1+A1*np.sin(t),0])
def wave2(t): return np.array([X0+SX*t,Y2+A2*np.cos(t),0])
def arrow(p,q,color,op=1.,w=7):
    d=unit(q-p); tip=Triangle(fill_color=color,fill_opacity=op,stroke_width=0).scale(.2).rotate(np.arctan2(d[1],d[0])-PI/2)
    tip.move_to(q-d*.2)                    # circumradius .2: the tip vertex lands on q
    return VGroup(glow(Line(p,q-d*.25),color,w,op),tip)


DESC=set('gjpqy,;'); FLOAT=set('=+-')
def _metrics(t,s):
    ch=[c for c in s if not c.isspace()]
    if len(ch)!=len(t.submobjects): return t.get_bottom()[1],None
    base=[g.get_bottom()[1] for c,g in zip(ch,t) if c not in DESC|FLOAT]
    xh=[g.height for c,g in zip(ch,t) if c in 'acemnorsuvwxz']
    return (float(np.median(base)) if base else None),(float(np.median(xh)) if xh else None)
def row(*parts,y):
    """One line of type on a shared baseline (Lexend, palette colours): a word space between parts, a thin space
    around '='; '=' sits at the middle of the x-height."""
    ts=[T(s,sz,c) for s,sz,c in parts]
    g=VGroup(*ts)
    for k in range(1,len(ts)):
        a,b=parts[k-1],parts[k]
        gap=.22 if FLOAT&{a[0].strip(),b[0].strip()} else .005*min(a[1],b[1])
        ts[k].next_to(ts[k-1],RIGHT,buff=gap)
    m=[_metrics(t,s) for t,(s,_,_) in zip(ts,parts)]
    xh=max([x for _,x in m if x] or [.5])
    for t,(b,_),(s,_,_) in zip(ts,m,parts):
        if s.strip() in FLOAT: t.move_to([t.get_x(),xh*.5,0])
        elif b is not None: t.shift(DOWN*b)
    return fit_safe(g).move_to([CX,y,0])
def swap(old,new):
    return Succession(FadeOut(old,shift=UP*.1,run_time=.16),FadeIn(new,shift=UP*.18,run_time=.26))
def sched(keys):
    """Piecewise schedule [(t, value, ease)], ease in (None, 'io', 'out'); a key may jump (same t twice)."""
    E={None:lambda u:u,'io':smooth,'out':lambda u:1-(1-u)**2}
    def f(t):
        if t<=keys[0][0]: return keys[0][1]
        for (t0,a0,_),(t1,a1,e) in zip(keys,keys[1:]):
            if t<=t1: return a1 if t1<=t0 else a0+(a1-a0)*E[e]((t-t0)/(t1-t0))
        return keys[-1][1]
    return f


# the point's angle and the ski's position, as functions of time (one continuous motion across the cuts)
T_FEED,T_CUT1,T_CUT2=5.5,7.85,9.35
TH=sched([(0,TH0,None),(T_FEED,TH0,None),(T_CUT1,TH0+3.6,None),(T_CUT2,TH0+5.85,None),(13.3,TOP-.35,None),(14.1,TOP,'out'),
          (17.8,TOP,None),(18.4,TOP+.25,'io'),(19.0,TOP,'io'),(W['now'],TOP,None),(W['now']+.9,AHA,'io')])
T_SWEEP=W['so']+.5
SKI0,SKI1=.45,3*PI-.45                    # the ski's range in the payoff: its tangent bar stays inside the safe box
TC=sched([(0,.8,None),(4.55,.8+1.3*4.55,None),(4.56,SKI0,None),(T_SWEEP,SKI0,None),(W['follow']-.2,SKI1,'io'),(W['follow']-.01,SKI1,None),
          (W['follow'],SKI0,None),(W['follow']+.25,SKI0,None),(TOTAL,.8,None)])


class SinCosShort(Scene):
    def construct(self):
        self.sfx=[]; self.drift=[]
        bg=ImageMobject(str(BG_IMG)).scale_to_fit_height(16).move_to(ORIGIN); bg.set_z_index(-100); self.add(bg)
        # the frame clock: the renderer's time is the timestamp of the frame being drawn (a dt sum loses a frame per play)
        clk=ValueTracker(0.)
        drv=Mobject(); drv.add_updater(lambda m,dt: clk.set_value(self.renderer.time)); self.add(drv)
        th=lambda: TH(clk.get_value())

        # =============== 1. HOOK: the ski on the sine wave; its steepness draws the cosine ===============
        w_op=ValueTracker(1.)
        sinw=glow(line_pts(wave1,0,SPAN),SIN,7)
        axis1=DashedLine([X0,Y1,0],[X1,Y1,0],color=MUTE,stroke_width=2,dash_length=.1,stroke_opacity=.35)
        axis2=DashedLine([X0,Y2,0],[X1,Y2,0],color=MUTE,stroke_width=2,dash_length=.1,stroke_opacity=.35)
        def moving():
            o=w_op.get_value(); t=TC(clk.get_value()); g=VGroup()
            if o<.01: return g
            p=wave1(t); q=wave2(t)
            if t>.02: g.add(glow(line_pts(wave2,0,t,max(4,int(40*t))),COS,7,o))
            g.add(DashedLine(p,q,color=INK,stroke_width=2.5,dash_length=.12,stroke_opacity=.3*o))
            d=unit(np.array([SX,A1*np.cos(t),0]))
            g.add(glow(Line(p-d*.95,p+d*.95),INK,6,o))
            g.add(gdot(p,SIN,.12,o),gdot(q,COS,.13,o))
            return g
        mv=always_redraw(moving)
        def hook_text():
            head=row(('steepness of',72,INK),('sin',124,SIN),y=TOP_Y)
            tag=T('its steepness',38,MUTE,weight=NORMAL)
            tag=VGroup(SurroundingRectangle(tag,buff=.12,corner_radius=.12,stroke_width=0,fill_color=BG,fill_opacity=.9),tag)
            tag.move_to([X0+tag.width/2,(Y1-A1+Y2+A2)/2,0])
            eqc=row(('=',110,INK),('cos',130,COS),y=CAP_Y)
            return head,tag,eqc
        head,tag,eqcos=hook_text()
        delta=delta_dark(PAL,.95).move_to([SAFE_L+.7,CAP_Y-.15,0])
        eqcos.shift(RIGHT*.35)
        self.add(axis1,axis2,sinw,mv,head,tag,eqcos,delta)
        self.hit('whoosh',0.); self.hit('stamp',0.)
        self.play(delta.arm_to(np.array([X0+SX*1.6,Y2+.5,0])),run_time=1.2)
        self.at(W['cosine']-.05)
        self.play(eqcos.animate(rate_func=there_and_back).scale(1.14),Flash(eqcos[1].get_right()+RIGHT*.1,color=COS,line_length=.25,flash_radius=.5),run_time=.6)
        self.hit('ding',self.t-.55)
        # 'That's no coincidence. The reason is a circle.'
        self.at(W['no_coinc'])
        self.play(FadeOut(delta,scale=.85),run_time=.5)

        # =============== 2. THE REASON: the wave's right half winds up into a circle that keeps feeding it ===============
        why=row(('the reason:',70,INK),('a circle',112,INK),y=TOP_Y)
        right=glow(line_pts(wave1,(XS-X0)/SX,SPAN),SIN,7)
        small=glow(Arc(radius=RS,start_angle=TH0,angle=TAU,arc_center=OS),SIN,6)
        s_op=ValueTracker(0.); sh_op=ValueTracker(0.)
        def feeder():
            a=th(); o=s_op.get_value(); p=OS+RS*np.array([np.cos(a),np.sin(a),0]); g=VGroup()
            g.add(glow(line_pts(lambda x:np.array([x,Y1+A1*np.sin(a+(x-XS)/SX),0]),X0,XS,120),SIN,7))
            hd=np.array([XS,p[1],0])
            g.add(DashedLine(p,hd,color=INK,stroke_width=2.5,dash_length=.1,stroke_opacity=.45*o))
            g.add(Line(OS,p,color=INK,stroke_width=4,stroke_opacity=o))
            if sh_op.get_value()>.01: g.add(glow(Line([p[0],OS[1],0],p),SIN,6,sh_op.get_value()))
            g.add(Dot(OS,radius=.05,color=INK,fill_opacity=o),gdot(hd,SIN,.1),gdot(p,SIN,.12,o))
            return g
        fd=always_redraw(feeder)
        self.at(W['reason']-.05)
        ski=mv.copy().clear_updaters()          # the ski and its trace, frozen, fade with the cosine
        self.remove(sinw,mv); self.add(fd,right,ski)
        self.hit('whoosh')
        self.play(swap(head,why),FadeOut(VGroup(axis2,tag,eqcos,ski),shift=DOWN*.2),
                  ReplacementTransform(right,small),axis1.animate.set_stroke(opacity=.18),
                  s_op.animate.set_value(1.),run_time=max(.3,T_FEED-self.t),rate_func=smooth)
        # 'A sine wave is just the height of a point going round and round.'
        hs=row(('height',100,INK),('=',100,INK),('sin',120,SIN),y=CAP_Y)
        self.at(W['height']-.08)
        self.play(sh_op.animate.set_value(1.),FadeIn(hs,shift=UP*.2),run_time=.4); self.hit('pop')

        # ----- B-roll (hard cut): a Ferris wheel, same angle; its red cabin's height is the yellow line -----
        fz=ValueTracker(1.06)
        def ferris():
            a=th(); g=VGroup(); gy=FO[1]-FR-.75
            g.add(Line([SAFE_L+.25,gy,0],[SAFE_R-.25,gy,0],color=MUTE,stroke_width=3,stroke_opacity=.6))
            for sx in (-1,1): g.add(Line(FO,[FO[0]+sx*1.45,gy,0],color='#5A6272',stroke_width=12))
            g.add(Line([FO[0]-.95,gy+.75,0],[FO[0]+.95,gy+.75,0],color='#5A6272',stroke_width=7))
            g.add(Circle(radius=FR,color='#AEB6C4',stroke_width=7).move_to(FO),Circle(radius=FR-.2,color='#7D8696',stroke_width=2.5).move_to(FO))
            for k in range(12):
                b=a+k*TAU/12; q=FO+FR*np.array([np.cos(b),np.sin(b),0])
                g.add(Line(FO,q,color='#7D8696',stroke_width=2,stroke_opacity=.75))
            for k in range(24):
                b=a+(k+.5)*TAU/24; g.add(Dot(FO+(FR-.1)*np.array([np.cos(b),np.sin(b),0]),radius=.04,color=SIN,fill_opacity=.85))
            for k in range(12):
                b=a+k*TAU/12; q=FO+FR*np.array([np.cos(b),np.sin(b),0])
                g.add(Line(q,q+DOWN*.2,color='#AEB6C4',stroke_width=3),
                      RoundedRectangle(width=.46,height=.4,corner_radius=.1,stroke_width=0,fill_color=HOT if k==0 else '#5A6272',fill_opacity=1).move_to(q+DOWN*.38))
            q=FO+FR*np.array([np.cos(a),np.sin(a),0])
            g.add(DashedLine(FO+LEFT*FR,FO+RIGHT*FR,color=MUTE,stroke_width=2,dash_length=.1,stroke_opacity=.5),
                  glow(Line([q[0],FO[1],0],q),SIN,6),Dot(FO,radius=.12,color=INK))
            return g.scale(fz.get_value(),about_point=FO)
        fw=always_redraw(ferris)
        self.at(T_CUT1)
        self.remove(fd,small,axis1); self.add(fw); self.hit('whoosh',self.t-.05)
        self.play(fz.animate.set_value(1.),run_time=T_CUT2-T_CUT1-.02,rate_func=linear)

        # ----- hard cut back: the same circle, big -----
        sp_op=ValueTracker(1.); h_op=ValueTracker(1.); b_op=ValueTracker(0.); f_op=ValueTracker(0.); v_len=ValueTracker(0.)
        ra_op=ValueTracker(0.); gk=ValueTracker(0.); gr=ValueTracker(0.); g_op=ValueTracker(0.); sp_w=ValueTracker(1.)
        circ=glow(Circle(radius=R).move_to(O),SIN,7)
        def rig():
            a=th(); p=O+R*np.array([np.cos(a),np.sin(a),0]); X=np.array([p[0],O[1],0]); vv=R*np.array([-np.sin(a),np.cos(a),0]); g=VGroup()
            g.add(DashedLine(O+LEFT*R,O+RIGHT*R,color=MUTE,stroke_width=2,dash_length=.1,stroke_opacity=.3))
            if f_op.get_value()>.01: g.add(Polygon(O,X,p,stroke_width=0,fill_color=INK,fill_opacity=.09*f_op.get_value()))
            if b_op.get_value()>.01: g.add(glow(Line(O,X),COS,7,b_op.get_value()))
            if h_op.get_value()>.01: g.add(glow(Line(X,p),SIN,7,h_op.get_value()))
            g.add(Line(O,p,color=INK,stroke_width=6*sp_w.get_value(),stroke_opacity=sp_op.get_value()))
            if g_op.get_value()>.01:               # ghost spoke: turns a quarter turn about the centre, then slides out to the point
                s=O+gk.get_value()*(p-O)
                g.add(DashedLine(s,s+rot(p-O,gr.get_value()*PI/2),color=INK,stroke_width=5,dash_length=.14,stroke_opacity=.85*g_op.get_value()))
            if v_len.get_value()>.02: g.add(arrow(p,p+vv*v_len.get_value(),VEL))
            if ra_op.get_value()>.01:
                u1=unit(O-p)*.36; u2=unit(vv)*.36
                g.add(VMobject(stroke_color=INK,stroke_width=5,stroke_opacity=ra_op.get_value()).set_points_as_corners([p+u1,p+u1+u2,p+u2]))
            g.add(Dot(O,radius=.07,color=INK),gdot(p,SIN,.14))
            return g
        rg=always_redraw(rig)
        self.at(T_CUT2)
        self.remove(fw); self.add(circ,rg); self.hit('whoosh',self.t-.05)
        # 'And its motion always points a quarter turn away from the spoke.'
        mo=row(('its',76,INK),('motion',112,VEL),y=TOP_Y)
        self.at(W['motion']-.1)
        self.play(swap(why,mo),v_len.animate.set_value(1.),run_time=.6); self.hit('swipe')
        qt=row(('¼ turn',108,VEL),('from the spoke',76,INK),y=CAP_Y)
        self.at(W['quarter']-.3)
        self.play(g_op.animate.set_value(1.),gr.animate.set_value(1.),swap(hs,qt),run_time=.5,rate_func=smooth); self.hit('swipe')
        self.play(gk.animate.set_value(1.),run_time=.4,rate_func=smooth)
        self.play(ra_op.animate.set_value(1.),g_op.animate.set_value(0.),run_time=.35); self.hit('stamp')
        self.at(W['spoke']-.05)
        self.play(sp_w.animate(rate_func=there_and_back).set_value(2.),run_time=.5)

        # =============== mid-roll rehook: at the very top, how fast is it rising? ===============
        top=row(('rising speed:',80,INK),('?',130,SIN),y=TOP_Y)
        self.at(13.3)
        self.play(swap(mo,top),FadeOut(qt,shift=DOWN*.2),run_time=.6); self.hit('swipe')
        chips=VGroup(*[VGroup(RoundedRectangle(width=2.0,height=.92,corner_radius=.46,stroke_color=INK,stroke_width=4,fill_color='#0E1015',fill_opacity=1),
                               T(t_,50,INK)) for t_ in ('fast','slow','zero')]).arrange(RIGHT,buff=.3)
        for c_ in chips: c_[1].move_to(c_[0])
        fit_safe(chips).move_to([CX,CAP_Y,0])
        self.at(W['rising']-.1)
        self.play(LaggedStart(*[FadeIn(c_,scale=1.15) for c_ in chips],lag_ratio=.25),run_time=.6)
        for k in range(3): self.hit('pop',self.t-.55+.15*k)
        # the guess: a highlight runs over the chips while the viewer decides
        self.at(W['guess']+.15)
        for k in (0,1,2,0):
            self.play(chips[k][0].animate(rate_func=there_and_back).set_stroke(SIN,7),run_time=.22); self.hit('tick',self.t-.2)
        # 'Zero. It's moving sideways. That's why the wave is flat at its peak.'
        z=row(('rising speed:',80,INK),('0',130,SIN),y=TOP_Y)
        self.at(W['zero']-.06)
        self.play(chips[2][0].animate.set_stroke(SIN,7).set_fill(SIN,.18),chips[2][1].animate.set_color(SIN),
                  chips[0].animate.set_opacity(.25),chips[1].animate.set_opacity(.25),ReplacementTransform(top,z),run_time=.45); self.hit('stamp')
        def mini(t): return np.array([CX-2.6+t*(5.2/TAU),CAP_Y+.05+.6*np.sin(t),0])
        mw=glow(line_pts(mini,0,TAU),SIN,5)
        pk=mini(PI/2); flat=glow(Line(pk+LEFT*.85,pk+RIGHT*.85),INK,5); pkd=gdot(pk,SIN,.11)
        self.at(W['wave']-.15)
        self.play(FadeOut(chips,shift=DOWN*.2),FadeIn(mw,shift=UP*.2),run_time=.45); self.hit('swipe')
        self.at(W['flat']-.08)
        self.play(GrowFromCenter(flat),FadeIn(pkd,scale=2),run_time=.4); self.hit('pop')
        self.at(W['peak']-.05)
        self.play(Flash(pk,color=SIN,line_length=.22,flash_radius=.4),run_time=.5); self.hit('ding')

        # =============== 3. AHA: turn the triangle a quarter turn and slide it onto the point ===============
        tf=row(('turn it',84,INK),('¼',124,VEL),y=TOP_Y)
        self.at(W['now']-.05)
        self.play(FadeOut(VGroup(mw,flat,pkd),shift=DOWN*.2),swap(z,tf),ra_op.animate.set_value(0.),b_op.animate.set_value(1.),f_op.animate.set_value(1.),run_time=.6)
        self.hit('swipe',self.t-.6)
        pa=O+R*np.array([np.cos(AHA),np.sin(AHA),0]); Xa=np.array([pa[0],O[1],0]); va=R*np.array([-np.sin(AHA),np.cos(AHA),0])
        tri=VGroup(Polygon(O,Xa,pa,stroke_width=0,fill_color=INK,fill_opacity=.16),
                   glow(Line(O,Xa),COS,8),glow(Line(Xa,pa),SIN,8),Line(O,pa,color=INK,stroke_width=7))
        self.at(W['now']+.95)
        self.add(tri); self.hit('whoosh')
        self.play(Rotate(tri,PI/2,about_point=O),run_time=.7,rate_func=smooth); self.hit('swipe')
        self.play(tri.animate.shift(pa-O),run_time=.45,rate_func=smooth); self.hit('stamp')
        self.play(Flash(pa+va,color=VEL,line_length=.22,flash_radius=.4),tri[3].animate.set_stroke(VEL,9),run_time=.4)
        # 'Its flat side stands up, and that is exactly how fast the height grows.'
        top_b=pa+np.array([0,R*np.cos(AHA),0])
        self.at(W['its_flat']-.05)
        self.play(ShowPassingFlash(glow(Line(O,Xa),'#BDEBF7',9),time_width=.6),ShowPassingFlash(glow(Line(pa,top_b),'#BDEBF7',9),time_width=.6),run_time=.8); self.hit('pop')
        chev=Triangle(fill_color=COS,fill_opacity=1,stroke_width=0).scale(.2).move_to(top_b+UP*.32)
        self.at(W['stands']-.1)
        self.play(GrowFromPoint(chev,top_b),run_time=.35)
        rs=VGroup(row(('rising speed',72,INK),y=CAP_Y+.65),row(('=',110,INK),('blue side',110,COS),y=CAP_Y-.25))
        self.at(W['how_fast']-.08)
        self.play(FadeIn(rs,shift=UP*.2),Flash(top_b,color=COS,line_length=.22,flash_radius=.45),run_time=.5); self.hit('stamp')
        self.at(W['grows']-.1)
        self.play(chev.animate(rate_func=there_and_back).shift(UP*.18),ShowPassingFlash(glow(Line(pa,top_b),'#BDEBF7',9),time_width=.6),run_time=.6)

        # =============== payoff: the flat side is the cosine; back to the two waves (loop) ===============
        bc=row(('blue side',100,COS),('=',100,INK),('cos',130,COS),y=CAP_Y)
        self.at(W['flat2']-.1)
        self.play(ShowPassingFlash(glow(Line(O,Xa),'#BDEBF7',9),time_width=.6),run_time=.6)
        self.at(W['cos2']-.08)
        self.play(swap(rs,bc),run_time=.45); self.hit('stamp'); self.hit('ding',self.t+.05)
        head2,tag2,eqcos2=hook_text(); eqcos2.shift(RIGHT*.35)
        sinw2=glow(line_pts(wave1,0,SPAN),SIN,7)
        axis1.set_stroke(opacity=.35)
        self.at(W['so']-.05)
        w_op.set_value(0.); self.add(mv)
        self.hit('whoosh')
        self.play(FadeOut(VGroup(circ,tri,chev,bc),scale=.92),FadeOut(rg),FadeIn(VGroup(sinw2,axis1,axis2,tag2)),
                  swap(tf,head2),w_op.animate.set_value(1.),run_time=.5,rate_func=smooth)
        self.hit('riser:1.6',T_SWEEP)
        self.at(W['cos3']-.08)
        self.play(FadeIn(eqcos2,shift=UP*.2,scale=1.15),run_time=.4); self.hit('stamp')
        delta2=delta_dark(PAL,.95).move_to([SAFE_L+.7,CAP_Y-.15,0])
        self.at(W['always']-.06)
        self.play(FadeIn(delta2,scale=.85),run_time=.4); self.hit('pop')
        self.play(delta2.arm_to(np.array([X0+SX*1.6,Y2+.5,0])),run_time=.35)
        # 'Follow, and remember.' The ski restarts at the wave's start: the last frame is frame 0.
        self.at(W['follow']-.25)
        self.play(w_op.animate.set_value(0.),run_time=.24)
        self.play(w_op.animate.set_value(1.),run_time=.3); self.hit('swipe',self.t-.3)
        self.play(delta2.arm_rest(),run_time=.6)
        self.at(TOTAL)
        (HERE/'audio'/'sfx_events.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'end':self.t}))

    @property
    def t(self): return self.renderer.time
    def hit(self,k,t=None): self.sfx.append((self.t if t is None else t,k))
    def at(self,t):
        dt=t-self.t
        if dt>1e-3: self.wait(dt)
        elif dt<-.06: self.drift.append((round(t,3),round(-dt,3)))
