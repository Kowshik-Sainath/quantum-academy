"""Manim animations for Lesson 1.4: Supporting Math for Quantum Computing."""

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
    Dot,
    FadeIn,
    GrowArrow,
    RoundedRectangle,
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
    PURPLE,
    RED,
    TEAL,
    TEXT_WHITE,
    apply_theme,
    make_text,
    make_title,
    swap_caption,
)


class ReversibleVsIrreversible(Scene):
    """Compare information-losing AND gate vs reversible CNOT gate."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Irreversible Classical Gates vs. Reversible Quantum Gates")
        self.play(FadeIn(title, run_time=0.7))

        # Top: Classical AND
        and_box = RoundedRectangle(width=2.1, height=1.1, corner_radius=0.15, color=RED).shift(UP * 1.15)
        and_lbl = make_text("AND Gate", size=22, color=RED, weight="BOLD").move_to(and_box)
        in_left = VGroup(
            make_text("0, 0", size=20, color=TEXT_WHITE),
            make_text("0, 1", size=20, color=TEXT_WHITE),
            make_text("1, 0", size=20, color=TEXT_WHITE),
        ).arrange(DOWN, buff=0.14).next_to(and_box, LEFT, buff=1.2)
        out_right = make_text("0  (Cannot tell which input!)", size=21, color=RED).next_to(and_box, RIGHT, buff=0.9)
        arrows_and = VGroup(*[Arrow(m.get_right(), and_box.get_left(), buff=0.1, color=RED, stroke_width=3) for m in in_left])
        arrow_out = Arrow(and_box.get_right(), out_right.get_left(), buff=0.1, color=RED, stroke_width=4)

        cap = swap_caption(self, None, "Classical AND collapses three different inputs to 0: information is erased.")
        self.play(Create(and_box), FadeIn(and_lbl, in_left, out_right), *[GrowArrow(a) for a in arrows_and], GrowArrow(arrow_out), run_time=1.5)
        self.wait(1.3)

        # Bottom: Quantum CNOT
        cnot_box = RoundedRectangle(width=2.2, height=1.35, corner_radius=0.15, color=TEAL).shift(DOWN * 1.15)
        cnot_lbl = make_text("CNOT Gate", size=22, color=TEAL, weight="BOLD").move_to(cnot_box)
        c_in = VGroup(
            make_text("00", size=20, color=BLUE),
            make_text("01", size=20, color=BLUE),
            make_text("10", size=20, color=PURPLE),
            make_text("11", size=20, color=PURPLE),
        ).arrange(DOWN, buff=0.1).next_to(cnot_box, LEFT, buff=1.2)
        c_out = VGroup(
            make_text("00", size=20, color=BLUE),
            make_text("01", size=20, color=BLUE),
            make_text("11", size=20, color=PURPLE),
            make_text("10", size=20, color=PURPLE),
        ).arrange(DOWN, buff=0.1).next_to(cnot_box, RIGHT, buff=1.2)

        c_in_arrows = VGroup(*[Arrow(m.get_right(), cnot_box.get_left(), buff=0.12, color=TEAL, stroke_width=3) for m in c_in])
        c_out_arrows = VGroup(*[Arrow(cnot_box.get_right(), m.get_left(), buff=0.12, color=TEAL, stroke_width=3) for m in c_out])

        cap = swap_caption(self, cap, "Quantum gates like CNOT are 1-to-1 permutations: applying CNOT again recovers the input!")
        self.play(Create(cnot_box), FadeIn(cnot_lbl, c_in, c_out), *[GrowArrow(a) for a in c_in_arrows], *[GrowArrow(a) for a in c_out_arrows], run_time=1.4)
        self.wait(2.5)


class GradientDescentLandscape(Scene):
    """Ball rolling down a cost surface with parameter theta updating."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Gradient Descent: Tuning a Parameter θ")
        self.play(FadeIn(title, run_time=0.7))

        axes = Axes(
            x_range=[-2.0, 2.5, 0.5],
            y_range=[0.0, 5.5, 1.0],
            x_length=7.4,
            y_length=3.9,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
        ).shift(DOWN * 0.25)

        def cost(t: float) -> float:
            return float((t - 0.9) ** 2 + 0.4 + 0.25 * np.sin(3.0 * t))

        curve = axes.plot(cost, x_range=[-1.15, 2.2], color=BLUE, stroke_width=4)
        x_lbl = make_text("Parameter θ", size=20, color=AXIS_COLOR).next_to(axes.x_axis, DOWN, buff=0.15)
        y_lbl = make_text("Cost C(θ)", size=20, color=AXIS_COLOR).next_to(axes.y_axis, LEFT, buff=0.15)

        self.play(Create(axes), Create(curve), FadeIn(x_lbl, y_lbl), run_time=1.3)

        theta = ValueTracker(-1.1)
        ball = always_redraw(
            lambda: Dot(axes.c2p(theta.get_value(), cost(theta.get_value())), color=GOLD, radius=0.13)
        )
        readout = always_redraw(
            lambda: make_text(
                f"θ = {theta.get_value():+.2f}   |   Cost C(θ) = {cost(theta.get_value()):.2f}",
                size=23,
                color=GOLD,
                weight="BOLD",
            ).to_edge(RIGHT, buff=0.8).shift(UP * 1.75)
        )

        self.add(ball, readout)
        cap = swap_caption(self, None, "Start at initial parameter θ = -1.10 and measure the local slope dC/dθ.")
        self.wait(1.0)

        cap = swap_caption(self, cap, "Each update θ ← θ - η(dC/dθ) rolls downhill toward the lowest cost!")
        for target in [-0.65, -0.1, 0.4, 0.72]:
            self.play(theta.animate.set_value(target), run_time=1.1, rate_func=smooth)

        min_lbl = make_text("Minimum found!", size=22, color=TEAL, weight="BOLD").move_to(
            axes.c2p(1.25, cost(0.72)) + UP * 0.65
        )
        self.play(FadeIn(min_lbl), run_time=0.8)
        self.wait(2.5)
