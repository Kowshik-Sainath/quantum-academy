"""Manim animations for Lesson 1.1: Complex Numbers & Quantum Phase."""

from __future__ import annotations

import numpy as np
from manim import (
    BLUE_E,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arrow,
    BarChart,
    Circle,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    GrowArrow,
    Line,
    NumberPlane,
    Scene,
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


def _plane(x_range=(-4, 4, 1), y_range=(-3, 3, 1), length=6.8, height=4.6) -> NumberPlane:
    return NumberPlane(
        x_range=x_range,
        y_range=y_range,
        x_length=length,
        y_length=height,
        background_line_style={"stroke_color": GRID_COLOR, "stroke_width": 1.2, "stroke_opacity": 0.7},
        axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
    )


class ComplexPlane(Scene):
    """Plot a + bi as a 2-D arrow with real and imaginary axes."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("The Complex Plane", "Every complex number z = a + bi is a 2-D point or arrow")
        self.play(FadeIn(title, run_time=0.8))

        plane = _plane((-4, 4, 1), (-3, 3, 1), length=6.0, height=4.4).shift(RIGHT * 1.8 + DOWN * 0.15)
        re_lbl = make_text("Real (a)", size=20, color=AXIS_COLOR).next_to(plane.x_axis, RIGHT, buff=0.15)
        im_lbl = make_text("Imag (bi)", size=20, color=AXIS_COLOR).next_to(plane.y_axis, UP, buff=0.12)
        self.play(Create(plane, run_time=1.2), FadeIn(re_lbl, im_lbl, run_time=0.6))

        cap = swap_caption(self, None, "Start at the origin and walk a = 3 along the Real axis.")
        origin = plane.c2p(0, 0)
        p_re = plane.c2p(3, 0)
        p_z = plane.c2p(3, 2)

        leg_re = DashedLine(origin, p_re, color=BLUE, stroke_width=4)
        lbl_re = make_text("a = 3", size=22, color=BLUE).next_to(leg_re, DOWN, buff=0.14)
        self.play(Create(leg_re), FadeIn(lbl_re), run_time=1.2)
        self.wait(0.8)

        cap = swap_caption(self, cap, "Then step b = 2 along the Imaginary axis.")
        leg_im = DashedLine(p_re, p_z, color=TEAL, stroke_width=4)
        lbl_im = make_text("b = 2i", size=22, color=TEAL).next_to(leg_im, RIGHT, buff=0.15)
        dot = Dot(p_z, color=GOLD, radius=0.09)
        self.play(Create(leg_im), FadeIn(lbl_im, dot), run_time=1.2)
        self.wait(0.8)

        cap = swap_caption(self, cap, "Connect origin to (3, 2): an arrow with length |z| and angle θ.")
        arrow = Arrow(origin, p_z, buff=0, color=GOLD, stroke_width=5)
        lbl_z = make_text("z = 3 + 2i", size=24, color=GOLD, weight="BOLD").next_to(dot, UP + RIGHT, buff=0.12)
        stats = make_text("|z| = √(3² + 2²) = √13 ≈ 3.61    θ ≈ 33.7°", size=22, color=TEXT_WHITE)
        stats.to_edge(LEFT, buff=0.5).shift(UP * 1.45)
        self.play(GrowArrow(arrow), FadeIn(lbl_z), run_time=1.2)
        self.play(FadeIn(stats), run_time=0.9)
        self.wait(2.5)


class ComplexAddMultiply(Scene):
    """Show addition as tip-to-tail vectors and multiplication as scale + rotation."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Adding vs. Multiplying Complex Numbers")
        self.play(FadeIn(title, run_time=0.7))

        plane = _plane((-4, 4, 1), (-1, 5, 1), length=7.2, height=4.5).shift(DOWN * 0.2)
        self.play(Create(plane, run_time=1.0))

        o = plane.c2p(0, 0)
        z1_pt = plane.c2p(2, 1)
        z2_pt = plane.c2p(1, 2)
        sum_pt = plane.c2p(3, 3)

        a1 = Arrow(o, z1_pt, buff=0, color=BLUE, stroke_width=5)
        a2 = Arrow(o, z2_pt, buff=0, color=TEAL, stroke_width=5)
        l1 = make_text("z₁ = 2 + i", size=21, color=BLUE).next_to(z1_pt, RIGHT, buff=0.12)
        l2 = make_text("z₂ = 1 + 2i", size=21, color=TEAL).next_to(z2_pt, LEFT, buff=0.12)

        cap = swap_caption(self, None, "To add z₁ + z₂, slide z₂ tip-to-tail onto the end of z₁.")
        self.play(GrowArrow(a1), GrowArrow(a2), FadeIn(l1, l2), run_time=1.2)

        a2_shifted = Arrow(z1_pt, sum_pt, buff=0, color=TEAL, stroke_width=4)
        a_sum = Arrow(o, sum_pt, buff=0, color=GOLD, stroke_width=5)
        l_sum = make_text("z₁ + z₂ = 3 + 3i", size=22, color=GOLD, weight="BOLD").next_to(sum_pt, RIGHT, buff=0.12)
        self.play(Transform(a2.copy(), a2_shifted), run_time=1.2)
        self.play(GrowArrow(a_sum), FadeIn(l_sum), run_time=1.0)
        self.wait(1.6)

        # Transition to multiplication
        self.play(FadeOut(a2_shifted, a_sum, l_sum), run_time=0.6)
        cap = swap_caption(self, cap, "To multiply z₁ · z₂: multiply lengths (√5·√5 = 5) and add angles (26.6° + 63.4° = 90°).")
        prod_pt = plane.c2p(0, 5)
        a_prod = Arrow(o, prod_pt, buff=0, color=PURPLE, stroke_width=5)
        l_prod = make_text("z₁ · z₂ = 0 + 5i", size=23, color=PURPLE, weight="BOLD").next_to(prod_pt, RIGHT, buff=0.15)
        self.play(GrowArrow(a_prod), FadeIn(l_prod), run_time=1.4)
        self.wait(2.5)


class ConjugateAndModulus(Scene):
    """Reflect across the real axis and show |z|^2 = z * z-bar on the real axis."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Complex Conjugate & Modulus Squared")
        self.play(FadeIn(title, run_time=0.7))

        plane = _plane((-2, 7, 1), (-3, 3, 1), length=8.0, height=4.4).shift(DOWN * 0.2)
        self.play(Create(plane, run_time=1.0))

        o = plane.c2p(0, 0)
        pz = plane.c2p(2, 1.5)
        pbar = plane.c2p(2, -1.5)
        pprod = plane.c2p(6.25, 0)

        az = Arrow(o, pz, buff=0, color=BLUE, stroke_width=5)
        lz = make_text("z = 2 + 1.5i   (+36.9°)", size=21, color=BLUE).next_to(pz, UP + RIGHT, buff=0.1)
        cap = swap_caption(self, None, "Flip the sign of the imaginary part to reflect z across the Real axis.")
        self.play(GrowArrow(az), FadeIn(lz), run_time=1.2)
        self.wait(0.8)

        mirror_line = DashedLine(pz, pbar, color=TEXT_MUTED, stroke_width=2.5)
        abar = Arrow(o, pbar, buff=0, color=RED, stroke_width=5)
        lbar = make_text("z̄ = 2 - 1.5i   (-36.9°)", size=21, color=RED).next_to(pbar, DOWN + RIGHT, buff=0.1)
        self.play(Create(mirror_line), GrowArrow(abar), FadeIn(lbar), run_time=1.3)
        self.wait(1.0)

        cap = swap_caption(self, cap, "Multiply z · z̄: opposite angles cancel (+36.9° - 36.9° = 0°), leaving a real number!")
        aprod = Arrow(o, pprod, buff=0, color=GOLD, stroke_width=6)
        lprod = make_text("z · z̄ = |z|² = 6.25", size=23, color=GOLD, weight="BOLD").next_to(pprod, UP, buff=0.2)
        self.play(GrowArrow(aprod), FadeIn(lprod), run_time=1.4)
        self.wait(2.5)


class EulerFormula(Scene):
    """Travel the unit circle as theta grows, ending at e^{i pi} = -1."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Euler's Formula: e^(iθ) = cos(θ) + i sin(θ)")
        self.play(FadeIn(title, run_time=0.7))

        plane = _plane((-2, 2, 1), (-1.5, 1.5, 1), length=5.6, height=4.2).shift(DOWN * 0.2)
        radius = plane.c2p(1, 0)[0] - plane.c2p(0, 0)[0]
        circle = Circle(radius=radius, color=GRID_COLOR, stroke_width=2.5).move_to(plane.c2p(0, 0))
        self.play(Create(plane), Create(circle), run_time=1.1)

        theta = ValueTracker(0.0)
        o = plane.c2p(0, 0)

        arrow = always_redraw(
            lambda: Arrow(
                o,
                plane.c2p(np.cos(theta.get_value()), np.sin(theta.get_value())),
                buff=0,
                color=GOLD,
                stroke_width=5,
            )
        )
        cos_line = always_redraw(
            lambda: Line(o, plane.c2p(np.cos(theta.get_value()), 0), color=BLUE, stroke_width=5)
        )
        sin_line = always_redraw(
            lambda: DashedLine(
                plane.c2p(np.cos(theta.get_value()), 0),
                plane.c2p(np.cos(theta.get_value()), np.sin(theta.get_value())),
                color=TEAL,
                stroke_width=4,
            )
        )
        readout = always_redraw(
            lambda: make_text(
                f"θ = {theta.get_value():.2f} rad   |   cos(θ) = {np.cos(theta.get_value()):+.2f}   sin(θ) = {np.sin(theta.get_value()):+.2f}",
                size=22,
                color=TEXT_WHITE,
            ).to_edge(LEFT, buff=0.5).shift(UP * 1.95)
        )

        self.add(arrow, cos_line, sin_line, readout)
        cap = swap_caption(self, None, "As θ grows, e^(iθ) walks counter-clockwise around the unit circle.")
        self.play(theta.animate.set_value(np.pi / 2), run_time=2.5, rate_func=smooth)
        cap = swap_caption(self, cap, "At θ = π/2, cos = 0 and sin = 1, so e^(iπ/2) = i.")
        self.wait(1.0)

        cap = swap_caption(self, cap, "Keep walking to θ = π: we land cleanly at -1 + 0i!")
        self.play(theta.animate.set_value(np.pi), run_time=2.5, rate_func=smooth)
        eq_box = make_text("e^(iπ) = -1   ⇒   e^(iπ) + 1 = 0", size=26, color=GOLD, weight="BOLD").next_to(
            plane.c2p(-1, 0), LEFT, buff=0.2
        ).shift(DOWN * 0.7)
        self.play(FadeIn(eq_box), run_time=0.9)
        self.wait(2.5)


class PhaseVsMagnitude(Scene):
    """Two equal-magnitude amplitudes interfering constructively vs destructively."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Phase vs. Magnitude: Quantum Interference")
        self.play(FadeIn(title, run_time=0.7))

        plane = _plane((-1.5, 1.5, 0.5), (-1.2, 1.2, 0.5), length=5.0, height=4.0).shift(LEFT * 2.3 + DOWN * 0.2)
        self.play(Create(plane, run_time=0.9))

        phi = ValueTracker(0.0)
        o = plane.c2p(0, 0)
        p1 = plane.c2p(0.5, 0)

        a1 = Arrow(o, p1, buff=0, color=BLUE, stroke_width=5)
        a2 = always_redraw(
            lambda: Arrow(
                p1,
                plane.c2p(0.5 + 0.5 * np.cos(phi.get_value()), 0.5 * np.sin(phi.get_value())),
                buff=0,
                color=TEAL,
                stroke_width=5,
            )
        )
        asum = always_redraw(
            lambda: Arrow(
                o,
                plane.c2p(0.5 + 0.5 * np.cos(phi.get_value()), 0.5 * np.sin(phi.get_value())),
                buff=0,
                color=GOLD,
                stroke_width=6,
            )
            if abs(0.5 + 0.5 * np.cos(phi.get_value())) + abs(0.5 * np.sin(phi.get_value())) > 0.04
            else Dot(o, color=GOLD, radius=0.09)
        )

        # Probability bar on the right
        bar_base = RIGHT * 2.7 + DOWN * 1.4
        bar_frame = Line(bar_base + LEFT * 0.7, bar_base + RIGHT * 0.7, color=AXIS_COLOR, stroke_width=3)
        bar_lbl = make_text("Probability |a₁ + a₂|²", size=22, color=TEXT_WHITE).next_to(bar_frame, DOWN, buff=0.2)
        prob_readout = always_redraw(
            lambda: make_text(
                f"{abs(0.5 + 0.5 * np.exp(1j * phi.get_value())) ** 2 * 100:.0f}%",
                size=28,
                color=GOLD,
                weight="BOLD",
            ).move_to(bar_base + UP * 3.1)
        )
        prob_bar = always_redraw(
            lambda: Line(
                bar_base,
                bar_base + UP * max(0.02, 2.6 * abs(0.5 + 0.5 * np.exp(1j * phi.get_value())) ** 2),
                color=PURPLE,
                stroke_width=46,
            )
        )

        self.add(a1, a2, asum, bar_frame, bar_lbl, prob_bar, prob_readout)
        cap = swap_caption(self, None, "In phase (φ = 0°): two length-0.5 arrows add constructively to 100% probability.")
        self.wait(2.0)

        cap = swap_caption(self, cap, "Rotate the second amplitude by φ = 180°: opposite phases cancel to 0%!")
        self.play(phi.animate.set_value(np.pi), run_time=3.2, rate_func=smooth)
        self.wait(2.5)
