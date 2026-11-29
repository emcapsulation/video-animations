from manim import *


class Array:
	def __init__(self, elements, colours, show_indexes=False):
		self.elements = elements
		self.colours = colours
		self.show_indexes = show_indexes
		self.V_array = self.make_array()

	def make_array(self):
		res = VGroup(Text("["))

		for i in range(0, len(self.elements)):
			s = str(self.elements[i])
			if i < len(self.elements)-1:
				s += ", "
			res.add(Text(s, color=self.colours[i], t2c={',': WHITE}))

		res.add(Text("]"))
		res.arrange(RIGHT, buff=0.5)

		if not self.show_indexes:
			return res		

		indexes = VGroup()
		for i in range(1, len(res)-1):
			index = Text(f"{i-1}", font_size=16).move_to(res[i].get_center() + UP*0.75).align_to(res[i], LEFT)
			indexes.add(index)
		res.add(indexes)

		return res

	def get_Melem(self, index):
		return self.V_array[index+1]

	def change_elements(self, new_elements):
		self.elements = new_elements
		return Transform(self.V_array, self.make_array())

	def change_element(self, index, new_element, new_colour):
		self.elements[index] = new_element
		self.colours[index] = new_colour

		pos = self.get_Melem(index).get_center()
		s = str(self.elements[index])
		if index < len(self.elements)-1:
			s += ", "
		return Transform(self.get_Melem(index), Text(s, color=self.colours[index], t2c={',': WHITE}).move_to(pos))