"""3Blue1Brown-style Manim animations for Lesson 1.4: Reversibility & Gradient Descent."""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arrow,
    Axes,
    Circle,
    Create,
    Dot,
    FadeIn,
    FadeOut,
    GrowArrow,
    Line,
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


class ReversibleVsIrreversible(Scene):
    """Compare information-losing AND gate vs unitary reversible quantum oracle U_f / CNOT."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Irreversible Classical AND vs. Reversible Quantum Gates")
        self.play(FadeIn(title, run_time=0.7))

        # Top: Irreversible AND
        and_box = RoundedRectangle(width=2.1, height=1.1, corner_radius=0.15, color=RED).shift(UP * 1.2)
        and_lbl = make_text("AND", size=24, color=RED).move_to(and_box)
        in_left = VGroup(
            make_text("0, 0", size=20, color=TEXT_WHITE),
            make_text("0, 1", size=20, color=TEXT_WHITE),
            make_text("1, 0", size=20, color=TEXT_WHITE),
        ).arrange(DOWN, buff=0.14).next_to(and_box, LEFT, buff=1.3)
        out_right = make_text("0  (3 inputs merged!)", size=21, color=RED).next_to(and_box, RIGHT, buff=0.9)
        arrows_and = VGroup(*[Arrow(m.get_right(), and_box.get_left(), buff=0.1, color=RED, stroke_width=3) for m in in_left])
        arrow_out = Arrow(and_box.get_right(), out_right.get_left(), buff=0.1, color=RED, stroke_width=4)

        cap = swap_caption(self, None, "Classical AND erases history: seeing output 0 cannot tell you which input arrived.")
        self.play(Create(and_box), FadeIn(and_lbl, in_left, out_right), *[GrowArrow(a) for a in arrows_and], GrowArrow(arrow_out), run_time=1.5)
        self.wait(1.2)

        # Bottom: Reversible Quantum Oracle / CNOT
        cnot_box = RoundedRectangle(width=2.8, height=1.45, corner_radius=0.15, color=TEAL).shift(DOWN * 1.15)
        cnot_lbl = make_text("U_f : |x⟩|y⟩ → |x⟩|y⊕f(x)⟩\n(e.g. CNOT)", size=18, color=TEAL).move_to(cnot_box)
        c_in = VGroup(
            make_text("00", size=20, color=BLUE),
            make_text("01", size=20, color=BLUE),
            make_text("10", size=20, color=PURPLE),
            make_text("11", size=20, color=PURPLE),
        ).arrange(DOWN, buff=0.1).next_to(cnot_box, LEFT, buff=1.1)
        c_out = VGroup(
            make_text("00", size=20, color=BLUE),
            make_text("01", size=20, color=BLUE),
            make_text("11", size=20, color=PURPLE),
            make_text("10", size=20, color=PURPLE),
        ).arrange(DOWN, buff=0.1).next_to(cnot_box, RIGHT, buff=1.1)
        c_in_arr = VGroup(*[Arrow(m.get_right(), cnot_box.get_left(), buff=0.12, color=TEAL, stroke_width=3) for m in c_in])
        c_out_arr = VGroup(*[Arrow(cnot_box.get_right(), m.get_left(), buff=0.12, color=TEAL, stroke_width=3) for m in c_out])

        cap = swap_caption(self, cap, "Unitary gates preserve every input distinctly (1-to-1), so U† always recovers the input.")
        self.play(Create(cnot_box), FadeIn(cnot_lbl, c_in, c_out), *[GrowArrow(a) for a in c_in_arr], *[GrowArrow(a) for a in c_out_arr], run_time=1.6)
        self.wait(2.5)


class GradientDescentLandscape(Scene):
    """Synchronized 2-panel gradient descent on C(theta) = <psi(theta)|Z|psi(theta)> = cos(theta)."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Variational Gradient Descent: Minimizing ⟨ψ(θ)|Z|ψ(θ)⟩")
        self.play(FadeIn(title, run_time=0.7))

        # Left: Cost landscape C(theta) = cos(theta)
        axes = Axes(
            x_range=[0.0, np.pi * 1.15, np.pi / 4],
            y_range=[-1.3, 1.3, 0.5],
            x_length=5.6,
            y_length=3.5,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
        ).shift(LEFT * 2.5 + DOWN * 0.25)
        curve = axes.plot(np.cos, x_range=[0.05, np.pi * 1.1], color=BLUE, stroke_width=4)
        ax_lbl = make_text("Cost C(θ) = cos(θ)", size=20, color=BLUE).next_to(axes, UP, buff=0.14)
        x_lbl = make_text("Parameter θ (0 → π)", size=18, color=TEXT_MUTED).next_to(axes, DOWN, buff=0.16)

        # Right: Synchronized qubit state |psi(theta)> = cos(theta/2)|0> + sin(theta/2)|1>
        r_center = RIGHT * 3.8 + DOWN * 0.2
        r_circle = Circle(radius=1.55, color=GRID_COLOR, stroke_width=2.5).move_to(r_center)
        lbl_0 = make_text("|0⟩ (C = +1)", size=18, color=TEAL).next_to(r_circle, UP, buff=0.14)
        lbl_1 = make_text("|1⟩ (C = -1)", size=18, color=PURPLE).next_to(r_circle, DOWN, buff=0.14)

        self.play(Create(axes), Create(curve), Create(r_circle), FadeIn(ax_lbl, x_lbl, lbl_0, lbl_1), run_time=1.3)

        theta = ValueTracker(0.5)
        ball = always_redraw(lambda: Dot(axes.c2p(theta.get_value(), np.cos(theta.get_value())), color=GOLD, radius=0.12))
        tangent = always_redraw(
            lambda: Line(
                axes.c2p(theta.get_value() - 0.35, np.cos(theta.get_value()) + 0.35 * np.sin(theta.get_value())),
                axes.c2p(theta.get_value() + 0.35, np.cos(theta.get_value()) - 0.35 * np.sin(theta.get_value())),
                color=RED,
                stroke_width=3,
            )
        )
        state_arrow = always_redraw(
            lambda: Arrow(
                r_center,
                r_center + RIGHT * 1.55 * np.sin(theta.get_value()) + UP * 1.55 * np.cos(theta.get_value()),
                buff=0,
                color=GOLD,
                stroke_width=5,
            )
        )
        readout = always_redraw(
            lambda: make_text(
                f"θ = {theta.get_value():.2f}   |   ⟨Z⟩ = {np.cos(theta.get_value()):+.2f}",
                size=21,
                color=GOLD,
            ).to_edge(RIGHT, buff=0.5).shift(UP * 1.95)
        )

        self.add(ball, tangent, state_arrow, readout)
        cap = swap_caption(self, None, "Start at θ = 0.50: the red tangent slope dC/dθ < 0 tells the optimizer to increase θ.")
        self.wait(1.2)

        cap = swap_caption(self, cap, "Gradient steps θ ← θ - η(dC/dθ) roll the cost downhill while rotating |ψ(θ)⟩ toward |1⟩.")
        for nxt in [1.15, 1.95, 2.65, np.pi]:
            self.play(theta.animate.set_value(nxt), run_time=1.15, rate_func=smooth)

        min_lbl = make_text("Minimum: θ = π, |ψ⟩ = |1⟩", size=20, color=TEAL).next_to(axes.c2p(np.pi, -1.0), UP, buff=0.55).shift(RIGHT * 0.15)
        self.play(FadeIn(min_lbl), run_time=0.8)
        self.wait(2.4)
