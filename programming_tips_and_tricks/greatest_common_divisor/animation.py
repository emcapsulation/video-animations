import math

from manim import *
from constants import *

from data_structures_and_algorithms.fenwick_tree import BinaryByte
from programming_tips_and_tricks.bit_manipulation import BinaryNumber
from props import CodeBlock, HintBox, Ruler

config.background_color = DEFAULT_BACKGROUND



class GcdDefinition(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		text_one = Text("Greatest Common Divisor", font_size=24, t2c={'G': PASTEL_ORANGE, 'C': PASTEL_ORANGE, 'D': PASTEL_ORANGE})
		s_definition = "The greatest common divisor of two integers a and b is commonly\ndefined as the largest positive integer d such that d | a and d | b "
		T_definition = Text(s_definition, font_size=20, t2c={' a ': PASTEL_ORANGE, ' b ': PASTEL_GOLD, ' d ': PASTEL_YELLOW})
		text_group = VGroup(text_one, T_definition).arrange(DOWN)
		
		T_gcd = Text("Greatest Common Divisor", t2c={'G': PASTEL_ORANGE, 'C': PASTEL_ORANGE, 'D': PASTEL_ORANGE})
		hb = HintBox(T_gcd, PASTEL_RED)
		self.play(FadeIn(hb.box))
		self.wait(2)

		self.play(hb.change_text(text_group))
		self.wait(2)


		# Example: 18 and 45
		gcd_box = RoundedRectangle(width=8, height=4, corner_radius=0.25, stroke_color=WHITE, stroke_width=0.5, fill_color=WHITE, fill_opacity=0.05).move_to(UP*0.25)
		self.play(Create(gcd_box))

		a, b = 18, 45

		T_gcd_ex = Text(f"gcd({a}, {b})", font_size=24, t2c={f'{a}': PASTEL_ORANGE, f'{b}': PASTEL_GOLD}).move_to(UP*1.5)
		self.play(AddTextLetterByLetter(T_gcd_ex))
		self.wait(2)


		# Write the factors of each
		def create_factor_text(n, colour):
			T_factors_n = Text(f"{n} = {{", font_size=20, t2c={f'{n}': colour})
			V_factors_n = VGroup(T_factors_n)

			for i in range(1, n+1):
				if n%i == 0:
					if i == 1:
						V_factors_n.add(Text(f"{i}", font_size=20))
					else:
						V_factors_n.add(Text(f", {i}", font_size=20))
			
			V_factors_n.add(Text("}", font_size=20))
			return V_factors_n.arrange(RIGHT)


		step_box = RoundedRectangle(width=8, height=1.5, corner_radius=0.25, stroke_color=PASTEL_ORANGE, stroke_width=0.5, fill_color=PASTEL_ORANGE, fill_opacity=0.05)
		step_text = Text("1. List all the factors of 18 and 45.", font_size=20).move_to(step_box.get_center())
		step_group = VGroup(step_box, step_text).move_to(DOWN*3)
		self.play(Create(step_group))

		V_factors_18 = create_factor_text(a, PASTEL_ORANGE).move_to(UP*0.5)
		V_factors_45 = create_factor_text(b, PASTEL_GOLD)

		self.play(LaggedStart(*[FadeIn(factor) for factor in V_factors_18], lag_ratio=1))
		self.play(LaggedStart(*[FadeIn(factor) for factor in V_factors_45], lag_ratio=1))


		# Highlight common factors
		step_text_2 = Text("2. Highlight common factors.", font_size=20).move_to(step_box.get_center())
		self.play(Transform(step_text, step_text_2))

		def get_highlight_box(colour):
			return Rectangle(
				width=0.5, height=0.5,
				fill_color=colour, fill_opacity=0.1,
				stroke_width=1
			)


		i_a_factor_count, i_b_factor_count = 0, 0
		V_a_boxes, V_b_boxes = VGroup(), VGroup()
		V_common = VGroup(Text("common = {", font_size=24, t2c={f'common': PASTEL_YELLOW}))

		for i in range(1, a):
			if a%i == 0:
				i_a_factor_count += 1
			if b%i == 0:
				i_b_factor_count += 1
			if a%i == 0 and b%i == 0:
				R_box_a = get_highlight_box(PASTEL_YELLOW).move_to(V_factors_18[i_a_factor_count].get_center())
				R_box_b = get_highlight_box(PASTEL_YELLOW).move_to(V_factors_45[i_b_factor_count].get_center())
				if i != 1:
					R_box_a.shift(RIGHT*0.125)
					R_box_b.shift(RIGHT*0.125)
					V_common.add(Text(f", {i}", font_size=24))
				else:
					V_common.add(Text(f"{i}", font_size=24))

				V_a_boxes.add(R_box_a)
				V_b_boxes.add(R_box_b)

				self.play(LaggedStart(FadeIn(R_box_a), FadeIn(R_box_b), lag_ratio=0.25))

		V_common.add(Text("}", font_size=24))
		V_common.arrange(RIGHT).move_to(DOWN*1)

		self.play(AddTextLetterByLetter(V_common[0]))
		i_v_common = 1
		for i in range(0, len(V_a_boxes)):
			self.play(Transform(VGroup(V_a_boxes[i], V_b_boxes[i]), V_common[i_v_common]))
			i_v_common += 1
		self.play(AddTextLetterByLetter(V_common[i_v_common]))
		self.wait(2)


		# Show 9 as the answer
		step_text_2 = Text("3. Return the largest.", font_size=20).move_to(step_box.get_center())
		self.play(Transform(step_text, step_text_2))

		R_box = get_highlight_box(PASTEL_YELLOW).move_to(V_common[len(V_common)-2].get_center() + RIGHT*0.175)
		self.play(FadeIn(R_box))
		self.wait(1)

		T_gcd_ex_ans = VGroup(T_gcd_ex.copy(), Text("= 9", font_size=24)).arrange(RIGHT).move_to(UP*1.5)
		self.play(Transform(T_gcd_ex, T_gcd_ex_ans[0]))
		self.play(Transform(V_common[len(V_common)-2], T_gcd_ex_ans[1]), FadeOut(R_box))
		self.wait(2)



class GcdProperties(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		text_one = Text("Greatest Common Divisor Properties", font_size=24, t2c={'G': PASTEL_ORANGE, 'C': PASTEL_ORANGE, 'D': PASTEL_ORANGE})
		s_definition = "The greatest common divisor of two integers a and b is commonly\ndefined as the largest positive integer d such that d | a and d | b "
		T_definition = Text(s_definition, font_size=20, t2c={' a ': PASTEL_ORANGE, ' b ': PASTEL_GOLD, ' d ': PASTEL_YELLOW})
		text_group = VGroup(text_one, T_definition).arrange(DOWN)
		
		hb = HintBox(text_group, PASTEL_RED)
		self.add((hb.box))
		self.wait(2)


		def get_property(T_property):
			R_background = SurroundingRectangle(
				T_property,
				buff=0.25,
				fill_color=WHITE, fill_opacity=1,
				stroke_width=0, corner_radius=0.25
			)
			return VGroup(R_background, T_property)

		t2c = {'a': PASTEL_ORANGE, 'b': PASTEL_GOLD}
		left_shift = 3

		V_properties = VGroup()

		V_property_1 = get_property(
			Text("gcd(a, b) = gcd(b, a)", font_size=24, color=BLACK, t2c=t2c)
		).move_to(DOWN*2 + LEFT*left_shift)
		self.play(FadeIn(V_property_1))
		self.wait(2)
		self.play(V_property_1.animate.move_to(UP + LEFT*left_shift))
		V_properties.add(V_property_1)

		V_property_2 = get_property(
			Text("gcd(a, b) = gcd(|a|, |b|)", font_size=24, color=BLACK, t2c=t2c)
		).move_to(DOWN*2 + LEFT*left_shift)
		self.play(FadeIn(V_property_2))
		self.wait(2)
		self.play(V_property_2.animate.move_to(ORIGIN + LEFT*left_shift))
		V_properties.add(V_property_2)

		V_property_3 = get_property(
			Text("gcd(a, 0) = |a|", font_size=24, color=BLACK, t2c=t2c)
		).move_to(DOWN*2 + LEFT*left_shift)
		self.play(FadeIn(V_property_3))
		self.wait(2)
		self.play(V_property_3.animate.move_to(DOWN + LEFT*left_shift))
		V_properties.add(V_property_3)

		V_property_4 = get_property(
			Text("gcd(0, 0) = 0", font_size=24, color=BLACK, t2c=t2c)
		).move_to(DOWN*2 + LEFT*left_shift)
		self.play(FadeIn(V_property_4))
		self.wait(2)
		V_properties.add(V_property_4)

		self.play(V_properties.animate.shift(RIGHT*left_shift))
		self.wait(2)



class NaiveTimeComplexity(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		text_one = Text("Naive Approach", font_size=30)
		T_definition = Text("Time Complexity = O(min(a, b))", font_size=20, t2c={'a': PASTEL_ORANGE, 'b': PASTEL_GOLD})
		text_group = VGroup(text_one, T_definition).arrange(DOWN)
		
		hb = HintBox(text_group, PASTEL_RED)
		self.play(Create(hb.box))
		self.wait(2)


		def make_list_to_min(a, b):
			V_candidates = VGroup()
			for i in range(1, min(a, b)+1):
				V_candidates.add(Text(str(i), font_size=24))
			V_candidates.arrange(RIGHT, buff=0.5).move_to(UP*0.5)
			return V_candidates


		def find_gcd_naive_anim(a, b, rev):
			T_gcd_ex = Text(f"gcd({a}, {b})", font_size=30, t2c={f'{a}': PASTEL_ORANGE, f'{b}': PASTEL_GOLD}).move_to(UP*1.5)
			self.play(AddTextLetterByLetter(T_gcd_ex))
			self.wait(2)

			V_candidates = make_list_to_min(a, b)
			self.play(LaggedStart(*[FadeIn(f, shift=UP*0.5) for f in V_candidates], lag_ratio=0.1))
			self.wait(2)

			arrow_start = 0 if rev == False else len(V_candidates)-1
			arrow = Arrow(start=ORIGIN, end=UP, color=PASTEL_RED).move_to(V_candidates[arrow_start].get_center() + DOWN*0.5)
			
			first_mod = 1 if rev == False else min(a, b)
			T_a_mod_box = RoundedRectangle(width=3, height=1, corner_radius=0.25, stroke_color=PASTEL_ORANGE, stroke_width=0.5, fill_color=PASTEL_ORANGE, fill_opacity=0.05).move_to(LEFT*3 + DOWN)
			T_a_mod = Text(f"{a} % {first_mod} = {a%first_mod}", font_size=24).move_to(LEFT*3 + DOWN)

			T_b_mod_box = RoundedRectangle(width=3, height=1, corner_radius=0.25, stroke_color=PASTEL_GOLD, stroke_width=0.5, fill_color=PASTEL_GOLD, fill_opacity=0.05).move_to(RIGHT*3 + DOWN)
			T_b_mod = Text(f"{b} % {first_mod} = {b%first_mod}", font_size=24).move_to(RIGHT*3 + DOWN)
			
			ret_box = RoundedRectangle(width=3, height=1, corner_radius=0.25, stroke_color=PASTEL_RED, stroke_width=0.5, fill_color=PASTEL_RED, fill_opacity=0.05).move_to(DOWN*2)
			ret = Text(f"res = {first_mod}", font_size=30, t2c={f'{first_mod}': PASTEL_RED}).move_to(DOWN*2)
			if rev == True:
				ret = Text(f"res = {math.gcd(a, b)}", font_size=30, t2c={f'{math.gcd(a, b)}': PASTEL_RED}).move_to(DOWN*2)

			range_start = 1 if rev == False else min(a, b)
			range_end = min(a, b)+1 if rev == False else 0
			range_step = 1 if rev == False else -1

			num_gcd, count = 0, 0
			for i in range(range_start, range_end, range_step):
				count += 1

				new_arrow = Arrow(start=ORIGIN, end=UP, color=PASTEL_RED).move_to(V_candidates[i-1].get_center() + DOWN*0.5)
				if count == 1:
					self.play(FadeIn(arrow))
				else:
					self.play(Transform(arrow, new_arrow))

				T_a_mod_new = Text(f"{a} % {i} = {a%i}", font_size=24).move_to(LEFT*3 + DOWN)
				T_b_mod_new = Text(f"{b} % {i} = {b%i}", font_size=24).move_to(RIGHT*3 + DOWN)

				if count == 1:
					self.play(Create(T_a_mod_box), Create(T_b_mod_box))
					self.play(AddTextLetterByLetter(T_a_mod), AddTextLetterByLetter(T_b_mod))
				else:
					self.play(Transform(T_a_mod, T_a_mod_new), Transform(T_b_mod, T_b_mod_new))

				if a%i == 0 and b%i == 0:
					num_gcd += 1
					self.play(
						Indicate(T_a_mod, color=PASTEL_GREEN), 
						Indicate(T_b_mod, color=PASTEL_GREEN)
					)

					new_ret = Text(f"res = {i}", font_size=30, t2c={f'{i}': PASTEL_RED}).move_to(DOWN*2)
					if num_gcd == 1:
						self.play(Create(ret_box))
						self.play(FadeIn(ret))
					else:
						self.play(Transform(ret, new_ret))

					if rev == True:
						break

			self.wait(2)
			self.play(Circumscribe(ret, color=PASTEL_RED), run_time=3)

			self.wait(1)
			self.play(FadeOut(arrow), FadeOut(T_a_mod), FadeOut(T_b_mod), 
				FadeOut(V_candidates), FadeOut(ret), FadeOut(T_gcd_ex),
				FadeOut(T_a_mod_box), FadeOut(T_b_mod_box), FadeOut(ret_box))


		# Example: 12, 18
		find_gcd_naive_anim(12, 18, False)
		find_gcd_naive_anim(12, 17, True)
		find_gcd_naive_anim(12, 18, True)


class EuclidsMethod(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		T_title = Text("Euclid's Method", font_size=30)
		
		hb = HintBox(T_title, PASTEL_ORANGE)
		self.play(Create(hb.box))
		self.wait(2)

		a, b = 36, 21
		start_point = LEFT*6
		line_scale = 0.3
		a_shift, b_shift = UP*0.5, DOWN*1.5

		def get_end_point(start_point, x):
			return start_point + RIGHT*x*line_scale

		L_a = Line(
			start=start_point, end=get_end_point(start_point, a),
			stroke_width=10,
			color=WHITE
		).shift(a_shift)
		T_a_label = Text(f"{a}", font_size=24, color=PASTEL_ORANGE).next_to(L_a, UP, buff=1)

		L_b = Line(
			start=start_point, end=get_end_point(start_point, b),
			stroke_width=10,
			color=WHITE
		).shift(b_shift)
		T_b_label = Text(f"{b}", font_size=24, color=PASTEL_YELLOW).next_to(L_b, DOWN, buff=1)

		self.play(Create(L_a))
		self.play(Write(T_a_label))
		self.wait(1)

		self.play(Create(L_b))
		self.play(Write(T_b_label))
		self.wait(1)


		T_title = Text("Euclid's Method", font_size=30)
		T_definition = Text("GCD = length of the longest ruler which evenly measures both sticks.", font_size=20, t2c={'smaller': PASTEL_ORANGE, 'larger': PASTEL_GOLD})
		V_text_group = VGroup(T_title, T_definition).arrange(DOWN)

		self.play(hb.change_text(V_text_group))
		self.wait(2)

		ruler = Ruler().get_ruler()
		self.play(Create(ruler))

		smol_ruler = Ruler(scale=0.3).get_ruler().move_to(LEFT*(6-1.5*0.3))
		self.play(Transform(ruler, smol_ruler))

		def measure_stick_with_rulers(start_ruler, stick_length, from_start=False):
			prev_ruler = start_ruler
			smol_rulers = VGroup(start_ruler)
			for i in range(1, stick_length//3):
				new_ruler = Ruler(scale=0.3).get_ruler().next_to(prev_ruler, RIGHT, buff=0)
				prev_ruler = new_ruler
				smol_rulers.add(new_ruler)
			self.play(LaggedStart(*[FadeIn(smol_rulers[i]) for i in range(1 if not from_start else 0, len(smol_rulers))], lag_ratio=0.25))

			return smol_rulers

		a_rulers = measure_stick_with_rulers(ruler, a)

		smol_ruler_2 = Ruler(scale=0.3).get_ruler().move_to(LEFT*(6-1.5*0.3)+DOWN*2)
		self.play(FadeIn(smol_ruler_2))
		b_rulers = measure_stick_with_rulers(smol_ruler_2, b)
		self.wait(2)

		ruler_big = b_rulers[-1].copy()
		self.play(ruler_big.animate.scale(1.2).move_to(DOWN*2 + RIGHT*2))
		equals_gcd = Text(f"= GCD({a}, {b})", font_size=24, t2c={f'{a}': PASTEL_ORANGE, f'{b}': PASTEL_YELLOW}).next_to(ruler_big.get_right())
		self.play(FadeIn(equals_gcd))
		self.wait(2)

		self.play(FadeOut(a_rulers), FadeOut(b_rulers), FadeOut(ruler_big), FadeOut(equals_gcd))


		T_title = Text("Euclid's Method", font_size=30)
		T_definition = Text("Repeatedly subtract the smaller integer from the larger.", font_size=20, t2c={'smaller': PASTEL_YELLOW, 'larger': PASTEL_ORANGE})
		V_text_group = VGroup(T_title, T_definition).arrange(DOWN)

		self.play(hb.change_text(V_text_group))
		self.wait(2)


		colours = [PASTEL_YELLOW, PASTEL_GOLD, PASTEL_ORANGE, PASTEL_RED]
		i_colour = 0
		cur_scale = 0.75
		a_lines, b_lines = VGroup(), VGroup()

		a_rem, b_rem = a, b
		a_start, b_start = LEFT*6, LEFT*6


		# So we can retrace our steps with the rulers
		retrace = []
		retrace_group = VGroup()


		def create_brace(start, x, shift):
			rem_brace = BraceBetweenPoints(
				start, get_end_point(start, x), direction=DOWN
			)
			rem_label = Text(f"{x}", font_size=24).next_to(rem_brace, DOWN)
			return VGroup(rem_brace, rem_label).shift(shift)

		a_brace = create_brace(a_start, a, UP*0.5)
		b_brace = create_brace(b_start, b, DOWN*1.5)

		self.play(FadeOut(T_a_label), FadeOut(T_b_label))
		self.play(Create(a_brace), Create(b_brace))
		self.wait(2)


		def subtract_lines(brace, brace_shift, brace_rem, i_colour, line_start, line_rem, line_shift):
			line = Line(
				start=line_start, end=get_end_point(line_start, line_rem),
				stroke_width=20, stroke_opacity=0.5,
				color=colours[i_colour]
			).shift(line_shift)
			line_label = Text(f"{line_rem}", font_size=24*cur_scale, color=colours[i_colour]).next_to(line, UP, buff=1*cur_scale)

			self.play(FadeIn(line), Write(line_label))

			line_start += (RIGHT*line_rem*line_scale)
			brace_rem -= line_rem

			new_brace = create_brace(line_start, brace_rem, brace_shift)
			self.play(Transform(brace, new_brace))
			self.wait(2)

			return line_start, brace, brace_rem, line_rem


		while a_rem > 0 and b_rem > 0:
			while a_rem > 0 and b_rem > 0 and b_rem <= a_rem:
				self.play(Flash(b_brace[1], color=colours[i_colour]))

				retrace.append(['a', b_rem])
				if len(retrace_group) == 0:
					retrace_text = Text(f"A: {a_rem} - {b_rem} = {a_rem-b_rem}", font_size=20).move_to(RIGHT*4 + DOWN*1.5)					
				else:
					retrace_text = Text(f"A: {a_rem} - {b_rem} = {a_rem-b_rem}", font_size=20).next_to(retrace_group[-1], DOWN, buff=0.15, aligned_edge=LEFT)

				self.play(AddTextLetterByLetter(retrace_text))
				retrace_group.add(retrace_text)

				a_start, a_brace, a_rem, b_rem = subtract_lines(a_brace, UP*0.5, a_rem, i_colour, a_start, b_rem, a_shift)

			self.wait(2)
			i_colour += 1
			cur_scale -= 0.1

			while a_rem > 0 and b_rem > 0 and a_rem <= b_rem:
				self.play(Flash(a_brace[1], color=colours[i_colour]))

				retrace.append(['b', a_rem])
				retrace_text = Text(f"B: {b_rem} - {a_rem} = {b_rem-a_rem}", font_size=20).next_to(retrace_group[-1], DOWN, buff=0.15, aligned_edge=LEFT)

				self.play(AddTextLetterByLetter(retrace_text))
				retrace_group.add(retrace_text)

				b_start, b_brace, b_rem, a_rem = subtract_lines(b_brace, DOWN*1.5, b_rem, i_colour, b_start, a_rem, b_shift)

			self.wait(2)
			i_colour += 1
			cur_scale -= 0.1


		gcd_answer = Text(f"gcd({a}, {b}) = 3", font_size=24, t2c={f'{a}': PASTEL_ORANGE, f'{b}': PASTEL_YELLOW}).next_to(DOWN*3 + LEFT*4)
		self.play(FadeIn(gcd_answer), Circumscribe(b_brace[1], color=PASTEL_ORANGE))
		self.wait(2)


		three_ruler = Ruler(scale=0.3, length_text=True).get_ruler().move_to(a_start, aligned_edge=LEFT)
		self.play(FadeOut(b_brace), ReplacementTransform(a_brace, three_ruler))

		a_group = VGroup(three_ruler)
		b_group = VGroup()

		arrow_index = -1
		arrow = Arrow(start=LEFT, end=ORIGIN, color=PASTEL_ORANGE).next_to(retrace_group[-1].get_left() + LEFT)
		self.play(FadeIn(arrow))

		for step in reversed(retrace):
			self.play(arrow.animate.next_to(retrace_group[arrow_index].get_left() + LEFT))

			if step[0] == 'a':
				b_group_copy = b_group.copy()
				a_start -= RIGHT*step[1]*line_scale
				b_group_on_a = b_group.copy().move_to(a_start, aligned_edge=LEFT)
				a_group.add(b_group_on_a)
				self.play(ReplacementTransform(b_group_copy, b_group_on_a))
			else:
				a_group_copy = a_group.copy()
				b_start -= RIGHT*step[1]*line_scale
				a_group_on_b = a_group.copy().move_to(b_start, aligned_edge=LEFT).shift(DOWN*2)
				b_group.add(a_group_on_b)
				self.play(ReplacementTransform(a_group_copy, a_group_on_b))

			arrow_index -= 1

			self.wait(1)

		self.wait(2)
		self.play(FadeOut(a_group), FadeOut(b_group), FadeOut(arrow))


		# Greatest explanation
		ruler_a = Ruler(scale=0.3).get_ruler().move_to(LEFT*(6-1.5*0.3))
		a_rulers = measure_stick_with_rulers(ruler_a, a, from_start=True)

		ruler_b = Ruler(scale=0.3).get_ruler().move_to(LEFT*(6-1.5*0.3) + DOWN*2)
		b_rulers = measure_stick_with_rulers(ruler_b, b, from_start=True)

		i_colour = 0

		a_rem, b_rem = a, b
		a_start, b_start = LEFT*6, LEFT*6


		def shift_rulers(small_group, big_group, i_colour, line_start, line_rem, line_shift, vertical):
			small_group_copy = small_group.copy()
			for r in small_group_copy:
				r[0].fill_color = colours[i_colour]
				r[0].fill_opacity = 0.1

			self.play(FadeIn(small_group_copy))
			self.wait(2)
			self.play(small_group_copy.animate.next_to(line_start, aligned_edge=LEFT, buff=0).shift(line_shift))
			self.play(vertical.animate.next_to(small_group_copy, buff=0))

			big_group = big_group[len(small_group):len(big_group)]
			return big_group

		a_line_vert = Line(start=UP, end=DOWN).move_to(LEFT*6)
		b_line_vert = Line(start=UP, end=DOWN).move_to(LEFT*6 + DOWN*2)
		self.play(FadeIn(a_line_vert), FadeIn(b_line_vert))

		while a_rem > 0 and b_rem > 0:
			while a_rem > 0 and b_rem > 0 and b_rem <= a_rem:
				a_rulers = shift_rulers(b_rulers, a_rulers, i_colour, a_start, b_rem, UP*0, a_line_vert)
				a_rem -= b_rem
				a_start += (RIGHT*b_rem*line_scale)
			i_colour += 1

			while a_rem > 0 and b_rem > 0 and a_rem <= b_rem:
				b_rulers = shift_rulers(a_rulers, b_rulers, i_colour, b_start, a_rem, DOWN*2, b_line_vert)
				b_rem -= a_rem
				b_start += (RIGHT*a_rem*line_scale)
			i_colour += 1



class EuclidsMethodImprovement(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		T_title = Text("Euclid's Method", font_size=30)
		T_definition = Text("Repeatedly subtract the smaller integer from the larger.", font_size=20, t2c={'smaller': PASTEL_ORANGE, 'larger': PASTEL_YELLOW})
		V_text_group = VGroup(T_title, T_definition).arrange(DOWN)

		hb = HintBox(V_text_group, PASTEL_ORANGE)
		self.play(Create(hb.box))
		self.wait(2)

		a, b = 63, 14
		a_rem, b_rem = a, b

		V_gcd_lines = VGroup()
		T_step = Text(f"gcd({a_rem}, {b_rem})", color=PASTEL_ORANGE, font_size=20).move_to(UP*1.5 + LEFT*5)
		self.play(AddTextLetterByLetter(T_step))
		V_gcd_lines.add(VGroup(T_step))


		def add_line(text, transform=False, colour=WHITE):
			if not transform:
				T_step = Text(f"{text}", font_size=20, color=colour).next_to(V_gcd_lines[-1], DOWN, buff=0.25, aligned_edge=LEFT)
				self.play(AddTextLetterByLetter(T_step))
				V_gcd_lines.add(VGroup(T_step))
			else:
				T_step = Text(f"{text}", font_size=20, color=colour).next_to(V_gcd_lines[-1], RIGHT, buff=0.25)
				self.play(FadeIn(T_step))
				V_gcd_lines[-1].add(T_step)
		
		while b_rem > 0:
			if b_rem > a_rem:
				a_rem, b_rem = b_rem, a_rem
				self.wait(1)
				add_line(f"= gcd({a_rem}, {b_rem})")

			if b_rem > 0:
				add_line(f"= gcd({a_rem} - {b_rem}, {b_rem})")
				a_rem -= b_rem
				add_line(f"= gcd({a_rem}, {b_rem})", transform=True)

		add_line(f"= {a_rem}", colour=PASTEL_ORANGE)
		self.wait(2)


		def make_brace(start_line, end_line, start_a, start_b):
			subtraction_brace = BraceBetweenPoints(
				((V_gcd_lines[start_line].get_right() + RIGHT*0.25)[0], V_gcd_lines[start_line].get_top()[1], 0), 
				((V_gcd_lines[start_line].get_right() + RIGHT*0.25)[0], V_gcd_lines[end_line].get_bottom()[1], 0), 
				direction=RIGHT
			)
			subtraction_text = Text(f"{end_line-start_line+1} Subtractions", font_size=24).next_to(subtraction_brace, RIGHT)
			subtraction_group = VGroup(subtraction_brace, subtraction_text)
			self.play(Create(subtraction_group))
			self.wait(2)

			T_step = Text(f"= gcd({start_a} mod {start_b}, {start_b})", color=PASTEL_GOLD, font_size=20).next_to(subtraction_text, DOWN)
			self.play(
				ReplacementTransform(
					VGroup(*[V_gcd_lines[i].copy() for i in range(start_line, end_line+1)]),
					T_step
				)
			)

			T_step_2 = Text(f"= gcd({start_a % start_b}, {start_b})", color=PASTEL_GOLD, font_size=20).next_to(T_step, RIGHT, buff=0.25)
			self.play(FadeIn(T_step_2))

			return subtraction_group, VGroup(T_step, T_step_2)

		sg_1, t_1 = make_brace(1, 4, a, b)
		self.wait(2)
		sg_2, t_2 = make_brace(6, 7, 14, 7)
		self.wait(2)

		self.play(FadeOut(sg_1), FadeOut(sg_2), FadeOut(t_1), FadeOut(t_2))

		T_title = Text("Euclidean Algorithm", font_size=30)
		T_definition = Text("Replace larger, a, with a mod b.", font_size=20, t2c={'b': PASTEL_YELLOW, ' a': PASTEL_ORANGE})
		V_text_group = VGroup(T_title, T_definition).arrange(DOWN)
		self.play(hb.change_text(V_text_group))

		sum_parts = VGroup(
			Text(f"{a} =", font_size=24),
			Text("4 x 14", font_size=24),
			Text("+ 7", font_size=24)
		).arrange(RIGHT, buff=0.25).shift(RIGHT*3)

		self.play(AddTextLetterByLetter(sum_parts[0]))
		self.wait(1)

		self.play(AddTextLetterByLetter(sum_parts[1]))
		caption_1 = Text("Can subtract\n4 lots of 14", font_size=18, color=PASTEL_YELLOW).next_to(sum_parts[1], DOWN)
		self.play(FadeIn(caption_1, shift=UP))
		self.wait(1)

		self.play(AddTextLetterByLetter(sum_parts[2]))
		caption_2 = Text("63 mod 14", font_size=18, color=PASTEL_GOLD).next_to(sum_parts[2], UP).shift(RIGHT*0.25)
		self.play(FadeIn(caption_2, shift=DOWN))
		self.wait(1)


		def replace_lines(start_line, end_line, start_a, start_b):
			T_step = Text(f"= gcd({start_a} mod {start_b}, {start_b}) = gcd({start_a % start_b}, {start_b})", color=PASTEL_GOLD, font_size=20).next_to(V_gcd_lines[start_line-1], DOWN, buff=0.25, aligned_edge=LEFT)
			self.play(
				ReplacementTransform(
					VGroup(*[V_gcd_lines[i] for i in range(start_line, end_line+1)]),
					T_step
				)
			)

		replace_lines(1, 4, a, b)
		self.wait(2)
		replace_lines(6, 7, 14, 7)
		self.wait(2)



class EuclidsMethodExample(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		T_title = Text("Euclid's Method Example", font_size=30)
		a, b = 36, 21
		T_definition = Text(f"gcd({a}, {b})", font_size=20, t2c={f'{a}': PASTEL_ORANGE, f'{b}': PASTEL_YELLOW})
		
		V_text_group = VGroup(T_title, T_definition).arrange(DOWN)

		hb = HintBox(V_text_group, PASTEL_ORANGE)
		self.play(Create(hb.box))
		self.wait(2)

		middle_line = Line(start=UP*2, end=DOWN*3.5)

		self.wait(1)
		up_mult, left_mult = 2, 5.5
		while a > 0:
			if b > a:
				tmp = a
				a = b
				b = tmp

			text_pos = UP*up_mult + LEFT*left_mult
			minus = Text(f"= gcd({a} - {b}, {b})", font_size=20).move_to(text_pos, aligned_edge=LEFT)
			self.play(AddTextLetterByLetter(minus))

			up_mult -= 0.5
			text_pos = UP*up_mult + LEFT*left_mult
			minus_res = Text(f"= gcd({a-b}, {b})", font_size=20).move_to(text_pos, aligned_edge=LEFT)
			self.play(ReplacementTransform(minus.copy(), minus_res))

			a -= b
			if a < b:
				swap_res = Text(f"= gcd({b}, {a})", font_size=20).next_to(minus_res, RIGHT)
				self.play(FadeIn(swap_res))

			up_mult -= 1
			if up_mult < -3:
				self.play(Create(middle_line))
				up_mult = 2
				left_mult = -1.5


		box = Rectangle(width=0.4, height=0.6, fill_color=PASTEL_GOLD, fill_opacity=0.05, stroke_color=PASTEL_GOLD, stroke_width=1).move_to(swap_res.get_center()).shift(RIGHT*0.175)
		self.play(FadeIn(box))

		ans = Text(f"= {b}", color=PASTEL_GOLD).move_to(UP*up_mult + LEFT*left_mult).shift(DOWN*0.5 + RIGHT*1.5)
		self.play(FadeIn(ans))
		self.wait(2)



class LamesTheoremExample(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		T_title = Text("Lamé's Theorem", font_size=30)
		a, b = 36, 21
		T_definition = Text(f"Number of steps <= 5 x number of digits in the smaller input.", font_size=20, t2c={'smaller': PASTEL_YELLOW})
		
		V_text_group = VGroup(T_title, T_definition).arrange(DOWN)

		hb = HintBox(V_text_group, PASTEL_YELLOW)
		self.play(Create(hb.box))
		self.wait(2)

		a, b = 1597, 987
		example = Text(f"gcd({a}, {b})", font_size=24, t2c={f'{a}': PASTEL_ORANGE, f'{b}': PASTEL_YELLOW}).move_to(UP*2)
		self.play(AddTextLetterByLetter(example))

		smol_box = Rectangle(width=0.75, height=0.5, fill_color=YELLOW, fill_opacity=0.05, stroke_color=YELLOW, stroke_width=1).move_to(example.get_center()+RIGHT*0.925)
		smol_label = Text("Number of steps\n<= 5*3\n= 15", font_size=20, color=GRAY_A).next_to(smol_box, DOWN)
		smol_group = VGroup(smol_box, smol_label)
		self.play(FadeIn(smol_group))
		self.wait(1)

		# List out the steps
		step_count = 1

		def get_background_colour(cur_step):
			return interpolate_color(ManimColor(PASTEL_YELLOW), ManimColor(PASTEL_ORANGE), (cur_step-1)/(15-1))

		background_box = RoundedRectangle(width=4, height=2.5, fill_color=get_background_colour(1), fill_opacity=0.05, stroke_color=get_background_colour(1), stroke_width=1, corner_radius=0.1).shift(DOWN*1.5)
		self.play(Create(background_box))

		step_number, swap_res = None, None
		while b > 0:	
			new_step_number = Text(f"Step {step_count}", font_size=24, color=get_background_colour(step_count))

			initial_step = Text(f"= gcd({a}, {b})", font_size=20).next_to(new_step_number, DOWN, buff=0.5)
			mod_step = Text(f"= gcd({a} mod {b}, {b})", font_size=20).next_to(initial_step, DOWN)	
			mod_step_res = Text(f"= gcd({a%b}, {b})", font_size=20).next_to(mod_step, DOWN)

			a %= b
			new_swap_res = Text(f"= gcd({b}, {a})", font_size=20).next_to(mod_step_res, DOWN)	

			if step_count == 1:	
				self.play(FadeIn(new_step_number, shift=DOWN))	
				step_number = new_step_number		
				self.play(AddTextLetterByLetter(initial_step))
			else:
				new_background_box = background_box.copy()
				new_background_box.fill_color = get_background_colour(step_count)
				new_background_box.stroke_color = get_background_colour(step_count)
				self.play(
					Transform(background_box, new_background_box),
					Transform(step_number, new_step_number), 
					swap_res.animate.move_to(initial_step.get_center()))
				initial_step = swap_res

			self.play(LaggedStart(FadeIn(mod_step), FadeIn(mod_step_res), FadeIn(new_swap_res), lag_ratio=0.5))
			self.play(FadeOut(initial_step), FadeOut(mod_step), FadeOut(mod_step_res))
			swap_res = new_swap_res

			tmp = a
			a = b
			b = tmp

			step_count += 1

		self.play(swap_res.animate.move_to(initial_step.get_center()))
		box = Rectangle(width=0.4, height=0.6, fill_color=PASTEL_GOLD, fill_opacity=0.05, stroke_color=PASTEL_GOLD, stroke_width=1).move_to(swap_res.get_center()).shift(RIGHT*0.175)
		self.play(FadeOut(background_box), FadeIn(box))
		self.wait(2)



class LamesTheoremProof(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		T_title = Text("Lamé's Theorem", font_size=30)
		a, b = 36, 21
		T_definition = Text(f"Number of steps <= 5 x number of digits in the smaller input.", font_size=20, t2c={'smaller': PASTEL_YELLOW})
		
		V_text_group = VGroup(T_title, T_definition).arrange(DOWN)

		hb = HintBox(V_text_group, PASTEL_YELLOW)
		self.play(Create(hb.box))
		self.wait(2)

		example = MathTex("\\gcd(r_0, r_1)", tex_to_color_map={"r_0": PASTEL_RED, "r_1": PASTEL_ORANGE}, font_size=30).move_to(UP*2)
		self.play(AddTextLetterByLetter(example))

		step_rect = RoundedRectangle(width=8, height=1, fill_color=WHITE, fill_opacity=1, stroke_width=0, corner_radius=0.2).move_to(UP)
		step_1 = Text("Repeatedly replace the larger integer with\nthe remainder after dividing it by the smaller.", color=BLACK, font_size=20, t2c={'larger': PASTEL_ORANGE, 'smaller': PASTEL_YELLOW}).move_to(step_rect.get_center())
		step_group = VGroup(step_rect, step_1)
		self.play(Create(step_group))

		self.wait(2)


		subscripts = [["r_0", "r_1", "r_2", "q_1", "F_{n+1}", "F_n", "F_{n+2}"], ["r_1", "r_2", "r_3", "q_2", "F_n", "F_{n-1}", "F_{n+1}"], ["r_{n-3}", "r_{n-2}", "r_{n-1}", "q_{n-2}", "F_4", "F_3", "F_5"], ["r_{n-2}", "r_{n-1}", "r_n", "q_{n-1}", "F_3", "F_2", "F_4"], ["r_{n-1}", "r_n", "0", "q_n", "F_2", "F_3"]]
		up_mult = 0
		count = 0

		left_steps = VGroup()
		relations = VGroup()
		ellipses = VGroup()
		relation_steps = []

		for ss in subscripts:
			if count == 2:
				ellipses_1 = Text("...", font_size=24).move_to(LEFT*4 + UP*up_mult)
				left_steps.add(ellipses_1)
				ellipses_2 = Text("...", font_size=24).move_to(RIGHT*5 + UP*up_mult)
				relations.add(ellipses_2)
				relations.add(ellipses_2)

				self.play(Write(ellipses_1), Write(ellipses_2))
				up_mult -= 0.5

			initial = MathTex(f"\\gcd({ss[0]}, {ss[1]})", tex_to_color_map={f"{ss[0]}": PASTEL_RED, f"{ss[1]}": PASTEL_ORANGE}, font_size=24)
			mod_step = MathTex(f"= \\gcd({ss[0]}\\bmod{{{ss[1]}}}, {ss[1]})", tex_to_color_map={f"{ss[0]}": PASTEL_RED, f"{ss[1]}": PASTEL_ORANGE}, font_size=24)
			mod_res = MathTex(f"= \\gcd({ss[2]}, {ss[1]})", tex_to_color_map={f"{ss[1]}": PASTEL_ORANGE, f"{ss[2]}": PASTEL_YELLOW}, font_size=24)
			swap_res = MathTex(f"= \\gcd({ss[1]}, {ss[2]})", tex_to_color_map={f"{ss[1]}": PASTEL_ORANGE, f"{ss[2]}": PASTEL_YELLOW}, font_size=24)

			big_step = VGroup(initial, mod_step, mod_res, swap_res).arrange(RIGHT).align_to(LEFT*6.5, LEFT).shift(UP*up_mult)
			self.play(LaggedStart(*[FadeIn(part) for part in big_step], lag_ratio=0.5))
			left_steps.add(big_step)
			self.wait(2)

			relation = MathTex(f"{ss[0]} = {ss[3]}{ss[1]} + {ss[2]}", tex_to_color_map={f"{ss[0]}": PASTEL_RED, f"{ss[1]}": PASTEL_ORANGE, f"{ss[2]}": PASTEL_YELLOW}, font_size=24).align_to(RIGHT*6, RIGHT).shift(UP*up_mult)
			self.play(Write(relation))
			relations.add(relation)
			relation_steps.append(relation)

			up_mult -= 0.5
			count += 1
		self.wait(2)

		ans = MathTex("\\gcd(r_0, r_1) = r_n", tex_to_color_map={"r_0": PASTEL_RED, "r_1": PASTEL_ORANGE, "r_n": PASTEL_YELLOW}, font_size=30).move_to(UP*2)
		self.play(Transform(example, ans))
		self.wait(2)

		self.play(FadeOut(left_steps))
		self.play(*[relation.animate.align_to(LEFT*6.5, LEFT) for relation in relations])

		step_2 = Tex(r"In each step, $r_i \ge 1$ and $q_i \ge 1$. In the last step, $q_{n} \ge 2$.", color=BLACK, font_size=24).move_to(step_rect.get_center())
		self.play(Transform(step_1, step_2))
		self.wait(2)


		left_edge = relation_steps[0].get_left()[0]
		row_positions = [relation.get_center()[1] for relation in relation_steps]

		for i in reversed(range(len(relation_steps))):
			ss = subscripts[i]

			if i == len(relation_steps) - 1:
				inequality = MathTex(
					rf"{ss[0]} \geq 2{ss[1]}",
					tex_to_color_map={
						ss[0]: PASTEL_RED,
						ss[1]: PASTEL_ORANGE
					},
					font_size=24
				)
			else:
				inequality = MathTex(
					rf"{ss[0]} \geq {ss[1]} + {ss[2]}",
					tex_to_color_map={
						ss[0]: PASTEL_RED,
						ss[1]: PASTEL_ORANGE,
						ss[2]: PASTEL_YELLOW
					},
					font_size=24
				)

			inequality.move_to([left_edge + inequality.width / 2, row_positions[i], 0])
			self.play(Transform(relation_steps[i], inequality), run_time=0.8)
			self.wait(0.5)


		# r_n >= F_2
		relation = MathTex("r_n \\ge 1", tex_to_color_map={"r_n": PASTEL_RED}, font_size=24).align_to(LEFT*6.5, LEFT).shift(UP*up_mult)
		self.play(Write(relation))
		self.wait(1)

		fib_transform = MathTex("r_n \\ge 1 = F_2", tex_to_color_map={"r_n": PASTEL_RED}, font_size=24).align_to(LEFT*6.5, LEFT).shift(UP*up_mult)
		self.play(Transform(relation, fib_transform))
		self.wait(1)


		for i in reversed(range(len(relation_steps))):
			ss = subscripts[i]

			if i == len(relation_steps) - 1:
				inequality_2 = MathTex(rf"\geq 2{ss[4]}", tex_to_color_map={ss[0]: PASTEL_RED, ss[4]: PASTEL_ORANGE}, font_size=24).next_to(row_positions[i], RIGHT).align_to(LEFT*4, LEFT)
				self.play(FadeIn(inequality_2), run_time=0.8)
				self.wait(1)

				inequality_3 = MathTex(rf"= {ss[5]}", font_size=24).next_to(inequality_2, RIGHT)
				self.play(FadeIn(inequality_3, shift=UP), run_time=0.8)
				self.wait(1)

			else:
				inequality = MathTex(rf"= {ss[1]} + {ss[2]}",
					tex_to_color_map={ss[1]: PASTEL_ORANGE, ss[2]: PASTEL_YELLOW},
					font_size=24
				).next_to(row_positions[i], RIGHT).align_to(LEFT*4, LEFT)
				self.play(FadeIn(inequality, shift=UP), run_time=0.8)

				inequality_2 = MathTex(rf"\geq {ss[4]} + {ss[2]}",
					tex_to_color_map={ss[4]: PASTEL_ORANGE, ss[2]: PASTEL_YELLOW},
					font_size=24
				).next_to(row_positions[i], RIGHT).align_to(LEFT*4, LEFT)
				self.play(Transform(inequality, inequality_2), run_time=0.8)

				inequality_2 = MathTex(rf"\geq {ss[4]} + {ss[5]}",
					tex_to_color_map={ss[4]: PASTEL_ORANGE, ss[5]: PASTEL_YELLOW},
					font_size=24
				).next_to(row_positions[i], RIGHT).align_to(LEFT*4, LEFT)
				self.play(Transform(inequality, inequality_2), run_time=0.8)
				self.wait(1)

				inequality_3 = MathTex(rf"= {ss[6]}", font_size=24).next_to(inequality, RIGHT)
				self.play(FadeIn(inequality_3), run_time=0.8)
				self.wait(1)

		self.wait(10)


		step_2 = Tex(r"Time Complexity = $O(\log_{10}(\min(r_0, r_1)))$", color=BLACK, font_size=24).move_to(step_rect.get_center())
		self.play(Transform(step_1, step_2))
		self.wait(2)



class GcdPropertiesBinary(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		text_one = Text("Greatest Common Divisor Properties", font_size=24, t2c={'G': PASTEL_ORANGE, 'C': PASTEL_ORANGE, 'D': PASTEL_ORANGE})
		s_definition = "The greatest common divisor of two integers a and b is commonly\ndefined as the largest positive integer d such that d | a and d | b "
		T_definition = Text(s_definition, font_size=20, t2c={' a ': PASTEL_ORANGE, ' b ': PASTEL_GOLD, ' d ': PASTEL_YELLOW})
		text_group = VGroup(text_one, T_definition).arrange(DOWN)
		
		hb = HintBox(text_group, PASTEL_LIME)
		self.add((hb.box))
		self.wait(2)


		def get_property(T_property):
			R_background = SurroundingRectangle(
				T_property,
				buff=0.25,
				fill_color=WHITE, fill_opacity=1,
				stroke_width=0, corner_radius=0.25
			)
			return VGroup(R_background, T_property)

		t2c = {'a': PASTEL_ORANGE, 'b': PASTEL_GOLD}
		left_shift = 3

		V_properties = VGroup()

		V_property_1 = get_property(
			Text("gcd(2a, 2b) = 2 x gcd(a, b)", font_size=24, color=BLACK, t2c=t2c)
		).move_to(DOWN*2 + LEFT*left_shift)
		self.play(FadeIn(V_property_1))
		self.wait(2)
		self.play(V_property_1.animate.move_to(UP + LEFT*left_shift))
		V_properties.add(V_property_1)

		V_property_2 = get_property(
			Text("gcd(2a, b) = gcd(a, b)", font_size=24, color=BLACK, t2c=t2c)
		).move_to(DOWN*2 + LEFT*left_shift)
		self.play(FadeIn(V_property_2))
		self.wait(2)
		self.play(V_property_2.animate.move_to(ORIGIN + LEFT*left_shift))
		V_properties.add(V_property_2)

		V_property_3 = get_property(
			Text("gcd(a, b) = gcd(a-b, b)", font_size=24, color=BLACK, t2c=t2c)
		).move_to(DOWN*2 + LEFT*left_shift)
		self.play(FadeIn(V_property_3))
		self.wait(2)
		self.play(V_property_3.animate.move_to(DOWN + LEFT*left_shift))
		V_properties.add(V_property_3)

		self.play(V_properties.animate.shift(RIGHT*left_shift))
		self.wait(2)



class BinaryGcdPart1(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)
		T_title = Text("Binary GCD Algorithm", font_size=30)
		a, b = 240, 168
		T_definition = Text(f"gcd({a}, {b})", font_size=20, t2c={f'{a}': PASTEL_ORANGE, f'{b}': PASTEL_YELLOW})
		
		V_text_group = VGroup(T_title, T_definition).arrange(DOWN)

		hb = HintBox(V_text_group, PASTEL_LIME)
		self.play(Create(hb.box))
		self.wait(2)


		# Properties
		def get_property(T_property):
			R_background = SurroundingRectangle(
				T_property,
				buff=0.25,
				fill_color=WHITE, fill_opacity=1,
				stroke_width=0, corner_radius=0.25
			)
			return VGroup(R_background, T_property).scale(0.5)

		t2c_2 = {'a': PASTEL_ORANGE, 'b': PASTEL_GOLD}
		left_shift = -5

		V_property_1 = get_property(
			Text("gcd(2a, 2b) = 2 x gcd(a, b)", font_size=24, color=BLACK, t2c=t2c_2)
		).move_to(UP*0.5 + LEFT*left_shift)

		V_property_2 = get_property(
			Text("gcd(2a, b) = gcd(a, b)", font_size=24, color=BLACK, t2c=t2c_2)
		).move_to(DOWN*1.5 + LEFT*left_shift)


		# Code blocks
		part_1_lines = [
			"-- PART 1: Make at least a odd", 
			"WHILE both inputs are even:", 
			"$$$$* Repeatedly divide both inputs by 2 until at least one is odd.", 
			"$$$$* Store the number of divisions to multiply the final result, since:",
			"$$$$$$gcd(2a, 2b) = 2 x gcd(a, b)",
			"* Repeatedly divide a by 2 until it is odd.",
			"$$gcd(2a, b) = gcd(a, b)"
		]

		part_2_lines = [
			"-- PART 2: Main loop",
			"WHILE (b != 0):",
			"$$$$* Repeatedly divide b by 2 until it is odd.",
			"$$$$$$gcd(a, 2b) = gcd(a, b)",
			"$$$$IF a > b:",
			"$$$$$$$$* SWAP a and b",
			"$$$$b -= a",
			"$$$$",
			"RETURN a * 2^(num divisions in PART 1)"
		]

		cb_t2c = {
			"WHILE": PASTEL_BLUE,
			"IF": PASTEL_GREEN,
			"gcd(2a, 2b) = 2 x gcd(a, b)": PASTEL_GOLD,
			"gcd(2a, b) = gcd(a, b)": PASTEL_GOLD,
			"gcd(a, 2b) = gcd(a, b)": PASTEL_GOLD,
			"-- PART 1: Make at least a odd": GREY_C,
			"-- PART 2: Main loop": GREY_C,
			"$": BLACK
		}


		cb_full = CodeBlock(
			part_1_lines + ["$$$$"] + part_2_lines,
			font_size=16, 
			pos=DOWN, 
			stroke_colour=PASTEL_LIME,
			fill_colour=BLACK,
			arrow_colour=PASTEL_LIME,
			t2c = cb_t2c
		)
		self.play(FadeIn(cb_full.code_block))
		self.wait(2)

		cb_part_1 = CodeBlock(
			part_1_lines,
			font_size=16, 
			pos=DOWN*3 + RIGHT*3, 
			stroke_colour=PASTEL_LIME,
			fill_colour=BLACK,
			arrow_colour=PASTEL_LIME,
			t2c = cb_t2c
		)

		self.play(ReplacementTransform(cb_full.code_block, cb_part_1.code_block.scale(0.7)))
		self.wait(2)


		# Part 1
		part_1_title = Text("Part 1: Make at least a odd.", color=GRAY_B, font_size=24).move_to(UP*2 + LEFT*3)
		self.play(FadeIn(part_1_title))
		self.wait(2)

		# Part 1 Step 1
		step_1_title = Text("Step 1: Repeatedly divide both inputs by 2 until at least one is odd.", font_size=20, t2c={"Step 1": PASTEL_LIME}).move_to(UP*2 + LEFT*4).next_to(part_1_title, DOWN, aligned_edge=LEFT, buff=0.5)
		self.play(FadeIn(step_1_title))
		cb_part_1.arrow.next_to(cb_part_1.line_group[2], LEFT)
		self.play(cb_part_1.move_arrow_to_line(2))
		self.wait(2)

		self.play(FadeIn(V_property_1))
		self.wait(2)

		a_cur, b_cur = a, b
		gcd_text = Text(f"gcd({int(a_cur)}, {int(b_cur)})", font_size=20, t2c={f'{a_cur}': PASTEL_ORANGE, f'{b_cur}': PASTEL_YELLOW}).next_to(step_1_title, DOWN, aligned_edge=LEFT)
		self.play(AddTextLetterByLetter(gcd_text))
		self.wait(2)

		factor = 1
		while a_cur%2 == 0 and b_cur%2 == 0:
			a_cur /= 2
			b_cur /= 2

			if factor == 1:
				gcd_text_2 = Text(f"= 2 x gcd({int(a_cur)}, {int(b_cur)})", font_size=20, t2c={f"2 x ": PASTEL_GREEN}).next_to(gcd_text, DOWN, aligned_edge=LEFT)
				self.play(FadeIn(gcd_text_2, shift=DOWN))
				factor *= 2

			else:
				gcd_text_2 = Text(f"= {factor} x (2 x gcd({int(a_cur)}, {int(b_cur)}))", font_size=20, t2c={f"{factor} x ": PASTEL_GREEN, f"2 x ": PASTEL_GREEN}).next_to(gcd_text, DOWN, aligned_edge=LEFT)
				self.play(FadeIn(gcd_text_2, shift=DOWN))
				factor *= 2
				gcd_text_3 = Text(f"= {factor} x gcd({int(a_cur)}, {int(b_cur)})", font_size=20, t2c={f"{factor} x ": PASTEL_GREEN}).next_to(gcd_text, DOWN, aligned_edge=LEFT)
				self.play(Transform(gcd_text_2, gcd_text_3))

			gcd_text = gcd_text_2
			self.wait(1)			

		self.wait(2)

		# Part 1 Step 2
		step_2_title = Text("Step 2: Repeatedly divide a by 2 until it is odd.", font_size=20, t2c={"Step 2": PASTEL_LIME, " a": PASTEL_ORANGE}).move_to(UP*2 + LEFT*4).next_to(gcd_text, DOWN, aligned_edge=LEFT, buff=0.5)
		self.play(FadeIn(step_2_title))
		self.play(cb_part_1.move_arrow_to_line(5))
		self.wait(2)

		self.play(FadeIn(V_property_2))
		self.wait(2)

		gcd_text = Text(f"= {factor} x gcd({int(a_cur)}, {int(b_cur)})", font_size=20, t2c={f'{a_cur}': PASTEL_ORANGE, f'{b_cur}': PASTEL_YELLOW, f'{factor} x': PASTEL_GREEN}).next_to(step_2_title, DOWN, aligned_edge=LEFT)
		self.play(AddTextLetterByLetter(gcd_text))
		self.wait(1)

		while a_cur%2 == 0:
			a_cur /= 2
			gcd_text_2 = Text(f"= {factor} x gcd({int(a_cur)}, {int(b_cur)})", font_size=20, t2c={f"{factor} x ": PASTEL_GREEN}).next_to(gcd_text, DOWN, aligned_edge=LEFT)
			self.play(FadeIn(gcd_text_2, shift=DOWN))
			gcd_text = gcd_text_2
			self.wait(1)

		self.wait(2)



class BinaryGcdPart2(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)
		T_title = Text("Binary GCD Algorithm", font_size=30)
		a, b = 240, 168
		T_definition = Text(f"gcd({a}, {b})", font_size=20, t2c={f'{a}': PASTEL_ORANGE, f'{b}': PASTEL_YELLOW})
		
		V_text_group = VGroup(T_title, T_definition).arrange(DOWN)

		hb = HintBox(V_text_group, PASTEL_LIME)
		self.play(Create(hb.box))
		self.wait(2)


		# Properties
		def get_property(T_property):
			R_background = SurroundingRectangle(
				T_property,
				buff=0.25,
				fill_color=WHITE, fill_opacity=1,
				stroke_width=0, corner_radius=0.25
			)
			return VGroup(R_background, T_property).scale(0.5)

		t2c_2 = {'a': PASTEL_ORANGE, 'b': PASTEL_GOLD}
		left_shift = -5

		V_property_3 = get_property(
			Text("gcd(a, 2b) = gcd(a, b)", font_size=24, color=BLACK, t2c=t2c_2)
		).move_to(UP*0.5 + LEFT*left_shift)

		V_property_4 = get_property(
			Text("gcd(a, b) = gcd(b, a)", font_size=24, color=BLACK, t2c=t2c_2)
		).move_to(DOWN*1 + LEFT*left_shift)

		V_property_5 = get_property(
			Text("gcd(a, b) = gcd(a, b-a)", font_size=24, color=BLACK, t2c=t2c_2)
		).move_to(DOWN*2.5)


		# Code blocks
		part_2_lines = [
			"-- PART 2: Main loop",
			"WHILE (b != 0):",
			"$$$$* Repeatedly divide b by 2 until it is odd.",
			"$$$$$$gcd(a, 2b) = gcd(a, b)",
			"$$$$IF a > b:",
			"$$$$$$$$* SWAP a and b",
			"$$$$b -= a"
		]

		cb_t2c = {
			"WHILE": PASTEL_BLUE,
			"IF": PASTEL_GREEN,
			"gcd(2a, 2b) = 2 x gcd(a, b)": PASTEL_GOLD,
			"gcd(2a, b) = gcd(a, b)": PASTEL_GOLD,
			"gcd(a, 2b) = gcd(a, b)": PASTEL_GOLD,
			"-- PART 1: Make at least a odd": GREY_C,
			"-- PART 2: Main loop": GREY_C,
			"$": BLACK
		}

		cb_part_2 = CodeBlock(
			part_2_lines,
			font_size=16, 
			pos=DOWN*3 + RIGHT*4.25, 
			stroke_colour=PASTEL_LIME,
			fill_colour=BLACK,
			arrow_colour=PASTEL_LIME,
			t2c = cb_t2c
		)

		self.play(FadeIn(cb_part_2.code_block.scale(0.7)))
		self.wait(2)


		# Part 2
		a_cur, b_cur = 15, 21
		i = 0

		part_2_title = Text(f"Part 2: Main loop - gcd({int(a_cur)}, {int(b_cur)})", color=GRAY_B, font_size=24, t2c={f'{int(a_cur)}': PASTEL_ORANGE, f'{int(b_cur)}': PASTEL_YELLOW}).move_to(UP*2 + LEFT*3)
		gcds = VGroup()
		cb_part_2.arrow.next_to(cb_part_2.line_group[2], LEFT)

		gcd_saved = None

		while int(b_cur) != 0:
			part_2_title_a = Text(f"Part 2: Main loop - gcd({int(a_cur)}, {int(b_cur)})", color=GRAY_B, font_size=24, t2c={f'{int(a_cur)}': PASTEL_ORANGE, f'{int(b_cur)}': PASTEL_YELLOW}).move_to(UP*2 + LEFT*3)
			if i == 0:
				self.play(FadeIn(part_2_title))
			else:
				self.play(Transform(part_2_title, part_2_title_a))
			self.wait(2)

			# Part 2 Step 2
			step_1_title = Text("Step 1: Repeatedly divide b by 2 until it is odd.", font_size=20, t2c={"Step 1": PASTEL_LIME}).move_to(UP*2 + LEFT*4).next_to(part_2_title, DOWN, aligned_edge=LEFT, buff=0.5)
			if i == 0:
				self.play(FadeIn(step_1_title))

			self.play(cb_part_2.move_arrow_to_line(2))
			self.wait(2)

			if i == 0:
				self.play(FadeIn(V_property_3.next_to(step_1_title, RIGHT, buff=0.5)))
				self.wait(2)

			gcd_text = Text(f"gcd({int(a_cur)}, {int(b_cur)})", font_size=20, t2c={f'{int(a_cur)}': PASTEL_ORANGE, f'{int(b_cur)}': PASTEL_YELLOW}).next_to(step_1_title, DOWN, aligned_edge=LEFT)
			self.play(AddTextLetterByLetter(gcd_text))
			gcds.add(gcd_text)
			self.wait(2)

			while b_cur%2 == 0:
				b_cur /= 2

				gcd_text_2 = Text(f"= gcd({int(a_cur)}, {int(b_cur)})", font_size=20).next_to(gcd_text, DOWN, aligned_edge=LEFT)
				self.play(FadeIn(gcd_text_2, shift=DOWN))
				gcds.add(gcd_text_2)

				gcd_text = gcd_text_2
				self.wait(1)			

			self.wait(2)

			# Part 2 Step 2
			step_2_title = Text("Step 2: Swap a and b to make a the smaller input.", font_size=20, t2c={"Step 2": PASTEL_LIME, " a ": PASTEL_ORANGE, " b ": PASTEL_YELLOW}).next_to(gcd_text, DOWN, aligned_edge=LEFT, buff=1.5)
			if i == 0:
				self.play(FadeIn(step_2_title))
			
			self.play(cb_part_2.move_arrow_to_line(4))
			self.wait(2)

			if i == 0:
				self.play(FadeIn(V_property_4.next_to(step_2_title, RIGHT, buff=0.5)))
				self.wait(2)

			if a_cur > b_cur:
				tmp = a_cur
				a_cur = b_cur
				b_cur = tmp

			gcd_text = Text(f"= gcd({int(a_cur)}, {int(b_cur)})", font_size=20, t2c={f'{a_cur}': PASTEL_ORANGE, f'{b_cur}': PASTEL_YELLOW}).move_to(DOWN*1.75 + LEFT*5.1)
			self.play(AddTextLetterByLetter(gcd_text))
			gcds.add(gcd_text)
			self.wait(1)


			# Part 2 Step 3
			step_3_title = Text("Step 3: Subtract a from b.", font_size=20, t2c={"Step 3": PASTEL_LIME, " a ": PASTEL_ORANGE, " b": PASTEL_YELLOW}).next_to(gcd_text, DOWN, aligned_edge=LEFT, buff=0.5)
			if i == 0:
				self.play(FadeIn(step_3_title))
			self.play(cb_part_2.move_arrow_to_line(6))
			self.wait(2)

			if i == 0:
				self.play(FadeIn(V_property_5.next_to(step_3_title, RIGHT, buff=0.5)))
				self.wait(2)

			b_cur -= a_cur

			gcd_text = Text(f"= gcd({int(a_cur)}, {int(b_cur)})", font_size=20, t2c={f'{int(a_cur)}': PASTEL_ORANGE, f'{int(b_cur)}': PASTEL_YELLOW}).move_to(DOWN*3.1 + LEFT*5.1)
			self.play(AddTextLetterByLetter(gcd_text))
			self.wait(1)

			i += 1
			self.play(FadeOut(gcds))
			gcds = VGroup()

			self.wait(1)
			if int(b_cur) != 0:
				self.play(FadeOut(gcd_text))



class BinaryTheory(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)
		T_title = Text("Binary Theory", font_size=30)
		T_definition = Text(f"std::countr_zero", font_size=20, t2c={f'std::': PASTEL_LIME})		
		V_text_group = VGroup(T_title, T_definition).arrange(DOWN)

		hb = HintBox(V_text_group, PASTEL_LIME)
		self.play(Create(hb.box))
		self.wait(2)


		question = Text("The number of trailing zero bits is directly related\nto the highest power of two which divides an integer.", font_size=24, t2c={'zero': PASTEL_LIME}).move_to(UP*2)
		self.play(AddTextLetterByLetter(question))
		self.wait(5)

		bb = BinaryByte(116, colour_scheme=[PASTEL_RED, PASTEL_ORANGE, PASTEL_GOLD, PASTEL_YELLOW, PASTEL_LIME])
		self.play(FadeOut(question))
		self.play(FadeIn(bb.v_binary))


		ascending_arrow = Arrow(start=bb.v_binary[7].get_top(), end=bb.v_binary[0].get_top(), stroke_width=1)
		ascending_text = Text("ascending powers of 2", font_size=16)
		ascending_group = VGroup(ascending_text, ascending_arrow).arrange(DOWN, buff=0.1).next_to(bb.v_binary, UP)
		self.play(GrowFromEdge(ascending_group, RIGHT))
		self.wait(2)


		question = Text("Is 116 divisible by 4 (2^2)?", font_size=24, t2c={'2^2': bb.get_bit(3)[0].color}).move_to(DOWN*1.5)
		self.play(Write(question))
		self.wait(2)


		equation = VGroup(
			MathTex("116 = "),
			bb.get_bit(6)[0].copy(),
			MathTex("+"),
			bb.get_bit(5)[0].copy(),
			MathTex("+"),
			bb.get_bit(4)[0].copy(),
			MathTex("+"),
			bb.get_bit(2)[0].copy()
		).arrange(RIGHT).move_to(DOWN*2)
		self.play(LaggedStart(*[FadeIn(item) for item in equation], lag_ratio=0.2))
		self.wait(2)

		equation_2 = VGroup(
			MathTex("= "),
			bb.get_bit(2)[0].copy(),
			MathTex("("),
			bb.get_bit(4)[0].copy(),
			MathTex("+"),
			bb.get_bit(3)[0].copy(),
			MathTex("+"),
			bb.get_bit(2)[0].copy(),
			MathTex("+"),
			bb.get_bit(0)[0].copy(),
			MathTex(")")
		).arrange(RIGHT).move_to(DOWN*2.5)
		self.play(LaggedStart(*[FadeIn(item) for item in equation_2], lag_ratio=0.2))
		self.wait(2)


		green_check = Text("✓", color=GREEN).move_to(question.get_center())
		self.play(SpinInFromNothing(green_check))
		self.wait(1)
		self.play(FadeOut(green_check), FadeOut(equation_2))
		self.wait(2)


		question_2 = Text("Is 116 divisible by 8 (2^3)?", font_size=24, t2c={'2^3': bb.get_bit(3)[0].color}).move_to(DOWN*1.5)
		self.play(Transform(question, question_2))
		self.wait(2)

		equation_2 = VGroup(
			MathTex("= "),
			bb.get_bit(3)[0].copy(),
			MathTex("("),
			bb.get_bit(3)[0].copy(),
			MathTex("+"),
			bb.get_bit(2)[0].copy(),
			MathTex("+"),
			bb.get_bit(1)[0].copy(),
			MathTex(")"),
			MathTex("+"),
			bb.get_bit(2)[0].copy()
			
		).arrange(RIGHT).move_to(DOWN*2.5)
		self.play(LaggedStart(*[FadeIn(item) for item in equation_2], lag_ratio=0.2))
		self.wait(2)


		red_x = Text("X", color=RED).move_to(question.get_center())
		self.play(SpinInFromNothing(red_x))
		self.wait(1)
		self.play(FadeOut(red_x), FadeOut(equation_2))
		self.wait(2)


		self.play(Circumscribe(bb.get_bit(2), color=bb.get_bit(2)[0].color), run_time=2)
		self.wait(5)
		self.play(FadeOut(question), FadeOut(equation), FadeOut(equation_2), FadeOut(ascending_group), bb.v_binary.animate.shift(LEFT*3))
		self.wait(2)

		bb_2 = BinaryByte(56, colour_scheme=[PASTEL_RED, PASTEL_ORANGE, PASTEL_GOLD, PASTEL_YELLOW, PASTEL_LIME])
		self.play(ReplacementTransform(bb.v_binary, bb_2.v_binary.shift(LEFT*3)))
		self.wait(10)



class BinaryDivide(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)


		def make_shift_table():
			shift_table = VGroup()
			rows = [
				["<<", "Left Shift", "Shifts all bits k steps left."],
				[">>", "Right Shift", "Shifts all bits k steps right."]
			]

			for row in rows:
				r = VGroup()
				for col in row:
					col_text = Text(col, color=(PASTEL_LIME if len(col)==2 else WHITE), font_size=16)
					r.add(col_text)
				shift_table.add(r.arrange(RIGHT, buff=0.5))
			return shift_table.arrange(DOWN).move_to(ORIGIN)


		FZ = 24


		shift_table = make_shift_table()
		self.add(shift_table.shift(DOWN*5))
		self.wait(2)


		binary = BinaryNumber(self, 8, colour_scheme=[PASTEL_RED, PASTEL_ORANGE, PASTEL_GOLD, PASTEL_YELLOW, PASTEL_LIME])
		binary_table = binary.binary_table.scale(0.9).move_to(ORIGIN)
		binary.create_binary_table()


		def show_multiplication(num, k):
			FS = 30

			binary_str = bin(num)
			binary_str_2 = bin(int(num*(2**k)))
			mult = "2^{" + f"{k}" + "}"

			expand, expand_2 = "", ""
			power = len(binary_str)-3
			for c in range(2, len(binary_str)):
				if binary_str[c] == '1':
					expand += "2^{" + f"{power}" + "} + "
					expand_2 += "2^{" + f"{power+k}" + "} + "

				power -= 1
			expand = expand[0:-3]
			expand_2 = expand_2[0:-3]


			num_text = MathTex(f"{num}", font_size=FS).move_to(DOWN*2)
			self.play(Write(num_text))

			num_text_bin = MathTex(f"{num}", "=", f"{expand}", font_size=FS).move_to(DOWN*2)
			self.play(TransformMatchingTex(num_text, num_text_bin))

			
			num_text_2 = MathTex(f"{num}", "=", f"{expand}", 
				"=", f"{binary_str}", font_size=FS).move_to(DOWN*2)
			self.play(TransformMatchingTex(num_text_bin, num_text_2))
			self.wait(2)


			num_text_3 = MathTex(f"{mult} \\times", f"{num}", 
				"=", f"{mult}", "(", f"{expand}", ")", 
				"=", f"{mult} \\times", f"{binary_str}", font_size=FS).move_to(DOWN*2)
			self.play(TransformMatchingTex(num_text_2, num_text_3))
			self.wait(2)

			
			num_text_4 = MathTex("=", f"{expand_2}", font_size=FS).move_to(DOWN*3)
			self.play(Write(num_text_4))
			self.wait(2)


			# Shift
			if k < 0:
				binary.shift("right", -1*k)
			else:
				binary.shift("left", k)
			self.wait(2)


			num_text_5 = MathTex("=", f"{expand_2}", "=", f"{binary_str_2}", font_size=FS).move_to(DOWN*3)
			self.play(TransformMatchingTex(num_text_4, num_text_5))
			self.wait(2)


			num_text_6 = MathTex("=", f"{expand_2}", 
				"=", f"{binary_str_2}", 
				"=", f"{int(2**k * num)}", font_size=FS).move_to(DOWN*3)
			self.play(TransformMatchingTex(num_text_5, num_text_6))
			self.wait(2)


			self.play(FadeOut(num_text_3), FadeOut(num_text_6))


		num = 13


		binary.add_num_to_table(num, pace="fast")
		show_multiplication(num, 3)
		binary.remove_num_from_table()


		num = 104
		binary.add_num_to_table(num, pace="fast")
		show_multiplication(num, -3)
		binary.remove_num_from_table()



class Thumbnail(Scene):
	def construct(self):
		Text.set_default(font=MONOSPACE_FONT)

		title_text = Text("Greatest Common Divisor").shift(UP*3)
		self.add(title_text)

		question_text = Text("Can we find the GCD faster than Euclid?", 
			font_size=24,
			t2c={"GCD": PASTEL_ORANGE, "Euclid": PASTEL_YELLOW}
		).shift(UP*2)
		self.add(question_text)

		a, b = 36, 21
		start_point = LEFT*6
		line_scale = 0.3
		a_shift, b_shift = UP*0, DOWN*2

		def get_end_point(start_point, x):
			return start_point + RIGHT*x*line_scale

		L_a = Line(
			start=start_point, end=get_end_point(start_point, a),
			stroke_width=10,
			color=WHITE
		).shift(a_shift)

		L_b = Line(
			start=start_point, end=get_end_point(start_point, b),
			stroke_width=10,
			color=WHITE
		).shift(b_shift)

		self.add(L_a)
		self.add(L_b)

		ruler = Ruler(scale=0.3).get_ruler().move_to(LEFT*(6-1.5*0.3)+DOWN*0.5)
		self.add(ruler)

		def measure_stick_with_rulers(start_ruler, stick_length, from_start=False):
			prev_ruler = start_ruler
			smol_rulers = VGroup(start_ruler)
			for i in range(1, stick_length//3):
				new_ruler = Ruler(scale=0.3).get_ruler().next_to(prev_ruler, RIGHT, buff=0)
				prev_ruler = new_ruler
				smol_rulers.add(new_ruler)
			for i in range(1 if not from_start else 0, len(smol_rulers)):
				self.add(smol_rulers[i])

			return smol_rulers

		a_rulers = measure_stick_with_rulers(ruler, a)

		smol_ruler_2 = Ruler(scale=0.3).get_ruler().move_to(LEFT*(6-1.5*0.3)+DOWN*2.5)
		self.add(smol_ruler_2)
		b_rulers = measure_stick_with_rulers(smol_ruler_2, b)

		ruler_big = b_rulers[-1].copy()
		self.add(ruler_big.scale(1.2).move_to(DOWN*2.5 + RIGHT*2))
		equals_gcd = Text(f"= GCD({a}, {b})", font_size=24, t2c={f'{a}': PASTEL_ORANGE, f'{b}': PASTEL_YELLOW}).next_to(ruler_big.get_right())
		self.add(equals_gcd)



		colours = [PASTEL_YELLOW, PASTEL_GOLD, PASTEL_ORANGE, PASTEL_RED]
		i_colour = 0
		cur_scale = 0.75
		a_lines, b_lines = VGroup(), VGroup()

		a_rem, b_rem = a, b
		a_start, b_start = LEFT*6, LEFT*6


		# So we can retrace our steps with the rulers
		retrace = []
		retrace_group = VGroup()


		def create_brace(start, x, shift):
			rem_brace = BraceBetweenPoints(
				start, get_end_point(start, x), direction=DOWN
			)
			rem_label = Text(f"{x}", font_size=24).next_to(rem_brace, DOWN)
			return VGroup(rem_brace, rem_label).shift(shift)

		a_brace = create_brace(a_start, a, DOWN)
		b_brace = create_brace(b_start, b, DOWN*2)


		def subtract_lines(brace, brace_shift, brace_rem, i_colour, line_start, line_rem, line_shift):
			line = Line(
				start=line_start, end=get_end_point(line_start, line_rem),
				stroke_width=20, stroke_opacity=0.5,
				color=colours[i_colour]
			).shift(line_shift)
			line_label = Text(f"{line_rem}", font_size=24*cur_scale, color=colours[i_colour]).next_to(line, UP, buff=1*cur_scale)

			self.add(line, line_label)

			line_start += (RIGHT*line_rem*line_scale)
			brace_rem -= line_rem

			new_brace = create_brace(line_start, brace_rem, brace_shift)
			brace = new_brace

			return line_start, brace, brace_rem, line_rem


		while a_rem > 0 and b_rem > 0:
			while a_rem > 0 and b_rem > 0 and b_rem <= a_rem:

				retrace.append(['a', b_rem])
				if len(retrace_group) == 0:
					retrace_text = Text(f"A: {a_rem} - {b_rem} = {a_rem-b_rem}", font_size=20).move_to(RIGHT*4 + DOWN*1.5)					
				else:
					retrace_text = Text(f"A: {a_rem} - {b_rem} = {a_rem-b_rem}", font_size=20).next_to(retrace_group[-1], DOWN, buff=0.15, aligned_edge=LEFT)

				retrace_group.add(retrace_text)
				a_start, a_brace, a_rem, b_rem = subtract_lines(a_brace, DOWN*0.75, a_rem, i_colour, a_start, b_rem, a_shift)

			i_colour += 1
			cur_scale -= 0.1

			while a_rem > 0 and b_rem > 0 and a_rem <= b_rem:

				retrace.append(['b', a_rem])
				retrace_text = Text(f"B: {b_rem} - {a_rem} = {b_rem-a_rem}", font_size=20).next_to(retrace_group[-1], DOWN, buff=0.15, aligned_edge=LEFT)

				retrace_group.add(retrace_text)
				b_start, b_brace, b_rem, a_rem = subtract_lines(b_brace, DOWN*2.5, b_rem, i_colour, b_start, a_rem, b_shift)

			i_colour += 1
			cur_scale -= 0.1


		gcd_answer = Text(f"gcd({a}, {b}) = 3", font_size=24, t2c={f'{a}': PASTEL_ORANGE, f'{b}': PASTEL_YELLOW}).next_to(DOWN*3 + LEFT*4)
		self.add(a_brace)


