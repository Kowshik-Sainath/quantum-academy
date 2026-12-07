"""3Blue1Brown-style Manim animations for Lesson 2.5: Uncertainty, Wave Packets & Tunnelling."""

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
    FadeIn,
    FadeOut,
    Line,
    Rectangle,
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

from quantum_academy.interference import rectangular_barrier_transmission


class FourierUncertainty(Scene):
    """Real NumPy FFT pair showing squeezing position width sigma_x widens momentum width sigma_k."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Heisenberg Uncertainty Is Wave Geometry (Fourier Tradeoff)")
        self.play(FadeIn(title, run_time=0.7))

        sigma_tr = ValueTracker(1.6)
        xs = np.linspace(-6.0, 6.0, 512)
        dx = xs[1] - xs[0]
        ks = np.fft.fftshift(np.fft.fftfreq(len(xs), d=dx)) * 2.0 * np.pi
        mask_k = (ks >= -5.0) & (ks <= 5.0)
        ks_plot = ks[mask_k]

        ax_x = Axes(
            x_range=[-6.0, 6.0, 2.0],
            y_range=[0.0, 1.35, 0.5],
            x_length=5.3,
            y_length=3.0,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
        ).move_to(LEFT * 3.15 + DOWN * 0.15)

        ax_k = Axes(
            x_range=[-5.0, 5.0, 2.0],
            y_range=[0.0, 1.35, 0.5],
            x_length=5.3,
            y_length=3.0,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
        ).move_to(RIGHT * 3.15 + DOWN * 0.15)

        x_hdr = make_text("Position Space |psi(x)|^2", size=19, color=BLUE).next_to(ax_x, UP, buff=0.45)
        k_hdr = make_text("Momentum Space |phi(k)|^2", size=19, color=GOLD).next_to(ax_k, UP, buff=0.45)

        def get_curves() -> VGroup:
            sx = sigma_tr.get_value()
            # Normalized Gaussian wavepacket psi(x) = (2*pi*sx^2)^(-1/4) exp(-x^2 / (4*sx^2))
            psi = np.exp(-(xs**2) / (4.0 * sx**2)) / ((2.0 * np.pi * sx**2) ** 0.25)
            prob_x = np.abs(psi) ** 2
            # Numerical FFT via NumPy
            phi_k = np.fft.fftshift(np.fft.fft(np.fft.ifftshift(psi))) * (dx / np.sqrt(2.0 * np.pi))
            prob_k = (np.abs(phi_k) ** 2)[mask_k]

            # Normalize peaks relative to initial sx=1.6 visual headroom (~1.25 max)
            g_x = ax_x.plot_line_graph(xs, np.clip(prob_x, 0.0, 1.3), add_vertex_dots=False, line_color=BLUE, stroke_width=3.3)
            g_k = ax_k.plot_line_graph(ks_plot, np.clip(prob_k, 0.0, 1.3), add_vertex_dots=False, line_color=GOLD, stroke_width=3.3)
            sk = 0.5 / sx
            lx = make_text(f"Delta x = {sx:.2f}", size=18, color=BLUE).next_to(ax_x, DOWN, buff=0.2)
            lk = make_text(f"Delta p ~ {sk:.2f}  (product = 0.50 hbar)", size=18, color=GOLD).next_to(ax_k, DOWN, buff=0.2)
            return VGroup(g_x, g_k, lx, lk)

        curves = always_redraw(get_curves)

        cap = swap_caption(self, None, "A broad position packet (large Delta x) needs only a narrow band of momenta (small Delta p).")
        self.play(Create(ax_x), Create(ax_k), FadeIn(x_hdr), FadeIn(k_hdr), FadeIn(curves), run_time=1.6)
        self.wait(1.3)

        cap = swap_caption(self, cap, "Squeezing Delta x smaller forces the Fourier spectrum |phi(k)|^2 to spread outward inversely!")
        self.play(sigma_tr.animate.set_value(0.32), run_time=4.0, rate_func=smooth)
        self.wait(1.4)

        cap = swap_caption(self, cap, "Relaxing position localization lets momentum narrow back down — a theorem of all waves.")
        self.play(sigma_tr.animate.set_value(1.1), run_time=2.5, rate_func=smooth)
        self.wait(2.0)


class WavepacketVsEigenstate(Scene):
    """Contrast a delocalized plane wave exp(i*k0*x) vs a localized Gaussian superposition wave packet."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Sharp Momentum Wave vs. Localized Wave Packet")
        self.play(FadeIn(title, run_time=0.7))

        xs = np.linspace(-6.0, 6.0, 400)
        ax_top = Axes(
            x_range=[-6.0, 6.0, 2.0],
            y_range=[-1.2, 1.2, 0.5],
            x_length=9.8,
            y_length=1.8,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 1.8},
        ).shift(UP * 1.15)
        ax_bot = Axes(
            x_range=[-6.0, 6.0, 2.0],
            y_range=[-1.2, 1.2, 0.5],
            x_length=9.8,
            y_length=1.8,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 1.8},
        ).shift(DOWN * 1.15)

        k0 = 4.2
        plane_re = np.cos(k0 * xs)
        packet_env = np.exp(-(xs**2) / (2.0 * 1.05**2))
        packet_re = packet_env * np.cos(k0 * xs)

        g_top = ax_top.plot_line_graph(xs, plane_re, add_vertex_dots=False, line_color=TEAL, stroke_width=2.6)
        g_bot = ax_bot.plot_line_graph(xs, packet_re, add_vertex_dots=False, line_color=BLUE, stroke_width=2.9)
        g_env_p = ax_bot.plot_line_graph(xs, packet_env, add_vertex_dots=False, line_color=GOLD, stroke_width=1.8)
        g_env_m = ax_bot.plot_line_graph(xs, -packet_env, add_vertex_dots=False, line_color=GOLD, stroke_width=1.8)

        lbl_top = make_text("Single momentum state Re[exp(i k_0 x)]: exact p, completely delocalized", size=18, color=TEAL).next_to(ax_top, UP, buff=0.14)
        lbl_bot = make_text("Superposition wave packet: localized near x = 0, requires spread in k", size=18, color=BLUE).next_to(ax_bot, UP, buff=0.14)

        cap = swap_caption(self, None, "A pure momentum eigenstate has one exact wavelength, so it stretches infinitely far in space.")
        self.play(Create(ax_top), Create(g_top), FadeIn(lbl_top), run_time=1.8)
        self.wait(1.3)

        cap = swap_caption(self, cap, "Adding waves across a band of momenta builds a localized packet that cancels out in the tails.")
        self.play(Create(ax_bot), Create(g_env_p), Create(g_env_m), Create(g_bot), FadeIn(lbl_bot), run_time=2.0)
        self.wait(2.2)


class QuantumTunnelling(Scene):
    """Analytic 1-D rectangular barrier wave amplitude showing exponential decay and non-zero transmission."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("Quantum Tunnelling: Evanescent Decay Inside a Barrier")
        self.play(FadeIn(title, run_time=0.7))

        width_tr = ValueTracker(0.25)  # barrier width a in nm

        axes = Axes(
            x_range=[-2.0, 3.0, 1.0],
            y_range=[-1.6, 1.6, 0.8],
            x_length=9.8,
            y_length=3.6,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 2},
        ).shift(DOWN * 0.15)

        e_ev = 1.6
        v0_ev = 3.0
        ev_to_j = 1.602176634e-19
        # Physical electron kappa in nm^-1: sqrt(2*m_e*(V0 - E)) / hbar * 1e-9 ~ 6.08 nm^-1
        kappa_nm = 6.08
        k_nm = 6.48

        def get_tunnelling_visual() -> VGroup:
            a = width_tr.get_value()
            t_prob = rectangular_barrier_transmission(e_ev * ev_to_j, v0_ev * ev_to_j, a * 1e-9)
            t_amp = float(np.sqrt(t_prob))
            # Map barrier [0, a] inside x_range [-2, 3]
            p_bl = axes.c2p(0.0, 0.0)
            p_tr = axes.c2p(a, 1.35)
            barrier_box = Rectangle(
                width=max(0.05, p_tr[0] - p_bl[0]),
                height=abs(p_tr[1] - axes.c2p(0.0, -1.35)[1]),
                color=GOLD,
                fill_color=GOLD,
                fill_opacity=0.22,
                stroke_width=2.0,
            ).move_to(0.5 * (axes.c2p(0.0, -1.35) + axes.c2p(a, 1.35)))

            x1 = np.linspace(-2.0, 0.0, 120)
            y1 = 0.95 * np.cos(k_nm * x1) + 0.35 * np.sqrt(max(0.0, 1.0 - t_prob)) * np.cos(-k_nm * x1)
            x2 = np.linspace(0.0, a, 80)
            # Continuous evanescent match scaled cleanly for visibility
            y2 = (0.95 + 0.35 * np.sqrt(max(0.0, 1.0 - t_prob))) * np.exp(-kappa_nm * x2)
            x3 = np.linspace(a, 3.0, 160)
            y3 = 1.15 * t_amp * np.cos(k_nm * (x3 - a))

            g1 = axes.plot_line_graph(x1, np.clip(y1, -1.5, 1.5), add_vertex_dots=False, line_color=BLUE, stroke_width=2.8)
            g2 = axes.plot_line_graph(x2, np.clip(y2, -1.5, 1.5), add_vertex_dots=False, line_color=RED, stroke_width=3.2)
            g3 = axes.plot_line_graph(x3, np.clip(y3, -1.5, 1.5), add_vertex_dots=False, line_color=TEAL, stroke_width=3.0)
            badge = make_text(
                f"Width a = {a:.2f} nm    T = {t_prob * 100:.2f}%   (E=1.6 eV < V0=3.0 eV)",
                size=19,
                color=TEXT_WHITE,
            ).next_to(axes, UP, buff=0.2)
            return VGroup(barrier_box, g1, g2, g3, badge)

        vis = always_redraw(get_tunnelling_visual)

        cap = swap_caption(self, None, "An electron (E < V0) hits a classically forbidden barrier; inside, the wave decays as exp(-kappa*x).")
        self.play(Create(axes), FadeIn(vis), run_time=1.6)
        self.wait(1.3)

        cap = swap_caption(self, cap, "Widening the barrier causes transmission probability T to drop exponentially.")
        self.play(width_tr.animate.set_value(0.60), run_time=3.5, rate_func=smooth)
        self.wait(1.2)

        cap = swap_caption(self, cap, "Thin barriers (~0.15 nm) transmit strongly — the basis of Josephson junctions & flash memory.")
        self.play(width_tr.animate.set_value(0.15), run_time=2.5, rate_func=smooth)
        self.wait(2.2)


class HardwareTunnellingAndSuperposition(Scene):
    """Connect tunnelling across a thin AlOx barrier to symmetric/antisymmetric double-well qubit levels."""

    def construct(self) -> None:
        apply_theme()
        title = make_title("From Barrier Tunnelling to Superconducting Qubit States")
        self.play(FadeIn(title, run_time=0.7))

        # Left panel: Josephson junction schematic
        al1 = Rectangle(width=1.8, height=2.2, color=BLUE, fill_color=BLUE, fill_opacity=0.25).move_to(LEFT * 4.3 + DOWN * 0.05)
        ox = Rectangle(width=0.35, height=2.2, color=GOLD, fill_color=GOLD, fill_opacity=0.55).next_to(al1, RIGHT, buff=0)
        al2 = Rectangle(width=1.8, height=2.2, color=TEAL, fill_color=TEAL, fill_opacity=0.25).next_to(ox, RIGHT, buff=0)
        jj_lbl = VGroup(
            make_text("Superconductor", size=15, color=BLUE).move_to(al1),
            make_text("AlOx", size=14, color=GOLD).next_to(ox, UP, buff=0.14),
            make_text("Superconductor", size=15, color=TEAL).move_to(al2),
            make_text("Josephson Junction (~1 nm barrier)", size=18, color=TEXT_WHITE).next_to(ox, DOWN, buff=1.35),
        )
        tunnel_line = DashedLine(al1.get_center() + UP * 0.45, al2.get_center() + UP * 0.45, color=GOLD, stroke_width=3)

        # Right panel: Double well potential + split ground states
        ax = Axes(
            x_range=[-2.2, 2.2, 1.0],
            y_range=[0.0, 2.5, 1.0],
            x_length=5.2,
            y_length=3.1,
            axis_config={"color": AXIS_COLOR, "include_numbers": False, "stroke_width": 1.8},
        ).move_to(RIGHT * 3.1 + DOWN * 0.1)
        xs = np.linspace(-1.85, 1.85, 250)
        v_well = 0.42 * (xs**2 - 1.25) ** 2
        well_curve = ax.plot_line_graph(xs, np.clip(v_well, 0.0, 2.4), add_vertex_dots=False, line_color=TEXT_MUTED, stroke_width=2.8)
        lvl0 = DashedLine(ax.c2p(-1.45, 0.28), ax.c2p(1.45, 0.28), color=BLUE, stroke_width=3)
        lvl1 = DashedLine(ax.c2p(-1.45, 0.85), ax.c2p(1.45, 0.85), color=PURPLE, stroke_width=3)
        well_lbls = VGroup(
            make_text("|0> (symmetric)", size=16, color=BLUE).next_to(lvl0, DOWN, buff=0.08),
            make_text("|1> (antisymmetric)", size=16, color=PURPLE).next_to(lvl1, UP, buff=0.10),
            make_text("Double-Well Tunnel Splitting", size=18, color=TEXT_WHITE).next_to(ax, DOWN, buff=0.22),
        )

        cap = swap_caption(self, None, "In a Josephson junction, Cooper pairs tunnel coherently across an oxide barrier ~1 nm thick.")
        self.play(FadeIn(al1), FadeIn(ox), FadeIn(al2), FadeIn(jj_lbl), Create(tunnel_line), run_time=1.8)
        self.wait(1.2)

        cap = swap_caption(self, cap, "Tunnelling couples the two wells, splitting degenerate states into distinct |0> and |1> qubit levels.")
        self.play(Create(ax), Create(well_curve), Create(lvl0), Create(lvl1), FadeIn(well_lbls), run_time=2.0)
        self.wait(2.2)
