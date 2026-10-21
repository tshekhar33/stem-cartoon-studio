import sys; sys.path.insert(0,'/home/user/stem-cartoon-studio/src')
from manim import *
from characters.delta import DeltaCharacter
from shorts_style import fit_safe
config.frame_width=9; config.frame_height=16
# Shorts safe zone (units: 120 px = 1): left 5%, right 14%, top 10%, bottom 25%
SAFE_L,SAFE_R,SAFE_T,SAFE_B=-4.5+.45,4.5-1.26,8-1.6,-8+4.0
CX=(SAFE_L+SAFE_R)/2

STYLES={
 'A_midnight': dict(bg='#14161B',ink='#ECEFF4',mute='#8B93A1',a='#58C4DD',b='#F9D65C',c='#FC6255',d='#5CD0B3',font='Lexend',w=BOLD),
 'B_chalk':    dict(bg='#1E2B26',ink='#F1F1E8',mute='#9DB0A6',a='#8EC5E8',b='#F3D46B',c='#F28AA0',d='#A8E0B5',font='Kalam',w=BOLD),
 'C_blueprint':dict(bg='#0B1D33',ink='#F3F6FA',mute='#7F95B2',a='#4FD1E8',b='#FFB547',c='#FF6B6B',d='#7CE0C3',font='Outfit Thin',w=BOLD),
}

def delta_dark(st):
    d=DeltaCharacter().scale(1.1)
    for m in d.family_members_with_points():
        if m.get_stroke_opacity()>0 and ManimColor(m.get_stroke_color()).to_hex().upper() in ('#16243A','#1B2A44','#16243A'.upper()):
            m.set_stroke(color=st['mute'])
    d.legs.set_stroke(color=st['mute']); d.eyes.set_color('#16243A'); d.mouth.set_stroke(color='#16243A')
    return d

def frame(scene,st,guides=False):
    scene.camera.background_color=st['bg']
    T=lambda s,size,col,w=st['w']: Text(s,font=st['font'],weight=w,font_size=size,color=col)
    head=VGroup(T('always',96,st['ink']),T('90°',150,st['b'])).arrange(RIGHT,buff=.35,aligned_edge=DOWN)
    fit_safe(head).move_to([CX,SAFE_T-.15-head.height/2,0])
    sub=T('push it anywhere on the circle',44,st['mute'],NORMAL)
    fit_safe(sub)
    sub.next_to(head,DOWN,buff=.3).set_x(CX)
    R=2.85; O=np.array([CX,.2,0]); A=O+LEFT*R; B=O+RIGHT*R; th=np.radians(118); P=O+R*np.array([np.cos(th),np.sin(th),0])
    circ=Circle(radius=R,color=st['ink'],stroke_width=9).move_to(O)
    dia=Line(A,B,color=st['ink'],stroke_width=9)
    legs=VGroup(Line(P,A,color=st['c'],stroke_width=11),Line(P,B,color=st['c'],stroke_width=11))
    u,v=(A-P)/np.linalg.norm(A-P)*.5,(B-P)/np.linalg.norm(B-P)*.5
    sq=Polygon(P,P+u,P+u+v,P+v,stroke_color=st['b'],stroke_width=7,fill_color=st['b'],fill_opacity=.35)
    dots=VGroup(*[Dot(X,radius=.13,color=st['ink']) for X in (A,B)],Dot(P,radius=.16,color=st['c']))
    lab=T('90°',64,st['b']).move_to(P+np.array([-.85,.15,0]))
    ghost=VGroup(*[Dot(O+R*np.array([np.cos(np.radians(a)),np.sin(np.radians(a)),0]),radius=.08,color=st['a'],fill_opacity=.6) for a in (30,60,150)])
    eq=VGroup(T('90°',72,st['b']),T('=',72,st['ink']),T('90°',72,st['b']),T('=',72,st['ink']),T('90°',72,st['b'])).arrange(RIGHT,buff=.25); fit_safe(eq).move_to([CX,-3.35,0])
    d=delta_dark(st).scale(.8).move_to([SAFE_R-.45,4.0,0])
    scene.add(circ,dia,legs,sq,dots,lab,ghost,head,sub,eq)
    if guides:
        g=DashedVMobject(Rectangle(width=SAFE_R-SAFE_L,height=SAFE_T-SAFE_B).move_to([(SAFE_L+SAFE_R)/2,(SAFE_T+SAFE_B)/2,0]).set_stroke(st['c'],3),num_dashes=80)
        scene.add(g)

for k,st in STYLES.items():
    globals()[k]=type(k,(Scene,),{'construct':lambda self,st=st: frame(self,st)})
    globals()[k+'_guides']=type(k+'_guides',(Scene,),{'construct':lambda self,st=st: frame(self,st,True)})
