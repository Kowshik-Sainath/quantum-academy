"""Manim animations for Lesson 1.2: Linear Algebra for Quantum States."""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    ApplyMatrix,
    Arrow,
    Circle,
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
    SurroundingRectangle,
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


def _plane(x_range=(-2, 2, 1), y_range=(-2, 2, 1), length=4.6, height=4.6) -> NumberPlane:
    return NumberPlane(
        x_range=x_range,
        y_range=y_range,
        x_length=length,
        y_length=height,
        background_line_style={"stroke_color": GRID_COLOR, "stroke_width": 1.2, "stroke_opacity": 0.75},
        axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
    )


class VectorsAsStates(Scene):
    """Plot |0>, |1>, and alpha|0> + beta|1> with the normalization unit circle."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Quantum States as Unit Vectors")
        self.play(FadeIn(title, run_time=0.7))

        plane = _plane((-1.5, 1.5, 0.5), (-1.5, 1.5, 0.5), length=4.6, height=4.6).shift(LEFT * 2.2 + DOWN * 0.2)
        radius = plane.c2p(1, 0)[0] - plane.c2p(0, 0)[0]
        circle = Circle(radius=radius, color=TEAL, stroke_width=2.5).move_to(plane.c2p(0, 0))
        self.play(Create(plane), Create(circle), run_time=1.1)

        o = plane.c2p(0, 0)
        a0 = Arrow(o, plane.c2p(1, 0), buff=0, color=BLUE, stroke_width=5)
        l0 = make_text("|0⟩ = [1, 0]", size=21, color=BLUE).next_to(plane.c2p(1, 0), DOWN + RIGHT, buff=0.12)
        a1 = Arrow(o, plane.c2p(0, 1), buff=0, color=PURPLE, stroke_width=5)
        l1 = make_text("|1⟩ = [0, 1]", size=21, color=PURPLE).next_to(plane.c2p(0, 1), UP, buff=0.14)

        cap = swap_caption(self, None, "|0⟩ and |1⟩ are perpendicular unit vectors along the axes.")
        self.play(GrowArrow(a0), FadeIn(l0), GrowArrow(a1), FadeIn(l1), run_time=1.2)
        self.wait(1.0)

        theta = ValueTracker(0.0)
        psi_arrow = always_redraw(
            lambda: Arrow(
                o,
                plane.c2p(np.cos(theta.get_value()), np.sin(theta.get_value())),
                buff=0,
                color=GOLD,
                stroke_width=6,
            )
        )
        info = always_redraw(
            lambda: make_text(
                f"|ψ⟩ = {np.cos(theta.get_value()):.2f}|0⟩ + {np.sin(theta.get_value()):.2f}|1⟩\n|α|² + |β|² = 1.00",
                size=22,
                color=GOLD,
            ).move_to(RIGHT * 3.3 + UP * 0.7)
        )

        self.add(psi_arrow, info)
        cap = swap_caption(self, cap, "Every valid qubit state α|0⟩ + β|1⟩ has length 1 and lives on the unit circle.")
        self.play(theta.animate.set_value(np.pi / 4), run_time=2.5, rate_func=smooth)
        plus_lbl = make_text("|+⟩", size=22, color=GOLD, weight="BOLD").next_to(
            plane.c2p(1 / np.sqrt(2), 1 / np.sqrt(2)), UP + RIGHT, buff=0.1
        )
        self.play(FadeIn(plus_lbl), run_time=0.7)
        self.wait(2.5)


class InnerProductOverlap(Scene):
    """Project one state vector onto another and show orthogonality."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Inner Product ⟨φ|ψ⟩ = Vector Overlap")
        self.play(FadeIn(title, run_time=0.7))

        plane = _plane((-1.4, 1.4, 0.5), (-1.4, 1.4, 0.5), length=4.6, height=4.6).shift(LEFT * 1.6 + DOWN * 0.2)
        self.play(Create(plane), run_time=0.9)

        o = plane.c2p(0, 0)
        phi_end = plane.c2p(1, 0)
        a_phi = Arrow(o, phi_end, buff=0, color=BLUE, stroke_width=5)
        l_phi = make_text("|φ⟩", size=22, color=BLUE).next_to(phi_end, DOWN, buff=0.15)
        self.play(GrowArrow(a_phi), FadeIn(l_phi), run_time=0.9)

        angle = ValueTracker(np.pi / 5)
        a_psi = always_redraw(
            lambda: Arrow(
                o,
                plane.c2p(np.cos(angle.get_value()), np.sin(angle.get_value())),
                buff=0,
                color=GOLD,
                stroke_width=5,
            )
        )
        proj_line = always_redraw(
            lambda: DashedLine(
                plane.c2p(np.cos(angle.get_value()), np.sin(angle.get_value())),
                plane.c2p(np.cos(angle.get_value()), 0),
                color=TEXT_MUTED,
                stroke_width=2.5,
            )
        )
        overlap_seg = always_redraw(
            lambda: Line(
                o,
                plane.c2p(np.cos(angle.get_value()), 0),
                color=TEAL,
                stroke_width=7,
            )
        )
        readout = always_redraw(
            lambda: make_text(
                f"⟨φ|ψ⟩ = {np.cos(angle.get_value()):.2f}\n|⟨φ|ψ⟩|² = {np.cos(angle.get_value()) ** 2 * 100:.0f}% overlap",
                size=23,
                color=TEAL,
            ).move_to(RIGHT * 3.1 + UP * 0.2)
        )

        self.add(a_psi, proj_line, overlap_seg, readout)
        cap = swap_caption(self, None, "⟨φ|ψ⟩ measures how much |ψ⟩ projects onto |φ⟩.")
        self.wait(1.8)

        cap = swap_caption(self, cap, "At 90°, the projection shrinks to zero: ⟨φ|ψ⟩ = 0 (orthogonal states).")
        self.play(angle.animate.set_value(np.pi / 2), run_time=2.8, rate_func=smooth)
        self.wait(2.5)


class MatrixAsTransformation(Scene):
    """Deform a 2D grid with a matrix, then show Hadamard as a rotation/reflection."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("2×2 Matrices Transform Space")
        self.play(FadeIn(title, run_time=0.7))

        grid = _plane((-3, 3, 1), (-3, 3, 1), length=5.0, height=5.0).shift(DOWN * 0.2)
        bg_grid = grid.copy().set_opacity(0.25)
        o = grid.c2p(0, 0)
        i_vec = Arrow(o, grid.c2p(1, 0), buff=0, color=BLUE, stroke_width=5)
        j_vec = Arrow(o, grid.c2p(0, 1), buff=0, color=TEAL, stroke_width=5)
        group = VGroup(grid, i_vec, j_vec)

        self.add(bg_grid)
        self.play(Create(grid), GrowArrow(i_vec), GrowArrow(j_vec), run_time=1.1)
        cap = swap_caption(self, None, "Any 2×2 matrix moves basis vectors |0⟩ and |1⟩ and stretches the grid linearly.")

        mat_shear = np.array([[1.2, 0.6], [0.2, 0.9]])
        self.play(ApplyMatrix(mat_shear, group, about_point=o), run_time=2.4)
        self.wait(1.2)

        # Reset and show Hadamard
        cap = swap_caption(self, cap, "Resetting grid—now watch the Hadamard matrix H rotate and reflect without stretching.")
        inv_shear = np.linalg.inv(mat_shear)
        self.play(ApplyMatrix(inv_shear, group, about_point=o), run_time=1.3)
        h_mat = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
        self.play(ApplyMatrix(h_mat, group, about_point=o), run_time=2.4)
        self.wait(2.5)


class UnitaryPreservesLength(Scene):
    """Unit circle stays a unit circle under unitary H, but squashes under non-unitary M."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Why Quantum Gates Must Be Unitary")
        self.play(FadeIn(title, run_time=0.7))

        left_plane = _plane((-2, 2, 1), (-2, 2, 1), length=3.8, height=3.8).shift(LEFT * 3.1 + DOWN * 0.25)
        right_plane = _plane((-2, 2, 1), (-2, 2, 1), length=3.8, height=3.8).shift(RIGHT * 3.1 + DOWN * 0.25)

        l_rad = left_plane.c2p(1, 0)[0] - left_plane.c2p(0, 0)[0]
        r_rad = right_plane.c2p(1, 0)[0] - right_plane.c2p(0, 0)[0]
        l_circ = Circle(radius=l_rad, color=TEAL, stroke_width=4).move_to(left_plane.c2p(0, 0))
        r_circ = Circle(radius=r_rad, color=RED, stroke_width=4).move_to(right_plane.c2p(0, 0))

        l_lbl = make_text("Unitary H (U†U = I)", size=22, color=TEAL, weight="BOLD").next_to(left_plane, UP, buff=0.16)
        r_lbl = make_text("Non-Unitary M", size=22, color=RED, weight="BOLD").next_to(right_plane, UP, buff=0.16)

        self.play(Create(left_plane), Create(right_plane), Create(l_circ), Create(r_circ), FadeIn(l_lbl, r_lbl), run_time=1.2)
        cap = swap_caption(self, None, "Total probability is 1 everywhere on the circle. Watch both matrices act simultaneously!")

        h_mat = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
        m_mat = np.array([[1.4, 0.5], [0.0, 0.5]])
        self.play(
            ApplyMatrix(h_mat, VGroup(left_plane, l_circ), about_point=left_plane.c2p(0, 0)),
            ApplyMatrix(m_mat, VGroup(right_plane, r_circ), about_point=right_plane.c2p(0, 0)),
            run_time=2.6,
        )
        cap = swap_caption(self, cap, "Unitary H keeps the unit circle intact (total probability = 1). Non-unitary M breaks it!")
        self.wait(2.5)


class EigenvectorsSurviveTransform(Scene):
    """Eigenvectors stay on their dashed span lines while other vectors rotate."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Eigenvectors Keep Their Direction")
        self.play(FadeIn(title, run_time=0.7))

        plane = _plane((-2, 2, 1), (-2, 2, 1), length=4.6, height=4.6).shift(LEFT * 1.4 + DOWN * 0.2)
        o = plane.c2p(0, 0)
        self.play(Create(plane), run_time=0.9)

        # Hadamard eigenvectors: cos(pi/8), sin(pi/8) (lambda=+1) and -sin(pi/8), cos(pi/8) (lambda=-1)
        ang = np.pi / 8
        e1 = np.array([np.cos(ang), np.sin(ang)])
        e2 = np.array([-np.sin(ang), np.cos(ang)])

        span1 = DashedLine(plane.c2p(*(-1.6 * e1)), plane.c2p(*(1.6 * e1)), color=TEAL, stroke_width=2.5)
        span2 = DashedLine(plane.c2p(*(-1.6 * e2)), plane.c2p(*(1.6 * e2)), color=PURPLE, stroke_width=2.5)
        span0 = DashedLine(plane.c2p(-1.6, 0), plane.c2p(1.6, 0), color=GOLD, stroke_width=2.0)

        v1 = Arrow(o, plane.c2p(*e1), buff=0, color=TEAL, stroke_width=5)
        v2 = Arrow(o, plane.c2p(*e2), buff=0, color=PURPLE, stroke_width=5)
        vw = Arrow(o, plane.c2p(1, 0), buff=0, color=GOLD, stroke_width=5)

        legend = make_text(
            "Teal: Eigenvector λ = +1\nPurple: Eigenvector λ = -1\nGold: Regular vector |0⟩",
            size=21,
            color=TEXT_WHITE,
        ).move_to(RIGHT * 3.3 + UP * 0.2)

        self.play(Create(span1), Create(span2), Create(span0), GrowArrow(v1), GrowArrow(v2), GrowArrow(vw), FadeIn(legend), run_time=1.4)
        cap = swap_caption(self, None, "Apply Hadamard H: watch which arrows stay on their dashed span lines.")

        h_mat = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
        self.play(ApplyMatrix(h_mat, VGroup(v1, v2, vw), about_point=o), run_time=2.5)
        cap = swap_caption(self, cap, "Teal stays fixed (λ=+1), Purple flips along its line (λ=-1), while |0⟩ leaves its span!")
        self.wait(2.5)


class TensorProductBuild(Scene):
    """Build |0> tensor |1> = |01> and show 2->4->8 amplitude growth."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Tensor Products & Exponential State Space")
        self.play(FadeIn(title, run_time=0.7))

        eq = make_text("|0⟩ ⊗ |1⟩  =  [1, 0]ᵀ ⊗ [0, 1]ᵀ  =  [0, 1, 0, 0]ᵀ  =  |01⟩", size=24, color=BLUE)
        eq.shift(UP * 1.8)
        cap = swap_caption(self, None, "Tensor product combines two 2-D qubits into one 4-D state vector.")
        self.play(FadeIn(eq), run_time=1.3)
        self.wait(1.0)

        baseline = Line(LEFT * 3.8 + DOWN * 2.0, RIGHT * 3.8 + DOWN * 2.0, color=AXIS_COLOR, stroke_width=2.5)
        specs = [
            (-2.3, 0.55, BLUE, "1 Qubit (2¹)", "2"),
            (0.0, 1.1, TEAL, "2 Qubits (2²)", "4"),
            (2.3, 2.2, PURPLE, "3 Qubits (2³)", "8 amplitudes"),
        ]
        bars = VGroup()
        lbls = VGroup()
        for x_pos, h, col, name, top_txt in specs:
            rect = Rectangle(width=1.1, height=h, color=col, fill_color=col, fill_opacity=0.85)
            rect.move_to(RIGHT * x_pos + DOWN * (2.0 - h / 2))
            bars.add(rect)
            lbls.add(make_text(name, size=20, color=TEXT_WHITE).next_to(rect, DOWN, buff=0.18))
            lbls.add(make_text(top_txt, size=21, color=col, weight="BOLD").next_to(rect, UP, buff=0.14))

        cap = swap_caption(self, cap, "Every extra qubit doubles the amplitude count: n qubits require 2ⁿ complex numbers.")
        self.play(Create(baseline), FadeIn(bars), FadeIn(lbls), run_time=1.8)
        self.wait(2.5)


class EntangledNotAProduct(Scene):
    """Show why Bell state (|00> + |11>)/sqrt(2) has rank-2 matrix and cannot factor."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Why Entangled States Cannot Factor")
        self.play(FadeIn(title, run_time=0.7))

        left_box = VGroup(
            make_text("Product State: |0+⟩", size=24, color=TEAL, weight="BOLD"),
            make_text("[1/√2, 1/√2, 0, 0]ᵀ", size=20, color=TEXT_MUTED),
            make_text("2×2 Coefficient Matrix:", size=20, color=TEXT_WHITE),
            make_text("[ 1/√2   1/√2 ]\n[  0      0   ]", size=23, color=TEAL),
            make_text("Rank = 1  ⇒  Factors as |0⟩ ⊗ |+⟩", size=20, color=TEAL, weight="BOLD"),
        ).arrange(DOWN, buff=0.24).shift(LEFT * 3.2 + DOWN * 0.1)

        right_box = VGroup(
            make_text("Bell State: |Φ⁺⟩", size=24, color=PURPLE, weight="BOLD"),
            make_text("[1/√2, 0, 0, 1/√2]ᵀ", size=20, color=TEXT_MUTED),
            make_text("2×2 Coefficient Matrix:", size=20, color=TEXT_WHITE),
            make_text("[ 1/√2    0   ]\n[  0    1/√2  ]", size=23, color=PURPLE),
            make_text("Rank = 2  ⇒  No |a⟩ ⊗ |b⟩ exists!", size=20, color=GOLD, weight="BOLD"),
        ).arrange(DOWN, buff=0.24).shift(RIGHT * 3.2 + DOWN * 0.1)

        cap = swap_caption(self, None, "Reshape a 2-qubit state [c₀₀, c₀₁, c₁₀, c₁₁] into a 2×2 matrix to test for entanglement.")
        self.play(FadeIn(left_box), run_time=1.4)
        self.wait(1.4)

        cap = swap_caption(self, cap, "Bell state |Φ⁺⟩ forms a diagonal rank-2 matrix: its rows are independent, so it cannot factor.")
        self.play(FadeIn(right_box), run_time=1.4)
        rect = SurroundingRectangle(right_box[3], color=GOLD, buff=0.14)
        self.play(Create(rect), run_time=0.9)
        self.wait(2.5)
