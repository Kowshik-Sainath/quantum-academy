"""3Blue1Brown-style Manim animations for Lesson 2.2: Double-Slit Interference."""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Axes,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Line,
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
from pathlib import Path
import sys

_SRC_DIR = str(Path(__file__).resolve().parents[1] / "src")
if _SRC_DIR not in sys.path:
    sys.path.insert(0, _SRC_DIR)

from quantum_academy.interference import two_slit_intensity


def _slit_barrier(x_pos: float = -3.8, gap: float = 0.65) -> VGroup:
    top = Line(np.array([x_pos, 1.9, 0]), np.array([x_pos, gap + 0.18, 0]), color=TEXT_MUTED, stroke_width=5)
    mid = Line(np.array([x_pos, gap - 0.18, 0]), np.array([x_pos, -gap + 0.18, 0]), color=TEXT_MUTED, stroke_width=5)
    bot = Line(np.array([x_pos, -gap - 0.18, 0]), np.array([x_pos, -1.9, 0]), color=TEXT_MUTED, stroke_width=5)
    return VGroup(top, mid, bot)


class ClassicalPellets(Scene):
    """Show classical particles passing through two slits add monotonically without dark bands."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Classical Expectation: Two Pellets Humps Simply Add")
        self.play(FadeIn(title, run_time=0.7))

        barrier = _slit_barrier(x_pos=-3.2, gap=0.65)
        screen = Line(np.array([-0.5, -1.9, 0]), np.array([-0.5, 1.9, 0]), color=TEXT_WHITE, stroke_width=2.5)
        axes = Axes(
            x_range=[-3.0, 3.0, 1.0],
            y_range=[0.0, 2.2, 0.5],
            x_length=5.4,
            y_length=3.4,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
        ).shift(RIGHT * 3.1 + DOWN * 0.1)

        xs = np.linspace(-3.0, 3.0, 300)
        i1 = 0.9 * np.exp(-((xs - 0.65) / 0.72) ** 2)
        i2 = 0.9 * np.exp(-((xs + 0.65) / 0.72) ** 2)
        isum = i1 + i2

        c1 = axes.plot_line_graph(xs, i1, add_vertex_dots=False, line_color=GOLD, stroke_width=2.5)
        c2 = axes.plot_line_graph(xs, i2, add_vertex_dots=False, line_color=TEAL, stroke_width=2.5)
        csum = axes.plot_line_graph(xs, isum, add_vertex_dots=False, line_color=BLUE, stroke_width=3.6)

        rng = np.random.default_rng(7)
        dots1 = VGroup(*[
            Dot(np.array([-0.5, float(rng.normal(0.65, 0.42)), 0.0]), radius=0.04, color=GOLD).set_opacity(0.75)
            for _ in range(36)
        ])
        dots2 = VGroup(*[
            Dot(np.array([-0.5, float(rng.normal(-0.65, 0.42)), 0.0]), radius=0.04, color=TEAL).set_opacity(0.75)
            for _ in range(36)
        ])

        lbls = VGroup(
            make_text("I_1 (slit 1)", size=17, color=GOLD).move_to(RIGHT * 2.2 + UP * 1.9),
            make_text("I_2 (slit 2)", size=17, color=TEAL).move_to(RIGHT * 4.2 + UP * 1.9),
            make_text("I_total = I_1 + I_2", size=19, color=BLUE).next_to(axes, DOWN, buff=0.22),
        )

        cap = swap_caption(self, None, "Classically, pellets through slit 1 form one smooth band I_1 on the detector.")
        self.play(Create(barrier), Create(screen), Create(axes), FadeIn(lbls[0]), Create(c1), FadeIn(dots1), run_time=1.8)
        self.wait(1.0)

        cap = swap_caption(self, cap, "Pellets through slit 2 form a second smooth band I_2.")
        self.play(FadeIn(lbls[1]), Create(c2), FadeIn(dots2), run_time=1.5)
        self.wait(1.0)

        cap = swap_caption(self, cap, "Opening both slits simply adds the probabilities: I_total = I_1 + I_2 >= I_1 everywhere.")
        self.play(Create(csum), FadeIn(lbls[2]), run_time=1.6)
        self.wait(2.2)


class WaveInterference(Scene):
    """Visualize physical path-length difference r2 - r1 driving constructive & destructive Fraunhofer fringes."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Path Difference r_2 - r_1 Creates Bright & Dark Fringes")
        self.play(FadeIn(title, run_time=0.7))

        # Geometry diagram on left
        s_top = np.array([-4.5, 0.75, 0.0])
        s_bot = np.array([-4.5, -0.75, 0.0])
        barrier = _slit_barrier(x_pos=-4.5, gap=0.75)
        screen_x = -0.7
        screen = Line(np.array([screen_x, -2.0, 0]), np.array([screen_x, 2.0, 0]), color=TEXT_WHITE, stroke_width=2.5)

        x_tr = ValueTracker(0.0)

        def rays_and_phasor() -> VGroup:
            y_hit = x_tr.get_value()
            target = np.array([screen_x, y_hit, 0.0])
            l1 = Line(s_top, target, color=GOLD, stroke_width=2.6)
            l2 = Line(s_bot, target, color=TEAL, stroke_width=2.6)
            dot = Dot(target, color=BLUE, radius=0.07)
            return VGroup(l1, l2, dot)

        rays = always_redraw(rays_and_phasor)

        # Physical parameters for right-side axes
        lam = 550e-9
        d = 0.12e-3
        a = 0.028e-3
        L = 1.2
        xs_phys = np.linspace(-0.014, 0.014, 600)
        ys_phys = two_slit_intensity(xs_phys, lam, d, L, slit_width=a, visibility=1.0)
        ys_cl = two_slit_intensity(xs_phys, lam, d, L, slit_width=a, visibility=0.0)

        axes = Axes(
            x_range=[-14, 14, 5],
            y_range=[0.0, 4.3, 1.0],
            x_length=5.3,
            y_length=3.5,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
        ).shift(RIGHT * 3.1 + DOWN * 0.1)

        curve_q = axes.plot_line_graph(xs_phys * 1e3, ys_phys, add_vertex_dots=False, line_color=BLUE, stroke_width=3.2)
        curve_cl = axes.plot_line_graph(xs_phys * 1e3, ys_cl, add_vertex_dots=False, line_color=TEXT_MUTED, stroke_width=2.0)

        def get_marker() -> VGroup:
            # Map screen y in [-1.8, 1.8] linearly to [-14mm, 14mm]
            y_val = x_tr.get_value()
            x_mm = (y_val / 1.8) * 14.0
            i_val = float(two_slit_intensity(np.array([x_mm * 1e-3]), lam, d, L, slit_width=a, visibility=1.0)[0])
            dot = Dot(axes.c2p(x_mm, i_val), color=GOLD, radius=0.09)
            lbl = make_text(f"I(x) = {i_val:.2f}", size=18, color=TEXT_WHITE).next_to(axes, UP, buff=0.18)
            return VGroup(dot, lbl)

        marker = always_redraw(get_marker)
        lbl_ax = make_text("Fraunhofer sinc^2 * cos^2 intensity", size=17, color=BLUE).next_to(axes, DOWN, buff=0.2)

        cap = swap_caption(self, None, "At x = 0, r_1 = r_2 so amplitudes arrive in phase -> bright central maximum (4x single slit).")
        self.play(Create(barrier), Create(screen), Create(axes), Create(curve_cl), Create(curve_q), FadeIn(rays), FadeIn(marker), FadeIn(lbl_ax), run_time=1.8)
        self.wait(1.2)

        # Move to first destructive dark fringe (~2.75 mm -> y_val = 2.75/14 * 1.8 = 0.354)
        cap = swap_caption(self, cap, "When r_2 - r_1 = lambda / 2, paths are 180 deg out of phase -> COMPLETE DARKNESS.")
        self.play(x_tr.animate.set_value(0.354), run_time=2.4, rate_func=smooth)
        self.wait(1.3)

        cap = swap_caption(self, cap, "Sweeping across x traces bright peaks spaced by lambda*L/d inside the sinc^2 envelope.")
        self.play(x_tr.animate.set_value(1.35), run_time=2.8, rate_func=smooth)
        self.play(x_tr.animate.set_value(-1.05), run_time=2.4, rate_func=smooth)
        self.wait(2.0)


class SingleParticleBuildup(Scene):
    """Animate single electrons/photons landing one dot at a time until fringes emerge."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("One Particle at a Time: Discrete Hits Build a Wave Pattern")
        self.play(FadeIn(title, run_time=0.7))

        lam, d, a, L = 550e-9, 0.12e-3, 0.028e-3, 1.2
        xs_phys = np.linspace(-0.013, 0.013, 2000)
        pdf = two_slit_intensity(xs_phys, lam, d, L, slit_width=a, visibility=1.0)
        pdf = pdf / np.sum(pdf)

        panel = Rectangle(width=10.6, height=3.1, color=AXIS_COLOR, stroke_width=2).shift(UP * 0.25)
        rng = np.random.default_rng(42)

        def make_dots(count: int, color: str = BLUE) -> VGroup:
            hits_x = rng.choice(xs_phys, size=count, p=pdf)
            # Map [-0.013, 0.013] -> [-5.0, 5.0]
            pxs = (hits_x / 0.013) * 5.0
            pys = rng.uniform(-1.15, 1.65, size=count)
            return VGroup(*[Dot(np.array([float(px), float(py), 0.0]), radius=0.032, color=color).set_opacity(0.65) for px, py in zip(pxs, pys)])

        batch1 = make_dots(25, GOLD)
        batch2 = make_dots(150, BLUE)
        batch3 = make_dots(500, TEAL)

        counter = make_text("N = 25 impacts", size=21, color=TEXT_WHITE).next_to(panel, DOWN, buff=0.22)

        cap = swap_caption(self, None, "First 25 detections land as isolated points — each particle hits one place only.")
        self.play(Create(panel), FadeIn(batch1, lag_ratio=0.05), FadeIn(counter), run_time=1.8)
        self.wait(1.0)

        cap = swap_caption(self, cap, "After ~175 particles, clusters begin forming along bright phase corridors.")
        self.play(
            FadeIn(batch2, lag_ratio=0.01),
            Transform(counter, make_text("N = 175 impacts", size=21, color=TEXT_WHITE).next_to(panel, DOWN, buff=0.22)),
            run_time=2.0,
        )
        self.wait(1.0)

        cap = swap_caption(self, cap, "By 675+ impacts, bright and dark interference fringes stand out unmistakably.")
        self.play(
            FadeIn(batch3, lag_ratio=0.004),
            Transform(counter, make_text("N = 675 impacts", size=21, color=TEXT_WHITE).next_to(panel, DOWN, buff=0.22)),
            run_time=2.4,
        )
        self.wait(2.2)


class WhichPathErasure(Scene):
    """Sweep interference visibility V from 1.0 to 0.0 to show which-path information destroying fringes."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Which-Path Information Destroys Interference (V: 1 -> 0)")
        self.play(FadeIn(title, run_time=0.7))

        lam, d, a, L = 550e-9, 0.12e-3, 0.025e-3, 1.2
        xs_phys = np.linspace(-0.014, 0.014, 320)

        axes = Axes(
            x_range=[-14, 14, 5],
            y_range=[0.0, 4.3, 1.0],
            x_length=8.8,
            y_length=3.7,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
        ).shift(DOWN * 0.1)

        v_tr = ValueTracker(1.0)
        ref_classical = axes.plot_line_graph(
            xs_phys * 1e3,
            two_slit_intensity(xs_phys, lam, d, L, slit_width=a, visibility=0.0),
            add_vertex_dots=False,
            line_color=TEXT_MUTED,
            stroke_width=2.0,
        )

        def make_curve() -> VGroup:
            v = v_tr.get_value()
            ys = two_slit_intensity(xs_phys, lam, d, L, slit_width=a, visibility=v)
            graph = axes.plot_line_graph(xs_phys * 1e3, ys, add_vertex_dots=False, line_color=BLUE if v > 0.35 else GOLD, stroke_width=3.5)
            badge = make_text(f"Visibility V = {v:.2f}", size=22, color=TEXT_WHITE).next_to(axes, UP, buff=0.2)
            return VGroup(graph, badge)

        dyn_curve = always_redraw(make_curve)

        cap = swap_caption(self, None, "With no which-path detector (V = 1.00), paths are indistinguishable and fringes reach 0.")
        self.play(Create(axes), Create(ref_classical), FadeIn(dyn_curve), run_time=1.4)
        self.wait(1.3)

        cap = swap_caption(self, cap, "As a detector gains partial path information (V drops), the cross-term shrinks.")
        self.play(v_tr.animate.set_value(0.45), run_time=2.5, rate_func=smooth)
        self.wait(0.8)

        cap = swap_caption(self, cap, "Full which-path knowledge (V = 0.00): interference vanishes into I_1 + I_2.")
        self.play(v_tr.animate.set_value(0.0), run_time=2.4, rate_func=smooth)
        self.wait(2.2)
