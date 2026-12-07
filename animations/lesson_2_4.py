"""3Blue1Brown-style Manim animations for Lesson 2.4: Stern-Gerlach & Quantum Measurement."""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arrow,
    Circle,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    Rectangle,
    Scene,
    Transform,
    VGroup,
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


class SternGerlachDiscrete(Scene):
    """Compare classical continuous magnet smear vs quantized spin-1/2 discrete spots (+Z, -Z)."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Stern-Gerlach: Classical Smear vs. Discrete Spin Quantization")
        self.play(FadeIn(title, run_time=0.7))

        # Top row: Classical expectation (continuous smear)
        oven1 = Rectangle(width=1.0, height=0.65, color=GOLD, fill_color=GOLD, fill_opacity=0.25).move_to(LEFT * 5.0 + UP * 1.15)
        mag1 = Rectangle(width=1.4, height=0.85, color=TEXT_MUTED, stroke_width=2).move_to(LEFT * 2.1 + UP * 1.15)
        scr1 = Line(RIGHT * 1.8 + UP * 0.45, RIGHT * 1.8 + UP * 1.85, color=TEXT_WHITE, stroke_width=3)
        smear = Rectangle(width=0.22, height=1.15, color=GOLD, fill_color=GOLD, fill_opacity=0.75, stroke_width=0).move_to(RIGHT * 1.8 + UP * 1.15)
        rays1 = VGroup(*[
            Line(oven1.get_right(), RIGHT * 1.7 + UP * float(1.15 + dy), color=GOLD, stroke_width=1.6).set_opacity(0.6)
            for dy in np.linspace(-0.48, 0.48, 7)
        ])
        lbl1 = make_text("Classical Prediction:\nContinuous vertical band", size=18, color=GOLD).move_to(RIGHT * 4.2 + UP * 1.15)

        # Bottom row: Actual quantum observation (two discrete spots +Z, -Z)
        oven2 = Rectangle(width=1.0, height=0.65, color=BLUE, fill_color=BLUE, fill_opacity=0.25).move_to(LEFT * 5.0 + DOWN * 1.0)
        mag2 = Rectangle(width=1.4, height=0.85, color=TEAL, stroke_width=2).move_to(LEFT * 2.1 + DOWN * 1.0)
        scr2 = Line(RIGHT * 1.8 + DOWN * 1.7, RIGHT * 1.8 + DOWN * 0.3, color=TEXT_WHITE, stroke_width=3)
        beam_in = Line(oven2.get_right(), mag2.get_left(), color=BLUE, stroke_width=2.5)
        beam_up = Line(mag2.get_right(), RIGHT * 1.7 + DOWN * 0.52, color=BLUE, stroke_width=3.2)
        beam_dn = Line(mag2.get_right(), RIGHT * 1.7 + DOWN * 1.48, color=PURPLE, stroke_width=3.2)
        spot_up = Dot(RIGHT * 1.8 + DOWN * 0.52, radius=0.11, color=BLUE)
        spot_dn = Dot(RIGHT * 1.8 + DOWN * 1.48, radius=0.11, color=PURPLE)
        lbl2 = make_text("Quantum Observation:\nOnly two discrete values (+Z, -Z)", size=18, color=BLUE).move_to(RIGHT * 4.2 + DOWN * 1.0)

        t_mag1 = make_text("SG-Z", size=16, color=TEXT_MUTED).move_to(mag1)
        t_mag2 = make_text("SG-Z", size=16, color=TEAL).move_to(mag2)

        cap = swap_caption(self, None, "Classically, randomly oriented atomic magnets should smear evenly across the detector.")
        self.play(FadeIn(oven1), FadeIn(mag1), FadeIn(t_mag1), Create(scr1), Create(rays1), FadeIn(smear), FadeIn(lbl1), run_time=1.8)
        self.wait(1.3)

        cap = swap_caption(self, cap, "Actual silver atoms split cleanly into ONLY two spots: |+Z> and |-Z> — never in between!")
        self.play(FadeIn(oven2), FadeIn(mag2), FadeIn(t_mag2), Create(scr2), Create(beam_in), Create(beam_up), Create(beam_dn), FadeIn(spot_up), FadeIn(spot_dn), FadeIn(lbl2), run_time=1.9)
        self.wait(2.2)


class SequentialSGErasesZ(Scene):
    """Show Z+ -> Z- = 0%, whereas inserting X+ resets spin to (|Z+> + |Z->)/sqrt(2) so 25% exits Z-."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Measuring X Erases Certainty About Z")
        self.play(FadeIn(title, run_time=0.7))

        b1 = Rectangle(width=1.4, height=0.9, color=BLUE, fill_color=BLUE, fill_opacity=0.18).move_to(LEFT * 4.4 + UP * 0.35)
        b1_t = make_text("SG-Z\nkeep +Z", size=16, color=BLUE).move_to(b1)
        b3 = Rectangle(width=1.4, height=0.9, color=PURPLE, fill_color=PURPLE, fill_opacity=0.18).move_to(RIGHT * 3.4 + UP * 0.35)
        b3_t = make_text("SG-Z\nkeep -Z", size=16, color=PURPLE).move_to(b3)

        l_in = Line(LEFT * 5.8 + UP * 0.35, b1.get_left(), color=TEXT_MUTED, stroke_width=3)
        l_mid_direct = Line(b1.get_right(), b3.get_left(), color=BLUE, stroke_width=4)
        l_out_zero = DashedLine(b3.get_right(), RIGHT * 5.6 + UP * 0.35, color=RED, stroke_width=2)
        out_lbl = make_text("0% exit (-Z)", size=20, color=RED).next_to(l_out_zero, UP, buff=0.18)

        cap = swap_caption(self, None, "Atoms exiting +Z are guaranteed spin-up; a subsequent -Z filter blocks 100% of them.")
        self.play(Create(l_in), FadeIn(b1), FadeIn(b1_t), Create(l_mid_direct), FadeIn(b3), FadeIn(b3_t), Create(l_out_zero), FadeIn(out_lbl), run_time=1.8)
        self.wait(1.4)

        # Insert middle SG-X keeping +X
        b2 = Rectangle(width=1.6, height=0.9, color=GOLD, fill_color=GOLD, fill_opacity=0.18).move_to(LEFT * 0.5 + UP * 0.35)
        b2_t = make_text("SG-X\nkeep +X", size=16, color=GOLD).move_to(b2)
        l_12 = Line(b1.get_right(), b2.get_left(), color=BLUE, stroke_width=4)
        l_23 = Line(b2.get_right(), b3.get_left(), color=GOLD, stroke_width=3.2)
        l_out_live = Line(b3.get_right(), RIGHT * 5.6 + UP * 0.35, color=PURPLE, stroke_width=2.8)
        lbl_12 = make_text("100% |+Z>", size=16, color=BLUE).next_to(l_12, DOWN, buff=0.18)
        lbl_23 = make_text("50% |+X>", size=16, color=GOLD).next_to(l_23, DOWN, buff=0.18)
        out_live_lbl = make_text("25% exit |-Z>!", size=18, color=PURPLE).next_to(l_out_live, UP, buff=0.22).shift(RIGHT * 0.28)

        cap = swap_caption(self, cap, "Insert SG-X (+X): |+Z> = (|+X> + |-X>)/sqrt(2), so 50% survives into |+X>.")
        self.play(
            FadeOut(l_mid_direct), FadeOut(l_out_zero),
            FadeIn(b2), FadeIn(b2_t), Create(l_12), Create(l_23), Create(l_out_live),
            FadeIn(lbl_12), FadeIn(lbl_23), Transform(out_lbl, out_live_lbl),
            run_time=2.0,
        )
        self.wait(1.2)

        cap = swap_caption(self, cap, "Because |+X> = (|+Z> + |-Z>)/sqrt(2), Z memory is erased: 25% of |+Z> atoms now exit |-Z>!")
        self.wait(2.4)


class EigenstatesAndProjectors(Scene):
    """Visualize orthogonal basis projection P_i|psi> and Born-rule probability |<u_i|psi>|^2."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Measurement Rule: Project Onto Basis, Square the Length")
        self.play(FadeIn(title, run_time=0.7))

        origin = LEFT * 2.5 + DOWN * 0.9
        scale = 2.5
        circle = Circle(radius=scale, color=AXIS_COLOR, stroke_width=1.4).move_to(origin)

        # Basis vectors |u0> (vertical) and |u1> (horizontal)
        ax_0 = Arrow(origin, origin + UP * (scale + 0.35), buff=0, color=BLUE, stroke_width=3.2, max_tip_length_to_length_ratio=0.14)
        ax_1 = Arrow(origin, origin + RIGHT * (scale + 0.35), buff=0, color=TEAL, stroke_width=3.2, max_tip_length_to_length_ratio=0.14)
        l_0 = make_text("|u0>", size=19, color=BLUE).next_to(ax_0.get_end(), UP, buff=0.1)
        l_1 = make_text("|u1>", size=19, color=TEAL).next_to(ax_1.get_end(), RIGHT, buff=0.1)

        # State vector at 32 deg from |u0> -> cos(32)=0.848, sin(32)=0.530
        ang = np.deg2rad(32)
        cx, cy = float(np.sin(ang)), float(np.cos(ang))
        tip = origin + np.array([cx * scale, cy * scale, 0.0])
        psi = Arrow(origin, tip, buff=0, color=GOLD, stroke_width=5, max_tip_length_to_length_ratio=0.15)
        l_psi = make_text("|psi>", size=20, color=GOLD).next_to(tip, UP + RIGHT, buff=0.08)

        # Projections onto |u0> and |u1>
        p0_tip = origin + np.array([0.0, cy * scale, 0.0])
        p1_tip = origin + np.array([cx * scale, 0.0, 0.0])
        drop0 = DashedLine(tip, p0_tip, color=BLUE, stroke_width=1.8)
        drop1 = DashedLine(tip, p1_tip, color=TEAL, stroke_width=1.8)
        proj0 = Arrow(origin, p0_tip, buff=0, color=PURPLE, stroke_width=5, max_tip_length_to_length_ratio=0.15)

        info = VGroup(
            make_text(f"P(u0) = |<u0|psi>|^2 = {cy**2:.2f}", size=21, color=BLUE),
            make_text(f"P(u1) = |<u1|psi>|^2 = {cx**2:.2f}", size=21, color=TEAL),
            make_text("Post-measurement state updates\nonto the observed eigenstate", size=18, color=TEXT_MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(RIGHT * 3.1 + UP * 0.2)

        cap = swap_caption(self, None, "A measurement device defines an orthonormal basis {|u0>, |u1>} for your qubit.")
        self.play(Create(circle), Create(ax_0), Create(ax_1), FadeIn(l_0), FadeIn(l_1), Create(psi), FadeIn(l_psi), run_time=1.6)
        self.wait(1.0)

        cap = swap_caption(self, cap, "Born rule: project |psi> onto each basis axis; the squared length gives outcome probability.")
        self.play(Create(drop0), Create(drop1), FadeIn(info[0]), FadeIn(info[1]), run_time=1.6)
        self.wait(1.2)

        cap = swap_caption(self, cap, "In the standard formalism, observing u0 updates the state to normalized P_0|psi> = |u0> (interpretations differ).")
        self.play(Create(proj0), Transform(psi, Arrow(origin, origin + UP * scale, buff=0, color=GOLD, stroke_width=5, max_tip_length_to_length_ratio=0.15)), FadeIn(info[2]), run_time=1.8, rate_func=smooth)
        self.wait(2.2)
