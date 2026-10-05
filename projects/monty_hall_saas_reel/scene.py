"""Monty Hall — SaaS-style kinetic reel (cards, pills, selection boxes, spring motion).

Render: manim -r 1080,1920 --fps 60 --disable_caching scene.py MontyHallReel
All on-screen tallies come from tools/simulate.py (seed 2026, 1000 games).
Fonts: Inter + Playfair Display (SIL OFL, assets/fonts). All art is vector, drawn here.
"""
from manim import *
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
config.frame_height=16; config.frame_width=9

BG='#F3F3F1'; INK='#121417'; MUTED='#8A8F98'; CARD='#FFFFFF'
RED='#E5484D'; GREEN='#2EA44F'; BLUE='#3B82F6'; GOLD='#E8B931'
SANS='Inter'; SERIF='Playfair Display'

TL=json.loads((HERE/'audio'/'timeline.json').read_text())
LINES={l['id']:l for l in TL['lines']}
SIM=json.loads((HERE/'sim.json').read_text())
TOTAL=TL['duration']+.3


def cue(lid,word=None,nth=1):
    l=LINES[lid]
    if word is None: return l['start']
    i=-1
    for _ in range(nth): i=l['text'].index(word,i+1)
    return l['start']+(l['end']-l['start'])*i/len(l['text'])


def spring(t):
    """Overshoot-and-settle easing (ends exactly at 1)."""
    return 1-np.exp(-6.5*t)*np.cos(10.5*t) if t<1 else 1.


def sans(s,size=60,color=INK,weight=BOLD):
    return Text(s,font=SANS,font_size=size,color=color,weight=weight)


def serif(s,size=60,color=INK):
    return Text(s,font=SERIF,font_size=size,color=color,slant=ITALIC,weight=BOLD)


def shadow_card(w,h,r=.28,fill=CARD):
    """White rounded card with a soft layered drop shadow."""
    sh=VGroup(*[RoundedRectangle(width=w+.06*i,height=h+.06*i,corner_radius=r+.03*i,stroke_width=0,
                                 fill_color='#000000',fill_opacity=.022).shift(DOWN*(.12+.03*i)) for i in range(7)])
    body=RoundedRectangle(width=w,height=h,corner_radius=r,fill_color=fill,fill_opacity=1,stroke_color='#E4E4E0',stroke_width=2)
    return VGroup(sh,body)


def pill(s,color,size=40,filled=True):
    t=sans(s,size,WHITE if filled else color,BOLD)
    p=RoundedRectangle(width=t.width+.55,height=t.height+.32,corner_radius=(t.height+.32)/2,
                       fill_color=color,fill_opacity=1 if filled else 0,stroke_color=color,stroke_width=4)
    return VGroup(p,t.move_to(p))


def mark(ok,size=.42):
    c=Circle(radius=size/2,stroke_color=GREEN if ok else RED,stroke_width=5)
    if ok:
        g=VMobject(stroke_color=GREEN,stroke_width=6).set_points_as_corners([LEFT*.11+UP*.0,DOWN*.09+LEFT*.02,RIGHT*.13+UP*.1])
    else:
        g=VGroup(Line(UL*.08,DR*.08,color=RED,stroke_width=6),Line(UR*.08,DL*.08,color=RED,stroke_width=6))
    return VGroup(c,g.scale(size/.42))


def goat_icon(s=1.):
    head=Ellipse(width=.62,height=.78,fill_color='#D9D4C7',fill_opacity=1,stroke_color=INK,stroke_width=4)
    horns=VGroup(Arc(radius=.28,start_angle=PI/2,angle=PI*.7,color=INK,stroke_width=6).move_to(head.get_top()+LEFT*.2+UP*.1),
                 Arc(radius=.28,start_angle=PI/2,angle=-PI*.7,color=INK,stroke_width=6).move_to(head.get_top()+RIGHT*.2+UP*.1))
    ears=VGroup(Ellipse(width=.38,height=.16,fill_color='#D9D4C7',fill_opacity=1,stroke_color=INK,stroke_width=4).rotate(-.4).move_to(head.get_left()+UP*.12+LEFT*.1),
                Ellipse(width=.38,height=.16,fill_color='#D9D4C7',fill_opacity=1,stroke_color=INK,stroke_width=4).rotate(.4).move_to(head.get_right()+UP*.12+RIGHT*.1))
    eyes=VGroup(*[Dot(head.get_center()+UP*.08+v*RIGHT,radius=.045,color=INK) for v in (-.13,.13)])
    beard=Polygon(head.get_bottom()+LEFT*.08,head.get_bottom()+RIGHT*.08,head.get_bottom()+DOWN*.22,fill_color=INK,fill_opacity=1,stroke_width=0)
    return VGroup(horns,ears,head,eyes,beard).scale(s)


def car_icon(s=1.):
    body=RoundedRectangle(width=1.3,height=.38,corner_radius=.14,fill_color=GOLD,fill_opacity=1,stroke_color=INK,stroke_width=4)
    cab=RoundedRectangle(width=.72,height=.34,corner_radius=.12,fill_color=GOLD,fill_opacity=1,stroke_color=INK,stroke_width=4).next_to(body,UP,buff=-.06)
    win=RoundedRectangle(width=.5,height=.18,corner_radius=.06,fill_color='#BFE3FF',fill_opacity=1,stroke_width=0).move_to(cab).shift(UP*.02)
    wheels=VGroup(*[Circle(radius=.13,fill_color=INK,fill_opacity=1,stroke_width=0).move_to(body.get_bottom()+v*RIGHT) for v in (-.38,.38)])
    return VGroup(cab,win,body,wheels).scale(s)


class Door(VGroup):
    def __init__(self,n,w=2.6,h=3.9):
        super().__init__()
        self.card=shadow_card(w,h)
        self.panel=RoundedRectangle(width=w-.5,height=h-.9,corner_radius=.16,fill_color='#ECEDEF',fill_opacity=1,stroke_width=0).move_to(self.card).shift(DOWN*.2)
        self.num=sans(str(n),56,INK,HEAVY).move_to(self.card[1].get_top()+DOWN*.38)
        self.knob=Dot(self.panel.get_right()+LEFT*.28,radius=.07,color=MUTED)
        self.add(self.card,self.panel,self.num,self.knob)


def selection(m,color=BLUE,buff=.14):
    r=SurroundingRectangle(m,buff=buff,color=color,stroke_width=6,corner_radius=.06)
    handles=VGroup(*[Square(.16,fill_color=WHITE,fill_opacity=1,stroke_color=color,stroke_width=4).move_to(c) for c in (r.get_corner(UL),r.get_corner(UR),r.get_corner(DL),r.get_corner(DR))])
    return VGroup(r,handles)


def fit(m,w=8.0):
    if m.width>w: m.scale_to_fit_width(w)
    return m


class MontyHallReel(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.sfx=[]; self.drift=[]
        # ambient: faint dot grid + two slow drifting squares (as in SaaS reels)
        grid=VGroup(*[Dot([x,y,0],radius=.025,color='#D5D6D2') for x in np.arange(-4.2,4.3,.6) for y in np.arange(-7.8,7.9,.6)])
        sq=VGroup(Square(.55,fill_color='#C9CDD6',fill_opacity=.5,stroke_width=0).move_to([-3.4,6.4,0]),
                  Square(.4,fill_color='#C9CDD6',fill_opacity=.5,stroke_width=0).move_to([3.6,-6.2,0]))
        sq.add_updater(lambda m,dt: m.shift(np.array([.04,-.03,0])*dt))
        self.add(grid,sq)

        HY=5.3; DY=.6
        xs=(-2.9,0.,2.9)
        doors=VGroup(*[Door(i+1).move_to([x,DY,0]) for i,x in enumerate(xs)])

        # ---------------- HOOK ----------------
        w1=VGroup(sans('You',96),sans('pick',96),sans('a',96),sans('door.',96)).arrange(RIGHT,buff=.3).move_to([0,HY,0]); fit(w1)
        for d in doors: d.shift(DOWN*9)
        self.whoosh()
        self.play(*[d.animate(rate_func=spring,run_time=.6+.06*i).shift(UP*9) for i,d in enumerate(doors)],
                  LaggedStart(*[FadeIn(w,shift=UP*.4,scale=1.3) for w in w1],lag_ratio=.12,run_time=.55))
        sel=selection(doors[0][1][1] if False else doors[0].card[1])
        self.at(cue('h1','pick')-.05)
        self.play(Create(sel[0]),FadeIn(sel[1],scale=2),run_time=.3); self.hit('click')
        w2=VGroup(sans('The host opens',80),serif('another.',88,RED)).arrange(RIGHT,buff=.25).move_to([0,HY,0]); fit(w2).scale_to_fit_width(8.2)
        self.at(cue('h1','The host'))
        self.play(FadeOut(w1,shift=UP*.5),FadeIn(w2,shift=UP*.5),run_time=.3); self.hit('swipe')
        goat3=self.reveal(doors[2],goat_icon(1.15),RED,'GOAT')
        self.at(cue('h1','Goat')-.05)
        self.play(doors[2].animate.scale(1.09),rate_func=there_and_back,run_time=.35); self.hit('stamp')

        # ---------------- Should you switch? ----------------
        w3=VGroup(sans('Should you',92),serif('switch?',110,BLUE)).arrange(DOWN,buff=.12).move_to([0,HY-.1,0]); fit(w3)
        arrow=CurvedArrow(doors[0].get_top()+UP*.15+RIGHT*.3,doors[1].get_top()+UP*.15+LEFT*.3,angle=-PI/2.6,color=BLUE,stroke_width=7,tip_length=.28)
        self.at(cue('h2'))
        self.play(FadeOut(w2,shift=UP*.5),LaggedStart(*[FadeIn(w,shift=UP*.4,scale=1.25) for w in w3],lag_ratio=.25),run_time=.45); self.hit('swipe')
        self.play(Create(arrow),run_time=.4)
        bad=shadow_card(6.6,2.6); badp=pill('Most people say',RED,40).move_to(bad[1].get_top()+DOWN*.45+LEFT*1.35)
        rows=VGroup(*[VGroup(mark(False),serif(s,52,INK)).arrange(RIGHT,buff=.3) for s in ('It’s 50 / 50','It doesn’t matter')]).arrange(DOWN,aligned_edge=LEFT,buff=.35)
        rows.move_to(bad[1]).shift(DOWN*.35+LEFT*.6)
        badcard=VGroup(bad,badp,rows).move_to([0,-3.6,0])
        self.at(cue('h2','Most')-.05)
        badcard.shift(DOWN*6)
        self.play(badcard.animate(rate_func=spring).shift(UP*6),run_time=.7); self.hit('pop')
        self.at(cue('h2','doesn')-.05)
        self.play(LaggedStart(*[Indicate(r[0],color=RED,scale_factor=1.4) for r in rows],lag_ratio=.4),run_time=.6)

        # ---------------- They're wrong: 2/3 ----------------
        good=shadow_card(6.6,3.0); goodp=pill('Switching wins',GREEN,40).move_to(good[1].get_top()+DOWN*.45+LEFT*1.4)
        ring_bg=Circle(radius=.95,stroke_color='#E7E8EA',stroke_width=22)
        pct=ValueTracker(0)
        ring=always_redraw(lambda: Arc(radius=.95,start_angle=PI/2,angle=-TAU*max(.001,pct.get_value())/100,color=GREEN,stroke_width=22,arc_center=ring_bg.get_center()))
        num=always_redraw(lambda: sans(f'{round(pct.get_value())}%',54,INK,HEAVY).move_to(ring_bg))
        frac=VGroup(serif('2 out of 3',64,GREEN),sans('games',40,MUTED,MEDIUM)).arrange(DOWN,buff=.12)
        goodcard=VGroup(good,goodp,ring_bg,frac)
        goodcard.move_to([0,-3.75,0]); ring_bg.move_to(good[1].get_center()+LEFT*1.75+DOWN*.3); frac.move_to(good[1].get_center()+RIGHT*1.35+DOWN*.3)
        wrong=VGroup(sans('They’re',96),serif('wrong.',118,RED)).arrange(RIGHT,buff=.3).move_to([0,HY,0]); fit(wrong)
        self.at(cue('l1'))
        self.play(FadeOut(w3,shift=UP*.5),FadeIn(wrong,scale=1.4),FadeOut(arrow),run_time=.3); self.hit('stamp')
        self.play(FadeOut(badcard,shift=RIGHT*3,scale=.7),run_time=.35)
        goodcard.shift(DOWN*6)
        self.play(goodcard.animate(rate_func=spring).shift(UP*6),run_time=.6); self.hit('pop')
        self.add(ring,num)
        self.at(cue('l1','two out')-.1)
        self.riser(.9)
        self.play(pct.animate.set_value(66.7),run_time=.9,rate_func=smooth); self.hit('ding')

        # ---------------- Body 1: 1/3 vs 2/3 ----------------
        self.at(cue('b1a'))
        self.play(FadeOut(VGroup(goodcard,wrong)),FadeOut(ring),FadeOut(num),run_time=.3); self.remove(ring,num)
        self.unreveal(doors[2],goat3)
        h4=VGroup(sans('Your pick',90),serif('1 in 3',104,BLUE)).arrange(DOWN,buff=.1).move_to([0,HY,0]); fit(h4)
        c13=pill('1/3',BLUE,56).next_to(doors[0],DOWN,buff=.45)
        self.play(FadeIn(h4,shift=UP*.4),run_time=.35); self.hit('swipe')
        self.at(cue('b1a','one time')-.1)
        self.play(FadeIn(c13,scale=1.6),run_time=.35,rate_func=spring); self.hit('pop')
        brace=Brace(VGroup(doors[1],doors[2]),DOWN,color=GREEN,buff=.25).set_stroke(width=2)
        c23=pill('2/3',GREEN,56).next_to(brace,DOWN,buff=.25)
        h5=VGroup(sans('The other two',86),serif('2 in 3',104,GREEN)).arrange(DOWN,buff=.1).move_to([0,HY,0]); fit(h5)
        self.at(cue('b1b'))
        self.play(FadeOut(h4,shift=UP*.4),FadeIn(h5,shift=UP*.4),run_time=.35); self.hit('swipe')
        self.at(cue('b1b','two thirds')-.1)
        self.play(GrowFromCenter(brace),FadeIn(c23,scale=1.6),run_time=.4); self.hit('pop')

        # ---------------- Rehook: host ----------------
        h6=VGroup(sans('Now watch',92),serif('the host.',108,INK)).arrange(DOWN,buff=.1).move_to([0,HY,0]); fit(h6)
        self.at(cue('r1'))
        self.play(FadeOut(h5,shift=UP*.4),FadeIn(h6,shift=UP*.4,scale=1.2),run_time=.35); self.hit('swipe')
        self.play(doors[2].animate.shift(UP*.15),rate_func=there_and_back,run_time=.4)
        h7=VGroup(sans('He always opens',80),serif('a goat.',108,RED)).arrange(DOWN,buff=.1).move_to([0,HY,0]); fit(h7)
        self.at(cue('b2a','He always'))
        self.play(FadeOut(h6,shift=UP*.4),FadeIn(h7,shift=UP*.4),run_time=.35); self.hit('swipe')
        goat3=self.reveal(doors[2],goat_icon(1.15),RED,'GOAT')
        # 2/3 slides onto the last door
        h8=VGroup(sans('The 2/3 slides',84),serif('onto door 2.',100,GREEN)).arrange(DOWN,buff=.1).move_to([0,HY,0]); fit(h8)
        self.at(cue('b2b'))
        self.play(FadeOut(h7,shift=UP*.4),FadeIn(h8,shift=UP*.4),run_time=.35); self.hit('swipe')
        self.at(cue('b2b','slides')-.15)
        self.whoosh()
        self.play(c23.animate(rate_func=spring).next_to(doors[1],DOWN,buff=.45),
                  Transform(brace,Brace(doors[1],DOWN,color=GREEN,buff=.25).set_stroke(width=2)),
                  VGroup(doors[2].card[1],doors[2].panel,doors[2].num,goat3).animate.set_opacity(.3),doors[2].card[0].animate.set_opacity(0),run_time=.8)
        sel2=selection(doors[1].card[1],GREEN)
        self.play(Create(sel2[0]),FadeIn(sel2[1],scale=2),run_time=.3); self.hit('click')
        self.play(c23.animate.scale(1.25),rate_func=there_and_back,run_time=.4); self.hit('ding')

        # ---------------- 100 doors ----------------
        h9=VGroup(sans('Make it',92),serif('100 doors.',112,BLUE)).arrange(DOWN,buff=.1).move_to([0,HY,0]); fit(h9)
        cells=VGroup(*[RoundedRectangle(width=.7,height=.9,corner_radius=.08,fill_color=CARD,fill_opacity=1,stroke_color='#D9DAD6',stroke_width=2) for _ in range(100)]).arrange_in_grid(10,10,buff=(.1,.12)).move_to([0,-1.6,0])
        self.at(cue('r2','Make'))
        self.play(FadeOut(VGroup(h8,c13,c23,brace,sel,sel2,goat3)),FadeIn(h9,shift=UP*.4),run_time=.3); self.hit('swipe')
        self.whoosh()
        self.play(ReplacementTransform(doors,cells[:3]),LaggedStart(*[FadeIn(c,scale=.3) for c in cells[3:]],lag_ratio=.006),run_time=.9)
        mine,other=0,72
        self.at(cue('b3a'))
        self.play(cells[mine].animate.set_stroke(BLUE,width=8),run_time=.25); self.hit('click')
        h10=VGroup(sans('He opens',88),serif('98 goats.',112,RED)).arrange(DOWN,buff=.1).move_to([0,HY,0]); fit(h10)
        self.at(cue('b3a','He opens'))
        self.play(FadeOut(h9,shift=UP*.4),FadeIn(h10,shift=UP*.4),run_time=.3)
        rest=[i for i in range(100) if i not in (mine,other)]
        dur=max(.6,cue('b3a','goats')+.25-self.t)
        for k in range(0,len(rest),7):
            self.sfx.append((self.t+dur*k/len(rest),'tick'))
        self.play(LaggedStart(*[cells[i].animate.set_fill(RED,opacity=.85).set_stroke(RED) for i in rest],lag_ratio=.03),run_time=dur)
        self.play(cells[other].animate.set_stroke(GREEN,width=8).scale(1.25),cells[mine].animate.scale(1.25),
                  VGroup(*[cells[i] for i in rest]).animate.set_opacity(.25),run_time=.35); self.hit('ding')
        h11=VGroup(sans('Would you',92),serif('really stay?',112,BLUE)).arrange(DOWN,buff=.1).move_to([0,HY,0]); fit(h11)
        self.at(cue('b3b'))
        self.play(FadeOut(h10,shift=UP*.4),FadeIn(h11,scale=1.3),run_time=.3); self.hit('stamp')
        self.play(cells[other].animate.scale(1.2),rate_func=there_and_back,run_time=.5)

        # ---------------- Simulation cards ----------------
        h12=VGroup(sans('I ran',92),serif('1,000 games.',108,INK)).arrange(DOWN,buff=.1).move_to([0,HY,0]); fit(h12)
        g=ValueTracker(0)
        def stat_card(label,color,idx,y,ok):
            card=shadow_card(7.4,2.4).move_to([0,y,0])
            p=pill(label,color,42).move_to(card[1].get_corner(UL)+RIGHT*1.25+DOWN*.5)
            m=mark(ok,.5).next_to(p,RIGHT,buff=.25)
            cnt=always_redraw(lambda: sans(f'{SIM["hist"][min(999,int(g.get_value()))][idx] if g.get_value()>=1 else 0}',84,color,HEAVY).move_to(card[1].get_right()+LEFT*1.35+UP*.35))
            bar_bg=RoundedRectangle(width=6.4,height=.28,corner_radius=.14,fill_color='#ECEDEF',fill_opacity=1,stroke_width=0).move_to(card[1].get_bottom()+UP*.55)
            bar=always_redraw(lambda: RoundedRectangle(width=max(.02,6.4*(SIM['hist'][min(999,int(g.get_value()))][idx] if g.get_value()>=1 else 0)/1000),height=.28,corner_radius=.14,fill_color=color,fill_opacity=1,stroke_width=0).align_to(bar_bg,LEFT).set_y(bar_bg.get_y()))
            return VGroup(card,p,m,bar_bg),cnt,bar
        sA,cA,bA=stat_card('Stay',RED,0,-1.3,False)
        sB,cB,bB=stat_card('Switch',GREEN,1,-4.2,True)
        self.at(cue('c1'))
        self.play(FadeOut(VGroup(h11,cells)),FadeIn(h12,shift=UP*.4),run_time=.35); self.hit('swipe')
        for s in (sA,sB): s.shift(DOWN*8)
        self.play(sA.animate(rate_func=spring).shift(UP*8),sB.animate(rate_func=spring,run_time=.85).shift(UP*8),run_time=.85); self.hit('pop')
        self.add(cA,cB,bA,bB)
        self.riser(2.4)
        self.play(g.animate.set_value(999),run_time=2.4,rate_func=smooth)
        foot=sans(f'Stay {SIM["stay"]}  ·  Switch {SIM["switch"]}  ·  seed 2026',30,MUTED,MEDIUM).move_to([0,-6.0,0])
        self.play(Indicate(cB,color=GREEN,scale_factor=1.15),FadeIn(foot),run_time=.5); self.hit('ding')

        # ---------------- CTA ----------------
        self.at(cue('cta')-.05)
        cta=VGroup(sans('More math your',80),VGroup(serif('gut',120,INK),sans('gets wrong.',80)).arrange(RIGHT,buff=.3)).arrange(DOWN,buff=.2).move_to([0,1.2,0]); fit(cta)
        follow=pill('Follow',BLUE,64).move_to([0,-2.4,0])
        self.play(FadeOut(VGroup(h12,sA,sB,cA,cB,bA,bB,foot),shift=UP*.6),run_time=.3); self.whoosh()
        self.play(LaggedStart(*[FadeIn(w,shift=UP*.5,scale=1.2) for w in cta],lag_ratio=.3),run_time=.6)
        gs=selection(cta[1][0],BLUE,.1)
        self.at(cue('cta','gut')-.05)
        self.play(Create(gs[0]),FadeIn(gs[1],scale=2),run_time=.3); self.hit('click')
        self.play(FadeIn(follow,scale=.5),rate_func=spring,run_time=.5); self.hit('pop')
        self.at(TOTAL-.02)
        (HERE/'audio'/'sfx_events.json').write_text(json.dumps({'events':self.sfx,'drift':self.drift,'end':self.t}))

    # ---------------- helpers ----------------
    @property
    def t(self): return self.renderer.time
    def hit(self,k): self.sfx.append((self.t,k))
    def whoosh(self): self.sfx.append((self.t,'whoosh'))
    def riser(self,d): self.sfx.append((self.t,f'riser:{d}'))
    def at(self,t):
        dt=t-self.renderer.time
        if dt>1e-3: self.wait(dt)
        elif dt<-.06: self.drift.append((round(t,3),round(-dt,3)))

    def reveal(self,door,icon,color,label):
        """Card flip: squash panel to 0 width, swap to the prize face, spring back."""
        face=VGroup(icon,pill(label,color,34)).arrange(DOWN,buff=.3).move_to(door.panel)
        self.play(door.panel.animate.stretch(0.02,0),door.knob.animate.set_opacity(0),run_time=.14,rate_func=rush_into)
        self.hit('swipe')
        face.stretch(.02,0)
        self.add(face)
        self.play(face.animate(rate_func=spring).stretch(50,0),run_time=.45)
        return face

    def unreveal(self,door,face):
        self.play(face.animate.stretch(.02,0),run_time=.14)
        self.remove(face)
        self.play(door.panel.animate(rate_func=spring).stretch(50,0),door.knob.animate.set_opacity(1),run_time=.4)
