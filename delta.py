from manim import *

class DeltaCharacter(VGroup):
    """Reusable, independently addressable vector guide."""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        navy='#16243A'; teal='#18A6A6'; skin='#D89B73'; hair='#4D352D'
        self.legs=VGroup(Line(LEFT*.18+DOWN*.35,LEFT*.22+DOWN*.78,color=navy,stroke_width=13),Line(RIGHT*.18+DOWN*.35,RIGHT*.23+DOWN*.78,color=navy,stroke_width=13))
        self.shoes=VGroup(Ellipse(width=.32,height=.13,fill_color='#EF6A67',fill_opacity=1,stroke_color=navy,stroke_width=2).move_to(LEFT*.22+DOWN*.81),Ellipse(width=.32,height=.13,fill_color='#EF6A67',fill_opacity=1,stroke_color=navy,stroke_width=2).move_to(RIGHT*.24+DOWN*.81))
        self.body=RoundedRectangle(width=.72,height=.78,corner_radius=.16,fill_color=teal,fill_opacity=1,stroke_color=navy,stroke_width=2).move_to(DOWN*.02)
        self.shirt=Triangle(fill_color='#F7F3E8',fill_opacity=1,stroke_width=0).scale(.14).rotate(PI).move_to(UP*.13)
        self.scarf=Line(LEFT*.19+UP*.34,RIGHT*.2+UP*.34,color='#BF663C',stroke_width=8)
        self.arms=VGroup(Line(LEFT*.35+UP*.16,LEFT*.57+DOWN*.18,color=teal,stroke_width=13),Line(RIGHT*.35+UP*.16,RIGHT*.58+UP*.02,color=teal,stroke_width=13))
        self.head=Circle(radius=.29,fill_color=skin,fill_opacity=1,stroke_color=navy,stroke_width=2).move_to(UP*.59)
        self.hair=Arc(radius=.29,start_angle=.12,angle=PI-.05,color=hair,stroke_width=11).move_to(UP*.59)
        self.glasses=VGroup(*[Circle(radius=.105,color='#B98227',stroke_width=3).move_to(UP*.6+v*RIGHT) for v in (-.12,.12)])
        self.eyes=VGroup(*[Dot(radius=.018,color=navy).move_to(UP*.6+v*RIGHT) for v in (-.12,.12)])
        self.mouth=Arc(radius=.075,start_angle=PI,angle=PI,color=navy,stroke_width=2).move_to(UP*.47)
        self.add(self.legs,self.shoes,self.body,self.shirt,self.scarf,self.arms,self.head,self.hair,self.glasses,self.eyes,self.mouth)
    def look_at(self, point):
        return self
