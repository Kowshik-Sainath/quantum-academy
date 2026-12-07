"""Manim animations for Lesson 1.3: Probability and the Born Rule."""

from __future__ import annotations

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arrow,
    Create,
    DashedLine,
    FadeIn,
    FadeOut,
    GrowArrow,
    Line,
    NumberPlane,
    Rectangle,
    Scene,
    ValueTracker,
    VGroup,
    always_redraw,
    smooth,
)

from animations.theme import (
    AXIS_COLOR,
    BLUE,
    GOLD,
    GRID_COLOR,
    PURPLE,
    TEAL,
    TEXT_WHITE,
    apply_theme,
    make_text,
    make_title,
    swap_caption,
)


class BornRuleBars(Scene):
    """Amplitude arrows to squared-magnitude probability bars summing to 1."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("The Born Rule: Amplitudes → Probabilities")
        self.play(FadeIn(title, run_time=0.7))

        plane = NumberPlane(
            x_range=(-1.2, 1.2, 0.5),
            y_range=(-1.2, 1.2, 0.5),
            x_length=4.0,
            y_length=4.0,
            background_line_style={"stroke_color": GRID_COLOR, "stroke_width": 1.1},
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
        ).shift(LEFT * 3.1 + DOWN * 0.2)
        o = plane.c2p(0, 0)
        a_alpha = Arrow(o, plane.c2p(0.8, 0), buff=0, color=BLUE, stroke_width=5)
        a_beta = Arrow(o, plane.c2p(0, 0.6), buff=0, color=TEAL, stroke_width=5)
        la = make_text("α = 0.8", size=21, color=BLUE).next_to(plane.c2p(0.8, 0), DOWN, buff=0.14)
        lb = make_text("β = 0.6i", size=21, color=TEAL).next_to(plane.c2p(0, 0.6), RIGHT, buff=0.14)

        cap = swap_caption(self, None, "Start with complex amplitudes α = 0.8 and β = 0.6i.")
        self.play(Create(plane), GrowArrow(a_alpha), GrowArrow(a_beta), FadeIn(la, lb), run_time=1.4)
        self.wait(1.0)

        base_y = -1.6
        max_h = 3.1
        baseline = Line(RIGHT * 0.4 + UP * base_y, RIGHT * 5.2 + UP * base_y, color=AXIS_COLOR, stroke_width=2.5)
        b0 = Rectangle(width=1.2, height=max_h * 0.64, color=BLUE, fill_color=BLUE, fill_opacity=0.85)
        b0.move_to(RIGHT * 1.7 + UP * (base_y + (max_h * 0.64) / 2))
        b1 = Rectangle(width=1.2, height=max_h * 0.36, color=TEAL, fill_color=TEAL, fill_opacity=0.85)
        b1.move_to(RIGHT * 3.9 + UP * (base_y + (max_h * 0.36) / 2))

        x_lbls = VGroup(
            make_text("P(0) = |α|²", size=20, color=TEXT_WHITE).next_to(b0, DOWN, buff=0.16),
            make_text("P(1) = |β|²", size=20, color=TEXT_WHITE).next_to(b1, DOWN, buff=0.16),
        )
        p_lbls = VGroup(
            make_text("64%", size=23, color=BLUE, weight="BOLD").next_to(b0, UP, buff=0.14),
            make_text("36%", size=23, color=TEAL, weight="BOLD").next_to(b1, UP, buff=0.14),
        )
        sum_lbl = make_text("|α|² + |β|² = 0.64 + 0.36 = 1.00", size=22, color=GOLD, weight="BOLD").move_to(
            RIGHT * 2.8 + UP * 1.45
        )

        cap = swap_caption(self, cap, "Square each arrow's length to get Born probabilities that sum to 100%.")
        self.play(Create(baseline), FadeIn(b0, b1, x_lbls, p_lbls, sum_lbl), run_time=1.6)
        self.wait(2.5)


class ManyShotsConverge(Scene):
    """Histogram of repeated shots converging toward theoretical Born probabilities."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Repeated Shots Converge (Law of Large Numbers)")
        self.play(FadeIn(title, run_time=0.7))

        base_y = -1.65
        max_h = 3.3
        baseline = Line(LEFT * 3.6 + UP * base_y, RIGHT * 1.6 + UP * base_y, color=AXIS_COLOR, stroke_width=2.5)
        y75 = base_y + max_h * 0.75
        y25 = base_y + max_h * 0.25
        t75 = DashedLine(LEFT * 3.6 + UP * y75, RIGHT * 1.6 + UP * y75, color=GOLD, stroke_width=2.5)
        t25 = DashedLine(LEFT * 3.6 + UP * y25, RIGHT * 1.6 + UP * y25, color=PURPLE, stroke_width=2.5)

        tl = make_text("Theory: P(0) = 75% (gold), P(1) = 25% (purple)", size=20, color=TEXT_WHITE)
        tl.to_edge(LEFT, buff=0.6).shift(UP * 1.9)

        p0 = ValueTracker(0.60)
        p1 = ValueTracker(0.40)

        bar0 = always_redraw(
            lambda: Rectangle(width=1.2, height=max(0.05, max_h * p0.get_value()), color=BLUE, fill_color=BLUE, fill_opacity=0.85)
            .move_to(LEFT * 2.1 + UP * (base_y + max(0.05, max_h * p0.get_value()) / 2))
        )
        bar1 = always_redraw(
            lambda: Rectangle(width=1.2, height=max(0.05, max_h * p1.get_value()), color=TEAL, fill_color=TEAL, fill_opacity=0.85)
            .move_to(RIGHT * 0.1 + UP * (base_y + max(0.05, max_h * p1.get_value()) / 2))
        )
        lbl_x0 = make_text("Measured 0", size=20, color=TEXT_WHITE).move_to(LEFT * 2.1 + UP * (base_y - 0.3))
        lbl_x1 = make_text("Measured 1", size=20, color=TEXT_WHITE).move_to(RIGHT * 0.1 + UP * (base_y - 0.3))

        shot_lbl = make_text("Shots: 10\n60% vs 40%", size=24, color=GOLD, weight="BOLD").move_to(RIGHT * 3.6 + UP * 0.2)

        self.play(Create(baseline), Create(t75), Create(t25), FadeIn(tl, lbl_x0, lbl_x1, shot_lbl), run_time=1.3)
        self.add(bar0, bar1)
        cap = swap_caption(self, None, "With only 10 shots, random fluctuations pull frequencies away from theory.")
        self.wait(1.2)

        stages = [
            (50, 0.70, 0.30, "With 50 shots, the bars begin settling near the dashed targets."),
            (250, 0.73, 0.27, "At 250 shots, sampling noise shrinks noticeably."),
            (2000, 0.75, 0.25, "At 2,000 shots, observed frequencies lock onto Born probabilities!"),
        ]
        for shots, v0, v1, text in stages:
            cap = swap_caption(self, cap, text)
            new_lbl = make_text(f"Shots: {shots}\n{v0 * 100:.0f}% vs {v1 * 100:.0f}%", size=24, color=GOLD, weight="BOLD").move_to(shot_lbl)
            self.play(
                p0.animate.set_value(v0),
                p1.animate.set_value(v1),
                FadeOut(shot_lbl, run_time=0.25),
                FadeIn(new_lbl, run_time=0.4),
                run_time=1.4,
                rate_func=smooth,
            )
            shot_lbl = new_lbl
            self.wait(0.8)

        self.wait(2.2)
