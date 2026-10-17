"""Thales backwards: 'Two straight edges just drew a perfect circle.' (same-object follow-up to the Thales Short)

Proof:  manim -r 540,960  --fps 30 --disable_caching scene.py ConverseShort
Master: manim -r 1080,1920 --fps 60 --disable_caching scene.py ConverseShort

House formula (RETENTION_PLAYBOOK.md, 2026-10-17 evidence): impossible claim against a known rule
(straight edges cannot draw a circle) proved on screen by ~2 s; one big object (two pins + a carpenter's
square); no letters; serif MathTex headlines; one-move proof (spin the triangle half a turn -> rectangle);
honest limit (wider angle sinks inside, narrower drifts outside); loop.
Geometry is exact: the vertex of an angle theta whose arms pass through pins A,B lies on the circle through
A,B with centre (0, oy + R cot theta) and radius R / sin theta; theta = 90 gives the circle on AB as diameter.
"""
from manim import *
import json
import sys
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'src'))
from characters.delta import DeltaCharacter

config.frame_height=16; config.frame_width=9
BG='#F7F3E8'; INK='#16243A'; TEAL='#18A6A6'; YELLOW='#F4C542'; CORAL='#EF6A67'; GOLD='#D9A21B'; PAPER='#FFFDF6'
TL=json.loads((HERE/'audio'/'timeline.json').read_text())
LINES={l['id']:l for l in TL['lines']}
ONS=json.loads((HERE/'audio'/'word_onsets.json').read_text())
TOTAL=TL['duration']+.3


def cue(lid,word=None,nth=1):
    l=LINES[lid]
    if word is None: return l['start']
    i=-1
    for _ in range(nth): i=l['text'].index(word,i+1)
    return l['start']+(l['end']-l['start'])*i/len(l['text'])


def tex(s,size=72,color=INK): return MathTex(s,font_size=size,color=color)
def head(s,size=100,color=INK): return MathTex(r'\text{'+s+'}',font_size=size,color=color)
def fit(m,w=8.3):
    if m.width>w: m.scale_to_fit_width(w)
    return m
def unit(v): return v/np.linalg.norm(v)
def swap(old,new,mode='shift'):
    kw=dict(shift=UP*.3) if mode=='shift' else dict(scale=1.35)
    return Succession(FadeOut(old,shift=UP*.3,run_time=.14),FadeIn(new,run_time=.22,**kw))
def spring(t): return 1-np.exp(-6.5*t)*np.cos(10.5*t) if t<1 else 1.
def ang(P,A,B):
    a,b=unit(A-P),unit(B-P); return np.degrees(np.arccos(np.clip(np.dot(a,b),-1,1)))


OY=-0.4; R=3.5; HY=5.6
O=np.array([0.,OY,0]); A=np.array([-R,OY,0]); B=np.array([R,OY,0])


def locus(theta,u):
    """Vertex of an angle theta (deg) whose arms pass through A and B; u in (0,1) runs over the upper arc
    from B to A (u outside [0,1] continues round the same circle)."""
    th=np.radians(theta); C=np.array([0.,OY+R/np.tan(th),0]); r=R/np.sin(th)
    pa=np.arctan2(*(A-C)[1::-1]); pb=np.arctan2(*(B-C)[1::-1])
    if pa<pb: pa+=2*PI
    psi=pb+u*(pa-pb)
    return C+r*np.array([np.cos(psi),np.sin(psi),0])


class ConverseShort(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.sfx=[]; self.drift=[]
        floor=Line([-4.6,-4.75,0],[-3.3,-4.75,0],color=INK,stroke_width=22)
        delta=DeltaCharacter().scale(.95); delta.move_to([-3.95,0,0]); delta.shift(UP*(-4.75+.12-delta.get_bottom()[1]))
        eyes_h=[e.height for e in delta.eyes]
        clk=ValueTracker(0.)
        drv=Mobject(); drv.add_updater(lambda m,dt: clk.increment_value(dt)); self.add(drv)   # keeps waits live
        def blink(m):
            t=clk.get_value()%3.3
            for e,h in zip(m,eyes_h): e.stretch_to_fit_height(h*(.15 if 3.14<t<3.26 else 1.))
        delta.eyes.add_updater(blink)

        th=ValueTracker(90.); u=ValueTracker(160/180)
        P=lambda: locus(th.get_value(),u.get_value())
        sq_op=ValueTracker(1.)
        def square():
            p=P(); o=sq_op.get_value(); g=VGroup()
            for X in (A,B):
                d=X-p
                if np.linalg.norm(d)<.08: continue
                end=X+unit(d)*.8
                g.add(Line(p,end,color=INK,stroke_width=34,stroke_opacity=o),Line(p,end,color=YELLOW,stroke_width=24,stroke_opacity=o))
            if np.linalg.norm(A-p)>.6 and np.linalg.norm(B-p)>.6:
                a_,b_=unit(A-p)*.42,unit(B-p)*.42
                g.add(VMobject(stroke_color=INK,stroke_width=6,stroke_opacity=o).set_points_as_corners([p+a_,p+a_+b_,p+b_]))
            g.add(Dot(p,radius=.13,color=CORAL,fill_opacity=o))
            return g
        sq=always_redraw(square)
        rd_op=ValueTracker(0.)
        def readout():
            p=P(); a=ang(p,A,B); o=rd_op.get_value()
            if np.linalg.norm(A-p)<.6 or np.linalg.norm(B-p)<.6: o=0
            bis=unit(unit(A-p)+unit(B-p)); pos=p-bis*.85
            if pos[1]>4.45: pos=p+bis*1.25        # keep clear of the headline: sit inside the angle
            return tex(f'{a:.0f}^\\circ',68,INK if abs(a-90)<.6 else CORAL).move_to(pos).set_opacity(o)
        rd=always_redraw(readout)
        pins=VGroup(*[VGroup(Circle(radius=.2,color=INK,stroke_width=6,fill_color='#B9C3CC',fill_opacity=1),Dot(radius=.06,color=INK)).move_to(X) for X in (A,B)])
        # the trail: the arc the corner has swept so far (exact circle on AB)
        t0=ValueTracker(160.); t1=ValueTracker(160.); tr_op=ValueTracker(1.)
        def trail():
            a0,a1=t0.get_value(),t1.get_value()
            if abs(a1-a0)<.5: return VMobject()
            return Arc(radius=R,start_angle=np.radians(a0),angle=np.radians(a1-a0),arc_center=O,color=CORAL,stroke_width=12,stroke_opacity=tr_op.get_value())
        trl=always_redraw(trail)
        def follow(m): t1.set_value(np.degrees(np.arctan2(*(P()-O)[1::-1])) if P()[1]>=OY-1e-6 else 360+np.degrees(np.arctan2(*(P()-O)[1::-1])))
        tracker=Mobject(); tracker.add_updater(follow)

        h0=fit(head('straight edges',104)).move_to([0,HY,0])
        self.add(floor,delta,trl,sq,pins,rd,h0,tracker)

        # ---------------- HOOK: the corner sweeps a full circle by ~2 s ----------------
        self.hit('whoosh',0.); self.hit('stamp',0.)
        self.riser(1.6,0.)
        t_circ=ONS['h1'][1]+.45
        # wrap t1 continuously: upper half 160 -> 0, then lower half 360 -> 200
        self.play(u.animate.set_value(0.),run_time=.95,rate_func=smooth)
        tracker.clear_updaters()
        t0.set_value(0.); t1.set_value(160.)       # upper arc done: [0,160]
        lo0=ValueTracker(360.)
        def lower():
            a=lo0.get_value()
            if a>359.5: return VMobject()
            return Arc(radius=R,start_angle=np.radians(a),angle=np.radians(360-a),arc_center=O,color=CORAL,stroke_width=12,stroke_opacity=tr_op.get_value())
        lw=always_redraw(lower); self.add(lw)
        tracker2=Mobject(); tracker2.add_updater(lambda m: lo0.set_value(360+np.degrees(np.arctan2(*(P()-O)[1::-1])) if P()[1]<OY-1e-6 else 360.))
        self.add(tracker2)
        self.play(u.animate.set_value(-160/180),run_time=max(.5,t_circ-.35-self.t),rate_func=smooth)
        tracker2.clear_updaters()
        circ=Circle(radius=R,color=CORAL,stroke_width=12).move_to(O).rotate(PI)
        h1=fit(VGroup(head('straight edges',96),VGroup(tex(r'\to',110,CORAL),head('perfect circle',104,CORAL)).arrange(RIGHT,buff=.25)).arrange(DOWN,buff=.12)).move_to([0,HY-.15,0])
        self.play(Create(circ),FadeOut(h0,run_time=.1),FadeIn(h1,scale=1.3,run_time=.25),run_time=.45); self.hit('stamp'); self.hit('ding',self.t+.05)
        self.remove(trl,lw)
        self.play(u.animate.set_value(-120/180),run_time=.5,rate_func=smooth)

        # ---------------- 'Push a right angle against two pins. Wherever it slides, ... one circle.' ----------------
        ra=fit(VGroup(head('a right angle',96),tex(r'90^\circ',120,TEAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(ONS['h2'][0]-.05)
        self.play(u.animate.set_value(.62),swap(h1,ra),rd_op.animate.set_value(1.),run_time=.5,rate_func=smooth); self.hit('stamp')
        pinh=fit(head('two pins',104,INK)).move_to([0,HY,0])
        self.at(ONS['h2'][1]-.05)
        self.play(swap(ra,pinh),Flash(A,color=YELLOW,line_length=.25,flash_radius=.4),Flash(B,color=YELLOW,line_length=.25,flash_radius=.4),run_time=.4); self.hit('click'); self.hit('click',self.t+.12)
        self.at(ONS['h2'][2]-.05)
        self.hit('whoosh')
        for v,d in ((.15,.55),(.85,.6),(.4,.45)):
            self.play(u.animate.set_value(v),run_time=d,rate_func=smooth); self.hit('tick')
        one=fit(VGroup(head('stays on',96),head('one circle',108,CORAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('h2','one circle')-.1)
        self.play(swap(pinh,one,'scale'),circ.animate.set_stroke(width=16),run_time=.36); self.hit('stamp')
        self.play(circ.animate.set_stroke(width=12),u.animate.set_value(.66),run_time=.7,rate_func=smooth)

        # ---------------- LOCK-IN: Thales, backwards ----------------
        tb=fit(VGroup(head("Thales' rule",96,TEAL),head('backwards',108,CORAL)).arrange(DOWN,buff=.12)).move_to([0,HY,0])
        self.at(ONS['l1'][0]-.05)
        self.play(Succession(FadeOut(one,shift=UP*.3,run_time=.14),FadeIn(tb[0],shift=UP*.3,run_time=.22)),run_time=.36); self.hit('swipe')
        self.at(ONS['l1'][1]-.05)
        bw=tb[1]
        self.play(FadeIn(bw,scale=1.3),run_time=.3); self.hit('stamp')
        self.play(Rotate(bw,PI,axis=UP),run_time=.3)
        self.play(Rotate(bw,PI,axis=UP),run_time=.3)
        self.at(cue('l1','I never')-.1)
        self.play(delta.arm_to(delta.get_top()+UP*.6+RIGHT*.15),delta.surprised(),run_time=.25)
        self.play(delta.arm_rest(),run_time=.25)

        # ---------------- BODY: join the corner to the middle ----------------
        M=O.copy()
        self.at(cue('b1a')+.02)
        why=fit(head("here's why",104)).move_to([0,HY,0])
        self.play(swap(tb,why),circ.animate.set_stroke(opacity=.25),rd_op.animate.set_value(0.),run_time=.36)
        mid=fit(head('the middle',104,GOLD)).move_to([0,HY,0])
        mdot=Dot(M,radius=.15,color=GOLD).set_stroke(INK,3)
        self.at(cue('b1a','middle')-.1)
        Pf=P()
        pm=DashedLine(Pf,M,color=INK,stroke_width=7,dash_length=.16)
        self.play(swap(why,mid),FadeIn(mdot,scale=2.2),Create(pm),run_time=.45); self.hit('pop')

        # ---------------- spin the triangle half a turn: a rectangle ----------------
        tri=Polygon(A,Pf,B,stroke_color=INK,stroke_width=5,fill_color=TEAL,fill_opacity=.45)
        Pp=2*M-Pf
        spin=fit(head('half a turn',104,TEAL)).move_to([0,HY,0])
        self.at(ONS['b1b'][0]-.05)
        self.play(FadeIn(tri),swap(mid,spin),run_time=.36); self.hit('pop')
        self.bring_to_front(sq,pins,mdot)
        cp=tri.copy().set_fill(CORAL,.45)
        self.at(cue('b1b','half a turn')-.1)
        self.hit('whoosh')
        self.play(Rotate(cp,PI,about_point=M),run_time=1.2,rate_func=smooth); self.hit('stamp')
        rect=Polygon(A,Pf,B,Pp,stroke_color=YELLOW,stroke_width=12,fill_opacity=0)
        def corner_mark(V,X,Y,s=.36):
            a_,b_=unit(X-V)*s,unit(Y-V)*s
            return VMobject(stroke_color=INK,stroke_width=6).set_points_as_corners([V+a_,V+a_+b_,V+b_])
        marks=VGroup(corner_mark(Pp,A,B),corner_mark(A,Pf,Pp),corner_mark(B,Pf,Pp))
        rh=fit(head('a rectangle',108,YELLOW)).move_to([0,HY,0]); rh.set_color(GOLD)
        self.at(ONS['b1b'][2]-.05)
        self.play(Create(rect),FadeIn(marks),swap(spin,rh,'scale'),run_time=.45); self.hit('stamp')
        self.bring_to_front(sq,pins,mdot)

        # ---------------- diagonals: equal, and they halve each other ----------------
        dg=Line(Pf,Pp,color=CORAL,stroke_width=11)
        ab=Line(A,B,color=TEAL,stroke_width=11)
        dh=fit(head('diagonals',108)).move_to([0,HY,0])
        self.at(ONS['b1c'][0]-.05)
        self.play(FadeOut(pm),Create(dg),Create(ab),swap(rh,dh),tri.animate.set_fill(opacity=.12),cp.animate.set_fill(opacity=.12),run_time=.5); self.hit('swipe')
        self.bring_to_front(sq,pins,mdot)
        rot=np.arctan2(*(B-A)[1::-1])-np.arctan2(*(Pp-Pf)[1::-1])
        dgc=dg.copy()
        eqh=fit(head('equal',116,CORAL)).move_to([0,HY,0])
        self.at(cue('b1c','equal')-.15)
        self.play(Rotate(dgc,rot,about_point=M),swap(dh,eqh,'scale'),run_time=.6,rate_func=smooth); self.hit('ding')
        self.play(FadeOut(dgc),run_time=.25)
        def tk(a_,b_):
            m_=(a_+b_)/2; d=unit(b_-a_); n=np.array([-d[1],d[0],0]); return Line(m_-n*.22,m_+n*.22,color=INK,stroke_width=8)
        ticks=VGroup(*[tk(M,X) for X in (A,B,Pf,Pp)])
        hh=fit(VGroup(head('cut in',100),head('half',116,GOLD)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(cue('b1c','cut')-.1)
        self.play(LaggedStart(*[FadeIn(t_,scale=2) for t_ in ticks],lag_ratio=.2),swap(eqh,hh),run_time=.6)
        for k in range(4): self.hit('click',self.t-.55+.13*k)

        # ---------------- so the corner is as far from the middle as each pin: a circle ----------------
        self.at(ONS['b1d'][0]-.05)
        self.play(FadeOut(VGroup(tri,cp,rect,marks,dg,ab,ticks)),run_time=.35)
        rad=VGroup(*[Line(M,X,color=GOLD,stroke_width=12) for X in (Pf,A,B)])
        sd=fit(VGroup(VGroup(head('corner',100,CORAL),tex('=',110),head('pin',100)).arrange(RIGHT,buff=.2),head('same distance',100,GOLD)).arrange(DOWN,buff=.12)).move_to([0,HY-.1,0])
        self.play(LaggedStart(*[Create(r_) for r_ in rad],lag_ratio=.3),swap(hh,sd),run_time=.7); self.hit('swipe')
        self.bring_to_front(sq,pins,mdot)
        live=always_redraw(lambda: Line(M,P(),color=GOLD,stroke_width=12))
        self.at(ONS['b1d'][2]-.05)
        self.remove(rad[0]); self.add(live); self.bring_to_front(sq,mdot); self.hit('whoosh')
        self.play(u.animate.set_value(.15),run_time=.4,rate_func=smooth)
        self.play(u.animate.set_value(.9),run_time=.45,rate_func=smooth); self.hit('tick')
        sweep=ValueTracker(0.)
        comp=always_redraw(lambda: Arc(radius=R,start_angle=0,angle=max(1e-3,sweep.get_value()),arc_center=O,color=CORAL,stroke_width=12))
        arm=always_redraw(lambda: Line(M,O+R*np.array([np.cos(sweep.get_value()),np.sin(sweep.get_value()),0]),color=GOLD,stroke_width=12))
        ch=fit(VGroup(head("that's a",96),head('circle',116,CORAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        self.at(ONS['b1d'][3]-.15)
        self.add(comp,arm); self.bring_to_front(sq,pins,mdot)
        self.play(sweep.animate.set_value(TAU),swap(sd,ch,'scale'),circ.animate.set_stroke(opacity=0),run_time=.9,rate_func=smooth); self.hit('ding')
        self.remove(comp,arm); circ.set_stroke(opacity=1); self.bring_to_front(sq,pins,mdot)
        self.play(FadeOut(VGroup(live.clear_updaters(),rad[1:])),delta.smile(),run_time=.4)

        # ---------------- REHOOK: what if the angle isn't 90? ----------------
        n90=fit(VGroup(head('not',100),tex(r'90^\circ',120,CORAL),tex('?',120,CORAL)).arrange(RIGHT,buff=.25)).move_to([0,HY,0])
        self.at(cue('r1')+.02)
        self.play(u.animate.set_value(.5),swap(ch,n90),FadeOut(mdot),rd_op.animate.set_value(1.),run_time=.6,rate_func=smooth); self.hit('stamp')
        self.play(delta.surprised(),run_time=.25)
        def arc_for(theta,col):
            C=np.array([0.,OY+R/np.tan(np.radians(theta)),0]); r=R/np.sin(np.radians(theta))
            pa=np.arctan2(*(A-C)[1::-1]); pb=np.arctan2(*(B-C)[1::-1])
            if pa<pb: pa+=2*PI
            return DashedVMobject(Arc(radius=r,start_angle=pb,angle=pa-pb,arc_center=C,color=col,stroke_width=9),num_dashes=48)
        # 'Open it wider, and the corner sinks inside.'
        self.at(ONS['b2'][0]-.05)
        self.hit('whoosh')
        self.play(th.animate.set_value(115.),run_time=.7,rate_func=smooth)
        ins=fit(VGroup(head('wider:',96),head('inside',112,TEAL)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        a115=arc_for(115,TEAL)
        self.at(ONS['b2'][1]-.05)
        self.play(swap(n90,ins),Create(a115),run_time=.5); self.hit('stamp')
        self.play(u.animate.set_value(.2),run_time=.55,rate_func=smooth)
        self.play(u.animate.set_value(.5),run_time=.45,rate_func=smooth)
        # 'Close it, and it drifts outside.'
        self.at(ONS['b2'][2]-.05)
        self.hit('whoosh')
        self.play(th.animate.set_value(75.),run_time=.45,rate_func=smooth)
        outs=fit(VGroup(head('narrower:',96),head('outside',112,GOLD)).arrange(RIGHT,buff=.3)).move_to([0,HY,0])
        a70=arc_for(75,GOLD)
        self.at(ONS['b2'][3]-.05)
        self.play(swap(ins,outs),Create(a70),run_time=.5); self.hit('stamp')
        self.play(u.animate.set_value(.75),run_time=.4,rate_func=smooth)
        self.play(u.animate.set_value(.5),run_time=.35,rate_func=smooth)
        # 'Only ninety stays on the circle.'
        only=fit(VGroup(head('only',100),tex(r'90^\circ',124,TEAL),head('stays on',96)).arrange(RIGHT,buff=.25)).move_to([0,HY,0])
        self.at(ONS['b2'][4]-.05)
        self.play(th.animate.set_value(90.),swap(outs,only),circ.animate.set_stroke(width=16),run_time=.6,rate_func=smooth); self.hit('ding')
        self.play(circ.animate.set_stroke(width=12),run_time=.4)

        # ---------------- CTA -> loop back to frame 0 ----------------
        self.at(cue('cta'))
        self.play(delta.arm_to(delta.get_top()+UP*.7+RIGHT*.3),delta.smile(),run_time=.2)
        self.play(delta.arm_rest(),run_time=.2)
        h0e=h0.copy()
        self.hit('whoosh')
        self.play(FadeOut(VGroup(a115,a70)),circ.animate.set_stroke(opacity=0),rd_op.animate.set_value(0.),u.animate.set_value(160/180),
                  Succession(FadeOut(only,run_time=.15),FadeIn(h0e,run_time=.25)),run_time=max(.5,TOTAL-self.t-.02),rate_func=smooth)
        (HERE/'audio'/'sfx_events.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'end':self.t}))

    @property
    def t(self): return self.renderer.time
    def hit(self,k,t=None): self.sfx.append((self.t if t is None else t,k))
    def riser(self,d,t=None): self.sfx.append((self.t if t is None else t,f'riser:{d}'))
    def at(self,t):
        dt=t-self.renderer.time
        if dt>1e-3: self.wait(dt)
        elif dt<-.06: self.drift.append((round(t,3),round(-dt,3)))
