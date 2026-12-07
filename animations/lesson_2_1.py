"""3Blue1Brown-style Manim animations for Lesson 2.1: Classical vs. Quantum Probability."""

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
    Polygon,
    Rectangle,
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


def _bar(width: float, height: float, color: str) -> Rectangle:
    h = max(0.03, float(height))
    return Rectangle(width=width, height=h, fill_color=color, fill_opacity=0.85, stroke_color=TEXT_WHITE, stroke_width=1.4)


class ProbabilityVsAmplitude(Scene):
    """Compare 1-D positive probability bars against 2-D complex amplitudes adding tip-to-tail."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Classical Probabilities Add; Quantum Amplitudes Interfere")
        self.play(FadeIn(title, run_time=0.7))

        # Left column: Classical 1-D non-negative bars
        left_hdr = make_text("Classical (p >= 0)", size=22, color=GOLD).move_to(LEFT * 3.3 + UP * 2.1)
        base_l = Line(LEFT * 5.2 + DOWN * 1.1, LEFT * 1.4 + DOWN * 1.1, color=AXIS_COLOR, stroke_width=2)
        b_p1 = _bar(0.7, 0.75, GOLD).next_to(base_l.get_left() + RIGHT * 0.65, UP, buff=0)
        b_p2 = _bar(0.7, 0.75, TEAL).next_to(base_l.get_left() + RIGHT * 1.65, UP, buff=0)
        b_sum = _bar(0.7, 1.50, BLUE).next_to(base_l.get_left() + RIGHT * 2.85, UP, buff=0)
        l_lbls = VGroup(
            make_text("p1=0.25", size=16, color=GOLD).next_to(b_p1, DOWN, buff=0.14),
            make_text("p2=0.25", size=16, color=TEAL).next_to(b_p2, DOWN, buff=0.14),
            make_text("sum=0.50", size=16, color=BLUE).next_to(b_sum, DOWN, buff=0.14),
        )

        # Right column: Quantum 2-D arrows + |psi1 + psi2|^2 meter
        right_hdr = make_text("Quantum (psi in C)", size=22, color=BLUE).move_to(RIGHT * 3.0 + UP * 2.1)
        axes_origin = RIGHT * 2.2 + DOWN * 0.05
        ring = Arc(radius=1.1, start_angle=0, angle=2 * np.pi, color=AXIS_COLOR, stroke_width=1.4).move_to(axes_origin)

        phi_tr = ValueTracker(0.0)
        vec_scale = 0.65

        def make_arrows() -> VGroup:
            phi = phi_tr.get_value()
            p0 = axes_origin
            p1 = p0 + np.array([vec_scale, 0.0, 0.0])
            p2 = p1 + np.array([vec_scale * np.cos(phi), vec_scale * np.sin(phi), 0.0])
            a1 = Arrow(p0, p1, buff=0, color=GOLD, stroke_width=4, max_tip_length_to_length_ratio=0.18)
            a2 = Arrow(p1, p2, buff=0, color=TEAL, stroke_width=4, max_tip_length_to_length_ratio=0.18)
            res = Arrow(p0, p2, buff=0, color=PURPLE, stroke_width=5, max_tip_length_to_length_ratio=0.16)
            return VGroup(a1, a2, res)

        arrows = always_redraw(make_arrows)

        bar_base = RIGHT * 4.8 + DOWN * 1.1
        bar_line = Line(bar_base + LEFT * 0.6, bar_base + RIGHT * 0.6, color=AXIS_COLOR, stroke_width=2)

        def make_qbar() -> VGroup:
            phi = phi_tr.get_value()
            prob = (0.5 + 0.5 * np.cos(phi))  # |0.5 + 0.5 e^{i*phi}|^2 normalized to max 1.0 -> actually 0.25*|1+e^{iphi}|^2 = cos^2(phi/2)
            # Show height proportional to P in [0, 1.0], where 0.50 classical corresponds to 1.50 units -> scale 3.0
            bar = _bar(0.75, 2.4 * prob, PURPLE).next_to(bar_base, UP, buff=0)
            lbl = make_text(f"P={prob:.2f}", size=17, color=TEXT_WHITE).next_to(bar_line, DOWN, buff=0.14)
            return VGroup(bar, lbl)

        qbar = always_redraw(make_qbar)
        divider = DashedLine(UP * 2.3, DOWN * 1.8, color=AXIS_COLOR, stroke_width=1.5).move_to(LEFT * 0.2 + UP * 0.25)

        cap = swap_caption(self, None, "Classically, two positive chances always add up (0.25 + 0.25 = 0.50).")
        self.play(
            FadeIn(left_hdr), FadeIn(right_hdr), Create(divider),
            Create(base_l), FadeIn(b_p1), FadeIn(b_p2), FadeIn(b_sum), FadeIn(l_lbls),
            Create(ring), Create(bar_line), FadeIn(arrows), FadeIn(qbar),
            run_time=1.4,
        )
        self.wait(1.0)

        cap = swap_caption(self, cap, "Aligned arrows double the amplitude and quadruple the probability (P = 1.00)!")
        self.wait(1.2)

        cap = swap_caption(self, cap, "Flip one arrow by 180 degrees (pi): equal amplitudes cancel to ZERO!")
        self.play(phi_tr.animate.set_value(np.pi), run_time=3.0, rate_func=smooth)
        self.wait(1.6)

        cap = swap_caption(self, cap, "Amplitudes add first as 2-D arrows, then length squared gives probability.")
        self.play(phi_tr.animate.set_value(2 * np.pi), run_time=3.0, rate_func=smooth)
        self.wait(2.0)


class CoinInterference(Scene):
    """Contrast a classical unbiased coin flip (50/50 twice) against the Hadamard quantum coin."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Classical Coin vs. Quantum Coin (Hadamard Interference)")
        self.play(FadeIn(title, run_time=0.7))

        # Classical tree (top) and Quantum tree (bottom)
        cl_lbl = make_text("Classical Coin (twice -> always 50/50):", size=20, color=GOLD).to_edge(LEFT, buff=0.7).shift(UP * 1.9)
        c_start = make_text("Heads", size=18, color=TEXT_WHITE).move_to(LEFT * 4.5 + UP * 1.15)
        c_h1 = make_text("H (0.5)", size=17, color=GOLD).move_to(LEFT * 1.2 + UP * 1.55)
        c_t1 = make_text("T (0.5)", size=17, color=TEAL).move_to(LEFT * 1.2 + UP * 0.75)
        c_out_h = make_text("H: 0.25 + 0.25 = 50%", size=18, color=TEXT_WHITE).move_to(RIGHT * 3.0 + UP * 1.55)
        c_out_t = make_text("T: 0.25 + 0.25 = 50%", size=18, color=TEXT_WHITE).move_to(RIGHT * 3.0 + UP * 0.75)
        c_lines = VGroup(
            Line(c_start.get_right() + RIGHT * 0.1, c_h1.get_left() + LEFT * 0.1, color=GOLD),
            Line(c_start.get_right() + RIGHT * 0.1, c_t1.get_left() + LEFT * 0.1, color=TEAL),
            Line(c_h1.get_right() + RIGHT * 0.1, c_out_h.get_left() + LEFT * 0.1, color=GOLD),
            Line(c_h1.get_right() + RIGHT * 0.1, c_out_t.get_left() + LEFT * 0.1, color=GOLD),
            Line(c_t1.get_right() + RIGHT * 0.1, c_out_h.get_left() + LEFT * 0.1, color=TEAL),
            Line(c_t1.get_right() + RIGHT * 0.1, c_out_t.get_left() + LEFT * 0.1, color=TEAL),
        )

        q_lbl = make_text("Quantum Coin H (twice -> deterministic 100% |0>!):", size=20, color=BLUE).to_edge(LEFT, buff=0.7).shift(DOWN * 0.15)
        q_start = make_text("|0>", size=20, color=TEXT_WHITE).move_to(LEFT * 4.5 + DOWN * 1.15)
        q_0 = make_text("|0> (+1/sqrt2)", size=17, color=BLUE).move_to(LEFT * 1.2 + DOWN * 0.7)
        q_1 = make_text("|1> (+1/sqrt2)", size=17, color=TEAL).move_to(LEFT * 1.2 + DOWN * 1.65)
        q_out_0 = make_text("|0>: (+1/2) + (+1/2) = 100%", size=18, color=BLUE).move_to(RIGHT * 3.2 + DOWN * 0.7)
        q_out_1 = make_text("|1>: (+1/2) + (-1/2) = 0%", size=18, color=RED).move_to(RIGHT * 3.2 + DOWN * 1.65)
        q_lines = VGroup(
            Line(q_start.get_right() + RIGHT * 0.1, q_0.get_left() + LEFT * 0.1, color=BLUE),
            Line(q_start.get_right() + RIGHT * 0.1, q_1.get_left() + LEFT * 0.1, color=TEAL),
            Line(q_0.get_right() + RIGHT * 0.1, q_out_0.get_left() + LEFT * 0.1, color=BLUE),
            Line(q_0.get_right() + RIGHT * 0.1, q_out_1.get_left() + LEFT * 0.1, color=BLUE),
            Line(q_1.get_right() + RIGHT * 0.1, q_out_0.get_left() + LEFT * 0.1, color=TEAL),
            DashedLine(q_1.get_right() + RIGHT * 0.1, q_out_1.get_left() + LEFT * 0.1, color=RED),
        )

        cap = swap_caption(self, None, "Flipping a classical fair coin twice leaves it 50% Heads, 50% Tails.")
        self.play(FadeIn(cl_lbl), FadeIn(c_start), FadeIn(c_h1), FadeIn(c_t1), Create(c_lines), FadeIn(c_out_h), FadeIn(c_out_t), run_time=1.8)
        self.wait(1.3)

        cap = swap_caption(self, cap, "Step 1 of Hadamard H puts |0> into an equal superposition of |0> and |1>.")
        self.play(FadeIn(q_lbl), FadeIn(q_start), Create(q_lines[:2]), FadeIn(q_0), FadeIn(q_1), run_time=1.4)
        self.wait(1.2)

        cap = swap_caption(self, cap, "Step 2 flips the sign on |1> -> |1> (-1/2), cancelling |1> completely! H*H = I.")
        self.play(Create(q_lines[2:]), FadeIn(q_out_0), FadeIn(q_out_1), run_time=1.8)
        self.wait(2.2)


class PhaseCancelsPaths(Scene):
    """Animate resultant path amplitude |1 + e^{i*phi}|/2 and output P = cos^2(phi/2)."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Sweeping Relative Phase Sweeps Output Probability")
        self.play(FadeIn(title, run_time=0.7))

        phi_tr = ValueTracker(0.0)
        origin = LEFT * 3.1 + DOWN * 0.1
        circle = Arc(radius=1.55, start_angle=0, angle=2 * np.pi, color=AXIS_COLOR, stroke_width=1.4).move_to(origin)

        def get_phasors() -> VGroup:
            phi = phi_tr.get_value()
            r = 0.8
            p0 = origin
            p1 = p0 + np.array([r, 0.0, 0.0])
            p2 = p1 + np.array([r * np.cos(phi), r * np.sin(phi), 0.0])
            v1 = Arrow(p0, p1, buff=0, color=BLUE, stroke_width=4, max_tip_length_to_length_ratio=0.18)
            v2 = Arrow(p1, p2, buff=0, color=TEAL, stroke_width=4, max_tip_length_to_length_ratio=0.18)
            vres = Arrow(p0, p2, buff=0, color=GOLD, stroke_width=5, max_tip_length_to_length_ratio=0.16)
            return VGroup(v1, v2, vres)

        phasors = always_redraw(get_phasors)

        axes = Axes(
            x_range=[0, 2 * np.pi, np.pi / 2],
            y_range=[0, 1.15, 0.25],
            x_length=5.6,
            y_length=3.3,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
        ).shift(RIGHT * 2.5 + DOWN * 0.1)

        xs = np.linspace(0, 2 * np.pi, 300)
        curve = axes.plot_line_graph(xs, np.cos(xs / 2.0) ** 2, add_vertex_dots=False, line_color=GOLD, stroke_width=3.2)

        def get_marker() -> VGroup:
            phi = phi_tr.get_value()
            p_val = float(np.cos(phi / 2.0) ** 2)
            dot = Dot(axes.c2p(phi, p_val), color=GOLD, radius=0.09)
            lbl = make_text(f"phi={phi / np.pi:.2f}pi   P={p_val:.2f}", size=19, color=TEXT_WHITE).next_to(axes, UP, buff=0.2)
            return VGroup(dot, lbl)

        marker = always_redraw(get_marker)
        x_lbl = make_text("Relative phase phi (0 to 2pi)", size=17, color=TEXT_MUTED).next_to(axes.x_axis, DOWN, buff=0.2)
        y_lbl = make_text("P = cos^2(phi/2)", size=17, color=GOLD).next_to(axes.y_axis, UP, buff=0.12)

        cap = swap_caption(self, None, "At phi = 0, both path arrows align and output probability reaches 100%.")
        self.play(Create(circle), FadeIn(phasors), Create(axes), Create(curve), FadeIn(marker), FadeIn(x_lbl), FadeIn(y_lbl), run_time=1.5)
        self.wait(1.0)

        cap = swap_caption(self, cap, "As relative phase reaches pi, the second arrow reverses and cancels the first.")
        self.play(phi_tr.animate.set_value(np.pi), run_time=3.0, rate_func=smooth)
        self.wait(1.0)

        cap = swap_caption(self, cap, "Continuing to 2pi restores alignment -> interference is periodic in phase!")
        self.play(phi_tr.animate.set_value(2 * np.pi), run_time=3.0, rate_func=smooth)
        self.wait(2.0)
