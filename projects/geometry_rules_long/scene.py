"""7 Geometry Rules That Never Break — 16:9 long video, one Scene per chapter.

Proof (one chapter):  manim -r 960,540  --fps 30 --disable_caching scene.py Rule1
Master: tools/build.sh (renders every chapter at 1920x1080/60, pads each to its exact span, concatenates).

Chapters follow audio/timeline.json: Open, Rule1 (Thales), Rule2 (inscribed angle), Rule3 (triangle sum),
Rule4 (equal steps / BPT), Rule5 (Varignon), Rule6 (same base same parallels same area), Rule7 (Viviani),
Finale (flat paper; the 270° sphere triangle). House formula: one big object, seen payoffs, stamps on
measured onsets (audio/word_onsets.json), serif MathTex headlines, letters only when spoken.
"""
from common import *  # noqa: F401,F403


def static(*ms):
    for m in ms: m.clear_updaters()
    return VGroup(*ms)


# ======================================================================= OPEN
class Open(Chapter):
    CH='open'

    def construct(self):
        self.setup_chapter()
        rig=Rig(p=150.); base,legs,corner=rig.parts()
        # 'This corner is ninety degrees. Push it anywhere on the circle.'  (thumbnail A: always 90)
        h0=hl(head('this corner',90),tex('=',104),tex(r'90^\circ',112,TEAL))
        self.add(base,legs,corner,h0)
        self.play(rig.p.animate.set_value(118.),run_time=1.6,rate_func=smooth)
        self.at(on('o1',1)-.05)   # 'Push'
        self.play(rig.p.animate.set_value(22.),run_time=.5,rate_func=smooth,fast=True)
        self.play(rig.p.animate.set_value(162.),run_time=.65,rate_func=smooth,fast=True)
        self.play(rig.p.animate.set_value(70.),run_time=.5,rate_func=smooth,fast=True)
        # 'Still ninety. It never breaks.'
        alw=hl(head('always',104),tex(r'90^\circ',124,TEAL))
        self.at(cue('o2')-.05)
        self.play(swap(h0,alw),Flash(rig.P(),color=YELLOW,line_length=.3,flash_radius=.6),self.delta.smile(),run_time=.6); self.reveal('chime')
        self.play(rig.p.animate.set_value(110.),run_time=1.0,rate_func=smooth)
        # 'But draw a triangle on a ball, and you get ninety, ninety, ninety. Two hundred seventy degrees.'  (thumbnail B)
        G=Globe([3.1,-.75],2.75,lat=22,lon=10); G.op.set_value(0.)
        globe=always_redraw(G.body)
        N=sph(90,0); E0=sph(0,0); E90=sph(0,90)
        self.at(cue('o3')-.05)
        self.add(globe)
        self.play(rig.cx.animate.set_value(-3.9),rig.cy.animate.set_value(-.9),rig.R.animate.set_value(1.75),FadeOut(alw),run_time=.6,rate_func=smooth)
        self.play(G.op.animate.set_value(1.),G.lon.animate.set_value(40.),run_time=.6,rate_func=smooth)
        tri_t=ValueTracker(0.)
        def gtri():
            k=tri_t.get_value(); g=VGroup()
            for (p_,q_),f0 in zip(((N,E0),(E0,E90),(E90,N)),(0,1/3,2/3)):
                f=np.clip((k-f0)*3,0,1)
                if f>0: g.add(G.arc(p_,slerp(p_,q_,f),CORAL,10,n=40))
            return g
        gt=always_redraw(gtri); self.add(gt)
        O3=[2.30,2.90,3.45,4.25]   # measured: ninety, ninety, ninety, two hundred seventy (s after the line start)
        self.play(tri_t.animate.set_value(1.),G.lon.animate.set_value(45.),run_time=max(.6,cue('o3')+O3[0]-.1-self.t),rate_func=smooth)
        marks=[always_redraw(lambda P=P,Q=Q,R=R: G.corner(P,Q,R,.22,YELLOW)) for P,Q,R in ((E0,E90,N),(E90,N,E0),(N,E0,E90))]
        h270=hl(tex(r'90^\circ',112),tex('+',112),tex(r'90^\circ',112),tex('+',112),tex(r'90^\circ',112),tex('=',112),tex(r'270^\circ',124,CORAL),buff=.2)
        for k in range(3):
            self.at(cue('o3')+O3[k]-.06)
            anims=[Create(marks[k]),FadeIn(h270[2*k],scale=1.3)]
            if k: anims.append(FadeIn(h270[2*k-1]))
            self.play(*anims,run_time=.45,fast=True)
        self.at(cue('o3')+O3[3]-.06)
        self.play(FadeIn(h270[5]),FadeIn(h270[6],scale=1.3),self.delta.surprised(),run_time=.6); self.reveal('low')
        # 'So what is flat paper secretly doing for every rule you learned?'
        sheet=Rectangle(width=5.6,height=4.6,stroke_color=INK,stroke_width=3,fill_color=WHITE,fill_opacity=.95).move_to([-3.9,-.9,0]).rotate(-.02)
        shadow=sheet.copy().set_stroke(width=0).set_fill(BLACK,.07).shift(DOWN*.1+RIGHT*.08)
        paper=VGroup(shadow,sheet).set_z_index(-2)
        fq=hl(head('what is',96),head('flat paper',108,TEAL),head('doing?',96))
        self.at(cue('o4')-.05)
        self.play(FadeIn(paper,shift=UP*.4),swap(h270,fq),self.delta.arm_to(np.array([-3.9,-.9,0])),run_time=.8)
        self.play(self.delta.arm_rest(),run_time=.6)
        self.at(cue('o4','every rule')-.1)
        self.play(G.lon.animate.set_value(60.),run_time=1.2,rate_func=there_and_back)

        # ---------------- 'And it's not alone' -> the seven-rule grid ----------------
        frames=[tile_frame(i) for i in range(7)]
        icons=[always_redraw(lambda i=i: icon(i,self.clk.get_value())) for i in range(1,7)]
        f0c=TILE_C[0]+DOWN*.17
        self.at(LINES['o4']['end']+.1)   # move in the pause after the question
        self.hit('whoosh')
        self.add(frames[0]); self.bring_to_front(base,legs,corner)
        self.play(rig.cx.animate.set_value(f0c[0]),rig.cy.animate.set_value(f0c[1]),rig.R.animate.set_value(.85),
                  FadeIn(frames[0]),FadeOut(paper),FadeOut(static(globe,gt,*marks)),run_time=.8,rate_func=smooth)
        drv=Mobject(); drv.add_updater(lambda m: rig.p.set_value(95+55*np.sin(1.3*self.clk.get_value())));
        self.play(rig.p.animate.set_value(95+55*np.sin(1.3*(self.clk.get_value()+.4))),run_time=.4,rate_func=smooth,fast=True)
        self.add(drv)
        seven=hl(tex('7',124,TEAL),head('rules that never break',88))
        self.at(cue('o5','seven')-.1)
        self.play(swap(fq,seven),LaggedStart(*[AnimationGroup(FadeIn(frames[i],scale=.7),FadeIn(icons[i-1])) for i in range(1,7)],lag_ratio=.16),run_time=1.3)
        for k in range(6): self.hit('pop',self.t-1.2+.19*k)
        # 'I'll attack every one, and show you the single move that makes it unbreakable.'
        atk=hl(head('attack',104,CORAL),head('every one',96),minor=True)
        self.at(cue('o5','attack')-.1)
        self.play(swap(seven,atk),run_time=.36); self.hit('stamp')
        self.play(LaggedStart(*[Flash(TILE_C[i]+UP*.1,color=CORAL,line_length=.35,flash_radius=1.0) for i in range(7)],lag_ratio=.18),run_time=1.1)
        for k in range(7): self.hit('click',self.t-1.05+.15*k)
        one=hl(head('one move',104,TEAL),head('each',96))
        self.at(cue('o5','single move')-.1)
        self.play(swap(atk,one),run_time=.36); self.hit('stamp')
        # 'And at the end, the one hidden thing all seven depend on.'
        card=VGroup(tile_frame(7,num=False),tex('?',150,CORAL).move_to(TILE_C[7]))
        card[0][0].set_fill(INK,.06)
        hid=hl(tex('+1',116,CORAL),head('hidden thing',96))
        self.at(cue('o6','one thing')-.45)
        self.riser(.5)
        self.play(FadeIn(card,scale=.6),swap(one,hid),run_time=.7); self.hit('stamp')
        links=VGroup(*[DashedLine(TILE_C[7],TILE_C[i],color=CORAL,stroke_width=3,dash_length=.12,stroke_opacity=.6).set_z_index(-1) for i in range(7)])
        self.at(cue('o6','all seven')-.1)
        self.play(LaggedStart(*[Create(l_) for l_ in links],lag_ratio=.08),Indicate(card[1],color=CORAL,scale_factor=1.25),run_time=.7); self.hit('swipe')
        # zoom back into rule 1
        self.at(self.T1-.8)
        drv.clear_updaters(); self.remove(drv)
        self.hit('whoosh')
        self.play(FadeOut(VGroup(*frames,card,links,hid,*static(*icons))),rig.cx.animate.set_value(.9),rig.cy.animate.set_value(-1.0),
                  rig.R.animate.set_value(2.7),rig.p.animate.set_value(125.),self.delta.smile(),run_time=.7,rate_func=smooth)
        self.finish()


# ======================================================================= RULE 1
class Rule1(Chapter):
    CH='rule1'; RULE=1

    def construct(self):
        self.setup_chapter()
        self.remove(self.chip)
        rig=Rig(p=125.); base,legs,corner=rig.parts()
        self.add(base,legs,corner)
        h1=hl(head('the',90),tex(r'90^\circ',108,TEAL),head('corner',90))
        self.play(FadeIn(self.chip,shift=RIGHT*.3),FadeIn(h1,shift=UP*.3),run_time=.4); self.hit('swipe')
        self.play(rig.p.animate.set_value(108.),run_time=.95,rate_func=smooth)
        mem=hl(head('memorize it?',100),minor=True)
        self.at(cue('a1','Most')-.1)
        self.play(swap(h1,mem),run_time=.36); self.hit('swipe')
        self.at(cue('a1','I only')-.1)
        self.play(self.delta.arm_to(self.delta.get_top()+UP*.6+RIGHT*.15),run_time=.25)
        self.play(self.delta.arm_rest(),run_time=.25)
        xl=hl(head('one extra line',104,TEAL))
        self.at(cue('a1','one extra')-.1)
        self.play(swap(mem,xl,'scale'),Flash(rig.O(),color=TEAL,line_length=.3,flash_radius=.5),run_time=.4); self.hit('stamp')

        # ---------------- radius, equal lengths, two isosceles triangles ----------------
        O=rig.O()
        odot=Dot(O,radius=.11,color=INK)
        radius=always_redraw(lambda: Line(O,rig.P(),color=TEAL,stroke_width=9))
        self.at(cue('a2','center')-.15)
        self.add(odot)
        self.play(Create(radius),Flash(O,color=TEAL,line_length=.25,flash_radius=.4),run_time=.6); self.hit('pop')
        self.bring_to_front(legs,corner)
        tk=always_redraw(lambda: VGroup(*[tick_mark(O,X) for X in (rig.A(),rig.B(),rig.P())]))
        self.at(cue('a2','same length')-.1)
        self.play(FadeIn(tk,scale=1.5),run_time=.35); self.hit('click')
        fills=always_redraw(lambda: VGroup(Polygon(rig.A(),O,rig.P(),stroke_width=0,fill_color=TEAL,fill_opacity=.18),
                                           Polygon(O,rig.B(),rig.P(),stroke_width=0,fill_color=CORAL,fill_opacity=.16)))
        iso=hl(tex('2',116,TEAL),head('isosceles triangles',90))
        self.at(cue('a2','isosceles')-.15)
        self.play(FadeIn(fills),swap(xl,iso),run_time=.4); self.hit('swipe')
        self.bring_to_front(base,radius,legs,corner,odot)

        # ---------------- alpha / beta ----------------
        def lab(V,X,Y,s,c,r):
            return tex(s,62,c).move_to(V+unit(unit(X-V)+unit(Y-V))*r)
        aw=always_redraw(lambda: VGroup(wedge(rig.A(),rig.B(),rig.P(),.7,TEAL,.85),wedge(rig.P(),rig.A(),O,.62,TEAL,.85),
                                        lab(rig.A(),rig.B(),rig.P(),r'\alpha',TEAL,1.08),lab(rig.P(),rig.A(),O,r'\alpha',TEAL,.98)))
        bw=always_redraw(lambda: VGroup(wedge(rig.B(),rig.P(),rig.A(),.7,CORAL,.85),wedge(rig.P(),O,rig.B(),.8,CORAL,.85),
                                        lab(rig.B(),rig.P(),rig.A(),r'\beta',CORAL,1.08),lab(rig.P(),O,rig.B(),r'\beta',CORAL,1.2)))
        self.at(cue('a3')+.05)
        self.play(rig.mark.animate.set_value(0.),run_time=.3)
        self.at(on('a3',2)-.08)
        self.play(FadeIn(aw,scale=1.3),run_time=.3); self.hit('pop'); self.hit('pop',self.t+.15)
        self.at(on('a3',4)-.08)
        self.play(FadeIn(bw,scale=1.3),run_time=.3); self.hit('pop'); self.hit('pop',self.t+.15)

        # ---------------- 2alpha + 2beta = 180, halve it ----------------
        big=always_redraw(lambda: Polygon(rig.A(),rig.B(),rig.P(),stroke_color=YELLOW,stroke_width=14,fill_opacity=0))
        self.at(cue('a4')+.03)
        self.play(FadeOut(iso,shift=UP*.3),Create(big),run_time=.6); self.hit('whoosh')
        self.bring_to_front(legs,radius,aw,bw)
        eq=VGroup(tex(r'2\alpha',116,TEAL),tex('+',116),tex(r'2\beta',116,CORAL),tex('=',116),tex(r'180^\circ',116)).arrange(RIGHT,buff=.25)
        fit(eq).move_to([HX,HY,0])
        self.at(on('a4',2)-.06)
        self.play(FadeIn(eq[0],scale=1.4),run_time=.25); self.hit('stamp')
        self.at(on('a4',4)-.06)
        self.play(FadeIn(eq[1]),FadeIn(eq[2],scale=1.4),run_time=.25); self.hit('stamp')
        self.at(cue('a4','one eighty')-.1)
        self.play(FadeIn(eq[3]),FadeIn(eq[4],scale=1.4),run_time=.25); self.hit('stamp')
        eq2=VGroup(tex(r'\alpha',124,TEAL),tex('+',124),tex(r'\beta',124,CORAL),tex('=',124),tex(r'90^\circ',124,TEAL)).arrange(RIGHT,buff=.25)
        fit(eq2).move_to([HX,HY,0])
        self.at(on('a5',0)-.05)
        self.play(ReplacementTransform(eq[:4],eq2[:4]),FadeOut(eq[4],scale=.5),run_time=.45); self.hit('swipe')
        self.at(cue('a5','ninety')-.1)
        self.play(FadeIn(eq2[4],scale=1.5),run_time=.25); self.hit('stamp')
        self.at(cue('a5','corner')-.15)
        self.play(rig.mark.animate.set_value(1.),Flash(rig.P(),color=YELLOW,line_length=.3,flash_radius=.6),self.delta.smile(),run_time=.5); self.hit('ding'); self.reveal('chime')
        self.play(Circumscribe(eq2,color=YELLOW,buff=.15),run_time=.9)

        # ---------------- drag: the sum never leaves 90 ----------------
        def live():
            a=round(rig.p.get_value()/2); b=90-a
            return hl(tex(f'{a}^\\circ',116,TEAL),tex('+',116),tex(f'{b}^\\circ',116,CORAL),tex('=',116),tex(r'90^\circ',116,TEAL),buff=.25)
        lv=always_redraw(live)
        self.at(cue('a6')-.05)
        self.remove(*eq2); self.add(lv); self.hit('whoosh')
        self.play(self.delta.arm_to(rig.P()),run_time=.3)
        self.play(rig.p.animate.set_value(160.),run_time=max(.4,cue('a6','beta')-.1-self.t),rate_func=smooth)
        self.play(rig.p.animate.set_value(30.),run_time=max(.4,cue('a6','and the sum')-self.t),rate_func=smooth); self.hit('whoosh')
        self.play(rig.p.animate.set_value(110.),self.delta.arm_rest(),run_time=1.1,rate_func=smooth); self.hit('click')
        self.play(rig.p.animate.set_value(78.),run_time=1.0,rate_func=smooth)

        # ---------------- honest limit: the two ends ----------------
        self.at(cue('a6b')+.02)
        self.play(FadeOut(static(lv,aw,bw,big,radius,tk,fills)),FadeOut(odot),run_time=.35)
        ends=hl(head('except the',90),tex('2',116,CORAL),head('ends',90))
        self.at(cue('a6b','two ends')-.75)
        self.play(rig.p.animate.set_value(177.),run_time=.6,rate_func=smooth)
        ringA=Circle(radius=.42,color=CORAL,stroke_width=8).move_to(rig.A())
        self.play(Create(ringA),FadeIn(ends,shift=UP*.3),run_time=.4,fast=True); self.hit('pop')
        self.play(rig.p.animate.set_value(3.),run_time=.7,rate_func=smooth)
        ringB=Circle(radius=.42,color=CORAL,stroke_width=8).move_to(rig.B())
        self.play(Create(ringB),run_time=.25,fast=True); self.hit('pop')
        self.at(cue('a6b','no triangle')-.1)
        self.play(rig.p.animate.set_value(115.),FadeOut(VGroup(ringA,ringB)),run_time=.8,rate_func=smooth)

        # ---------------- move one end off the diameter ----------------
        self.at(cue('a7','move')-.1)
        self.hit('whoosh')
        self.play(rig.b.animate.set_value(-110.),run_time=max(.6,cue('a7','gone')-.25-self.t),rate_func=smooth)
        gone=hl(head('the',90),tex(r'90^\circ',108,CORAL),head('is gone',90))
        self.play(swap(ends,gone),run_time=.36); self.hit('stamp'); self.reveal('low')
        strike=Line(gone[1].get_corner(DL)+DL*.1,gone[1].get_corner(UR)+UR*.1,color=INK,stroke_width=8)
        self.play(Create(strike),run_time=.2)
        self.play(rig.a.animate.set_value(235.),rig.b.animate.set_value(-55.),rig.p.animate.set_value(170.),
                  FadeOut(VGroup(gone,strike),shift=UP*.3),run_time=max(.5,self.T1-.05-self.t),rate_func=smooth)
        self.finish()


# ======================================================================= RULE 2
class Rule2(Chapter):
    CH='rule2'; RULE=2

    def construct(self):
        self.setup_chapter()
        self.remove(self.chip)
        rig=Rig(a=235.,b=-55.,p=170.); base,legs,corner=rig.parts()
        rig.mark.set_value(0.)   # the ghosts carry wedge + readout during the tally
        self.add(base,legs,corner)
        A,B,O=rig.A(),rig.B(),rig.O()

        def ghost(d):
            P=rig.pt(d)
            return VGroup(Line(P,A,color=INK,stroke_width=5,stroke_opacity=.5),Line(P,B,color=INK,stroke_width=5,stroke_opacity=.5),
                          wedge(P,A,B,.55,CORAL,.85),Dot(P,radius=.12,color=CORAL),
                          tex(r'35^\circ',50,INK).move_to(P+unit(P-O)*.55+unit(unit(A-P)+unit(B-P))*-.1))
        tally=VGroup(*[tex(r'35^\circ',124,CORAL) if k%2==0 else tex('=',124) for k in range(5)]).arrange(RIGHT,buff=.3)
        fit(tally).move_to([HX,HY,0])
        ghosts=VGroup()
        for k,d in enumerate((170.,105.,40.)):
            if k:
                self.play(rig.p.animate.set_value(d),run_time=max(.25,on('b1',2*k)-.1-self.t),rate_func=smooth)
            g=ghost(d); ghosts.add(g)
            anims=[FadeIn(tally[2*k],scale=1.4),FadeIn(g)]
            if k: anims.append(FadeIn(tally[2*k-1]))
            else: anims.append(FadeIn(self.chip,shift=RIGHT*.3))
            self.play(*anims,run_time=.2 if k else .3); self.hit('stamp')
        every=hl(head('same at',90),head('every point',100,TEAL))
        self.at(cue('b1','every point')-.4)
        g4,g5=ghost(205.),ghost(8.); ghosts.add(g4,g5)
        self.play(swap(tally,every),LaggedStart(FadeIn(g4,scale=1.3),FadeIn(g5,scale=1.3),lag_ratio=.4),run_time=.6); self.hit('pop'); self.hit('pop',self.t+.2)
        self.play(rig.p.animate.set_value(105.),run_time=1.0,rate_func=smooth)

        # ---------------- rule two: edge = half the center ----------------
        self.at(cue('b2')+.05)
        self.play(ghosts.animate.set_opacity(.22),run_time=.4)
        chordhi=Line(A,B,color=TEAL,stroke_width=14)
        self.at(cue('b2','chord')-.1)
        self.play(Create(chordhi),run_time=.4); self.hit('swipe')
        arc_edge=Arc(radius=rig.R.get_value(),start_angle=np.radians(-55),angle=np.radians(290),arc_center=O,color=CORAL,stroke_width=14)
        self.at(cue('b2','along the edge')-.1)
        self.play(ShowPassingFlash(arc_edge,time_width=.5),run_time=1.0); self.hit('whoosh')
        half=hl(head('edge',92,CORAL),tex('=',104),tex(r'\tfrac12',104),head('center',92,TEAL))
        self.at(cue('b2','half')-.1)
        self.play(swap(every,half,'scale'),run_time=.36); self.hit('stamp')
        cw=VGroup(wedge(O,A,B,.75,TEAL,.85),tex(r'70^\circ',56,INK).move_to(O+unit(unit(A-O)+unit(B-O))*1.2))
        self.at(cue('b2','center')-.1)
        self.play(FadeIn(cw,scale=1.4),run_time=.3); self.hit('pop')

        # ---------------- same move: center, isosceles x/x, y/y ----------------
        P=rig.P()
        self.at(on('b3',0)-.05)
        self.play(FadeOut(ghosts),FadeOut(chordhi),FadeOut(cw),rig.mark.animate.set_value(0.),run_time=.35)
        odot=Dot(O,radius=.12,color=INK)
        radii=VGroup(*[Line(O,X,color=TEAL,stroke_width=8) for X in (P,A,B)])
        self.at(on('b3',1)-.05)
        self.add(odot)
        self.play(LaggedStart(*[Create(r) for r in radii],lag_ratio=.25),run_time=.6); self.hit('swipe')
        ticks=VGroup(*[tick_mark(O,X) for X in (P,A,B)])
        self.play(FadeIn(ticks,scale=1.5),run_time=.25,fast=True); self.hit('click')
        shade=VGroup(Polygon(P,O,A,stroke_width=0,fill_color=TEAL,fill_opacity=.16),Polygon(P,O,B,stroke_width=0,fill_color=YELLOW,fill_opacity=.22))
        self.at(on('b3',3)-.05)
        self.play(FadeIn(shade),run_time=.35)
        self.bring_to_front(radii,legs,odot)
        xP=wedge(P,A,O,.8,TEAL); xA=wedge(A,P,O,.8,TEAL); yP=wedge(P,O,B,.8,YELLOW); yB=wedge(B,O,P,.8,YELLOW)
        def lbl(V,X,Y,s,c,r=1.18): return tex(s,62,c).move_to(V+unit(unit(X-V)+unit(Y-V))*r)
        lx=VGroup(lbl(P,A,O,'x',TEAL),lbl(A,P,O,'x',TEAL)); ly=VGroup(lbl(P,O,B,'y',GOLD),lbl(B,O,P,'y',GOLD))
        self.at(on('b3',4)-.08)
        self.play(FadeIn(VGroup(xP,xA),scale=1.3),FadeIn(lx),run_time=.3); self.hit('pop')
        self.at(on('b3',5)-.08)
        self.play(FadeIn(VGroup(yP,yB),scale=1.3),FadeIn(ly),run_time=.3); self.hit('pop')

        # ---------------- slide the pieces to the center ----------------
        D=O+unit(O-P)*rig.R.get_value()
        dline=DashedLine(O,D,color=INK,stroke_width=6,dash_length=.15)
        xP2,xA2,yP2,yB2=xP.copy(),xA.copy(),yP.copy(),yB.copy()
        self.at(on('b4',0)-.05)
        self.add(dline); self.hit('whoosh')
        self.play(Create(dline,run_time=.3),xP2.animate(run_time=1.1,rate_func=smooth).shift(O-P),yP2.animate(run_time=1.1,rate_func=smooth).shift(O-P),
                  Rotate(xA2,PI,about_point=(O+A)/2,run_time=1.1,rate_func=smooth),Rotate(yB2,PI,about_point=(O+B)/2,run_time=1.1,rate_func=smooth)); self.hit('pop')
        two_x=tex('2x',62,TEAL).move_to(O+unit(unit(A-O)+unit(D-O))*1.25)
        two_y=tex('2y',62,GOLD).move_to(O+unit(unit(B-O)+unit(D-O))*1.25)
        self.at(on('b4',1)-.06)
        self.play(FadeIn(two_x,scale=1.5),run_time=.25); self.hit('stamp')
        self.at(on('b4',2)-.06)
        self.play(FadeIn(two_y,scale=1.5),run_time=.25); self.hit('stamp')
        r1=VGroup(head('center',62,TEAL),tex('=2x+2y',72)).arrange(RIGHT,buff=.2)
        r2=VGroup(head('edge',62,CORAL),tex('=x+y',72)).arrange(RIGHT,buff=.2)
        rows=fit(VGroup(r1,r2).arrange(DOWN,aligned_edge=LEFT,buff=.35),3.4).move_to([5.75,.2,0])
        self.at(on('b4',3)-.05)
        self.play(FadeIn(r1,shift=UP*.2),run_time=.3); self.hit('click')
        self.at(on('b4',4)-.05)
        self.play(FadeIn(r2,shift=UP*.2),run_time=.3); self.hit('click')
        exh=hl(head('exactly',96),head('half',116,CORAL),minor=True)
        self.at(on('b4',5)-.06)
        self.play(swap(half,exh,'scale'),run_time=.36); self.hit('stamp'); self.reveal('chime')
        self.play(Circumscribe(rows,color=YELLOW,buff=.15),run_time=1.0)

        # ---------------- open the chord into a diameter ----------------
        self.at(cue('b5')+.02)
        self.play(FadeOut(VGroup(xP,xA,yP,yB,xP2,xA2,yP2,yB2,lx,ly,two_x,two_y,shade,ticks,dline,radii,rows)),rig.mark.animate.set_value(1.),run_time=.4)
        def cwedge():
            a,b,p=rig.a.get_value()%360,rig.b.get_value()%360,rig.p.get_value()%360
            span=(b-a)%360
            if (p-a)%360<span: a,span=b,360-span      # use the arc that does NOT contain P
            pts=[rig.O()]+[rig.O()+.8*np.array([np.cos(np.radians(a+span*t)),np.sin(np.radians(a+span*t)),0]) for t in np.linspace(0,1,32)]
            mid=np.radians(a+span/2)
            return VGroup(Polygon(*pts,stroke_color=INK,stroke_width=3,fill_color=TEAL,fill_opacity=.85),
                          tex(f'{span:.0f}^\\circ',56,INK).move_to(rig.O()+1.3*np.array([np.cos(mid),np.sin(mid),0])))
        cwl=always_redraw(cwedge)
        self.add(cwl,odot); self.bring_to_front(legs,corner)
        self.at(cue('b5','diameter')-.7)
        self.riser(1.0)
        self.play(rig.a.animate.set_value(180.),rig.b.animate.set_value(0.),rig.p.animate.set_value(90.),run_time=1.1,rate_func=smooth); self.hit('ding')
        c180=hl(head('center',92,TEAL),tex(r'180^\circ',108,TEAL))
        self.at(on('b5',1)-.06)
        self.play(swap(exh,c180),run_time=.36); self.hit('stamp')
        e90=hl(head('center',92,TEAL),tex(r'180^\circ',108,TEAL),tex(r'\to',104),head('edge',92,CORAL),tex(r'90^\circ',108,CORAL))
        self.at(on('b5',2)-.06)
        self.play(FadeOut(c180,run_time=.05),FadeIn(e90[:2],run_time=.05),FadeIn(e90[2:],scale=1.4),Flash(rig.P(),color=YELLOW,line_length=.3,flash_radius=.6),run_time=.3); self.remove(c180); self.hit('stamp')
        r12=hl(head('rule 1',100,TEAL),tex('=',108),head('rule 2',100,CORAL))
        self.at(on('b5',3)-.06)
        self.play(swap(e90,r12,'scale'),self.delta.smile(),run_time=.36); self.hit('ding'); self.reveal('chime')
        self.play(rig.p.animate.set_value(130.),run_time=1.0,rate_func=smooth)

        # ---------------- the other side of the chord ----------------
        qa=ValueTracker(270.)
        def lower():
            Q=rig.pt(qa.get_value()); Aa,Bb=rig.A(),rig.B()
            return VGroup(Line(Q,Aa,color=INK,stroke_width=7),Line(Q,Bb,color=INK,stroke_width=7),wedge(Q,Aa,Bb,.45,GOLD,.9),
                          Dot(Q,radius=.14,color=GOLD),tex(f'{ang(Q,Aa,Bb):.0f}^\\circ',54,INK).move_to(Q+np.array([.95,-.2,0])))
        self.at(cue('b6')-.95)
        self.play(rig.a.animate.set_value(235.),rig.b.animate.set_value(-55.),rig.p.animate.set_value(105.),FadeOut(r12,shift=UP*.3),run_time=.8,rate_func=smooth)
        lw=always_redraw(lower)
        self.at(cue('b6','below')-.1)
        self.play(FadeIn(lw,shift=DOWN*.2),run_time=.35); self.hit('pop')
        o145=hl(head('other side:',90),tex(r'145^\circ',112,GOLD))
        self.at(cue('b6','One forty')-.12)
        self.play(FadeIn(o145,scale=1.3),run_time=.3); self.hit('stamp')
        self.play(qa.animate.set_value(285.),run_time=.5,rate_func=there_and_back)

        # ---------------- 35 + 145 = 180: opposite corners ----------------
        sm=VGroup(tex(r'35^\circ',116,CORAL),tex('+',116),tex(r'145^\circ',116,GOLD),tex('=',116),tex(r'180^\circ',116,TEAL)).arrange(RIGHT,buff=.25)
        fit(sm).move_to([HX,HY,0])
        self.at(on('b7',0)-.06)
        self.play(FadeOut(o145,shift=UP*.3,run_time=.12),FadeIn(sm[0],scale=1.4,run_time=.22)); self.hit('stamp')
        self.at(on('b7',3)-.06)
        self.play(FadeIn(sm[1]),FadeIn(sm[2],scale=1.4),run_time=.25,fast=True); self.hit('stamp')
        self.at(cue('b7','one eighty')-.1)
        self.play(FadeIn(sm[3]),FadeIn(sm[4],scale=1.4),run_time=.25,fast=True); self.hit('stamp')
        lw.clear_updaters()
        Q=rig.pt(270.); P=rig.P()
        quad=Polygon(P,A,Q,B,stroke_color=YELLOW,stroke_width=12,fill_color=YELLOW,fill_opacity=.12)
        self.at(on('b7',5)-.05)
        self.play(Create(quad),LaggedStart(*[Flash(X,color=YELLOW,line_length=.2,flash_radius=.35) for X in (P,A,Q,B)],lag_ratio=.2),run_time=.9)
        for k in range(4): self.hit('tick',self.t-.8+.18*k)
        self.bring_to_front(legs,corner,lw)
        opp=hl(head('opposite corners',88),tex('=',104),tex(r'180^\circ',112,TEAL))
        self.at(on('b7',8)-.05)
        self.play(Flash(P,color=CORAL,line_length=.25,flash_radius=.55),Flash(Q,color=CORAL,line_length=.25,flash_radius=.55),run_time=.6); self.hit('click')
        self.at(on('b7',10)-.06)
        self.play(swap(sm,opp,'scale'),run_time=.36); self.hit('stamp'); self.reveal('chime')

        # ---------------- both proofs leaned on the triangle sum ----------------
        self.at(cue('b8')+.02)
        self.play(FadeOut(VGroup(quad,lw)),run_time=.35)
        trif=Polygon(A,B,P,stroke_color=YELLOW,stroke_width=12,fill_color=YELLOW,fill_opacity=.18)
        tw=VGroup(wedge(A,B,P,.6,TEAL,.9),wedge(B,P,A,.6,CORAL,.9))
        tq=hl(head('triangle',100),tex('=',108),tex(r'180^\circ',112,TEAL),tex('?',112,CORAL))
        self.at(cue('b8','triangle')-.2)
        self.play(FadeIn(trif),FadeIn(tw,scale=1.3),swap(opp,tq),run_time=.45); self.hit('stamp')
        self.bring_to_front(legs,corner)
        self.play(self.delta.surprised(),run_time=.3)
        self.at(self.T1-.6)
        self.play(FadeOut(VGroup(trif,tw,odot,cwl.clear_updaters(),tq)),FadeOut(static(base,legs,corner)),run_time=.5)
        self.finish()


# ---------------- paper-tearing helpers (from the triangle Short) ----------------
def jag(P,Q,n=7,amp=.09,seed=0):
    rng=np.random.default_rng(seed); d=Q-P; nrm=np.array([-d[1],d[0],0])/np.linalg.norm(d)
    return [P+d*t+nrm*(amp*(1 if k%2 else -1)*rng.uniform(.5,1)) for k,t in enumerate(np.linspace(0,1,n))][1:-1]


def torn_pieces(A,B,C,d,colors,seed=1):
    V=[A,B,C]; pieces=[]; cuts=[]
    for i in range(3):
        P=V[i]; Q=V[(i+1)%3]; R=V[(i+2)%3]
        a=P+unit(Q-P)*d; b=P+unit(R-P)*d
        path=[a]+jag(a,b,seed=seed+i)+[b]; cuts.append(path)
        pieces.append(Polygon(P,*path,stroke_color=INK,stroke_width=3,fill_color=colors[i],fill_opacity=.95))
    pts=[]
    for i in range(3): pts+=cuts[i][::-1]
    body=Polygon(*pts,stroke_color=INK,stroke_width=5,fill_color=PAPER,fill_opacity=1)
    return pieces,body


def rigid(mob,pivot,angle,shift,rate=smooth):
    start=mob.copy()
    def upd(m,a):
        a=rate(a); m.become(start.copy().rotate(angle*a,about_point=pivot).shift(shift*a))
    return UpdateFromAlphaFunc(mob,upd)


def interior_start(V,P1,P2):
    a1=np.degrees(np.arctan2(*(P1-V)[1::-1])); a2=np.degrees(np.arctan2(*(P2-V)[1::-1]))
    return a1 if (a2-a1)%360<180 else a2


# ======================================================================= RULE 3
class Rule3(Chapter):
    CH='rule3'; RULE=3

    def construct(self):
        self.setup_chapter()
        self.remove(self.chip)
        A=np.array([-4.6,-3.0,0])
        bx=ValueTracker(1.8); cx=ValueTracker(-1.2); cy=ValueTracker(1.9); op=ValueTracker(0.)
        B=lambda: np.array([bx.get_value(),-3.0,0]); C=lambda: np.array([cx.get_value(),cy.get_value(),0])
        def tri():
            o=op.get_value(); a,b,c=A,B(),C(); r=min(.8,.32*min(np.linalg.norm(b-a),np.linalg.norm(c-a),np.linalg.norm(c-b)))
            return VGroup(Polygon(a,b,c,stroke_color=INK,stroke_width=10,fill_color=PAPER,fill_opacity=o).set_stroke(opacity=o),
                          wedge(a,b,c,r,TEAL,.9*o,3*o),wedge(b,c,a,r,CORAL,.9*o,3*o),wedge(c,a,b,r,YELLOW,.9*o,3*o))
        tr=always_redraw(tri)
        hop=ValueTracker(0.)
        def live():
            a=round(ang(A,B(),C())); b=round(ang(B(),C(),A)); c=180-a-b
            return hl(tex(f'{a}^\\circ',104,TEAL),tex('+',104),tex(f'{b}^\\circ',104,CORAL),tex('+',104),tex(f'{c}^\\circ',104,GOLD),
                      tex('=',104),tex(r'180^\circ',112),buff=.2).set_opacity(hop.get_value())
        lv=always_redraw(live)
        self.add(tr,lv)
        self.play(FadeIn(self.chip,shift=RIGHT*.3),op.animate.set_value(1.),run_time=.5); self.hit('swipe')
        self.at(cue('c1','Every')-.1)
        self.play(hop.animate.set_value(1.),run_time=.3); self.hit('stamp')
        self.play(cx.animate.set_value(-.6),run_time=.9,rate_func=smooth)
        # 'Stretch it. Squash it. Make it skinny. One eighty, every time.'
        for k,(x,y) in enumerate(((1.7,2.05),(-.2,-1.55))):
            self.at(on('c2',k)-.05)
            self.hit('whoosh')
            self.play(cx.animate.set_value(x),cy.animate.set_value(y),run_time=.7,rate_func=smooth); self.hit('click')
        self.at(on('c2',2)+.25)
        self.play(cx.animate.set_value(-1.5),cy.animate.set_value(-2.55),bx.animate.set_value(2.4),run_time=.6,rate_func=smooth); self.hit('click')
        self.at(on('c2',2)+.85)
        self.play(Circumscribe(lv,color=YELLOW,buff=.12),run_time=.5,fast=True); self.hit('stamp')
        self.play(cx.animate.set_value(-1.2),cy.animate.set_value(1.9),bx.animate.set_value(1.8),run_time=.7,rate_func=smooth)

        # ---------------- tear the corners, line them up ----------------
        Ap,Bp,Cp=A,B(),C()
        cols=[TEAL,CORAL,YELLOW]
        pieces,body=torn_pieces(Ap,Bp,Cp,1.3,cols,1)
        cen=(Ap+Bp+Cp)/3
        self.at(cue('c2b','Tear')-.05)
        self.remove(tr); self.add(body,*pieces)
        self.play(*[p.animate.shift(unit(p.get_center()-cen)*.35) for p in pieces],run_time=.35); self.hit('tear')
        Q=np.array([5.0,-1.4,0]); V=[Ap,Bp,Cp]
        aA,aB=ang(Ap,Bp,Cp),ang(Bp,Cp,Ap)
        tgt={1:0,2:aB,0:aB+(180-aA-aB)}
        baseL=Line(Q+LEFT*2.3,Q+RIGHT*2.3,color=INK,stroke_width=6)
        self.at(cue('c2b','line them')-.1)
        self.hit('whoosh')
        mv=[]
        for i in (1,2,0):
            P=V[i]; s0=interior_start(P,V[(i+1)%3],V[(i+2)%3]); pivot=P+unit(pieces[i].get_center()-cen)*.35
            mv.append(rigid(pieces[i],pivot,np.radians(tgt[i]-s0),Q-pivot,spring))
        self.play(LaggedStart(*mv,lag_ratio=.18),Create(baseL),run_time=1.2); self.hit('stamp')
        arc180=Arc(radius=1.3,start_angle=0,angle=PI,arc_center=Q,color=INK,stroke_width=5)
        sl=hl(head('straight line',96,TEAL),tex('=',104),tex(r'180^\circ',112))
        self.at(cue('c2b','straight')-.1)
        self.play(Create(arc180),baseL.animate.set_color(TEAL),FadeOut(lv),FadeIn(sl,shift=UP*.3),run_time=.4); self.hit('ding'); self.reveal('chime')
        tru=hl(head('true',104,TEAL),tex(r'\checkmark',104,TEAL))
        self.at(cue('c2c','true')-.1)
        self.play(swap(sl,tru,'scale'),run_time=.45,fast=True); self.hit('pop')
        lay=hl(head('true',104,TEAL),tex(r'\checkmark',104,TEAL),head('but why?',104,CORAL),buff=.3)
        extra=lay[2]; why=VGroup(tru,extra)
        self.at(cue('c2c','Not why')-.08)
        self.play(tru[0].animate.move_to(lay[0]),tru[1].animate.move_to(lay[1]),FadeIn(extra,scale=1.4),self.delta.surprised(),run_time=.3); self.hit('stamp')

        # ---------------- the parallel line: Z twins ----------------
        self.at(cue('c3')+.02)
        triS=Polygon(Ap,Bp,Cp,stroke_color=INK,stroke_width=10,fill_color=PAPER,fill_opacity=1)
        W=[wedge(Ap,Bp,Cp,.8,TEAL,.9),wedge(Bp,Cp,Ap,.8,CORAL,.9),wedge(Cp,Ap,Bp,.8,YELLOW,.9)]
        self.play(FadeOut(VGroup(body,*pieces,baseL,arc180)),FadeIn(triS),*[FadeIn(w) for w in W],self.delta.smile(),run_time=.4); self.hit('pop')
        par=DashedLine(Cp+LEFT*3.6,Cp+RIGHT*3.6,color=INK,stroke_width=7,dash_length=.18)
        self.at(cue('c3','one line')-.1)
        self.play(Create(par),run_time=.7); self.hit('swipe')
        pm=VGroup(*[Triangle(color=INK,fill_opacity=1,stroke_width=0).scale(.1).rotate(-PI/2).move_to(X) for X in ((Ap+Bp)/2,Cp+RIGHT*2.2)])
        pl=hl(head('parallel to the base',96,TEAL))
        self.at(cue('c3','parallel')-.1)
        self.play(FadeIn(pm,scale=1.5),swap(why,pl),run_time=.36); self.hit('click')
        z1=VMobject(stroke_color=TEAL,stroke_width=10).set_points_as_corners([Cp+LEFT*2.4,Cp,Ap,Ap+RIGHT*2.4])
        z2=VMobject(stroke_color=CORAL,stroke_width=10).set_points_as_corners([Cp+RIGHT*2.4,Cp,Bp,Bp+LEFT*2.4])
        ac,bc=W[0].copy(),W[1].copy()
        tw=hl(head('a twin',100),head('up top',100,TEAL),minor=True)
        self.at(on('c4',0)-.05)
        self.play(Create(z1),swap(pl,tw),run_time=.45); self.hit('click')
        self.play(Rotate(ac,PI,about_point=(Ap+Cp)/2),run_time=.8,rate_func=smooth); self.hit('pop')
        zz=hl(head('same Z',104,CORAL),head('same angle',96))
        self.at(on('c4',2)-.05)
        self.play(FadeOut(z1),Create(z2),swap(tw,zz),run_time=.45); self.hit('click')
        self.play(Rotate(bc,PI,about_point=(Bp+Cp)/2),run_time=.8,rate_func=smooth); self.hit('pop')
        self.play(FadeOut(z2),run_time=.25)
        top=Arc(radius=1.3,start_angle=0,angle=PI,arc_center=Cp,color=INK,stroke_width=6)
        st=hl(head('one straight line',96,TEAL),tex('=',104),tex(r'180^\circ',112))
        self.at(cue('c5','one straight')-.1)
        self.play(swap(zz,st),Create(top),par.animate.set_color(TEAL),run_time=.5); self.hit('ding'); self.reveal('chime')
        self.at(cue('c5','One eighty')-.1)
        self.play(VGroup(W[2],ac,bc).animate.scale(1.12,about_point=Cp),rate_func=there_and_back,run_time=.5); self.hit('stamp')

        # ---------------- remember that line: rules 4-6 stand on it; it is the step that can fail ----------------
        glow=Line(Cp+LEFT*3.6,Cp+RIGHT*3.6,color=TEAL,stroke_width=18)
        rem=hl(head('remember',96),head('this line',104,TEAL),minor=True)
        self.at(cue('c6')+.02)
        self.play(swap(st,rem),ShowPassingFlash(glow,time_width=.6),run_time=.8); self.hit('swipe')
        frs=VGroup(*[RoundedRectangle(width=2.5,height=1.75,corner_radius=.15,stroke_color=INK,stroke_width=3,fill_color=PAPER,fill_opacity=1).move_to([5.75,y,0]) for y in (1.55,-.45,-2.45)])
        nums=VGroup(*[tex(str(k),34,INK).move_to(f.get_corner(UL)+np.array([.2,-.2,0])) for k,f in zip((4,5,6),frs)])
        mini=[always_redraw(lambda i=i,y=y: icon(i,self.clk.get_value(),center=(5.75,y+.08,0),scale=.62)) for i,y in ((3,1.55),(4,-.45),(5,-2.45))]
        links=VGroup(*[DashedLine(Cp+RIGHT*3.6,f.get_left(),color=TEAL,stroke_width=3,dash_length=.12) for f in frs])
        self.at(cue('c6','Three more')-.1)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(f,scale=.7),FadeIn(n_),FadeIn(m_)) for f,n_,m_ in zip(frs,nums,mini)],lag_ratio=.25),
                  Create(links),run_time=.9)
        for k in range(3): self.hit('pop',self.t-.8+.22*k)
        fail=hl(head('the step that',92),head('can fail',104,CORAL))
        crack=VMobject(stroke_color=CORAL,stroke_width=8).set_points_as_corners([Cp+RIGHT*1.6+UP*.35,Cp+RIGHT*1.85+DOWN*.05,Cp+RIGHT*1.6+DOWN*.25,Cp+RIGHT*1.9+DOWN*.55])
        self.at(cue('c6','can fail')-.12)
        self.riser(.5,self.t-.5)
        self.play(swap(rem,fail),par.animate.set_color(CORAL),Create(crack),self.delta.surprised(),run_time=.4); self.hit('tear')
        self.at(self.T1-.5)
        self.play(FadeOut(VGroup(triS,*W,ac,bc,top,par,pm,crack,fail,frs,nums,links,*static(*mini))),run_time=.4)
        self.finish()


# ======================================================================= RULE 4
TA=np.array([-2.2,2.75,0]); TB=np.array([-3.6,-3.6,0]); TC=np.array([5.6,-3.6,0])


def lat(i,j,n): return TA+i*(TB-TA)/n+j*(TC-TB)/n
def ups(n): return [(i,j) for i in range(n) for j in range(i+1)]
def downs(n): return [(i,j) for i in range(1,n) for j in range(i)]
def up_tri(i,j,n,col=TEAL,op=.5):
    return Polygon(lat(i,j,n),lat(i+1,j,n),lat(i+1,j+1,n),stroke_color=INK,stroke_width=2,fill_color=col,fill_opacity=op)
def side_ticks(n,size=.22):
    g=VGroup()
    for P,col in ((TB,TEAL),(TC,CORAL)):
        d=unit(P-TA); nrm=np.array([-d[1],d[0],0])
        for k in range(1,n):
            X=TA+k/n*(P-TA); g.add(Line(X-nrm*size,X+nrm*size,color=col,stroke_width=7))
    return g


class Rule4(Chapter):
    CH='rule4'; RULE=4

    def construct(self):
        self.setup_chapter()
        self.remove(self.chip)
        A,B,C=TA,TB,TC
        tri=Polygon(A,B,C,stroke_color=INK,stroke_width=10,fill_color=PAPER,fill_opacity=1)
        left=Line(A,B,color=TEAL,stroke_width=13); right=Line(A,C,color=CORAL,stroke_width=13)
        tk=side_ticks(5)
        self.play(FadeIn(self.chip,shift=RIGHT*.3),FadeIn(tri,scale=.9),run_time=.45); self.hit('swipe')
        sh=hl(head('short side',96,TEAL))
        self.at(cue('d1','short')-.1)
        self.play(Create(left),FadeIn(sh,shift=UP*.3),LaggedStart(*[FadeIn(t_,scale=2) for t_ in tk[:4]],lag_ratio=.2),run_time=.6)
        for k in range(4): self.hit('tick',self.t-.5+.12*k)
        lo=hl(head('short side',96,TEAL),head('long side',96,CORAL),buff=.6)
        self.at(cue('d1','long')-.1)
        self.play(Create(right),FadeIn(lo[1],shift=UP*.3),sh.animate.move_to(lo[0]),LaggedStart(*[FadeIn(t_,scale=2) for t_ in tk[4:]],lag_ratio=.2),run_time=.6)
        for k in range(4): self.hit('tick',self.t-.5+.12*k)
        baseG=Line(B,C,color=GOLD,stroke_width=13)
        self.at(cue('d1','parallel')-.1)
        self.play(ShowPassingFlash(baseG,time_width=.8),run_time=.6); self.hit('swipe')
        # 'One. Two. Three. Four.'
        rungs=VGroup()
        for k in range(4):
            f=(k+1)/5; r=Line(A+f*(B-A),A+f*(C-A),color=INK,stroke_width=8)
            start=Line(A,A+(C-A)*1e-3,color=INK,stroke_width=8)
            self.at(on('d2',k)-.3)
            self.add(start)
            self.play(Transform(start,r),run_time=.3,rate_func=rush_into,fast=True)
            self.remove(start); self.add(r); rungs.add(r); self.hit('stamp')
            self.play(Flash(r.get_start(),color=YELLOW,line_length=.22,flash_radius=.35),Flash(r.get_end(),color=YELLOW,line_length=.22,flash_radius=.35),run_time=.22,fast=True)
        nums=VGroup()
        for k in range(1,5):
            for P,col,sgn in ((B,TEAL,-1),(C,CORAL,1)):
                X=A+k/5*(P-A); nums.add(tex(str(k),50,col).move_to(X+np.array([sgn*.55,.12,0])))
        sm=hl(head('same mark',104,TEAL))
        self.at(cue('d2','same mark')-.15)
        self.play(FadeOut(VGroup(sh,lo[1])),FadeIn(sm,scale=1.3),LaggedStart(*[FadeIn(n_,scale=1.5) for n_ in nums],lag_ratio=.06),run_time=.8); self.hit('pop')
        # 'Sixty percent down here means sixty percent down there.' + attack: slide it
        f=ValueTracker(.6)
        def slider():
            ff=f.get_value(); D=A+ff*(B-A); E=A+ff*(C-A)
            return VGroup(Line(D,E,color=GOLD,stroke_width=12),Dot(D,radius=.14,color=INK),Dot(E,radius=.14,color=INK),
                          tex(f'{ff*100:.0f}\\%',60,TEAL).next_to(D,LEFT,buff=.25),tex(f'{ff*100:.0f}\\%',60,CORAL).next_to(E,RIGHT,buff=.2))
        sl=always_redraw(slider)
        hp=always_redraw(lambda: hl(tex(f'{f.get_value()*100:.0f}\\%',116,TEAL),tex('=',116),tex(f'{f.get_value()*100:.0f}\\%',116,CORAL)))
        self.at(cue('d3')-.1)
        self.play(FadeOut(nums),FadeOut(sm),rungs.animate.set_stroke(opacity=.18),FadeIn(sl),run_time=.3)
        self.add(hp); self.hit('stamp')
        self.at(cue('d3','means')-.1)
        self.play(Flash(A+.6*(B-A),color=YELLOW,flash_radius=.4),Flash(A+.6*(C-A),color=YELLOW,flash_radius=.4),run_time=.4); self.hit('click')
        self.hit('whoosh')
        self.play(f.animate.set_value(.85),run_time=.75,rate_func=smooth)
        self.play(f.animate.set_value(.3),run_time=.8,rate_func=smooth)
        self.play(f.animate.set_value(.6),run_time=max(.4,cue('d4')-.05-self.t),rate_func=smooth); self.hit('click')

        # ---------------- copies of the top triangle tile it ----------------
        n=5
        self.remove(hp)
        why=hl(head("here's why",104))
        self.play(FadeOut(sl),FadeIn(why,shift=UP*.3),run_time=.45,fast=True)
        top=up_tri(0,0,n,TEAL,.85)
        sc=hl(head('slide copies',100),head('down',100,TEAL))
        self.at(cue('d4','Slide')-.1)
        self.play(swap(why,sc),FadeIn(top,scale=1.3),run_time=.4); self.hit('pop')
        self.play(top.animate.scale(1.25),rate_func=there_and_back,run_time=.45,fast=True)
        copies=[top.copy().set_fill(opacity=.5) for _ in ups(n)]
        self.at(cue('d4','tiny')-.1)
        self.hit('swipe')
        self.play(LaggedStart(*[c_.animate.shift(lat(i,j,n)-A) for c_,(i,j) in zip(copies,ups(n))],lag_ratio=.07),run_time=1.3)
        for k in range(0,15,2): self.hit('tick',self.t-1.2+.08*k)
        fl=hl(head('flipped copies',104,GOLD),minor=True)
        self.at(cue('d4','gaps')-.1)
        self.play(swap(sc,fl),run_time=.36)
        dcop=[]
        for i,j in downs(n):
            u=up_tri(i,j,n,YELLOW,.6); dcop.append((u,(lat(i,j,n)+lat(i+1,j+1,n))/2))
        self.play(LaggedStart(*[Rotate(u,PI,about_point=pv) for u,pv in dcop],lag_ratio=.08),run_time=1.2)
        for k in range(0,10,2): self.hit('tick',self.t-1.1+.1*k)
        self.bring_to_front(rungs)
        pf=hl(head('perfect tiling',104,TEAL))
        self.at(cue('d4','tile the')-.15)
        self.play(swap(fl,pf),Flash(tri.get_center(),color=YELLOW,line_length=.4,flash_radius=1.8),run_time=.5); self.hit('stamp')
        allt=[*copies,*[u for u,_ in dcop]]; allt.sort(key=lambda m_: -m_.get_center()[1])
        self.play(LaggedStart(*[m_.animate(rate_func=there_and_back).set_fill(opacity=.95) for m_ in allt],lag_ratio=.05),run_time=1.1)

        # ---------------- equal steps; count 3:2 on both sides ----------------
        tiles=VGroup(*copies,*[u for u,_ in dcop])
        lsteps=[Line(A+k/n*(B-A),A+(k+1)/n*(B-A),color=TEAL,stroke_width=20) for k in range(n)]
        rsteps=[Line(A+k/n*(C-A),A+(k+1)/n*(C-A),color=CORAL,stroke_width=20) for k in range(n)]
        es=hl(head('equal steps',104,GOLD))
        self.at(on('d5',0)-.05)
        self.play(swap(pf,es),run_time=.36)
        self.play(LaggedStart(*[AnimationGroup(ShowPassingFlash(l_.copy(),time_width=.9),ShowPassingFlash(r_.copy(),time_width=.9)) for l_,r_ in zip(lsteps,rsteps)],lag_ratio=.3),run_time=1.1)
        for k in range(n): self.hit('click',self.t-1.0+.22*k)
        cut=Line(A+.6*(B-A),A+.6*(C-A),color=GOLD,stroke_width=13)
        def cnt(P,col,ks,sgn):
            return VGroup(*[tex(str(ix+1),54,col).move_to(A+(k+.5)/n*(P-A)+np.array([sgn*.6,0,0])) for ix,k in enumerate(ks)])
        l3,r3=cnt(B,TEAL,[0,1,2],-1),cnt(C,CORAL,[0,1,2],1); l2,r2=cnt(B,INK,[3,4],-1),cnt(C,INK,[3,4],1)
        self.at(on('d5',2)-.08)
        self.play(tiles.animate.set_fill(opacity=.18),rungs.animate.set_stroke(opacity=.3),Create(cut),
                  LaggedStart(*[FadeIn(m_,scale=1.6) for m_ in (*l3,*r3)],lag_ratio=.1),run_time=.45,fast=True)
        for k in range(3): self.hit('pop',self.t-.4+.12*k)
        self.at(on('d5',3)-.06)
        self.play(LaggedStart(*[FadeIn(m_,scale=1.6) for m_ in (*l2,*r2)],lag_ratio=.12),run_time=.4,fast=True); self.hit('click')
        res=VGroup(tex('3:2',124,TEAL),tex('=',124),tex('3:2',124,CORAL)).arrange(RIGHT,buff=.35); fit(res).move_to([HX,HY,0])
        self.at(on('d5',4)-.06)
        self.play(FadeOut(es,shift=UP*.3,run_time=.14),FadeIn(res[0],scale=1.4,run_time=.25)); self.hit('stamp')
        self.at(on('d5',5)-.06)
        self.play(FadeIn(res[1:],scale=1.4),run_time=.3,fast=True); self.hit('stamp')
        self.play(Circumscribe(res,color=GOLD,buff=.15),self.delta.smile(),run_time=.8); self.hit('ding'); self.reveal('chime')
        allt2=sorted([*copies,*[u for u,_ in dcop]],key=lambda m_: -m_.get_center()[1])
        self.play(LaggedStart(*[m_.animate(rate_func=there_and_back).set_fill(opacity=.6) for m_ in allt2],lag_ratio=.05),
                  cut.animate(rate_func=there_and_back).set_stroke(width=20),run_time=1.6)   # keep the hold alive (no static >2.5 s)

        # ---------------- between the marks: smaller tiles ----------------
        btw=hl(head('between the marks?',100,CORAL))
        self.at(cue('d5b','between')-.1)
        self.play(swap(res,btw),FadeOut(VGroup(l3,r3,l2,r2)),cut.animate.put_start_and_end_on(A+.625*(B-A),A+.625*(C-A)),run_time=.5); self.hit('swipe')
        m=8
        tk8=side_ticks(m,.17)
        tiles8=VGroup(*[up_tri(i,j,m,TEAL,.45) for i,j in ups(m)],
                      *[Polygon(lat(i,j,m),lat(i,j+1,m),lat(i+1,j+1,m),stroke_color=INK,stroke_width=2,fill_color=YELLOW,fill_opacity=.5) for i,j in downs(m)])
        smt=hl(head('smaller tiles',104,TEAL),minor=True)
        self.at(cue('d5b','smaller')-.15)
        self.play(swap(btw,smt),FadeOut(VGroup(tiles,rungs,tk,top)),run_time=.36)
        self.play(LaggedStart(*[FadeIn(t_,scale=.5) for t_ in tiles8],lag_ratio=.012),FadeIn(tk8),run_time=1.0)
        for k in range(8): self.hit('tick',self.t-.9+.11*k)
        self.bring_to_front(cut)
        r8=hl(tex('5:3',124,TEAL),tex('=',124),tex('5:3',124,CORAL),buff=.35)
        self.at(cue('d5b','line up')-.15)
        self.play(swap(smt,r8),Flash(cut.get_start(),color=YELLOW,flash_radius=.4),Flash(cut.get_end(),color=YELLOW,flash_radius=.4),run_time=.5); self.hit('stamp')

        # ---------------- halfway: the midline is half the base ----------------
        D,E=(A+B)/2,(A+C)/2
        self.at(cue('d6','halfway')-.15)
        self.play(FadeOut(VGroup(tiles8,tk8)),FadeIn(tk),cut.animate.put_start_and_end_on(D,E),FadeOut(r8,shift=UP*.3),run_time=.5); self.hit('swipe')
        mids=VGroup(Dot(D,radius=.16,color=GOLD).set_stroke(INK,3),Dot(E,radius=.16,color=GOLD).set_stroke(INK,3))
        mp=hl(head('two midpoints',100,GOLD))
        self.at(cue('d6','midpoints')-.15)
        self.play(FadeIn(mids,scale=2),FadeIn(mp,shift=UP*.3),run_time=.35); self.hit('pop')
        c1,c2=cut.copy(),cut.copy().set_color(YELLOW)
        hb=hl(head('midline',100,GOLD),tex('=',108),tex(r'\tfrac12',108),head('base',100))
        self.at(cue('d6','half the base')-.3)
        self.hit('whoosh')
        self.play(c1.animate.shift(B-D),c2.animate.shift(B-D+(E-D)),swap(mp,hb),run_time=.8,rate_func=smooth); self.hit('stamp')
        x2=tex(r'\times 2',80,INK).next_to((B+C)/2,DOWN,buff=.15).shift(RIGHT*.4)
        self.play(FadeIn(x2,scale=1.5),run_time=.25,fast=True)
        self.at(cue('d6','Keep')-.1)
        self.play(Circumscribe(hb,color=GOLD,buff=.15),self.delta.arm_to(self.delta.get_top()+UP*.6+RIGHT*.2),run_time=.6); self.hit('ding'); self.reveal('chime')
        self.play(self.delta.arm_rest(),run_time=.25)
        self.at(self.T1-.5)
        self.play(FadeOut(VGroup(tri,left,right,tk,cut,mids,c1,c2,x2,hb)),run_time=.4)
        self.finish()


# ======================================================================= RULE 5 (Varignon)
def VT(x,y): return np.array([1.15*x+1.0,.75*y-1.15,0.])
VBASE=[(-3.4,2.6),(3.4,4.15),(2.35,-3.0),(-1.55,-1.5)]
VWOB=[(.7,.9,.3,1.1,.5,.2),(.6,1.2,1.4,.8,.7,2.1),(.75,.8,2.3,1.3,.6,.9),(.65,1.05,.7,.95,.7,1.7)]
def vwob(i,t):
    a,f,ph,g,b,ps=VWOB[i]; x,y=VBASE[i]
    return VT(x+1.2*a*np.sin(2*np.pi*f*t*.55+ph),y+1.2*b*np.cos(2*np.pi*g*t*.55+ps))
def shoelace(pts):
    x=[p[0] for p in pts]; y=[p[1] for p in pts]
    return .5*(sum(x[i]*y[(i+1)%len(pts)]-x[(i+1)%len(pts)]*y[i] for i in range(len(pts))))
def seg_cross(p1,p2,p3,p4):
    d=lambda a,b,c: (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    return d(p1,p2,p3)*d(p1,p2,p4)<0 and d(p3,p4,p1)*d(p3,p4,p2)<0
def inter(p1,p2,p3,p4):
    a=p2-p1; b=p4-p3; t=np.cross(p3-p1,b)[2]/np.cross(a,b)[2]; return p1+a*t
def true_area(A,B,C,D):
    if seg_cross(A,B,C,D):
        X=inter(A,B,C,D); return abs(shoelace([X,B,C]))+abs(shoelace([X,D,A]))
    if seg_cross(B,C,D,A):
        X=inter(B,C,D,A); return abs(shoelace([A,B,X]))+abs(shoelace([X,C,D]))
    return abs(shoelace([A,B,C,D]))


class Rule5(Chapter):
    CH='rule5'; RULE=5

    def construct(self):
        self.setup_chapter()
        self.remove(self.chip)
        X=[ValueTracker(vwob(i,0)[0]) for i in range(4)]; Y=[ValueTracker(vwob(i,0)[1]) for i in range(4)]
        V=lambda i: np.array([X[i].get_value(),Y[i].get_value(),0])
        def mids():
            A,B,C,D=[V(i) for i in range(4)]; return (A+B)/2,(B+C)/2,(C+D)/2,(D+A)/2
        qop=ValueTracker(0.)
        quad=always_redraw(lambda: Polygon(*[V(i) for i in range(4)],stroke_color=INK,stroke_width=10,fill_color=PAPER,fill_opacity=qop.get_value()).set_stroke(opacity=qop.get_value()))
        corners=always_redraw(lambda: VGroup(*[Dot(V(i),radius=.12,color=INK,fill_opacity=qop.get_value()) for i in range(4)]))
        mid_op=ValueTracker(0.); draw=ValueTracker(0.); fill_op=ValueTracker(0.)
        def inner():
            P,Q,R,S=mids(); k=draw.get_value(); g=VGroup()
            if fill_op.get_value()>.01: g.add(Polygon(P,Q,R,S,stroke_width=0,fill_color=YELLOW,fill_opacity=.45*fill_op.get_value()))
            if k>.01:
                for (a,b),c in zip(((P,Q),(Q,R),(R,S),(S,P)),(TEAL,CORAL,TEAL,CORAL)): g.add(Line(a,a+(b-a)*k,color=c,stroke_width=10))
            if mid_op.get_value()>.01:
                for M in (P,Q,R,S): g.add(Dot(M,radius=.15,color=GOLD,fill_opacity=mid_op.get_value()).set_stroke(INK,3,opacity=mid_op.get_value()))
            return g
        inn=always_redraw(inner)
        rop=ValueTracker(0.)
        def ratio():
            A,B,C,D=[V(i) for i in range(4)]; P,Q,R,S=mids()
            r=abs(shoelace([P,Q,R,S]))/true_area(A,B,C,D); ok=abs(r-.5)<.005
            return VGroup(head('inside $\\div$ outside',52),tex(f'={r:.2f}',80,INK if ok else CORAL)).arrange(RIGHT,buff=.2).move_to([7.45,-3.95,0],aligned_edge=RIGHT).set_opacity(rop.get_value())
        rat=always_redraw(ratio)
        self.add(quad,inn,corners,rat)
        clock=ValueTracker(0.)
        def drive(m):
            t=clock.get_value()
            for i in range(4):
                p_=vwob(i,t); X[i].set_value(p_[0]); Y[i].set_value(p_[1])
        drv=Mobject(); drv.add_updater(drive); self.add(drv)
        def run_clock(t_end):
            d=max(.1,t_end-self.t); self.play(clock.animate(rate_func=linear).set_value(clock.get_value()+d),run_time=d)
        self.play(FadeIn(self.chip,shift=RIGHT*.3),qop.animate.set_value(1.),clock.animate(rate_func=linear).set_value(.5),run_time=.5); self.hit('swipe')
        mess=hl(head('any',96),head('messy shape',104,CORAL))
        run_clock(cue('e1','messy')-.1)
        self.play(FadeIn(mess,shift=UP*.3),clock.animate(rate_func=linear).set_value(clock.get_value()+.3),run_time=.3); self.hit('stamp')
        run_clock(cue('e1','midpoints')-.1)
        self.play(mid_op.animate.set_value(1.),clock.animate(rate_func=linear).set_value(clock.get_value()+.3),run_time=.3,rate_func=linear)
        for k in range(4): self.hit('pop',self.t-.3+.07*k)
        self.play(draw.animate.set_value(1.),clock.animate(rate_func=linear).set_value(clock.get_value()+.5),run_time=.5,rate_func=linear); self.hit('swipe')
        run_clock(on('e2',0)-.12)
        drv.clear_updaters(); self.remove(drv)
        P,Q,R,S=mids()
        cp=Line(P,Q,color=YELLOW,stroke_width=15)
        perfect=hl(head('perfect',104,TEAL),head('parallelogram',104,TEAL))
        self.add(cp); self.hit('whoosh')
        self.play(cp.animate.shift((R+S)/2-(P+Q)/2),swap(mess,perfect,'scale'),run_time=.5,rate_func=smooth); self.hit('stamp'); self.reveal('chime')
        self.play(FadeOut(cp),Flash((R+S)/2,color=YELLOW,line_length=.3,flash_radius=.6),run_time=.35)
        # 'Drag any corner. It never breaks, even when the shape caves in.'
        def go(pts,d):
            anims=[]
            for i,xy in pts.items():
                q_=VT(*xy); anims+= [X[i].animate.set_value(q_[0]),Y[i].animate.set_value(q_[1])]
            self.play(*anims,run_time=d,rate_func=smooth)
        self.at(on('e2',2)-.05)
        self.hit('whoosh')
        go({1:(3.3,4.3),3:(-2.8,-1.6)},.6)
        go({0:(-2.0,3.6),2:(2.2,-2.3)},.6); self.hit('click')
        nb=hl(head('never breaks',104,TEAL))
        self.at(on('e2',3)-.06)
        self.play(swap(perfect,nb),run_time=.36); self.hit('stamp')
        cave=hl(head('even',96),head('caved in',104,CORAL),minor=True)
        self.at(on('e2',4)-.06)
        self.play(swap(nb,cave),X[2].animate.set_value(VT(.1,1.0)[0]),Y[2].animate.set_value(VT(.1,1.0)[1]),run_time=.8,rate_func=smooth); self.hit('stamp')
        go({0:(-3.2,3.0),1:(2.8,4.0)},.9)

        # ---------------- one diagonal: rule four inside each triangle ----------------
        self.at(cue('e3')+.02)
        go({i:VBASE[i] for i in range(4)},.7); self.hit('whoosh')
        A,B,C,D=[VT(*VBASE[i]) for i in range(4)]; P,Q,R,S=(A+B)/2,(B+C)/2,(C+D)/2,(D+A)/2
        diagAC=DashedLine(A,C,color=TEAL,stroke_width=8,dash_length=.18)
        od=hl(head('one diagonal',104,TEAL),minor=True)
        self.at(cue('e3','diagonal')-.1)
        self.play(swap(cave,od),Create(diagAC),run_time=.6); self.hit('swipe')
        t1=Polygon(A,B,C,stroke_width=0,fill_color=TEAL,fill_opacity=.18)
        self.at(cue('e3','each triangle')-.1)
        self.play(FadeIn(t1),run_time=.35); self.hit('pop')
        pq=Line(P,Q,color=TEAL,stroke_width=17)
        pa=hl(head('parallel',104,TEAL),minor=True)
        self.at(cue('e3','midpoint line')-.1)
        self.play(Create(pq),run_time=.4); self.hit('click')
        self.at(cue('e3','parallel')-.1)
        self.play(swap(od,pa),run_time=.36); self.hit('swipe')
        c1,c2=pq.copy(),pq.copy().set_color(YELLOW); M=(A+C)/2
        ph=hl(head('parallel',104,TEAL),head('and half',104))
        self.at(cue('e3','half as long')-.15)
        self.hit('whoosh')
        self.play(c1.animate.shift(A-P),c2.animate.shift(M-P),swap(pa,ph),run_time=.7,rate_func=smooth); self.hit('stamp')
        r4f=RoundedRectangle(width=2.4,height=1.7,corner_radius=.15,stroke_color=INK,stroke_width=3,fill_color=PAPER,fill_opacity=1).move_to([6.3,-1.3,0])
        r4i=always_redraw(lambda: icon(3,self.clk.get_value(),center=(6.3,-1.22,0),scale=.6))
        r4n=tex('4',34).move_to(r4f.get_corner(UL)+np.array([.2,-.2,0]))
        rf=hl(head('= rule 4',104,GOLD))
        self.at(cue('e3','rule four')-.12)
        self.play(swap(ph,rf),FadeIn(VGroup(r4f,r4n),scale=.7),FadeIn(r4i),run_time=.4); self.hit('pop')
        t2=Polygon(A,C,D,stroke_width=0,fill_color=TEAL,fill_opacity=.18); rs=Line(R,S,color=TEAL,stroke_width=17)
        self.play(FadeOut(VGroup(c1,c2,t1)),FadeIn(t2),Create(rs),run_time=.5); self.hit('click')

        # ---------------- twins; the other diagonal ----------------
        tw=hl(head('opposite sides:',92),head('twins',108,TEAL))
        self.at(cue('e4','twins')-.25)
        twc=pq.copy().set_color(YELLOW)
        self.play(swap(rf,tw),FadeOut(t2,run_time=.3),twc.animate(run_time=.55,rate_func=smooth).shift((R+S)/2-(P+Q)/2)); self.hit('stamp'); self.hit('ding'); self.reveal('chime')
        ep=hl(head('equal',104,TEAL),head('and parallel',104),minor=True)
        self.at(cue('e4','Equal')-.1)
        self.play(swap(tw,ep),FadeOut(twc),run_time=.36); self.hit('stamp')
        diagBD=DashedLine(B,D,color=CORAL,stroke_width=8,dash_length=.18)
        qr=Line(Q,R,color=CORAL,stroke_width=17); sp=Line(S,P,color=CORAL,stroke_width=17)
        self.at(cue('e4','other diagonal')-.1)
        self.play(Create(diagBD),run_time=.5); self.hit('swipe')
        self.play(Create(qr),Create(sp),run_time=.4); self.hit('click')
        tw2=qr.copy().set_color(YELLOW)
        self.at(cue('e4','other pair')-.15)
        self.play(tw2.animate.shift((S+P)/2-(Q+R)/2),run_time=.6,rate_func=smooth); self.hit('ding')
        self.play(FadeOut(tw2),run_time=.2)

        # ---------------- bonus: area exactly half (until the edges cross) ----------------
        bonus=hl(head('bonus:',104,GOLD),head('area',96),minor=True)
        self.at(cue('e5')-.05)
        self.play(swap(ep,bonus),FadeOut(VGroup(pq,rs,qr,sp,diagAC,diagBD,r4f,r4n,*static(r4i))),fill_op.animate.set_value(1.),rop.animate.set_value(1.),run_time=.45); self.hit('stamp')
        eh=hl(head('area',96),tex('=',104),head('exactly half',104,GOLD))
        self.at(cue('e5','exactly half')-.15)
        self.play(swap(bonus,eh),run_time=.36); self.hit('ding')
        self.hit('whoosh')
        go({1:(3.2,2.6),3:(-2.6,-1.2)},.8)
        self.at(cue('e5','edges')-.15)
        cross=hl(head('edges cross:',96),head('breaks',104,CORAL))
        self.hit('whoosh')
        go({0:(-3.4,2.0),1:(2.5,-2.6),2:(2.1,3.3),3:(-2.0,-.7)},.8)
        self.play(swap(eh,cross),self.delta.surprised(),run_time=.36); self.hit('stamp')
        self.at(self.T1-.5)
        self.play(FadeOut(static(quad,inn,corners,rat)),FadeOut(cross),self.delta.smile(),run_time=.4)
        self.finish()


# ======================================================================= RULE 6 (same base, same parallels, same area)
U6=.9; NC=6; NR=4; W6=NC*U6; H6=NR*U6; Y6=-3.3; X6=1.0
SHADES=[TEAL,'#3DB7B4']


class Rule6(Chapter):
    CH='rule6'; RULE=6

    def construct(self):
        self.setup_chapter()
        self.remove(self.chip)
        p=ValueTracker(0.); nr=ValueTracker(NR); gop=ValueTracker(0.)
        def x0(): return X6-(W6+p.get_value())/2
        def rows():
            g=VGroup(); pp=p.get_value(); k=int(round(nr.get_value())); o=gop.get_value()
            for r in range(k):
                off=x0()+pp*(r+.5)/NR
                for c in range(NC):
                    g.add(Square(U6,stroke_color=INK,stroke_width=2.5,stroke_opacity=o,fill_color=SHADES[(r+c)%2],fill_opacity=.85*o).move_to([off+(c+.5)*U6,Y6+(r+.5)*U6,0]))
            return g
        grid=always_redraw(rows)
        top_y=lambda: Y6+nr.get_value()*U6
        lop=ValueTracker(0.)
        par=always_redraw(lambda: VGroup(DashedLine([-5.2,Y6,0],[7.4,Y6,0],color=INK,stroke_width=5,dash_length=.2,stroke_opacity=.55*lop.get_value()),
                                          DashedLine([-5.2,top_y(),0],[7.4,top_y(),0],color=INK,stroke_width=5,dash_length=.2,stroke_opacity=.55*lop.get_value())))
        self.add(par,grid)
        self.play(FadeIn(self.chip,shift=RIGHT*.3),gop.animate.set_value(1.),lop.animate.set_value(1.),run_time=.45); self.hit('swipe')
        self.at(on('f1',1)-.05)
        self.hit('whoosh')
        lean=hl(head('lean it',104,TEAL))
        self.play(p.animate.set_value(1.3),FadeIn(lean,shift=UP*.3),run_time=.6,rate_func=smooth)
        self.at(on('f1',2)+.4)
        self.play(p.animate.set_value(2.3),run_time=.7,rate_func=smooth)
        stamps=[tex('24',124,TEAL),tex('=',124),tex('24',124,TEAL),tex('=',124),tex('24',124,TEAL)]
        tally=hl(*stamps,buff=.3)
        for k,(idx,pt_) in enumerate(zip((3,5,7),(2.8,3.3,3.7))):
            self.at(on('f1',idx)-.04)
            anims=[p.animate(rate_func=rush_from).set_value(pt_),FadeIn(tally[2*k],scale=1.3)]
            if k: anims.append(FadeIn(tally[2*k-1]))
            else: anims.append(FadeOut(lean,shift=UP*.3))
            self.play(*anims,run_time=.4); self.hit('stamp')
        # 'Same base, same height, same area.'
        bx=lambda: x0()+p.get_value()/(2*NR)
        base=always_redraw(lambda: Line([bx(),Y6,0],[bx()+W6,Y6,0],color=GOLD,stroke_width=15))
        hx=lambda: x0()+W6+p.get_value()+.4
        hgt=always_redraw(lambda: DoubleArrow([hx(),Y6,0],[hx(),top_y(),0],buff=0,color=CORAL,stroke_width=9,tip_length=.26))
        sbh=hl(head('same base',90,GOLD),head('same height',90,CORAL),head('same area',90,TEAL),buff=.75)
        self.at(cue('f2')-.03)
        self.play(Create(base),FadeOut(tally,shift=UP*.3,run_time=.14),FadeIn(sbh[0],shift=UP*.3),run_time=.36); self.hit('stamp')
        self.at(cue('f2','same height')-.1)
        self.play(GrowFromCenter(hgt),FadeIn(sbh[1],shift=UP*.3),run_time=.36); self.hit('stamp')
        self.at(cue('f2','same area')-.1)
        self.play(FadeIn(sbh[2],scale=1.3),run_time=.3); self.hit('stamp')
        self.play(p.animate.set_value(2.0),run_time=.6,rate_func=smooth)
        # 'Smooth out the steps, and you get a slanted parallelogram.'
        P=p.get_value(); X0=x0()
        BL=np.array([X0,Y6,0]); BR=BL+RIGHT*W6; TR=BR+np.array([P,H6,0]); TLp=BL+np.array([P,H6,0])
        para=Polygon(BL,BR,TR,TLp,stroke_color=INK,stroke_width=9,fill_color=TEAL,fill_opacity=.85)
        sm=hl(head('smooth out the steps',100),minor=True)
        self.at(cue('f2b')-.05)
        self.play(swap(sbh,sm),FadeOut(static(base,hgt)),run_time=.36)
        self.play(FadeIn(para),gop.animate.set_value(0.),run_time=.6); self.hit('swipe')
        pg=hl(head('parallelogram',104,TEAL),minor=True)
        self.at(cue('f2b','parallelogram')-.1)
        self.play(swap(sm,pg),para.animate(rate_func=there_and_back).scale(1.05),run_time=.4); self.hit('pop')
        # 'Cut the triangle off this end. Slide it to the other side. It fits perfectly.'
        foot=np.array([TLp[0],Y6,0])
        cutline=DashedLine(TLp,foot,color=INK,stroke_width=7,dash_length=.16)
        tri=Polygon(BL,foot,TLp,stroke_color=INK,stroke_width=5,fill_color=CORAL,fill_opacity=.95)
        rest=Polygon(foot,BR,TR,TLp,stroke_color=INK,stroke_width=9,fill_color=TEAL,fill_opacity=.85)
        cut=hl(head('one cut',108,CORAL))
        self.at(cue('f3','Cut')-.08)
        self.play(swap(pg,cut),Create(cutline),run_time=.45); self.hit('click')
        self.remove(para); self.add(rest,tri,cutline)
        self.play(tri.animate.shift(DOWN*.15+LEFT*.15),run_time=.25); self.hit('tear')
        sl=hl(head('slide it',108,CORAL),minor=True)
        self.at(cue('f3','Slide')-.1)
        self.hit('whoosh')
        self.play(swap(cut,sl),tri.animate.shift(RIGHT*W6+UP*.15+RIGHT*.15),FadeOut(cutline),run_time=.9,rate_func=smooth); self.hit('stamp')
        self.at(cue('f3','fits')-.1)
        self.play(Flash(BR+np.array([P/2,H6/2,0]),color=YELLOW,line_length=.35,flash_radius=1.0),tri.animate.set_fill(TEAL,opacity=.85),run_time=.5); self.hit('ding')
        rect=Polygon(foot,foot+RIGHT*W6,TR,TLp,stroke_color=INK,stroke_width=9,fill_color=TEAL,fill_opacity=.85)
        self.remove(rest,tri); self.add(rect)
        rg=VGroup(*[Line([foot[0]+c*U6,Y6,0],[foot[0]+c*U6,Y6+H6,0],color=INK,stroke_width=2.5) for c in range(1,NC)],
                  *[Line([foot[0],Y6+r*U6,0],[foot[0]+W6,Y6+r*U6,0],color=INK,stroke_width=2.5) for r in range(1,NR)])
        rc=hl(head('rectangle',108,TEAL),minor=True)
        self.at(on('f4',1)-.05)
        self.play(swap(sl,rc),Create(rg),run_time=.45); self.hit('pop')
        res=hl(tex('6',124,GOLD),tex(r'\times',124),tex('4',124,CORAL),tex('=',124),tex('24',124,TEAL),buff=.25)
        bl2=Line(foot,foot+RIGHT*W6,color=GOLD,stroke_width=15)
        hg2=DoubleArrow(foot+RIGHT*(W6+.4),foot+RIGHT*(W6+.4)+UP*H6,buff=0,color=CORAL,stroke_width=9,tip_length=.26)
        self.at(on('f4',2)-.05)
        self.play(Succession(FadeOut(rc,shift=UP*.3,run_time=.14),FadeIn(res[0],scale=1.3,run_time=.22)),Create(bl2),run_time=.4); self.hit('stamp')
        self.at(on('f4',3)-.05)
        self.play(FadeIn(res[1:3],scale=1.3),GrowFromCenter(hg2),run_time=.35); self.hit('stamp')
        self.at(on('f4',4)-.05)
        self.play(FadeIn(res[3:],scale=1.3),self.delta.smile(),run_time=.35); self.hit('ding'); self.reveal('chime')
        self.play(Circumscribe(res,color=YELLOW,buff=.15),run_time=.9)
        # 'The catch? Lift the top line, and the area grows. The height is the whole secret.'
        ct=hl(head('the catch?',108,CORAL),minor=True)
        self.at(cue('f5')-.03)
        p.set_value(1.6)
        hgt2=always_redraw(lambda: DoubleArrow([hx(),Y6,0],[hx(),top_y(),0],buff=0,color=CORAL,stroke_width=9,tip_length=.26))
        self.play(swap(res,ct),FadeOut(VGroup(rect,rg,bl2,hg2)),gop.animate.set_value(1.),run_time=.4); self.hit('stamp')
        self.add(hgt2)
        lift=hl(tex('30',124,CORAL),tex(r'\neq',124),tex('24',124,TEAL),buff=.3)
        self.at(cue('f5','Lift')-.1)
        self.hit('whoosh')
        self.play(nr.animate.set_value(5),run_time=.8,rate_func=smooth)
        self.play(Succession(FadeOut(ct,shift=UP*.3,run_time=.14),FadeIn(lift[0],scale=1.3,run_time=.22))); self.hit('stamp')
        self.at(cue('f5','grows')-.1)
        self.play(FadeIn(lift[1:],scale=1.3),run_time=.3); self.hit('stamp'); self.reveal('low')
        sec=hl(head('height',104,CORAL),head('is the secret',92))
        self.at(cue('f5','height')-.12)
        self.play(swap(lift,sec),nr.animate.set_value(4),run_time=.6); self.hit('click')
        self.at(self.T1-.5)
        self.play(gop.animate.set_value(0.),lop.animate.set_value(0.),FadeOut(sec),FadeOut(static(hgt2)),run_time=.4)
        self.finish()


# ======================================================================= RULE 7 (Viviani)
S7=6.6; H7=S7*np.sqrt(3)/2; BY7=-3.6; CX7=.3
V7=[np.array([CX7-S7/2,BY7,0]),np.array([CX7+S7/2,BY7,0]),np.array([CX7,BY7+H7,0])]
SIDES7=[(V7[0],V7[1]),(V7[1],V7[2]),(V7[2],V7[0])]
COLS7=[TEAL,CORAL,GOLD]
CEN7=sum(V7)/3
BARX=5.7
def foot(P,a,b):
    d=unit(b-a); return a+np.dot(P-a,d)*d
def dist7(P,a,b): return np.linalg.norm(P-foot(P,a,b))
def path7(u):
    a=2*np.pi*u; return CEN7+np.array([1.3*np.sin(a),1.05*np.sin(2*a+.5),0])


class Rule7(Chapter):
    CH='rule7'; RULE=7

    def construct(self):
        self.setup_chapter()
        self.remove(self.chip)
        tri=Polygon(*V7,stroke_color=INK,stroke_width=10,fill_color=PAPER,fill_opacity=1)
        px=ValueTracker(path7(0)[0]); py=ValueTracker(path7(0)[1])
        P=lambda: np.array([px.get_value(),py.get_value(),0])
        pk=ValueTracker(0.)
        def perps():
            g=VGroup(); k=pk.get_value()
            for (a,b),c in zip(SIDES7,COLS7):
                F=foot(P(),a,b); g.add(Line(P(),P()+(F-P())*k,color=c,stroke_width=10))
                if k>.99 and np.linalg.norm(P()-F)>.35:
                    d=unit(b-a); n=unit(P()-F)
                    g.add(VMobject(stroke_color=INK,stroke_width=3).set_points_as_corners([F+d*.16,F+d*.16+n*.16,F+n*.16]))
            return g
        pg=always_redraw(perps)
        pdot=always_redraw(lambda: Dot(P(),radius=.16,color=INK).set_stroke(WHITE,3))
        bop=ValueTracker(0.)
        def bar():
            o=bop.get_value(); g=VGroup(); y=BY7; tot=0
            g.add(DashedVMobject(Rectangle(width=.5,height=H7,stroke_color=INK,stroke_width=4).move_to([BARX,BY7+H7/2,0]),num_dashes=40).set_stroke(opacity=o))
            for (a,b),c in zip(SIDES7,COLS7):
                d=dist7(P(),a,b); tot+=d
                if d>1e-3: g.add(Rectangle(width=.5,height=d,stroke_width=0,fill_color=c,fill_opacity=o).move_to([BARX,y+d/2,0]))
                y+=d
            over=tot>H7+.02
            g.add(Line([BARX-.45,BY7+H7,0],[BARX+.45,BY7+H7,0],color=CORAL if over else INK,stroke_width=7,stroke_opacity=o))
            g.add(head('height',52,INK).next_to([BARX+.3,BY7+H7,0],RIGHT,buff=.15).set_opacity(o))
            return g
        bg=always_redraw(bar)
        self.add(bg)
        self.play(FadeIn(self.chip,shift=RIGHT*.3),FadeIn(tri,scale=.9),run_time=.45); self.hit('swipe')
        self.add(pg)
        eq=hl(head('equilateral',104,TEAL))
        self.at(cue('g1','equilateral')-.1)
        self.play(FadeIn(eq,shift=UP*.3),Circumscribe(tri,color=TEAL,buff=.05),run_time=.6); self.hit('stamp')
        self.at(cue('g1','a point')-.1)
        self.add(pdot)
        self.play(FadeIn(pdot,scale=2),run_time=.25); self.hit('pop')
        u=ValueTracker(0.)
        def follow(m): px.set_value(path7(u.get_value())[0]); py.set_value(path7(u.get_value())[1])
        drv=Mobject(); drv.add_updater(follow); self.add(drv)
        self.play(u.animate.set_value(.25),run_time=max(.3,cue('g1','Measure')-.1-self.t),rate_func=linear)
        ms=hl(head('straight to',96),head('each side',104,TEAL),minor=True)
        self.play(pk.animate.set_value(1.),swap(eq,ms),u.animate(rate_func=linear).set_value(.32),run_time=.5); self.hit('swipe')
        self.play(u.animate.set_value(.5),bop.animate.set_value(1.),run_time=max(.4,cue('g2')-self.t),rate_func=linear); self.hit('pop')
        # 'Drag the point. Pull it toward one side, and the others grow to cover it. The total never changes.'
        self.play(u.animate.set_value(1.0),run_time=max(.5,cue('g2','Pull')-.1-self.t),rate_func=smooth)
        drv.clear_updaters(); self.remove(drv)
        self.hit('whoosh')
        self.play(px.animate.set_value(CX7-.6),py.animate.set_value(BY7+.25),run_time=1.0,rate_func=smooth); self.hit('click')
        self.at(cue('g2','others grow')-.1)
        self.play(px.animate.set_value(CX7+.2),py.animate.set_value(BY7+H7-.75),run_time=1.0,rate_func=smooth); self.hit('click')
        tot=hl(head('total',100),tex('=',108),head('height',104,TEAL))
        self.at(cue('g2','total')-.1)
        self.play(swap(ms,tot,'scale'),Flash([BARX,BY7+H7,0],color=TEAL,line_length=.25,flash_radius=.45),run_time=.4); self.hit('ding'); self.reveal('chime')
        self.play(px.animate.set_value(CX7+1.1),py.animate.set_value(BY7+1.2),run_time=1.0,rate_func=smooth)
        self.play(px.animate.set_value(CX7-.45),py.animate.set_value(BY7+1.75),run_time=.9,rate_func=smooth)

        # ---------------- three triangles; areas ----------------
        Pf=P()
        spokes=VGroup(*[DashedLine(Pf,v,color=INK,stroke_width=6,dash_length=.14) for v in V7])
        self.at(cue('g3','corners')-.2)
        self.play(LaggedStart(*[Create(s_) for s_ in spokes],lag_ratio=.2),run_time=.6); self.hit('click')
        pieces=VGroup(*[Polygon(Pf,a,b,stroke_width=0,fill_color=c,fill_opacity=.22) for (a,b),c in zip(SIDES7,COLS7)])
        three=hl(tex('3',116,TEAL),head('smaller triangles',96))
        self.at(cue('g3','three smaller')-.1)
        self.play(LaggedStart(*[FadeIn(p_) for p_ in pieces],lag_ratio=.25),swap(tot,three),run_time=.6); self.hit('pop')
        self.bring_to_front(spokes,pg,pdot)
        edges=VGroup(*[Line(a,b,color=c,stroke_width=15) for (a,b),c in zip(SIDES7,COLS7)])
        self.at(cue('g3','full side')-.1)
        self.play(LaggedStart(*[Create(e) for e in edges],lag_ratio=.2),run_time=.6); self.hit('swipe')
        self.at(cue('g3','as tall')-.1)
        pulse=perps().set_stroke(width=20)
        self.play(FadeIn(pulse),run_time=.25); self.hit('click')
        self.play(FadeOut(pulse),run_time=.35)
        # 'Their areas add up to the whole triangle. The side is the same every time, so it cancels.'
        def term(c): return VGroup(tex(r'\tfrac12\,\text{side}\cdot',70),bar_glyph(c)).arrange(RIGHT,buff=.1)
        row=VGroup(term(TEAL),tex('+',76),term(CORAL),tex('+',76),term(GOLD),tex('=',76),
                   VGroup(tex(r'\tfrac12\,\text{side}\cdot',70),head('height',62)).arrange(RIGHT,buff=.1)).arrange(RIGHT,buff=.18)
        fit(row,11.2).move_to([HX,HY,0])
        self.at(on('g4',0)-.05)
        self.play(FadeOut(three,shift=UP*.3),*[p_.animate.shift(unit((SIDES7[i][0]+SIDES7[i][1])/2-Pf)*.35) for i,p_ in enumerate(pieces)],rate_func=there_and_back,run_time=.7)
        self.play(LaggedStart(*[FadeIn(m,shift=UP*.2) for m in row[:5]],lag_ratio=.15),run_time=.6); self.hit('click')
        self.at(cue('g4','whole triangle')-.1)
        self.play(FadeIn(row[5:],shift=UP*.2),pieces.animate.set_fill(opacity=.5),run_time=.4); self.hit('pop')
        self.play(pieces.animate.set_fill(opacity=.22),run_time=.3)
        sticks=VGroup(*[tick_mark(a,b,.25,8) for a,b in SIDES7])
        self.at(on('g4',3)-.05)
        self.play(LaggedStart(*[FadeIn(t_,scale=2) for t_ in sticks],lag_ratio=.25),run_time=.6); self.hit('click')
        halves=[row[0][0],row[2][0],row[4][0],row[6][0]]
        cancel=VGroup(*[Line(m.get_corner(DL),m.get_corner(UR),color=CORAL,stroke_width=7) for m in halves])
        self.at(on('g4',4)-.05)
        self.play(LaggedStart(*[Create(c_) for c_ in cancel],lag_ratio=.15),run_time=.5); self.hit('click')
        fin=hl(bar_glyph(TEAL,.8,.3),tex('+',116),bar_glyph(CORAL,.8,.3),tex('+',116),bar_glyph(GOLD,.8,.3),tex('=',116),head('height',108,TEAL),buff=.3)
        self.at(on('g4',5)-.06)
        self.play(FadeOut(VGroup(row,cancel),shift=UP*.3,run_time=.14),FadeIn(fin,scale=1.3,run_time=.25)); self.hit('stamp')
        self.play(FadeOut(VGroup(spokes,pieces,edges,sticks)),run_time=.4)
        self.at(on('g4',6)-.05)
        self.play(Circumscribe(bg,color=TEAL,buff=.1),run_time=.7); self.hit('ding'); self.reveal('chime')

        # ---------------- step outside: it overshoots ----------------
        self.at(cue('g5')-.05)
        self.hit('whoosh')
        self.play(px.animate.set_value(CX7+2.7),py.animate.set_value(BY7+2.9),run_time=.9,rate_func=smooth); self.hit('stamp')
        ov=hl(head('outside:',96),head('overshoots',104,CORAL))
        self.play(swap(fin,ov),self.delta.surprised(),run_time=.36)
        self.at(cue('g5','only works')-.1)
        self.play(px.animate.set_value(CEN7[0]),py.animate.set_value(CEN7[1]),self.delta.smile(),run_time=.8,rate_func=smooth); self.hit('ding')
        self.at(self.T1-.5)
        self.play(FadeOut(VGroup(tri,ov)),FadeOut(static(pg,pdot,bg)),run_time=.4)
        self.finish()


# ======================================================================= FINALE
def sph(lat,lon):
    la,lo=np.radians(lat),np.radians(lon)
    return np.array([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)])
def slerp(p,q,t):
    om=np.arccos(np.clip(np.dot(p,q),-1,1))
    if om<1e-9: return p
    return (np.sin((1-t)*om)*p+np.sin(t*om)*q)/np.sin(om)
def sph_angle(P,Q,R):
    tq=Q-np.dot(P,Q)*P; tr=R-np.dot(P,R)*P
    return np.degrees(np.arccos(np.clip(np.dot(tq,tr)/np.linalg.norm(tq)/np.linalg.norm(tr),-1,1)))


class Globe:
    """Orthographic globe (exact great-circle arcs), as in the triangle Short."""
    def __init__(self,center,radius,lat=22.,lon=45.):
        self.cx=ValueTracker(center[0]); self.cy=ValueTracker(center[1]); self.R=ValueTracker(radius)
        self.lat=ValueTracker(lat); self.lon=ValueTracker(lon); self.op=ValueTracker(1.)
    def basis(self):
        v=sph(self.lat.get_value(),self.lon.get_value()); r=np.cross([0,0,1],v); r/=np.linalg.norm(r); u=np.cross(v,r); return v,r,u
    def proj(self,p,b=None):
        v,r,u=b or self.basis()
        return np.array([self.cx.get_value()+self.R.get_value()*np.dot(p,r),self.cy.get_value()+self.R.get_value()*np.dot(p,u),0.]),np.dot(p,v)
    def curve(self,pts,color,width,opacity=1.,back=0.):
        b=self.basis(); g=VGroup(); seg=[]; vis=None; o=self.op.get_value()
        for p in pts:
            xy,d=self.proj(p,b); v=d>=0
            if vis is None: vis=v
            if v!=vis:
                if len(seg)>1: g.add(self._seg(seg,color,width,(opacity if vis else back)*o))
                seg=[seg[-1]] if seg else []; vis=v
            seg.append(xy)
        if len(seg)>1: g.add(self._seg(seg,color,width,(opacity if vis else back)*o))
        return g
    @staticmethod
    def _seg(pts,color,width,op):
        m=VMobject(stroke_color=color,stroke_width=width,stroke_opacity=op); m.set_points_as_corners(pts); return m
    def arc(self,p,q,color,width,n=60,**kw): return self.curve([slerp(p,q,t) for t in np.linspace(0,1,n)],color,width,**kw)
    def body(self):
        c=np.array([self.cx.get_value(),self.cy.get_value(),0]); o=self.op.get_value()
        disc=Circle(radius=self.R.get_value(),stroke_color=INK,stroke_width=8,stroke_opacity=o,fill_color='#E3F2F0',fill_opacity=o).move_to(c)
        grid=VGroup()
        for lon in range(0,360,30): grid.add(self.curve([sph(la,lon) for la in np.linspace(-90,90,40)],TEAL,2.5,.35))
        for lat in (-60,-30,0,30,60): grid.add(self.curve([sph(lat,lo) for lo in np.linspace(0,360,73)],TEAL,2.5 if lat else 3.5,.35 if lat else .55))
        return VGroup(disc,grid)
    def corner(self,P,Q,R,eps,color):
        a=slerp(P,Q,eps/np.arccos(np.dot(P,Q))); b=slerp(P,R,eps/np.arccos(np.dot(P,R))); m=a+b-P; m/=np.linalg.norm(m)
        return self.curve([a,m,b],color,7)


class Finale(Chapter):
    CH='finale'

    def construct(self):
        self.setup_chapter()
        chip=self.make_chip(8)
        frames=[tile_frame(i) for i in range(7)]
        icons=[always_redraw(lambda i=i: icon(i,self.clk.get_value())) for i in range(7)]
        sev=hl(tex('7',124,TEAL),head('rules',100),tex(r'\cdot',110),tex('0',124,CORAL),head('broke',100))
        self.play(FadeIn(chip,shift=RIGHT*.3),FadeIn(VGroup(*sev[:2]),shift=UP*.3),
                  LaggedStart(*[AnimationGroup(FadeIn(frames[i],scale=.8),FadeIn(icons[i])) for i in range(7)],lag_ratio=.06),run_time=.6)
        for k in range(7): self.hit('tick',self.t-.55+.075*k)
        checks=[tex(r'\checkmark',62,TEAL).move_to(TILE_C[i]+np.array([TILE_W/2-.32,TILE_H/2-.32,0])) for i in range(7)]
        self.at(cue('h1','Not one')-.1)
        self.play(FadeIn(VGroup(*sev[2:]),scale=1.3),LaggedStart(*[FadeIn(c_,scale=1.8) for c_ in checks],lag_ratio=.1),run_time=.8); self.hit('stamp')
        for k in range(7): self.hit('pop',self.t-.7+.09*k)

        # ---------------- what did every proof use? ----------------
        used=hl(head('what did the proofs use?',96))
        self.at(on('h2',0)-.05)
        self.play(swap(sev,used),run_time=.36); self.hit('swipe')
        def light(idx,color,txt,t_):
            self.at(t_-.06)
            h=hl(head(txt,104,color))
            anims=[f_[0].animate.set_stroke(color if k in idx else INK,9 if k in idx else 4) for k,f_ in enumerate(frames)]
            self.play(*anims,swap(self.cur,h),run_time=.45,fast=True); self.hit('stamp'); self.cur=h
        self.cur=used
        light((2,3,4),TEAL,'a parallel line',on('h2',2))
        light((1,3,5),CORAL,'a slide',on('h2',3))
        light((5,6),GOLD,'base $\\times$ height',on('h2',4))
        self.at(on('h2',5)-.05)
        self.play(*[f_[0].animate.set_stroke(INK,6) for f_ in frames],FadeOut(self.cur,shift=UP*.3),run_time=.35)
        sheet=Rectangle(width=13.1,height=6.4,stroke_color=INK,stroke_width=3,fill_color=WHITE,fill_opacity=.95).move_to([1.15,-.55,0]).rotate(-.012)
        shadow=sheet.copy().set_stroke(width=0).set_fill(BLACK,.07).shift(DOWN*.12+RIGHT*.1)
        paper=VGroup(shadow,sheet).set_z_index(-2)
        card=VGroup(tile_frame(7,num=False),tex('?',150,CORAL).move_to(TILE_C[7]))
        card[0][0].set_fill(INK,.06)
        flat=VGroup(head('flat',70,TEAL),head('paper',70,TEAL)).arrange(DOWN,buff=.1).move_to(TILE_C[7])
        fp=hl(head('flat paper',120,TEAL))
        self.add(paper.shift(DOWN*9))
        self.play(paper.animate.shift(UP*9),FadeIn(card,scale=.7),run_time=.5,rate_func=smooth); self.hit('whoosh')
        self.at(on('h2',6)-.1)
        self.play(card[1].animate.stretch(0,0),run_time=.15,fast=True)
        self.remove(card[1]); card[0][0].set_fill(PAPER,1)
        self.play(FadeIn(flat,scale=1.2),FadeIn(fp,scale=1.35),run_time=.3); self.hit('stamp'); self.hit('ding',self.t+.05); self.reveal('chime')
        self.play(Circumscribe(card,color=TEAL,buff=.06),run_time=.6)

        # ---------------- a triangle on a ball ----------------
        G=Globe([.4,-.7],3.0,lat=22,lon=-60); G.op.set_value(0.)
        globe=always_redraw(G.body)
        N=sph(90,0); E0=sph(0,0); E90=sph(0,90)
        ball=hl(head('on a ball',110,CORAL),minor=True)
        self.at(cue('h3')+.02)
        self.add(globe)
        self.play(FadeOut(VGroup(*frames,*checks,card,flat,paper,*static(*icons))),swap(fp,ball),G.op.animate.set_value(1.),
                  G.lon.animate(rate_func=smooth).set_value(30.),run_time=.8); self.hit('whoosh')
        tri_t=ValueTracker(0.)
        def gtri():
            k=tri_t.get_value(); g=VGroup()
            for (p_,q_),f0 in zip(((N,E0),(E0,E90),(E90,N)),(0,1/3,2/3)):
                f=np.clip((k-f0)*3,0,1)
                if f>0: g.add(G.arc(p_,slerp(p_,q_,f),CORAL,10,n=40))
            return g
        gt=always_redraw(gtri)
        self.add(gt)
        self.play(tri_t.animate.set_value(1.),G.lon.animate.set_value(45.),run_time=max(.4,on('h4',0)-.08-self.t),rate_func=smooth)
        marks=[always_redraw(lambda P=P,Q=Q,R=R: G.corner(P,Q,R,.22,YELLOW)) for P,Q,R in ((E0,E90,N),(E90,N,E0),(N,E0,E90))]
        h270=hl(tex(r'90^\circ',112),tex('+',112),tex(r'90^\circ',112),tex('+',112),tex(r'90^\circ',112),tex('=',112),tex(r'270^\circ',124,CORAL),buff=.2)
        for k in range(3):
            self.at(on('h4',k)-.06)
            anims=[Create(marks[k]),FadeIn(h270[2*k],scale=1.6)]
            if k: anims.append(FadeIn(h270[2*k-1]))
            else: anims.append(FadeOut(ball,shift=UP*.3))
            self.play(*anims,run_time=.25); self.hit('stamp')
        self.at(on('h4',3)-.06)
        self.play(FadeIn(h270[5]),FadeIn(h270[6],scale=1.8),run_time=.3,rate_func=spring); self.hit('stamp'); self.reveal('low')
        self.play(self.delta.surprised(),G.lon.animate.set_value(55.),run_time=.9,rate_func=there_and_back)

        # ---------------- no parallel lines: the step fails ----------------
        npl=hl(head('no parallel lines',104,CORAL))
        self.at(on('h5',0)-.05)
        self.play(swap(h270,npl),FadeOut(static(gt,*marks)),run_time=.36); self.hit('swipe')
        L1,L2=sph(0,15),sph(0,75)
        mt=ValueTracker(.001)
        mer=always_redraw(lambda: VGroup(G.arc(L1,slerp(L1,N,mt.get_value()),INK,9,n=40),G.arc(L2,slerp(L2,N,mt.get_value()),INK,9,n=40)))
        eqm=VGroup(always_redraw(lambda: G.corner(L1,N,sph(0,-30),.2,YELLOW)),always_redraw(lambda: G.corner(L2,N,sph(0,120),.2,YELLOW)))
        self.at(on('h5',1)-.05)
        self.add(mer); self.play(FadeIn(eqm),run_time=.3); self.hit('click')
        self.riser(1.2)
        self.play(mt.animate.set_value(1.),run_time=max(.6,cue('h5','crash')-self.t),rate_func=smooth)
        self.play(Flash(G.proj(N)[0],color=CORAL,line_length=.35,flash_radius=.5),run_time=.45); self.hit('stamp')
        fails=hl(head('that step',96),head('fails',112,CORAL),minor=True)
        self.at(on('h5',3)-.06)
        self.play(swap(npl,fails),run_time=.36); self.hit('stamp')
        def mini(i,y):
            f=RoundedRectangle(width=2.5,height=1.75,corner_radius=.15,stroke_color=INK,stroke_width=3,fill_color=PAPER,fill_opacity=1).move_to([6.0,y,0])
            n_=tex(str(i+1),34).move_to(f.get_corner(UL)+np.array([.2,-.2,0]))
            ic=icon(i,self.clk.get_value(),center=(6.0,y+.08,0),scale=.62)
            return VGroup(f,n_,ic)
        def broken(m):
            x=VGroup(Line(m.get_corner(UL)+DR*.25,m.get_corner(DR)+UL*.25,color=CORAL,stroke_width=10),
                     Line(m.get_corner(UR)+DL*.25,m.get_corner(DL)+UR*.25,color=CORAL,stroke_width=10))
            return x
        m3=mini(2,-2.05)
        self.at(on('h5',5)-.35)
        self.play(FadeIn(m3,shift=LEFT*.4),run_time=.3); self.hit('pop')
        x3=broken(m3[0])
        r3f=hl(head('rule 3',104,CORAL),head('falls',104))
        self.play(Create(x3),Rotate(m3,-.22,about_point=m3.get_corner(DR)),swap(fails,r3f),run_time=.4); self.hit('tear')

        # ---------------- the bigger the triangle, the more ----------------
        lat=ValueTracker(80.)
        def tri_pts(): return N,sph(lat.get_value(),0),sph(lat.get_value(),90)
        st=always_redraw(lambda: VGroup(*[G.arc(a_,b_,CORAL,10) for a_,b_ in zip(tri_pts(),tri_pts()[1:]+tri_pts()[:1])]))
        def ssum():
            P_,Q_,R_=tri_pts(); s_=sph_angle(P_,Q_,R_)+sph_angle(Q_,R_,P_)+sph_angle(R_,P_,Q_)
            return hl(head('sum',96),tex('=',108),tex(f'{s_:.0f}^\\circ',116,CORAL if s_>180.5 else INK))
        ss=always_redraw(ssum)
        self.at(cue('h5b')+.02)
        self.play(FadeOut(static(mer,*eqm)),FadeOut(r3f,shift=UP*.3),run_time=.3)
        self.add(st,ss)
        self.riser(2.0)
        self.play(lat.animate.set_value(0.),run_time=max(1.,cue('h5b','the more')+.7-self.t),rate_func=smooth); self.hit('ding')

        # ---------------- rules 1 and 2 stood on rule 3 ----------------
        m1,m2=mini(0,1.85),mini(1,-.1)
        arrows=VGroup(Arrow(m1.get_bottom(),m2.get_top(),buff=.05,color=INK,stroke_width=4,max_tip_length_to_length_ratio=.3),
                      Arrow(m2.get_bottom(),[6.0,-1.15,0],buff=.05,color=INK,stroke_width=4,max_tip_length_to_length_ratio=.3))
        on3=hl(head('rules 1, 2',100,TEAL),head('stand on rule 3',92))
        self.at(cue('h6','rules one')-.1)
        ss.clear_updaters()
        self.play(FadeIn(m1,shift=LEFT*.4),FadeIn(m2,shift=LEFT*.4),FadeOut(ss),FadeIn(on3,shift=UP*.3),run_time=.45); self.hit('pop')
        self.play(Create(arrows),run_time=.35)
        fall=hl(head('they fall',104,CORAL),head('with it',96))
        self.at(cue('h6','fall with')-.12)
        x1,x2=broken(m1[0]),broken(m2[0])
        self.play(Create(x2),Rotate(m2,-.22,about_point=m2.get_corner(DR)),swap(on3,fall),run_time=.35); self.hit('tear'); self.reveal('low')
        self.play(Create(x1),Rotate(m1,-.22,about_point=m1.get_corner(DR)),run_time=.35); self.hit('tear')

        # ---------------- you can tell if your world is flat ----------------
        self.at(cue('h7')+.02)
        self.play(FadeOut(VGroup(m1,m2,m3,x1,x2,x3,arrows,fall)),G.cx.animate.set_value(3.6),G.cy.animate.set_value(-.85),G.R.animate.set_value(2.45),run_time=.7,rate_func=smooth)
        Pa,Pb,Pc=np.array([-4.3,-2.6,0]),np.array([.2,-2.6,0]),np.array([-2.9,1.0,0])
        ptri=VGroup(Polygon(Pa,Pb,Pc,stroke_color=INK,stroke_width=9,fill_color=WHITE,fill_opacity=1),
                    wedge(Pa,Pb,Pc,.7,TEAL,.9),wedge(Pb,Pc,Pa,.7,CORAL,.9),wedge(Pc,Pa,Pb,.7,YELLOW,.9))
        isf=hl(head('is your world',96),head('flat?',112,TEAL))
        self.at(cue('h7','flat')-.25)
        self.play(FadeIn(ptri,shift=UP*.3),FadeIn(isf,shift=UP*.3),run_time=.45); self.hit('pop')
        lab_f=VGroup(tex(r'180^\circ',90,TEAL),head('flat',80,TEAL)).arrange(RIGHT,buff=.3).move_to([-2.05,-3.6,0])
        lab_c=VGroup(tex(r'>180^\circ',90,CORAL),head('curved',80,CORAL)).arrange(RIGHT,buff=.3).move_to([3.6,-3.95,0])
        add=hl(head('add up',96),head('the angles',104,GOLD))
        self.at(cue('h7','Add up')-.1)
        self.play(swap(isf,add),run_time=.36); self.hit('swipe')
        self.play(FadeIn(lab_f,scale=1.3),run_time=.3); self.hit('stamp')
        self.play(FadeIn(lab_c,scale=1.3),run_time=.3); self.hit('stamp')

        # ---------------- on flat paper, these seven never break ----------------
        frames2=[tile_frame(i) for i in range(7)]
        icons2=[always_redraw(lambda i=i: icon(i,self.clk.get_value())) for i in range(7)]
        checks2=[c_.copy() for c_ in checks]
        sheet2=paper.copy()
        nb=hl(head('on flat paper:',92),head('never break',108,TEAL))
        self.at(cue('h8')-.1)
        self.play(FadeOut(VGroup(ptri,lab_f,lab_c,add)),FadeOut(static(globe,st)),run_time=.35)
        self.add(sheet2)
        card2=VGroup(tile_frame(7,num=False),flat.copy())
        self.play(FadeIn(sheet2),LaggedStart(*[AnimationGroup(FadeIn(frames2[i],scale=.85),FadeIn(icons2[i]),FadeIn(checks2[i])) for i in range(7)],FadeIn(card2,scale=.85),lag_ratio=.06),
                  FadeIn(nb[0],shift=UP*.3),run_time=.8); self.hit('whoosh')
        self.at(cue('h8','never break')-.1)
        self.play(FadeIn(nb[1],scale=1.35),self.delta.smile(),run_time=.3); self.hit('stamp'); self.hit('ding',self.t+.05); self.reveal('resolve')
        self.at(cue('h8','Follow')-.1)
        self.wave(); self.wave(.6,.1)
        self.finish()
