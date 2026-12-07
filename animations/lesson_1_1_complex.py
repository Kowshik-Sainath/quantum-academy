"""3Blue1Brown-style Manim animations for Lesson 1.1: Complex Numbers & Quantum Phase."""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arc,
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
    Polygon,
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


def _plane(x_range=(-4, 4, 1), y_range=(-3, 3, 1), length=6.4, height=4.4) -> NumberPlane:
    return NumberPlane(
        x_range=x_range,
        y_range=y_range,
        x_length=length,
        y_length=height,
        background_line_style={"stroke_color": GRID_COLOR, "stroke_width": 1.1, "stroke_opacity": 0.65},
        axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
    )


class ComplexPlane(Scene):
    """Expand from 1-D real line to 2-D complex plane and show Cartesian vs Polar form."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("From 1-D Probabilities to the 2-D Complex Plane")
        self.play(FadeIn(title, run_time=0.8))

        plane = _plane((-4, 4, 1), (-3, 3, 1), length=6.0, height=4.4).shift(RIGHT * 1.65 + DOWN * 0.15)
        origin = plane.c2p(0, 0)
        real_line = Line(plane.c2p(-4, 0), plane.c2p(4, 0), color=BLUE, stroke_width=3.5)
        re_lbl = make_text("Real (a)", size=20, color=BLUE).next_to(real_line, RIGHT, buff=0.14)

        cap = swap_caption(self, None, "Classical probabilities live on a 1-D real line. Quantum amplitudes need a second dimension.")
        self.play(Create(real_line), FadeIn(re_lbl), run_time=1.3)
        self.wait(1.0)

        im_lbl = make_text("Imag (bi)", size=20, color=TEAL).next_to(plane.y_axis, UP, buff=0.12)
        self.play(Create(plane), FadeIn(im_lbl), FadeOut(real_line), run_time=1.4)

        p_re = plane.c2p(3, 0)
        p_z = plane.c2p(3, 2)
        leg_re = DashedLine(origin, p_re, color=BLUE, stroke_width=4)
        leg_im = DashedLine(p_re, p_z, color=TEAL, stroke_width=4)
        tri = Polygon(origin, p_re, p_z, color=BLUE, fill_color=BLUE, fill_opacity=0.14, stroke_width=0)
        lbl_re = make_text("a = 3", size=21, color=BLUE).next_to(leg_re, DOWN, buff=0.14)
        lbl_im = make_text("b = 2i", size=21, color=TEAL).next_to(leg_im, RIGHT, buff=0.14)

        cap = swap_caption(self, cap, "Walk a = 3 along Real and b = 2 along Imaginary to locate z = 3 + 2i.")
        self.play(Create(leg_re), FadeIn(lbl_re), run_time=1.0)
        self.play(Create(leg_im), FadeIn(lbl_im, tri), run_time=1.0)

        arrow = Arrow(origin, p_z, buff=0, color=GOLD, stroke_width=5.5)
        dot = Dot(p_z, color=GOLD, radius=0.09)
        angle_arc = Arc(radius=0.85, start_angle=0, angle=np.arctan2(2, 3), arc_center=origin, color=PURPLE, stroke_width=3.5)
        theta_lbl = make_text("θ", size=22, color=PURPLE).move_to(origin + RIGHT * 1.12 + UP * 0.32)
        lbl_z = make_text("z = 3 + 2i", size=23, color=GOLD).next_to(dot, UP + RIGHT, buff=0.1)

        cap = swap_caption(self, cap, "Every complex number encodes both length |z| and phase angle θ at once.")
        self.play(GrowArrow(arrow), FadeIn(dot, lbl_z), Create(angle_arc), FadeIn(theta_lbl), run_time=1.4)

        card = VGroup(
            make_text("Cartesian form:", size=21, color=TEXT_MUTED),
            make_text("  z = 3 + 2i", size=23, color=TEXT_WHITE),
            make_text("Polar form:", size=21, color=TEXT_MUTED),
            make_text("  |z| = √(3² + 2²) ≈ 3.61", size=22, color=GOLD),
            make_text("  θ = atan2(2, 3) ≈ 33.7°", size=22, color=PURPLE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.16).to_edge(LEFT, buff=0.45).shift(UP * 0.2)
        self.play(FadeIn(card), run_time=1.2)
        self.wait(2.6)


class ComplexAddMultiply(Scene):
    """Show addition via parallelogram vectors and multiplication via scale + angle addition."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Addition (Tip-to-Tail) vs. Multiplication (Scale + Rotate)")
        self.play(FadeIn(title, run_time=0.7))

        plane = _plane((-4, 4, 1), (-1, 5, 1), length=6.8, height=4.4).shift(RIGHT * 1.1 + DOWN * 0.15)
        self.play(Create(plane, run_time=1.0))

        o = plane.c2p(0, 0)
        p1 = plane.c2p(2, 1)
        p2 = plane.c2p(1, 2)
        psum = plane.c2p(3, 3)

        a1 = Arrow(o, p1, buff=0, color=BLUE, stroke_width=5)
        a2 = Arrow(o, p2, buff=0, color=TEAL, stroke_width=5)
        l1 = make_text("z₁ = 2 + i", size=21, color=BLUE).next_to(p1, RIGHT, buff=0.12)
        l2 = make_text("z₂ = 1 + 2i", size=21, color=TEAL).next_to(p2, LEFT, buff=0.12)
        self.play(GrowArrow(a1), GrowArrow(a2), FadeIn(l1, l2), run_time=1.2)

        cap = swap_caption(self, None, "Addition slides arrows tip-to-tail (and forms a symmetric parallelogram).")
        a2_tip = Arrow(p1, psum, buff=0, color=TEAL, stroke_width=4)
        a1_tip = DashedLine(p2, psum, color=BLUE, stroke_width=2.5)
        a_sum = Arrow(o, psum, buff=0, color=GOLD, stroke_width=5.5)
        l_sum = make_text("z₁ + z₂ = 3 + 3i", size=22, color=GOLD).next_to(psum, RIGHT, buff=0.12)
        self.play(Transform(a2.copy(), a2_tip), Create(a1_tip), run_time=1.2)
        self.play(GrowArrow(a_sum), FadeIn(l_sum), run_time=1.0)
        self.wait(1.3)

        self.play(FadeOut(a2_tip, a1_tip, a_sum, l_sum), run_time=0.6)
        cap = swap_caption(self, cap, "Now multiply: first notice × i rotates any vector cleanly by +90°.")
        p_rot_i = plane.c2p(-1, 2)
        a_roti = Arrow(o, p_rot_i, buff=0, color=PURPLE, stroke_width=4.5)
        l_roti = make_text("i·z₁ = -1 + 2i (+90°)", size=20, color=PURPLE).next_to(p_rot_i, LEFT, buff=0.12)
        self.play(Transform(a1.copy(), a_roti), FadeIn(l_roti), run_time=1.3)
        self.wait(1.2)
        self.play(FadeOut(a_roti, l_roti), run_time=0.5)

        cap = swap_caption(self, cap, "In general: multiply lengths (√5·√5 = 5) and add angles (26.6° + 63.4° = 90°).")
        ang1 = Arc(radius=0.75, start_angle=0, angle=np.arctan2(1, 2), arc_center=o, color=BLUE, stroke_width=3)
        ang2 = Arc(radius=1.0, start_angle=0, angle=np.arctan2(2, 1), arc_center=o, color=TEAL, stroke_width=3)
        ang_sum = Arc(radius=1.25, start_angle=0, angle=np.pi / 2, arc_center=o, color=GOLD, stroke_width=4)
        p_prod = plane.c2p(0, 5)
        a_prod = Arrow(o, p_prod, buff=0, color=GOLD, stroke_width=6)
        l_prod = make_text("z₁ · z₂ = 0 + 5i", size=22, color=GOLD).next_to(p_prod, RIGHT, buff=0.15)
        note = make_text("r = r₁·r₂ = 5\nθ = θ₁ + θ₂ = 90°", size=21, color=TEXT_WHITE).to_edge(LEFT, buff=0.45).shift(UP * 0.5)
        self.play(Create(ang1), Create(ang2), Create(ang_sum), GrowArrow(a_prod), FadeIn(l_prod, note), run_time=1.6)
        self.wait(2.5)


class ConjugateAndModulus(Scene):
    """Reflect z across the real axis and show why z * z* always equals real |z|^2."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Complex Conjugate z* & Squared Modulus |z|² = z*z")
        self.play(FadeIn(title, run_time=0.7))

        plane = _plane((-2, 7, 1), (-3, 3, 1), length=8.0, height=4.4).shift(DOWN * 0.15)
        self.play(Create(plane, run_time=1.0))

        o = plane.c2p(0, 0)
        pz = plane.c2p(2, 1.5)
        pbar = plane.c2p(2, -1.5)
        pprod = plane.c2p(6.25, 0)
        theta_val = np.arctan2(1.5, 2.0)

        az = Arrow(o, pz, buff=0, color=BLUE, stroke_width=5)
        arc_pos = Arc(radius=0.8, start_angle=0, angle=theta_val, arc_center=o, color=BLUE, stroke_width=3)
        lz = make_text("z = 2 + 1.5i  (+36.9°)", size=21, color=BLUE).next_to(pz, UP + RIGHT, buff=0.1)

        cap = swap_caption(self, None, "Complex conjugation z* negates the imaginary part—mirroring across the Real axis.")
        self.play(GrowArrow(az), Create(arc_pos), FadeIn(lz), run_time=1.2)

        mirror = Line(plane.c2p(-2, 0), plane.c2p(7, 0), color=GOLD, stroke_width=3)
        dashed_ref = DashedLine(pz, pbar, color=TEXT_MUTED, stroke_width=2.5)
        abar = Arrow(o, pbar, buff=0, color=RED, stroke_width=5)
        arc_neg = Arc(radius=0.8, start_angle=0, angle=-theta_val, arc_center=o, color=RED, stroke_width=3)
        lbar = make_text("z* = 2 - 1.5i  (-36.9°)", size=21, color=RED).next_to(pbar, DOWN + RIGHT, buff=0.1)
        self.play(Create(mirror), Create(dashed_ref), GrowArrow(abar), Create(arc_neg), FadeIn(lbar), run_time=1.5)
        self.wait(1.0)

        cap = swap_caption(self, cap, "Multiply z · z*: angles (+θ) + (-θ) cancel to 0°, landing strictly on the Real axis!")
        aprod = Arrow(o, pprod, buff=0, color=GOLD, stroke_width=6)
        lprod = make_text("z · z* = |z|² = 6.25 + 0i", size=23, color=GOLD).next_to(pprod, UP, buff=0.22)
        self.play(GrowArrow(aprod), FadeIn(lprod), run_time=1.4)
        self.wait(2.5)


class EulerFormula(Scene):
    """Synchronized unit circle and sine/cosine waves tracing Euler's formula."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Euler's Formula: e^(iθ) = cos(θ) + i sin(θ)")
        self.play(FadeIn(title, run_time=0.7))

        # Left: unit circle
        plane = _plane((-1.5, 1.5, 0.5), (-1.5, 1.5, 0.5), length=4.0, height=4.0).shift(LEFT * 3.4 + DOWN * 0.2)
        rad = plane.c2p(1, 0)[0] - plane.c2p(0, 0)[0]
        from manim import Circle
        circle = Circle(radius=rad, color=GRID_COLOR, stroke_width=2.5).move_to(plane.c2p(0, 0))
        o = plane.c2p(0, 0)

        # Right: wave axes for cos(theta) and sin(theta)
        wave_axes = Axes(
            x_range=[0, np.pi * 1.1, np.pi / 4],
            y_range=[-1.3, 1.3, 0.5],
            x_length=5.6,
            y_length=3.6,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
        ).shift(RIGHT * 2.5 + DOWN * 0.2)
        w_lbl = make_text("cos(θ) [blue]   &   sin(θ) [teal]", size=20, color=TEXT_WHITE).next_to(wave_axes, UP, buff=0.16)

        self.play(Create(plane), Create(circle), Create(wave_axes), FadeIn(w_lbl), run_time=1.3)

        theta = ValueTracker(0.01)
        arrow = always_redraw(
            lambda: Arrow(o, plane.c2p(np.cos(theta.get_value()), np.sin(theta.get_value())), buff=0, color=GOLD, stroke_width=5)
        )
        cos_seg = always_redraw(lambda: Line(o, plane.c2p(np.cos(theta.get_value()), 0), color=BLUE, stroke_width=5))
        sin_seg = always_redraw(
            lambda: DashedLine(
                plane.c2p(np.cos(theta.get_value()), 0),
                plane.c2p(np.cos(theta.get_value()), np.sin(theta.get_value())),
                color=TEAL,
                stroke_width=4,
            )
        )
        cos_curve = always_redraw(lambda: wave_axes.plot(np.cos, x_range=[0, max(0.02, theta.get_value())], color=BLUE, stroke_width=3.5))
        sin_curve = always_redraw(lambda: wave_axes.plot(np.sin, x_range=[0, max(0.02, theta.get_value())], color=TEAL, stroke_width=3.5))
        readout = always_redraw(
            lambda: make_text(
                f"θ = {theta.get_value():.2f} rad   |   e^(iθ) = {np.cos(theta.get_value()):+.2f} {np.sin(theta.get_value()):+.2f}i",
                size=21,
                color=GOLD,
            ).to_edge(LEFT, buff=0.5).shift(UP * 1.95)
        )

        self.add(arrow, cos_seg, sin_seg, cos_curve, sin_curve, readout)
        cap = swap_caption(self, None, "At θ = π/4 (T gate phase), cos = sin = 1/√2 ≈ 0.71.")
        self.play(theta.animate.set_value(np.pi / 4), run_time=1.8, rate_func=smooth)
        self.wait(0.8)

        cap = swap_caption(self, cap, "At θ = π/2 (S gate phase), e^(iπ/2) = i (purely vertical).")
        self.play(theta.animate.set_value(np.pi / 2), run_time=1.8, rate_func=smooth)
        self.wait(0.8)

        cap = swap_caption(self, cap, "At θ = π (Z gate phase flip), the arrow lands cleanly at e^(iπ) = -1!")
        self.play(theta.animate.set_value(np.pi), run_time=2.2, rate_func=smooth)
        eq_box = make_text("e^(iπ) + 1 = 0", size=24, color=GOLD).next_to(wave_axes, DOWN, buff=0.14)
        self.play(FadeIn(eq_box), run_time=0.8)
        self.wait(2.4)


class PhaseVsMagnitude(Scene):
    """Sweep relative phase phi and plot resulting interference probability live."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Relative Phase Drives Quantum Interference")
        self.play(FadeIn(title, run_time=0.7))

        plane = _plane((-1.3, 1.3, 0.5), (-1.2, 1.2, 0.5), length=4.2, height=3.8).shift(LEFT * 3.3 + DOWN * 0.2)
        o = plane.c2p(0, 0)
        p1 = plane.c2p(0.5, 0)

        prob_axes = Axes(
            x_range=[0, 360, 90],
            y_range=[0, 1.15, 0.5],
            x_length=5.4,
            y_length=3.4,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
        ).shift(RIGHT * 2.5 + DOWN * 0.25)
        ax_lbl = make_text("Probability P(φ) = |0.5 + 0.5 e^(iφ)|²", size=20, color=PURPLE).next_to(prob_axes, UP, buff=0.16)
        x_lbl = make_text("Relative Phase φ (0° → 360°)", size=18, color=TEXT_MUTED).next_to(prob_axes, DOWN, buff=0.14)

        self.play(Create(plane), Create(prob_axes), FadeIn(ax_lbl, x_lbl), run_time=1.2)

        phi = ValueTracker(0.01)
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
            if abs(0.5 + 0.5 * np.cos(phi.get_value())) + abs(0.5 * np.sin(phi.get_value())) > 0.05
            else Dot(o, color=GOLD, radius=0.09)
        )
        p_curve = always_redraw(
            lambda: prob_axes.plot(
                lambda deg: abs(0.5 + 0.5 * np.exp(1j * np.radians(deg))) ** 2,
                x_range=[0, max(1.0, np.degrees(phi.get_value()))],
                color=PURPLE,
                stroke_width=4,
            )
        )
        p_dot = always_redraw(
            lambda: Dot(
                prob_axes.c2p(
                    np.degrees(phi.get_value()),
                    abs(0.5 + 0.5 * np.exp(1j * phi.get_value())) ** 2,
                ),
                color=GOLD,
                radius=0.09,
            )
        )
        readout = always_redraw(
            lambda: make_text(
                f"φ = {np.degrees(phi.get_value()):.0f}°   ⇒   P = {abs(0.5 + 0.5 * np.exp(1j * phi.get_value())) ** 2 * 100:.0f}%",
                size=22,
                color=GOLD,
            ).to_edge(LEFT, buff=0.5).shift(UP * 1.95)
        )

        self.add(a1, a2, asum, p_curve, p_dot, readout)
        cap = swap_caption(self, None, "At φ = 0°, two equal-length paths align constructively for 100% probability.")
        self.wait(1.2)

        cap = swap_caption(self, cap, "At φ = 180°, opposite phases cancel completely to 0% (how H → H erases |1⟩!).")
        self.play(phi.animate.set_value(np.pi), run_time=2.6, rate_func=smooth)
        self.wait(1.1)

        cap = swap_caption(self, cap, "Continuing to φ = 360° restores constructive alignment back to 100%.")
        self.play(phi.animate.set_value(2 * np.pi), run_time=2.2, rate_func=smooth)
        self.wait(2.3)
