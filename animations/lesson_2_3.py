"""3Blue1Brown-style Manim animations for Lesson 2.3: Polarization & Mach-Zehnder Interferometer."""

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
    Circle,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Line,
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


class MalusProjection(Scene):
    """Visualize vector projection cos(theta) and intensity cos^2(theta) as polarizer rotates."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Malus's Law: Project Amplitude, Then Square")
        self.play(FadeIn(title, run_time=0.7))

        theta_tr = ValueTracker(0.0)
        origin = LEFT * 3.1 + DOWN * 0.1
        ring = Circle(radius=1.7, color=AXIS_COLOR, stroke_width=1.4).move_to(origin)
        e_in = Arrow(origin, origin + UP * 1.65, buff=0, color=GOLD, stroke_width=5, max_tip_length_to_length_ratio=0.16)
        in_lbl = make_text("Input E (0 deg)", size=17, color=GOLD).next_to(e_in, UP, buff=0.12)

        def get_proj() -> VGroup:
            th = theta_tr.get_value()
            # Axis tilted by th from vertical UP
            ux = np.sin(th)
            uy = np.cos(th)
            axis_dir = np.array([ux, uy, 0.0])
            axis_line = DashedLine(origin - 1.85 * axis_dir, origin + 1.85 * axis_dir, color=TEAL, stroke_width=2.5)
            amp = float(np.cos(th))
            proj_tip = origin + (1.65 * amp) * axis_dir
            proj_arrow = Arrow(origin, proj_tip, buff=0, color=BLUE, stroke_width=5, max_tip_length_to_length_ratio=0.18) if abs(amp) > 0.06 else Dot(origin, color=RED, radius=0.07)
            drop = DashedLine(origin + UP * 1.65, proj_tip, color=TEXT_MUTED, stroke_width=1.6)
            return VGroup(axis_line, drop, proj_arrow)

        proj_grp = always_redraw(get_proj)

        axes = Axes(
            x_range=[0, 90, 30],
            y_range=[0, 1.15, 0.25],
            x_length=5.3,
            y_length=3.3,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
        ).shift(RIGHT * 2.6 + DOWN * 0.1)
        degs = np.linspace(0, 90, 200)
        curve = axes.plot_line_graph(degs, np.cos(np.deg2rad(degs)) ** 2, add_vertex_dots=False, line_color=BLUE, stroke_width=3.2)

        def get_marker() -> VGroup:
            th = theta_tr.get_value()
            deg = np.rad2deg(th)
            inten = float(np.cos(th) ** 2)
            dot = Dot(axes.c2p(deg, inten), color=GOLD, radius=0.09)
            lbl = make_text(f"theta={deg:.0f} deg   I={inten:.2f}", size=19, color=TEXT_WHITE).next_to(axes, UP, buff=0.2)
            return VGroup(dot, lbl)

        marker = always_redraw(get_marker)
        xlbl = make_text("Filter angle theta (0 -> 90 deg)", size=17, color=TEXT_MUTED).next_to(axes.x_axis, DOWN, buff=0.2)
        ylbl = make_text("I = cos^2(theta)", size=17, color=BLUE).next_to(axes.y_axis, UP, buff=0.12)

        cap = swap_caption(self, None, "A linear polarizer keeps only the amplitude component parallel to its axis.")
        self.play(Create(ring), FadeIn(e_in), FadeIn(in_lbl), FadeIn(proj_grp), Create(axes), Create(curve), FadeIn(marker), FadeIn(xlbl), FadeIn(ylbl), run_time=1.6)
        self.wait(1.0)

        cap = swap_caption(self, cap, "At 45 deg, amplitude shrinks to 1/sqrt(2), so transmitted intensity is (1/sqrt(2))^2 = 50%.")
        self.play(theta_tr.animate.set_value(np.pi / 4), run_time=2.5, rate_func=smooth)
        self.wait(1.2)

        cap = swap_caption(self, cap, "At 90 deg, the projection vanishes -> orthogonal polarizers block 100% of light.")
        self.play(theta_tr.animate.set_value(np.pi / 2), run_time=2.5, rate_func=smooth)
        self.wait(2.2)


class ThreePolarizers(Scene):
    """Show 0 -> 90 transmitting 0%, then inserting a middle 45 deg polarizer restores 25% (12.5% of unpolarized)."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("The Three-Polarizer Surprise: Adding a Filter Lets Light Through")
        self.play(FadeIn(title, run_time=0.7))

        # Three filter frames at x = -3.8, 0.0, 3.8
        p1 = Square(side_length=1.6, color=GOLD, stroke_width=3).move_to(LEFT * 3.8 + UP * 0.25)
        l1 = Line(p1.get_bottom() + UP * 0.2, p1.get_top() + DOWN * 0.2, color=GOLD, stroke_width=4)
        t1 = make_text("P1: 0 deg\nI = 50%", size=17, color=GOLD).next_to(p1, DOWN, buff=0.22)

        p3 = Square(side_length=1.6, color=TEAL, stroke_width=3).move_to(RIGHT * 3.8 + UP * 0.25)
        l3 = Line(p3.get_left() + RIGHT * 0.2, p3.get_right() + LEFT * 0.2, color=TEAL, stroke_width=4)
        t3_dark = make_text("P3: 90 deg\nOutput = 0%", size=17, color=RED).next_to(p3, DOWN, buff=0.22)

        beam1 = Line(LEFT * 5.6 + UP * 0.25, p1.get_left(), color=TEXT_WHITE, stroke_width=6)
        beam_mid_dark = Line(p1.get_right(), p3.get_left(), color=GOLD, stroke_width=4.5)
        beam_out_zero = DashedLine(p3.get_right(), RIGHT * 5.6 + UP * 0.25, color=RED, stroke_width=1.5)

        cap = swap_caption(self, None, "P1 (0 deg) passes 50% of unpolarized light; crossed P3 (90 deg) blocks it completely (0%).")
        self.play(Create(beam1), FadeIn(p1), Create(l1), FadeIn(t1), Create(beam_mid_dark), FadeIn(p3), Create(l3), FadeIn(t3_dark), Create(beam_out_zero), run_time=1.8)
        self.wait(1.4)

        # Insert P2 at 45 deg
        p2 = Square(side_length=1.6, color=BLUE, stroke_width=3).move_to(UP * 0.25)
        l2 = Line(p2.get_corner(DOWN + LEFT) + np.array([0.25, 0.25, 0]), p2.get_corner(UP + RIGHT) + np.array([-0.25, -0.25, 0]), color=BLUE, stroke_width=4)
        t2 = make_text("P2: 45 deg\nI = 25% (x cos^2 45)", size=17, color=BLUE).next_to(p2, DOWN, buff=0.22)

        beam_12 = Line(p1.get_right(), p2.get_left(), color=GOLD, stroke_width=4.5)
        beam_23 = Line(p2.get_right(), p3.get_left(), color=BLUE, stroke_width=3.2)
        beam_out_live = Line(p3.get_right(), RIGHT * 5.6 + UP * 0.25, color=TEAL, stroke_width=2.6)
        t3_live = make_text("P3: 90 deg\nOutput = 12.5%!", size=17, color=TEAL).next_to(p3, DOWN, buff=0.22)

        cap = swap_caption(self, cap, "Insert P2 at 45 deg: it projects the beam onto a diagonal, unlocking a component along 90 deg!")
        self.play(
            FadeOut(beam_mid_dark), FadeOut(beam_out_zero),
            FadeIn(p2), Create(l2), FadeIn(t2),
            Create(beam_12), Create(beam_23), Create(beam_out_live),
            Transform(t3_dark, t3_live),
            run_time=2.0,
        )
        self.wait(1.2)

        cap = swap_caption(self, cap, "Each 45 deg step projects amplitude by 1/sqrt(2), so 50% -> 25% -> 12.5% exits.")
        self.wait(2.2)


class MachZehnderOpen(Scene):
    """Mach-Zehnder bench (H - P(phi) - H) with rotating arm phase arrow and live D0/D1 meters."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Mach-Zehnder Interferometer = Qiskit H - P(phi) - H")
        self.play(FadeIn(title, run_time=0.7))

        # Optical bench layout on left/center
        bs1 = Line(LEFT * 3.8 + DOWN * 0.4, LEFT * 3.0 + UP * 0.4, color=BLUE, stroke_width=4)
        bs2 = Line(RIGHT * 0.6 + UP * 0.9, RIGHT * 1.4 + UP * 1.7, color=BLUE, stroke_width=4)
        m_top = Line(LEFT * 3.8 + UP * 0.9, LEFT * 3.0 + UP * 1.7, color=TEXT_MUTED, stroke_width=4)
        m_bot = Line(RIGHT * 0.6 + DOWN * 0.4, RIGHT * 1.4 + UP * 0.4, color=TEXT_MUTED, stroke_width=4)

        p_in = Line(LEFT * 5.2, LEFT * 3.4, color=GOLD, stroke_width=3)
        p_up1 = Line(LEFT * 3.4, LEFT * 3.4 + UP * 1.3, color=GOLD, stroke_width=3)
        p_up2 = Line(LEFT * 3.4 + UP * 1.3, RIGHT * 1.0 + UP * 1.3, color=GOLD, stroke_width=3)
        p_lo1 = Line(LEFT * 3.4, RIGHT * 1.0, color=TEAL, stroke_width=3)
        p_lo2 = Line(RIGHT * 1.0, RIGHT * 1.0 + UP * 1.3, color=TEAL, stroke_width=3)
        p_d0 = Line(RIGHT * 1.0 + UP * 1.3, RIGHT * 2.5 + UP * 1.3, color=BLUE, stroke_width=3)
        p_d1 = Line(RIGHT * 1.0 + UP * 1.3, RIGHT * 1.0 + UP * 2.35, color=PURPLE, stroke_width=3)

        phase_box = Rectangle(width=0.75, height=0.45, color=PURPLE, fill_color=PURPLE, fill_opacity=0.25, stroke_width=2.5).move_to(LEFT * 1.2)
        bench = VGroup(p_in, p_up1, p_up2, p_lo1, p_lo2, p_d0, p_d1, bs1, bs2, m_top, m_bot, phase_box)
        bench_lbls = VGroup(
            make_text("|0>", size=18, color=GOLD).next_to(p_in, LEFT, buff=0.1),
            make_text("BS1 (H)", size=16, color=BLUE).next_to(bs1, DOWN, buff=0.14),
            make_text("BS2 (H)", size=16, color=BLUE).next_to(bs2, UP + LEFT, buff=0.05),
            make_text("phi", size=17, color=PURPLE).move_to(phase_box),
            make_text("D0", size=18, color=BLUE).next_to(p_d0, RIGHT, buff=0.1),
            make_text("D1", size=18, color=PURPLE).next_to(p_d1, UP, buff=0.08),
        )

        phi_tr = ValueTracker(0.0)
        bar_base = RIGHT * 4.3 + DOWN * 1.2
        base_line = Line(bar_base + LEFT * 1.1, bar_base + RIGHT * 1.1, color=AXIS_COLOR, stroke_width=2)

        def get_meters() -> VGroup:
            phi = phi_tr.get_value()
            p0 = float(np.cos(phi / 2.0) ** 2)
            p1 = float(np.sin(phi / 2.0) ** 2)
            h0 = max(0.03, 2.5 * p0)
            h1 = max(0.03, 2.5 * p1)
            b0 = Rectangle(width=0.75, height=h0, fill_color=BLUE, fill_opacity=0.85, stroke_color=TEXT_WHITE, stroke_width=1.4).next_to(bar_base + LEFT * 0.55, UP, buff=0)
            b1 = Rectangle(width=0.75, height=h1, fill_color=PURPLE, fill_opacity=0.85, stroke_color=TEXT_WHITE, stroke_width=1.4).next_to(bar_base + RIGHT * 0.55, UP, buff=0)
            t0 = make_text(f"D0\n{p0*100:.0f}%", size=16, color=BLUE).next_to(bar_base + LEFT * 0.55, DOWN, buff=0.14)
            t1 = make_text(f"D1\n{p1*100:.0f}%", size=16, color=PURPLE).next_to(bar_base + RIGHT * 0.55, DOWN, buff=0.14)
            hd = make_text(f"phi = {phi / np.pi:.2f}pi", size=20, color=TEXT_WHITE).move_to(RIGHT * 4.3 + UP * 1.9)
            return VGroup(b0, b1, t0, t1, hd)

        meters = always_redraw(get_meters)

        cap = swap_caption(self, None, "At phi = 0, both arm amplitudes combine constructively into D0 (100%) and cancel at D1 (0%).")
        self.play(Create(bench), FadeIn(bench_lbls), Create(base_line), FadeIn(meters), run_time=1.6)
        self.wait(1.2)

        cap = swap_caption(self, cap, "As phase shift phi reaches pi (like a Z gate), H-Z-H = X routes 100% of photons into D1!")
        self.play(phi_tr.animate.set_value(np.pi), run_time=3.0, rate_func=smooth)
        self.wait(1.3)

        cap = swap_caption(self, cap, "Rotating to 2pi swings interference smoothly back to D0.")
        self.play(phi_tr.animate.set_value(2 * np.pi), run_time=3.0, rate_func=smooth)
        self.wait(2.0)


class MachZehnderBlocked(Scene):
    """Block the lower arm: interference dies -> 25% D0, 25% D1, 50% absorbed."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Block One Arm: Which-Path Knowledge Kills Interference")
        self.play(FadeIn(title, run_time=0.7))

        bs1 = Line(LEFT * 3.8 + DOWN * 0.4, LEFT * 3.0 + UP * 0.4, color=BLUE, stroke_width=4)
        bs2 = Line(RIGHT * 0.6 + UP * 0.9, RIGHT * 1.4 + UP * 1.7, color=BLUE, stroke_width=4)
        m_top = Line(LEFT * 3.8 + UP * 0.9, LEFT * 3.0 + UP * 1.7, color=TEXT_MUTED, stroke_width=4)
        p_in = Line(LEFT * 5.2, LEFT * 3.4, color=GOLD, stroke_width=3)
        p_up1 = Line(LEFT * 3.4, LEFT * 3.4 + UP * 1.3, color=GOLD, stroke_width=3)
        p_up2 = Line(LEFT * 3.4 + UP * 1.3, RIGHT * 1.0 + UP * 1.3, color=GOLD, stroke_width=3)
        p_lo1 = Line(LEFT * 3.4, LEFT * 1.3, color=TEAL, stroke_width=3)
        p_lo_dead = DashedLine(LEFT * 1.1, RIGHT * 1.0, color=RED, stroke_width=1.8)
        p_lo_dead2 = DashedLine(RIGHT * 1.0, RIGHT * 1.0 + UP * 1.3, color=RED, stroke_width=1.8)
        p_d0 = Line(RIGHT * 1.0 + UP * 1.3, RIGHT * 2.5 + UP * 1.3, color=BLUE, stroke_width=2.5)
        p_d1 = Line(RIGHT * 1.0 + UP * 1.3, RIGHT * 1.0 + UP * 2.35, color=PURPLE, stroke_width=2.5)

        blocker = Rectangle(width=0.35, height=0.85, color=RED, fill_color=RED, fill_opacity=0.85).move_to(LEFT * 1.2)
        blk_lbl = make_text("BLOCKED\n(50%)", size=15, color=RED).next_to(blocker, DOWN, buff=0.14)

        lbls = VGroup(
            make_text("|0>", size=18, color=GOLD).next_to(p_in, LEFT, buff=0.1),
            make_text("D0", size=18, color=BLUE).next_to(p_d0, RIGHT, buff=0.1),
            make_text("D1", size=18, color=PURPLE).next_to(p_d1, UP, buff=0.08),
        )

        # Static 25 / 25 / 50 bars
        bar_base = RIGHT * 4.4 + DOWN * 1.2
        base_line = Line(bar_base + LEFT * 1.4, bar_base + RIGHT * 1.4, color=AXIS_COLOR, stroke_width=2)
        b_d0 = Rectangle(width=0.65, height=0.75, fill_color=BLUE, fill_opacity=0.85, stroke_color=TEXT_WHITE, stroke_width=1.4).next_to(bar_base + LEFT * 0.9, UP, buff=0)
        b_d1 = Rectangle(width=0.65, height=0.75, fill_color=PURPLE, fill_opacity=0.85, stroke_color=TEXT_WHITE, stroke_width=1.4).next_to(bar_base, UP, buff=0)
        b_ab = Rectangle(width=0.65, height=1.50, fill_color=RED, fill_opacity=0.85, stroke_color=TEXT_WHITE, stroke_width=1.4).next_to(bar_base + RIGHT * 0.9, UP, buff=0)
        bar_lbls = VGroup(
            make_text("D0\n25%", size=16, color=BLUE).next_to(b_d0, DOWN, buff=0.14),
            make_text("D1\n25%", size=16, color=PURPLE).next_to(b_d1, DOWN, buff=0.14),
            make_text("Block\n50%", size=16, color=RED).next_to(b_ab, DOWN, buff=0.14),
        )

        cap = swap_caption(self, None, "Drop a barrier into the lower path: half the photons are absorbed there (50%).")
        self.play(
            Create(p_in), Create(p_up1), Create(p_up2), Create(p_lo1),
            Create(bs1), Create(bs2), Create(m_top),
            FadeIn(blocker), FadeIn(blk_lbl), Create(p_lo_dead), Create(p_lo_dead2),
            Create(p_d0), Create(p_d1), FadeIn(lbls),
            run_time=1.8,
        )
        self.wait(1.0)

        cap = swap_caption(self, cap, "Photons taking the upper path have nothing to interfere with at BS2 -> 50/50 split!")
        self.play(Create(base_line), FadeIn(b_d0), FadeIn(b_d1), FadeIn(b_ab), FadeIn(bar_lbls), run_time=1.4)
        self.wait(1.2)

        cap = swap_caption(self, cap, "Result: 25% at D0, 25% at D1, 50% absorbed — independent of phase shift phi!")
        self.wait(2.2)
