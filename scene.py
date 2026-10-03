from manim import *
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from characters.delta import DeltaCharacter
from components.function_road import FunctionRoad

BG='#F7F3E8'; INK='#16243A'; TEAL='#18A6A6'; YELLOW='#F4C542'; CORAL='#EF6A67'
class DerivativeCartoon(Scene):
    def construct(self):
        self.camera.background_color=BG
        f=lambda x:.075*(x+1.5)**2-.55
        derivative=lambda x:.15*(x+1.5)
        x0=.15
        road=FunctionRoad(f,(-3.7,3.7),1.38,1.55,origin=DOWN*.25)
        # Subordinate, subject-derived contours: sampled offsets of the same curve.
        contours=VGroup(*[ParametricFunction(lambda t,off=off:road.point(t)+UP*off,t_range=[-3.7,3.7,.08],stroke_color=TEAL,stroke_opacity=.075,stroke_width=2) for off in (-.6,-.35,.35,.6)])
        axis=Line(LEFT*5.4+DOWN*2.55,RIGHT*5.4+DOWN*2.55,color=INK,stroke_width=2,stroke_opacity=.35)
        time_label=Text('time',font_size=25,color=INK).next_to(axis,RIGHT,buff=.12)
        title=Text('How fast at one instant?',font_size=42,color=INK,weight=BOLD).to_edge(UP,buff=.46)
        delta=DeltaCharacter().scale(.75).move_to(road.point(-2.4)+UP*.72)
        fixed=Dot(road.point(x0),radius=.095,color=TEAL)
        h=ValueTracker(1.9)
        moving=always_redraw(lambda:Dot(road.point(x0+h.get_value()),radius=.092,color=CORAL))
        secant=always_redraw(lambda:road.line_at(x0,road.secant_slope(x0,h.get_value()),4.15))
        gap=always_redraw(lambda:DoubleArrow(road.point(x0)+DOWN*.55,road.point(x0+h.get_value())+DOWN*.55,buff=0,tip_length=.13,color=YELLOW,stroke_width=4))
        gap_label=Text('time gap',font_size=24,color=INK).move_to(DOWN*2.0)
        avg=Text('average velocity',font_size=31,color=CORAL,weight=BOLD).move_to(UP*2.1+RIGHT*3.2)
        exact=Text('one exact instant?',font_size=34,color=INK,weight=BOLD).move_to(UP*2.05+RIGHT*3.15)
        tangent_label=Text('tangent slope',font_size=31,color=TEAL,weight=BOLD).move_to(UP*2.05+RIGHT*3.15)
        deriv=MathTex("f'(t)",font_size=56,color=TEAL).move_to(UP*2.02+RIGHT*3.2)
        ladder=VGroup(Text('POSITION',font_size=25,color=INK),Text('→',font_size=28,color=INK),Text('DERIVATIVE',font_size=25,color=TEAL),Text('→',font_size=28,color=INK),Text('VELOCITY',font_size=25,color=CORAL)).arrange(RIGHT,buff=.18).move_to(DOWN*3.15)
        anchor=Text('DERIVATIVE = CHANGE RIGHT NOW',font_size=36,color=INK,weight=BOLD).move_to(UP*2.15)
        self.add(contours,axis,time_label)
        self.play(FadeIn(title),Create(road),FadeIn(delta),run_time=2.4)
        self.play(FadeIn(fixed),FadeIn(moving),Create(secant),run_time=1.7)
        self.play(FadeIn(gap),FadeIn(gap_label),FadeIn(avg),run_time=1.3)
        self.wait(.8)
        self.play(ReplacementTransform(avg,exact),run_time=.8)
        self.wait(1.2)
        self.play(FadeOut(exact),FadeOut(gap_label),h.animate.set_value(.65),run_time=3.4,rate_func=smooth)
        self.play(h.animate.set_value(.18),run_time=3.2,rate_func=smooth)
        self.play(h.animate.set_value(.035),run_time=2.2,rate_func=smooth)
        self.play(FadeOut(secant),FadeOut(moving),FadeOut(gap),Create(road.line_at(x0,derivative(x0),4.15,color=TEAL)),FadeIn(tangent_label),run_time=1.4)
        self.wait(.6)
        self.play(FadeOut(tangent_label),run_time=.3)
        self.play(FadeIn(deriv),run_time=.7)
        self.wait(.8)
        self.play(FadeIn(ladder),run_time=1.6)
        self.wait(1.0)
        self.play(FadeOut(title),FadeOut(deriv),FadeIn(anchor),run_time=1.1)
        self.play(fixed.animate.scale(1.28),run_time=2.0,rate_func=there_and_back)
        self.play(fixed.animate.scale(1.28),run_time=2.0,rate_func=there_and_back)
        self.wait(1.5)
