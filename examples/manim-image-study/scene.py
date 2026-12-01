from pathlib import Path

from manim import DOWN, LEFT, RIGHT, UP, Create, FadeIn, ImageMobject, Line, Scene, Text, VGroup


class ProductImageStudy(Scene):
    def construct(self):
        self.camera.background_color = "#101827"
        artwork_path = Path(__file__).parent / "input" / "Magic-Hour-source.png"
        artwork = ImageMobject(str(artwork_path)).set_height(4.65)
        artwork.move_to(LEFT * 3.58)

        title = Text("Study the silhouette", font_size=38, color="#F5F8FF")
        detail = Text("A bright backdrop separates\nthe bottle from the desert.", font_size=24, color="#CED9ED")
        note = VGroup(title, detail).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        note.move_to(RIGHT * 2.8 + UP * 0.32)

        accent = Line(LEFT * 0.55, RIGHT * 0.55, color="#8FC9F8", stroke_width=4)
        accent.next_to(note, DOWN, aligned_edge=LEFT, buff=0.45)

        self.play(FadeIn(artwork, shift=RIGHT * 0.2), run_time=0.8)
        self.play(FadeIn(title, shift=UP * 0.1), run_time=0.5)
        self.play(FadeIn(detail), Create(accent), run_time=0.8)
        self.wait(1.4)
