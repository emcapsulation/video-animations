from manim import *

class Ruler:
	def __init__(self, scale=1, length=3, length_text=False):
		self.scale = scale
		self.length = length
		self.length_text = length_text
		self.ruler = self.make_ruler(scale, length, length_text, WHITE)


	def get_ruler(self):
		return self.ruler


	def make_ruler(self, scale, length, length_text, fill_colour):
		background = RoundedRectangle(
			width=length, height=1, 
			corner_radius=0.25, 
			fill_color=fill_colour, fill_opacity=0.8, 
			stroke_width=0
		)

		ticks = VGroup()
		for i in range(0, 15):
			ticks.add(Rectangle(
				width=0.075, height=0.2 if (i+1)%5 != 0 else 0.3,
				fill_color=BLACK, fill_opacity=1, stroke_width=0
			))
		ticks.arrange(RIGHT, buff=0.1).move_to(background.get_center()+UP*0.25)

		ruler_group = VGroup(background, ticks)

		if length_text:
			lt = Text(f"{length}", color=BLACK, font_size=30).move_to(background.get_center()).shift(DOWN*0.25)
			ruler_group.add(lt)

		return ruler_group.scale(scale)
