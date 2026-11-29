from manim import *


def fade_out_scene(scene):
	scene.play(
		*[FadeOut(mob)for mob in scene.mobjects]
	)