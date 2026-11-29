from manim import *

from shorts.algorithm_mini_challenges import *
from constants import *
from props.core import Array
from programming_tips_and_tricks.bit_manipulation import BitwiseTable
from utils import fade_out_scene

config.background_color = DEFAULT_BACKGROUND

config.pixel_width = MOBILE_WIDTH
config.pixel_height = MOBILE_HEIGHT
config.frame_width = MOBILE_FRAME_WIDTH
config.frame_height = MOBILE_FRAME_HEIGHT


def make_time_complexity(time_or_space, complexity, colour):
	RR = RoundedRectangle(
		height=2, width=5,
		fill_color=WHITE,
		fill_opacity=1.0,
		corner_radius=0.25
	)
	T_title = Text(f"{time_or_space} complexity", font_size=24, color=BLACK)
	T_complexity = Text(f"{complexity}", color=colour)

	return VGroup(RR, VGroup(T_title, T_complexity).arrange(DOWN).move_to(RR.get_center()))


def make_candidate(colour, start_num, candidate):
	RR_bg = RoundedRectangle(
		height=2, width=4,
		corner_radius=0.25,
		stroke_color=colour,
		fill_color=colour,
		fill_opacity=0.05
	)
	T_search = Text(f"{candidate}", font_size=24).move_to(RR_bg.get_center()+UP*0.35)
	T_num = Text(start_num).move_to(RR_bg.get_center()+DOWN*0.35)

	V_candidate = VGroup(RR_bg, T_num, T_search).move_to(UP*3)
	return V_candidate


def move_arrow_below_array_element(a, arrow, index, animate):
	if not animate:
		arrow.next_to(a.get_Melem(index), DOWN).shift(DOWN*0.5)
	else:
		return arrow.animate.next_to(a.get_Melem(index), DOWN).shift(DOWN*0.5)



class Idea1Naive(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		sh = ShortHint(self, "Idea 1: Loop through 1 to n and search for\nit in the list until one is missing.")
		sh.create_hint()

		a = Array([2, 5, 1, 3, 6], [GRAY, PASTEL_YELLOW, LIGHT_BROWN, PASTEL_PINK, PASTEL_TEAL], show_indexes=True)
		self.play(Create(a.V_array))


		n = 6
		V_candidate = make_candidate(PASTEL_PURPLE, "1", "candidate")
		

		arrow = Arrow(start=ORIGIN, end=UP, color=WHITE)
		move_arrow_below_array_element(a, arrow, 0, False)

		self.play(Create(V_candidate))
		self.play(Create(arrow))


		for i_candidate in range(1, n+1):
			new_T_num = Text(f"{i_candidate}").move_to(V_candidate[1].get_center())

			i_elem = 0
			while i_elem < len(a.elements) and a.elements[i_elem] != i_candidate:
				self.play(
					Transform(V_candidate[1], new_T_num), 
					move_arrow_below_array_element(a, arrow, i_elem, True)
				)
				self.play(Indicate(a.get_Melem(i_elem), color=PASTEL_RED, run_time=1))
				i_elem += 1

			self.play(move_arrow_below_array_element(a, arrow, i_elem, True))
			if i_elem == len(a.elements):
				# Not found
				finish_text = Text(f"{i_candidate} did not finish the race.", font_size=24).move_to(DOWN*2)
				self.play(Write(finish_text))
				break
			else:
				finish_text = Text(f"{i_candidate} finished the race.", font_size=24).move_to(DOWN*2)
				self.play(Write(finish_text))
			self.wait(1)
			self.play(FadeOut(finish_text))

		self.wait(2)

		self.play(FadeIn(make_time_complexity("time", "O(n^2)", PASTEL_RED).move_to(DOWN*5)))
		self.wait(2)




class Idea2Naive(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		sh = ShortHint(self, "Idea 2: Sort the list of finishers.\nFind which number is skipped.")
		sh.create_hint()


		a = Array([2, 5, 1, 3, 6], [GRAY, PASTEL_YELLOW, LIGHT_BROWN, PASTEL_PINK, PASTEL_TEAL], show_indexes=True)
		self.play(Create(a.V_array))
		self.wait(1)

		T_instruction = Text("Sort them!", font_size=24).move_to(UP*2)
		self.play(Write(T_instruction))
		new_elements = sorted(a.elements)
		self.play(a.change_elements(new_elements))
		self.play(FadeOut(T_instruction))


		n = 6
		V_candidate = make_candidate(PASTEL_PURPLE, "1", "expected")

		arrow = Arrow(start=ORIGIN, end=UP, color=WHITE)
		move_arrow_below_array_element(a, arrow, 0, False)

		self.play(Create(V_candidate))
		self.play(Create(arrow))


		i_elem = 0
		for i_candidate in range(1, n+1):
			new_T_num = Text(f"{i_candidate}").move_to(V_candidate[1].get_center())
			self.play(
				Transform(V_candidate[1], new_T_num), 
				move_arrow_below_array_element(a, arrow, i_elem, True)
			)
			
			if a.elements[i_elem] == i_candidate:				
				self.play(Indicate(a.get_Melem(i_elem), color=PASTEL_GREEN, run_time=1))
			else:
				self.play(Indicate(a.get_Melem(i_elem), color=PASTEL_RED, run_time=1))
				finish_text = Text(f"{i_candidate} did not finish the race.", font_size=24).move_to(DOWN*2)
				self.play(Write(finish_text))

				self.wait(1)
				break

			i_elem += 1

		self.wait(2)

		self.play(FadeIn(make_time_complexity("time", "O(nlog(n))", PASTEL_RED).move_to(DOWN*5)))
		self.wait(2)



class Idea3Naive(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		sh = ShortHint(self, "Idea 3: Create a new array of length n.\nPlace each race number at the right index.")
		sh.create_hint()


		colours = [GRAY, PASTEL_YELLOW, LIGHT_BROWN, PASTEL_PINK, PASTEL_TEAL]
		a = Array([2, 5, 1, 3, 6], colours, show_indexes=True)
		self.play(Create(a.V_array))
		self.wait(1)

		self.play(a.V_array.animate.shift(DOWN*3))

		T_instruction = Text("Create a new array of length n.", font_size=24).move_to(UP*2)
		self.play(Write(T_instruction))

		n=6
		a2 = Array([0]*n, [WHITE]*n, show_indexes=True)
		self.play(FadeIn(a2.V_array, shift=UP))
		self.wait(1)


		T_instruction_2 = Text("Place each element (value k) at index k-1.", font_size=24).move_to(UP*2)
		self.play(Transform(T_instruction, T_instruction_2))


		for i in range(0, len(a.elements)):
			old_Melem = a.get_Melem(i)
			old_Melem_copy = old_Melem.copy()
			new_Melem = a2.get_Melem(a.elements[i]-1)

			self.play(old_Melem_copy.animate.move_to(new_Melem.get_center()))
			self.play(FadeOut(old_Melem_copy), a2.change_element(a.elements[i]-1, a.elements[i], a.colours[i]))
		self.wait(1)


		T_instruction_2 = Text("Find the missing element.", font_size=24).move_to(UP*5)
		self.play(Transform(T_instruction, T_instruction_2))
		self.wait(1)


		n = 6
		V_candidate = make_candidate(PASTEL_PURPLE, "1", "expected")

		arrow = Arrow(start=ORIGIN, end=UP, color=WHITE)
		move_arrow_below_array_element(a2, arrow, 0, False)

		self.play(Create(V_candidate))
		self.play(Create(arrow))


		i_elem = 0
		for i_candidate in range(1, n+1):
			new_T_num = Text(f"{i_candidate}").move_to(V_candidate[1].get_center())
			self.play(
				Transform(V_candidate[1], new_T_num), 
				move_arrow_below_array_element(a2, arrow, i_elem, True)
			)
			
			if a2.elements[i_elem] == i_candidate:				
				self.play(Indicate(a2.get_Melem(i_elem), color=PASTEL_GREEN, run_time=1))
			else:
				self.play(Indicate(a2.get_Melem(i_elem), color=PASTEL_RED, run_time=1))
				finish_text = Text(f"{i_candidate} did not finish the race.", font_size=24).move_to(UP*5)
				self.play(Transform(T_instruction, finish_text))

				self.wait(1)
				break

			i_elem += 1

		self.wait(2)

		self.play(FadeIn(make_time_complexity("space", "O(n)", PASTEL_RED).move_to(DOWN*5)))
		self.wait(2)



class BitwiseXor1(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		sh = ShortHint(self, "Bitwise XOR", font_size=36)
		sh.create_hint()


		xor_tip = Text("a ^ a = 0", font_size=24).move_to(UP*5)
		self.play(Write(xor_tip))
		self.wait(2)


		bitwise_table = BitwiseTable(self, "^", PASTEL_TEAL)
		xor_table = bitwise_table.bitwise_table.shift(UP)
		self.play(FadeIn(xor_table))
		self.wait(2)


		# 210
		string_1 = "01010110"
		string_2 = "01010110"
		binary_table = bitwise_table.compare_two_binaries(string_1, string_2, mobile=True)
		self.wait(2)



class BitwiseXor2(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		sh = ShortHint(self, "Bitwise XOR", font_size=36)
		sh.create_hint()


		xor_tip_2 = Text("a ^ 0 = a", font_size=24).move_to(UP*5)
		self.play(FadeIn(xor_tip_2))
		self.wait(2)		

		bitwise_table = BitwiseTable(self, "^", PASTEL_TEAL)
		xor_table = bitwise_table.bitwise_table.shift(UP)
		self.play(FadeIn(xor_table))
		self.wait(2)


		string_1 = "01110101"
		string_2 = "00000000"
		binary_table = bitwise_table.compare_two_binaries(string_1, string_2, mobile=True)
		self.wait(2)



class BitwiseSolution(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		sh = ShortHint(self, "Bitwise XOR", font_size=36)
		sh.create_hint()


		colours = [GRAY, PASTEL_YELLOW, LIGHT_BROWN, PASTEL_PINK, PASTEL_TEAL]
		a = Array([2, 5, 1, 3, 6], colours, show_indexes=True)
		self.play(Create(a.V_array))
		self.wait(1)

		self.play(a.V_array.animate.shift(DOWN*4))

		T_instruction = Text("Take the bitwise XOR of integers 1 to n.", font_size=24).move_to(UP*5)
		self.play(Write(T_instruction))


		V_candidate = make_candidate(PASTEL_RED, "1", "current")
		self.play(Create(V_candidate))


		i_xor_res = 0
		xor_res = Text(f"{i_xor_res}").shift(LEFT)
		self.play(Write(xor_res))


		rainbow = [PASTEL_RED, PASTEL_ORANGE, PASTEL_YELLOW, PASTEL_GREEN, PASTEL_BLUE, PASTEL_PURPLE]
		n = 6
		for i in range(1, n+1):
			V_candidate_new = make_candidate(rainbow[i-1], f"{i}", "current")
			self.play(Transform(V_candidate, V_candidate_new))

			xor_with = Text(f"^ {i}", color=rainbow[i-1]).next_to(xor_res, RIGHT, buff=0.5)
			self.play(ReplacementTransform(V_candidate.copy(), xor_with))

			i_xor_res ^= i
			xor_res_new = Text(f"{i_xor_res}").move_to(xor_res.get_center())
			self.play(Transform(xor_res, xor_res_new), FadeOut(xor_with))
		self.wait(2)



		T_instruction_2 = Text("Take the bitwise XOR with\nintegers in your array.", font_size=24).move_to(UP*5)
		self.play(Transform(T_instruction, T_instruction_2), FadeOut(V_candidate))

		arrow = Arrow(start=ORIGIN, end=UP, color=WHITE)
		move_arrow_below_array_element(a, arrow, 0, False)
		self.play(Create(arrow))

		for i in range(1, n):
			self.play(move_arrow_below_array_element(a, arrow, i-1, True))

			xor_with = Text(f"^ {a.elements[i-1]}", color=a.colours[i-1]).next_to(xor_res, RIGHT, buff=0.5)
			self.play(ReplacementTransform(a.get_Melem(i-1).copy(), xor_with))

			i_xor_res ^= a.elements[i-1]
			xor_res_new = Text(f"{i_xor_res}").move_to(xor_res.get_center())
			self.play(Transform(xor_res, xor_res_new), FadeOut(xor_with))

		self.wait(2)


		T_instruction_2 = Text(f"{i_xor_res} did not finish the race.", font_size=24).move_to(DOWN*2)
		self.play(Transform(T_instruction, T_instruction_2), xor_res.animate.move_to(ORIGIN))

		self.wait(2)



class BitwiseSolution2(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		sh = ShortHint(self, "Bitwise XOR", font_size=36)
		sh.create_hint()


		T_group_1 = Text("1: Integers from 1 to n.", font_size=24).move_to(UP*4)
		self.play(Write(T_group_1))

		R_rect_1 = Rectangle(height=1, width=6, fill_color=PASTEL_RED, fill_opacity=0.05, stroke_width=0).next_to(T_group_1, DOWN)

		s = "1"
		n = 6
		for i in range(2, n+1):
			s += f" ^ {i}"
		T_group_1_xor = Text(f"{s}", font_size=20).move_to(R_rect_1.get_center())
		self.play(Create(R_rect_1), AddTextLetterByLetter(T_group_1_xor))
		self.wait(2)


		a_list = [2, 5, 1, 3, 6]
		T_group_2 = Text("2: Integers in the list of finishers.", font_size=24).move_to(UP*2)
		self.play(Write(T_group_2))

		R_rect_2 = Rectangle(height=1, width=6, fill_color=PASTEL_PINK, fill_opacity=0.05, stroke_width=0).next_to(T_group_2, DOWN)


		s = str(a_list[0])
		for i in range(1, len(a_list)):
			s += f" ^ {a_list[i]}"
		T_group_2_xor = Text(f"{s}", font_size=20).move_to(R_rect_2.get_center())
		self.play(Create(R_rect_2), AddTextLetterByLetter(T_group_2_xor))
		self.wait(2)


		T_group_3 = Text("3: Combined XOR of the two groups.", font_size=24).move_to(DOWN)
		self.play(Write(T_group_3))

		R_rect_3 = Rectangle(height=1, width=8, fill_color=PASTEL_ORANGE, fill_opacity=0.05, stroke_width=0).next_to(T_group_3, DOWN)
		self.play(Create(R_rect_3))

		T_group_3_xor = VGroup(Text("-", color="#15131c", font_size=24)).move_to(R_rect_3.get_left(), aligned_edge=LEFT).shift(RIGHT*0.25)


		for i in range(1, n+1):
			a_ptr, b_ptr = 0, 0

			for j in range(0, len(T_group_1_xor.text)):
				if T_group_1_xor.text[j] == str(i):
					break
				if T_group_1_xor.text[j] != " ":
					a_ptr += 1

			found = False
			for j in range(0, len(T_group_2_xor.text)):
				if T_group_2_xor.text[j] == str(i):
					found = True
					break
				if T_group_2_xor.text[j] != " ":
					b_ptr += 1

			V_xor_tmp_group = VGroup(T_group_1_xor[a_ptr])
			if found:
				V_xor_tmp_group.add(T_group_2_xor[b_ptr])

			s_group_3_xor_next = ""
			if i > 1:
				s_group_3_xor_next += " ^"
			s_group_3_xor_next += f" {i}"
			if found:
				s_group_3_xor_next += f" ^ {i}"
			T_group_3_xor_next = Text(f"{s_group_3_xor_next}", font_size=20).next_to(T_group_3_xor, RIGHT)
			self.play(ReplacementTransform(V_xor_tmp_group.copy(), T_group_3_xor_next))

			T_group_3_xor.add(T_group_3_xor_next)

		self.wait(2)


		V_lines = VGroup()
		for i in range(1, len(T_group_3_xor)):
			if i == 4:
				continue
			line = Line(start=LEFT*0.4, end=RIGHT*0.4, color=PASTEL_RED).move_to(T_group_3_xor[i].get_center())
			if i > 1:
				line.shift(RIGHT*0.15)
			self.play(GrowFromEdge(line, LEFT))

			T_zero = Text("0", color=PASTEL_RED, font_size=0).next_to(line, DOWN)
			self.play(FadeIn(T_zero))

			V_lines.add(VGroup(line, T_zero))
		self.wait(2)


		ans = Text("4", font_size=30).move_to(R_rect_3.get_center())
		self.play(FadeOut(V_lines), Transform(T_group_3_xor, ans))
		self.wait(2)




