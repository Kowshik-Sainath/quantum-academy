"""3Blue1Brown-style Manim animations for Lesson 1.2: Linear Algebra for Quantum States."""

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


def _plane(x_range=(-2, 2, 1), y_range=(-2, 2, 1), length=4.6, height=4.6) -> NumberPlane:
    return NumberPlane(
        x_range=x_range,
        y_range=y_range,
        x_length=length,
        y_length=height,
        background_line_style={"stroke_color": GRID_COLOR, "stroke_width": 1.1, "stroke_opacity": 0.7},
        axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
    )


class VectorsAsStates(Scene):
    """Normalize an arbitrary vector onto the unit circle and sweep superposition states."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Quantum States as Normalized Unit Vectors")
        self.play(FadeIn(title, run_time=0.7))

        plane = _plane((-2, 2, 0.5), (-2, 2, 0.5), length=4.8, height=4.8).shift(LEFT * 2.2 + DOWN * 0.2)
        radius = plane.c2p(1, 0)[0] - plane.c2p(0, 0)[0]
        circle = Circle(radius=radius, color=TEAL, stroke_width=2.5).move_to(plane.c2p(0, 0))
        o = plane.c2p(0, 0)
        self.play(Create(plane), Create(circle), run_time=1.1)

        a0 = Arrow(o, plane.c2p(1, 0), buff=0, color=BLUE, stroke_width=4.5)
        a1 = Arrow(o, plane.c2p(0, 1), buff=0, color=PURPLE, stroke_width=4.5)
        l0 = make_text("|0⟩ = [1, 0]ᵀ", size=20, color=BLUE).next_to(plane.c2p(1, 0), DOWN + RIGHT, buff=0.1)
        l1 = make_text("|1⟩ = [0, 1]ᵀ", size=20, color=PURPLE).next_to(plane.c2p(0, 1), UP, buff=0.1)
        self.play(GrowArrow(a0), GrowArrow(a1), FadeIn(l0, l1), run_time=1.1)

        cap = swap_caption(self, None, "An unnormalized vector [1.6, 1.2]ᵀ has length 2 — its squared amplitudes sum to 4, not 1.")
        raw_arrow = Arrow(o, plane.c2p(1.6, 1.2), buff=0, color=RED, stroke_width=5)
        raw_lbl = make_text("Raw: [1.6, 1.2]ᵀ (||v|| = 2)", size=21, color=RED).move_to(RIGHT * 3.2 + UP * 1.1)
        self.play(GrowArrow(raw_arrow), FadeIn(raw_lbl), run_time=1.2)
        self.wait(1.0)

        cap = swap_caption(self, cap, "Dividing by ||v|| = 2 shrinks it onto the unit circle: [0.8, 0.6]ᵀ (0.64 + 0.36 = 1).")
        norm_arrow = Arrow(o, plane.c2p(0.8, 0.6), buff=0, color=GOLD, stroke_width=5.5)
        norm_lbl = make_text("Normalized: [0.8, 0.6]ᵀ\n|α|² + |β|² = 0.64 + 0.36 = 1.00", size=21, color=GOLD).move_to(RIGHT * 3.3 + UP * 0.2)
        self.play(Transform(raw_arrow, norm_arrow), FadeOut(raw_lbl), FadeIn(norm_lbl), run_time=1.5)
        self.wait(1.2)

        cap = swap_caption(self, cap, "Every valid pure qubit state lives on the unit sphere/circle (|| |ψ⟩ || = 1).")
        self.wait(2.3)


class InnerProductOverlap(Scene):
    """Sweep |psi> around the circle while plotting live overlap <phi|psi> and |<phi|psi>|^2."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Inner Product ⟨φ|ψ⟩: Measuring State Overlap")
        self.play(FadeIn(title, run_time=0.7))

        plane = _plane((-1.3, 1.3, 0.5), (-1.3, 1.3, 0.5), length=4.4, height=4.4).shift(LEFT * 2.1 + DOWN * 0.2)
        o = plane.c2p(0, 0)
        self.play(Create(plane), run_time=0.9)

        a_phi = Arrow(o, plane.c2p(1, 0), buff=0, color=BLUE, stroke_width=5)
        l_phi = make_text("|φ⟩", size=22, color=BLUE).next_to(plane.c2p(1, 0), DOWN, buff=0.14)
        self.play(GrowArrow(a_phi), FadeIn(l_phi), run_time=0.9)

        angle = ValueTracker(0.01)
        a_psi = always_redraw(
            lambda: Arrow(o, plane.c2p(np.cos(angle.get_value()), np.sin(angle.get_value())), buff=0, color=GOLD, stroke_width=5)
        )
        proj_drop = always_redraw(
            lambda: DashedLine(
                plane.c2p(np.cos(angle.get_value()), np.sin(angle.get_value())),
                plane.c2p(np.cos(angle.get_value()), 0),
                color=TEXT_MUTED,
                stroke_width=2.5,
            )
        )
        overlap_seg = always_redraw(
            lambda: Line(o, plane.c2p(np.cos(angle.get_value()), 0), color=TEAL, stroke_width=7)
        )
        readout = always_redraw(
            lambda: VGroup(
                make_text(f"Angle: {np.degrees(angle.get_value()):.0f}°", size=22, color=TEXT_WHITE),
                make_text(f"⟨φ|ψ⟩ = {np.cos(angle.get_value()):+.2f}", size=24, color=TEAL),
                make_text(f"|⟨φ|ψ⟩|² = {np.cos(angle.get_value()) ** 2 * 100:.0f}% overlap", size=22, color=GOLD),
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(RIGHT * 3.0 + UP * 0.3)
        )

        self.add(a_psi, proj_drop, overlap_seg, readout)
        cap = swap_caption(self, None, "At 0°, |ψ⟩ = |φ⟩: complete overlap (⟨φ|ψ⟩ = 1).")
        self.wait(1.0)

        cap = swap_caption(self, cap, "At 45° (e.g. ⟨0|+⟩ = 1/√2 ≈ 0.71), squared overlap is 50%.")
        self.play(angle.animate.set_value(np.pi / 4), run_time=1.8, rate_func=smooth)
        self.wait(1.0)

        cap = swap_caption(self, cap, "At 90°, the perpendicular shadow vanishes: ⟨φ|ψ⟩ = 0 (orthogonal states!).")
        self.play(angle.animate.set_value(np.pi / 2), run_time=1.8, rate_func=smooth)
        self.wait(1.2)

        cap = swap_caption(self, cap, "At 180°, the vectors point opposite (⟨φ|ψ⟩ = -1, indistinguishable from +1 in squared overlap).")
        self.play(angle.animate.set_value(np.pi), run_time=2.0, rate_func=smooth)
        self.wait(2.2)


class MatrixAsTransformation(Scene):
    """3B1B grid transformation with basis vectors and test vector |psi>, then Hadamard."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("2×2 Matrices Transform Every Vector in Space")
        self.play(FadeIn(title, run_time=0.7))

        grid = _plane((-3, 3, 1), (-3, 3, 1), length=5.0, height=5.0).shift(LEFT * 1.4 + DOWN * 0.2)
        bg_grid = grid.copy().set_opacity(0.25)
        o = grid.c2p(0, 0)

        i_vec = Arrow(o, grid.c2p(1, 0), buff=0, color=BLUE, stroke_width=5)
        j_vec = Arrow(o, grid.c2p(0, 1), buff=0, color=TEAL, stroke_width=5)
        psi_vec = Arrow(o, grid.c2p(0.8, 0.6), buff=0, color=GOLD, stroke_width=5)
        group = VGroup(grid, i_vec, j_vec, psi_vec)

        legend = VGroup(
            make_text("Blue: |0⟩ (col 1)", size=20, color=BLUE),
            make_text("Teal: |1⟩ (col 2)", size=20, color=TEAL),
            make_text("Gold: |ψ⟩ = 0.8|0⟩ + 0.6|1⟩", size=20, color=GOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(RIGHT * 3.7 + UP * 0.5)

        self.add(bg_grid)
        self.play(Create(grid), GrowArrow(i_vec), GrowArrow(j_vec), GrowArrow(psi_vec), FadeIn(legend), run_time=1.3)

        cap = swap_caption(self, None, "A general matrix stretches and tilts the grid while keeping lines parallel.")
        mat_shear = np.array([[1.25, 0.55], [0.2, 0.85]])
        self.play(ApplyMatrix(mat_shear, group, about_point=o), run_time=2.3)
        self.wait(1.0)

        cap = swap_caption(self, cap, "Resetting grid—now watch Hadamard H rotate and reflect space rigidly:")
        self.play(ApplyMatrix(np.linalg.inv(mat_shear), group, about_point=o), run_time=1.2)
        h_mat = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
        h_note = make_text("H|0⟩ = |+⟩\nH|1⟩ = |-⟩", size=22, color=TEXT_WHITE).next_to(legend, DOWN, buff=0.4)
        self.play(ApplyMatrix(h_mat, group, about_point=o), FadeIn(h_note), run_time=2.4)
        self.wait(2.5)


class UnitaryPreservesLength(Scene):
    """Side-by-side 3B1B comparison of unitary H vs non-unitary M on unit circle + 8 vectors."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Why Quantum Gates Must Be Unitary (U†U = I)")
        self.play(FadeIn(title, run_time=0.7))

        lp = _plane((-2, 2, 1), (-2, 2, 1), length=3.8, height=3.8).shift(LEFT * 3.1 + DOWN * 0.25)
        rp = _plane((-2, 2, 1), (-2, 2, 1), length=3.8, height=3.8).shift(RIGHT * 3.1 + DOWN * 0.25)
        lo, ro = lp.c2p(0, 0), rp.c2p(0, 0)
        l_rad = lp.c2p(1, 0)[0] - lo[0]
        r_rad = rp.c2p(1, 0)[0] - ro[0]

        l_circ = Circle(radius=l_rad, color=TEAL, stroke_width=3.5).move_to(lo)
        r_circ = Circle(radius=r_rad, color=RED, stroke_width=3.5).move_to(ro)

        l_vecs = VGroup(*[
            Arrow(lo, lp.c2p(np.cos(k * np.pi / 4), np.sin(k * np.pi / 4)), buff=0, color=BLUE, stroke_width=3)
            for k in range(8)
        ])
        r_vecs = VGroup(*[
            Arrow(ro, rp.c2p(np.cos(k * np.pi / 4), np.sin(k * np.pi / 4)), buff=0, color=GOLD, stroke_width=3)
            for k in range(8)
        ])

        l_lbl = make_text("Unitary H (|λ| = 1)", size=22, color=TEAL).next_to(lp, UP, buff=0.16)
        r_lbl = make_text("Non-Unitary M (λ = 1, 0.5)", size=22, color=RED).next_to(rp, UP, buff=0.16)

        self.play(
            Create(lp), Create(rp), Create(l_circ), Create(r_circ),
            FadeIn(l_vecs, r_vecs, l_lbl, r_lbl), run_time=1.3
        )

        cap = swap_caption(self, None, "Every state on the circle has probability 1. Watch both operators act on all 8 vectors!")
        h_mat = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
        m_mat = np.array([[1.2, 0.4], [0.0, 0.5]])
        self.play(
            ApplyMatrix(h_mat, VGroup(lp, l_circ, l_vecs), about_point=lo),
            ApplyMatrix(m_mat, VGroup(rp, r_circ, r_vecs), about_point=ro),
            run_time=2.8,
        )
        cap = swap_caption(self, cap, "Unitary H keeps every arrow length = 1. Non-unitary M squashes vectors, breaking probability!")
        self.wait(2.5)


class EigenvectorsSurviveTransform(Scene):
    """Show 8 vectors transforming under Pauli-X while eigenvectors |+> and |-> stay on their spans."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Eigenvectors Stay on Their Span Lines")
        self.play(FadeIn(title, run_time=0.7))

        plane = _plane((-2, 2, 1), (-2, 2, 1), length=4.6, height=4.6).shift(LEFT * 1.8 + DOWN * 0.2)
        o = plane.c2p(0, 0)
        self.play(Create(plane), run_time=0.9)

        # Pauli X reflects across 45 deg line: eigenvectors are |+> (45 deg, +1) and |-> (135 deg, -1)
        s2 = 1 / np.sqrt(2)
        span_plus = DashedLine(plane.c2p(-1.5, -1.5), plane.c2p(1.5, 1.5), color=TEAL, stroke_width=2.5)
        span_minus = DashedLine(plane.c2p(1.5, -1.5), plane.c2p(-1.5, 1.5), color=PURPLE, stroke_width=2.5)
        span_0 = DashedLine(plane.c2p(-1.6, 0), plane.c2p(1.6, 0), color=GOLD, stroke_width=2.0)

        others = VGroup(*[
            Arrow(o, plane.c2p(np.cos(a), np.sin(a)), buff=0, color=GRID_COLOR, stroke_width=2.5)
            for a in [np.pi / 6, np.pi / 3, 2 * np.pi / 3, 5 * np.pi / 6]
        ])
        v_plus = Arrow(o, plane.c2p(s2, s2), buff=0, color=TEAL, stroke_width=5.5)
        v_minus = Arrow(o, plane.c2p(-s2, s2), buff=0, color=PURPLE, stroke_width=5.5)
        v_0 = Arrow(o, plane.c2p(1, 0), buff=0, color=GOLD, stroke_width=5.5)

        legend = VGroup(
            make_text("Apply Pauli-X = [[0, 1], [1, 0]]:", size=22, color=TEXT_WHITE),
            make_text("  Teal |+⟩:  X|+⟩ = +1|+⟩  (fixed)", size=20, color=TEAL),
            make_text("  Purple |-⟩: X|-⟩ = -1|-⟩  (flips on line)", size=20, color=PURPLE),
            make_text("  Gold |0⟩:  rotates to |1⟩  (off axis!)", size=20, color=GOLD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(RIGHT * 3.2 + UP * 0.3)

        self.play(
            Create(span_plus), Create(span_minus), Create(span_0),
            FadeIn(others, legend), GrowArrow(v_plus), GrowArrow(v_minus), GrowArrow(v_0),
            run_time=1.4,
        )
        cap = swap_caption(self, None, "Apply Pauli-X (reflection across the 45° line): watch which vectors leave their span.")
        x_mat = np.array([[0, 1], [1, 0]])
        self.play(ApplyMatrix(x_mat, VGroup(others, v_plus, v_minus, v_0), about_point=o), run_time=2.5)
        cap = swap_caption(self, cap, "|+⟩ stays put (λ=+1) and |-⟩ reverses along its own line (λ=-1); all others swing off!")
        self.wait(2.5)


class TensorProductBuild(Scene):
    """Animate Kronecker block expansion and 2^n exponential dimension growth."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Tensor Products (⊗) & Exponential State Space")
        self.play(FadeIn(title, run_time=0.7))

        step1 = make_text("|a⟩ ⊗ |b⟩  =  [a₀, a₁]ᵀ ⊗ [b₀, b₁]ᵀ  =  [ a₀|b⟩ ,  a₁|b⟩ ]ᵀ", size=23, color=BLUE).shift(UP * 2.0)
        step2 = make_text("Example: |0⟩ ⊗ |1⟩  =  [1·[0,1],  0·[0,1]]ᵀ  =  [0, 1, 0, 0]ᵀ  =  |01⟩", size=22, color=GOLD).shift(UP * 1.4)

        cap = swap_caption(self, None, "Tensor product multiplies each entry of |a⟩ by the entire vector |b⟩.")
        self.play(FadeIn(step1), run_time=1.2)
        self.play(FadeIn(step2), run_time=1.2)
        self.wait(1.0)

        base_y = -2.1
        baseline = Line(LEFT * 4.5 + UP * base_y, RIGHT * 4.5 + UP * base_y, color=AXIS_COLOR, stroke_width=2.5)
        specs = [
            (-3.1, 0.35, BLUE, "1 Qubit", "2"),
            (-1.0, 0.70, TEAL, "2 Qubits", "4"),
            (1.1, 1.40, PURPLE, "3 Qubits", "8"),
            (3.2, 2.55, GOLD, "4 Qubits", "16 amplitudes"),
        ]
        bars, lbls = VGroup(), VGroup()
        for xp, h, col, name, top in specs:
            rect = Rectangle(width=1.0, height=h, color=col, fill_color=col, fill_opacity=0.85)
            rect.move_to(RIGHT * xp + UP * (base_y + h / 2))
            bars.add(rect)
            lbls.add(make_text(name, size=19, color=TEXT_WHITE).next_to(rect, DOWN, buff=0.16))
            lbls.add(make_text(top, size=19, color=col).next_to(rect, UP, buff=0.12))

        cap = swap_caption(self, cap, "Adding just 1 qubit doubles vector length (2ⁿ): 50 qubits require ~1.12 × 10¹⁵ amplitudes!")
        self.play(Create(baseline), FadeIn(bars, lbls), run_time=1.8)
        self.wait(2.5)


class EntangledNotAProduct(Scene):
    """Show algebra contradiction + rank-2 coefficient matrix for Bell state |Phi+>."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Why Entangled States Cannot Factor Into |a⟩ ⊗ |b⟩")
        self.play(FadeIn(title, run_time=0.7))

        left_box = VGroup(
            make_text("Product State: |0+⟩", size=23, color=TEAL),
            make_text("[1/√2, 1/√2, 0, 0]ᵀ", size=20, color=TEXT_MUTED),
            make_text("2×2 Coefficient Matrix:", size=20, color=TEXT_WHITE),
            make_text("[ 1/√2   1/√2 ]\n[  0      0   ]", size=23, color=TEAL),
            make_text("Rank = 1  ⇒  |0⟩ ⊗ |+⟩", size=21, color=TEAL),
        ).arrange(DOWN, buff=0.22).shift(LEFT * 3.3 + DOWN * 0.05)

        right_box = VGroup(
            make_text("Bell State: |Φ⁺⟩", size=23, color=PURPLE),
            make_text("[1/√2, 0, 0, 1/√2]ᵀ", size=20, color=TEXT_MUTED),
            make_text("2×2 Coefficient Matrix:", size=20, color=TEXT_WHITE),
            make_text("[ 1/√2    0   ]\n[  0    1/√2  ]", size=23, color=PURPLE),
            make_text("Rank = 2  ⇒  Entangled!", size=21, color=GOLD),
        ).arrange(DOWN, buff=0.22).shift(RIGHT * 3.3 + DOWN * 0.05)

        cap = swap_caption(self, None, "Any separable state |a⟩⊗|b⟩ has dependent rows (matrix rank 1), like |0+⟩ on the left.")
        self.play(FadeIn(left_box), run_time=1.4)
        self.wait(1.2)

        cap = swap_caption(self, cap, "For |Φ⁺⟩: a₀b₀ ≠ 0 and a₁b₁ ≠ 0 would force a₀b₁ ≠ 0, contradicting 0! Its matrix has rank 2.")
        self.play(FadeIn(right_box), run_time=1.4)
        rect = SurroundingRectangle(right_box[3], color=GOLD, buff=0.14)
        self.play(Create(rect), run_time=0.9)
        self.wait(2.5)
