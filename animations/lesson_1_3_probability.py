"""3Blue1Brown-style Manim animations for Lesson 1.3: Probability and the Born Rule."""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arrow,
    Axes,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    GrowArrow,
    Line,
    NumberPlane,
    Rectangle,
    Scene,
    Square,
    Transform,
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
    RED,
    TEAL,
    TEXT_MUTED,
    TEXT_WHITE,
    apply_theme,
    make_text,
    make_title,
    swap_caption,
)


class BornRuleBars(Scene):
    """Visualize amplitude lengths turning into literal geometric squares that sum to 1."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("The Born Rule: Squaring Amplitudes Into Probabilities")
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
        p_a = plane.c2p(0.8, 0)
        p_b = plane.c2p(0, 0.6)

        a_alpha = Arrow(o, p_a, buff=0, color=BLUE, stroke_width=5)
        a_beta = Arrow(o, p_b, buff=0, color=TEAL, stroke_width=5)
        la = make_text("α = 0.8", size=20, color=BLUE).next_to(p_a, DOWN, buff=0.14)
        lb = make_text("β = 0.6i", size=20, color=TEAL).next_to(p_b, RIGHT, buff=0.14)

        cap = swap_caption(self, None, "Start with complex amplitudes α = 0.8 and β = 0.6i.")
        self.play(Create(plane), GrowArrow(a_alpha), GrowArrow(a_beta), FadeIn(la, lb), run_time=1.4)

        # Geometric squares attached to each amplitude length
        sq_a = Square(side_length=abs(p_a[0] - o[0]), color=BLUE, fill_color=BLUE, fill_opacity=0.25, stroke_width=2.5)
        sq_a.next_to(a_alpha, UP, buff=0)
        sq_b = Square(side_length=abs(p_b[1] - o[1]), color=TEAL, fill_color=TEAL, fill_opacity=0.25, stroke_width=2.5)
        sq_b.next_to(a_beta, LEFT, buff=0)

        cap = swap_caption(self, cap, "Born rule squares each length: area |α|² = 0.64 and area |β|² = 0.36.")
        self.play(FadeIn(sq_a, sq_b), run_time=1.3)
        self.wait(1.0)

        base_y = -1.65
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
            make_text("64%", size=23, color=BLUE).next_to(b0, UP, buff=0.14),
            make_text("36%", size=23, color=TEAL).next_to(b1, UP, buff=0.14),
        )
        sum_lbl = make_text("|α|² + |β|² = 0.64 + 0.36 = 1.00", size=22, color=GOLD).move_to(RIGHT * 2.8 + UP * 1.45)

        cap = swap_caption(self, cap, "Together the squared amplitudes always sum to 100% total probability.")
        self.play(Create(baseline), Transform(sq_a.copy(), b0), Transform(sq_b.copy(), b1), FadeIn(x_lbls, p_lbls, sum_lbl), run_time=1.7)
        self.wait(2.4)


class ManyShotsConverge(Scene):
    """Two-panel shot convergence: histogram bars + 1/sqrt(N) error decay curve."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Shot Convergence & The 1/√N Error Law")
        self.play(FadeIn(title, run_time=0.7))

        # Left: histogram for P(0)=0.20, P(1)=0.80
        base_y = -1.65
        max_h = 3.2
        baseline = Line(LEFT * 5.6 + UP * base_y, LEFT * 1.2 + UP * base_y, color=AXIS_COLOR, stroke_width=2.5)
        t0 = DashedLine(LEFT * 5.6 + UP * (base_y + max_h * 0.2), LEFT * 1.2 + UP * (base_y + max_h * 0.2), color=GOLD, stroke_width=2)
        t1 = DashedLine(LEFT * 5.6 + UP * (base_y + max_h * 0.8), LEFT * 1.2 + UP * (base_y + max_h * 0.8), color=PURPLE, stroke_width=2)

        p0 = ValueTracker(0.32)
        p1 = ValueTracker(0.68)
        bar0 = always_redraw(
            lambda: Rectangle(width=1.0, height=max(0.05, max_h * p0.get_value()), color=BLUE, fill_color=BLUE, fill_opacity=0.85)
            .move_to(LEFT * 4.4 + UP * (base_y + max(0.05, max_h * p0.get_value()) / 2))
        )
        bar1 = always_redraw(
            lambda: Rectangle(width=1.0, height=max(0.05, max_h * p1.get_value()), color=TEAL, fill_color=TEAL, fill_opacity=0.85)
            .move_to(LEFT * 2.4 + UP * (base_y + max(0.05, max_h * p1.get_value()) / 2))
        )
        lx0 = make_text("|0⟩ (20%)", size=18, color=TEXT_WHITE).move_to(LEFT * 4.4 + UP * (base_y - 0.3))
        lx1 = make_text("|1⟩ (80%)", size=18, color=TEXT_WHITE).move_to(LEFT * 2.4 + UP * (base_y - 0.3))

        # Right: 1/sqrt(N) error plot
        err_axes = Axes(
            x_range=[0, 4.2, 1],
            y_range=[0, 0.16, 0.05],
            x_length=5.0,
            y_length=3.1,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
        ).shift(RIGHT * 2.8 + DOWN * 0.25)
        err_curve = err_axes.plot(lambda x: 0.14 / np.sqrt(10 ** (x * 0.9)), x_range=[0.2, 4.0], color=GOLD, stroke_width=3.5)
        ex_lbl = make_text("Error ε ∝ 1/√N (4× shots = ½ error)", size=19, color=GOLD).next_to(err_axes, UP, buff=0.16)
        ex_x = make_text("Shots: 10 → 100 → 1k → 10k", size=18, color=TEXT_MUTED).next_to(err_axes, DOWN, buff=0.16)

        shot_lbl = make_text("N = 20 shots  |  est <Z> = -0.36", size=21, color=TEXT_WHITE).to_edge(LEFT, buff=0.6).shift(UP * 1.9)

        self.play(
            Create(baseline), Create(t0), Create(t1), Create(err_axes), Create(err_curve),
            FadeIn(lx0, lx1, ex_lbl, ex_x, shot_lbl), run_time=1.4
        )
        self.add(bar0, bar1)

        stages = [
            (100, 0.25, 0.75, -0.50, 1.3, "At 100 shots, sampling fluctuations still shift <Z> away from -0.60."),
            (1000, 0.21, 0.79, -0.58, 2.5, "At 1,000 shots, error drops by ~3×."),
            (10000, 0.20, 0.80, -0.60, 3.8, "At 10,000 shots, frequencies lock cleanly onto Born probabilities!"),
        ]
        dot_prev = Dot(err_axes.c2p(0.4, 0.12), color=RED, radius=0.09)
        self.add(dot_prev)

        cap = swap_caption(self, None, "With few shots, statistical shot noise perturbs observed outcome frequencies.")
        self.wait(1.0)
        for shots, v0, v1, exp_z, x_pt, msg in stages:
            cap = swap_caption(self, cap, msg)
            new_lbl = make_text(f"N = {shots:,} shots  |  est <Z> = {exp_z:+.2f}", size=21, color=TEXT_WHITE).move_to(shot_lbl)
            new_dot = Dot(err_axes.c2p(x_pt, max(0.01, abs(v0 - 0.20))), color=TEAL, radius=0.09)
            self.play(
                p0.animate.set_value(v0),
                p1.animate.set_value(v1),
                FadeOut(shot_lbl, run_time=0.2),
                FadeIn(new_lbl, new_dot, run_time=0.4),
                run_time=1.4,
                rate_func=smooth,
            )
            shot_lbl = new_lbl
            self.wait(0.8)

        self.wait(2.2)
