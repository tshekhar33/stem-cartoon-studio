"""Three thumbnail variants for Test & Compare (1280x720): manim -s -r 1280,720 thumbs.py ThumbA|ThumbB|ThumbC"""
from common import *  # noqa: F401,F403
from scene import Globe, sph


def thales(O,R,th,k=2.0):
    A=O+LEFT*R; B=O+RIGHT*R; P=O+R*np.array([np.cos(np.radians(th)),np.sin(np.radians(th)),0])
    u,v=unit(A-P)*.75,unit(B-P)*.75
    return VGroup(Circle(radius=R,color=INK,stroke_width=16*k/2).move_to(O),Line(A,B,color=INK,stroke_width=16*k/2),
                  Line(P,A,color=CORAL,stroke_width=18*k/2),Line(P,B,color=CORAL,stroke_width=18*k/2),
                  VMobject(stroke_color=YELLOW,stroke_width=14,fill_color=YELLOW,fill_opacity=.9).set_points_as_corners([P+u,P+u+v,P+v,P,P+u]),
                  Dot(P,radius=.2,color=CORAL),Dot(A,radius=.16,color=INK),Dot(B,radius=.16,color=INK))


class ThumbA(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(thales(np.array([-2.6,-.42,0]),3.6,118))
        t=VGroup(head('always',120),tex(r'90^\circ',260,TEAL)).arrange(DOWN,buff=.1).move_to([4.9,.2,0])
        self.add(t)


class ThumbB(Scene):
    def construct(self):
        self.camera.background_color=BG
        G=Globe([-2.6,-.4],3.9,lat=22,lon=45)
        N,E0,E90=sph(90,0),sph(0,0),sph(0,90)
        self.add(G.body(),G.arc(N,E0,CORAL,16),G.arc(E0,E90,CORAL,16),G.arc(E90,N,CORAL,16),
                 G.corner(E0,E90,N,.24,YELLOW).set_stroke(width=12),G.corner(E90,N,E0,.24,YELLOW).set_stroke(width=12),G.corner(N,E0,E90,.24,YELLOW).set_stroke(width=12))
        self.add(VGroup(tex(r'270^\circ',240,CORAL),tex('?',240,INK)).arrange(RIGHT,buff=.1).move_to([4.6,.1,0]))


class ThumbC(Scene):
    def construct(self):
        self.camera.background_color=BG
        self.add(thales(np.array([.8,-.42,0]),3.6,112))
        d=DeltaCharacter().scale(2.1); d.move_to([-6.0,-1.4,0])
        self.add(d); self.play(d.arm_to(np.array([.8,-.42,0])+3.6*np.array([np.cos(np.radians(112)),np.sin(np.radians(112)),0])),run_time=.1)
