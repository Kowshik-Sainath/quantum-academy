"""Shared visual theme, colorblind-safe palette, and helpers for Module 1 animations."""

from __future__ import annotations

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    BackgroundRectangle,
    FadeIn,
    FadeOut,
    Scene,
    Text,
    VGroup,
    config,
)

# Colorblind-safe Okabe-Ito / high-contrast palette on deep slate navy
BG_COLOR = "#0F172A"
GRID_COLOR = "#334155"
AXIS_COLOR = "#94A3B8"
TEXT_WHITE = "#F8FAFC"
TEXT_MUTED = "#CBD5E1"

BLUE = "#56B4E9"
TEAL = "#009E73"
GOLD = "#E69F00"
RED = "#D55E00"
PURPLE = "#CC79A7"
YELLOW = "#F0E442"

FONT_NAME = "Cambria Math"


def apply_theme() -> None:
    """Apply shared Manim background color globally."""
    config.background_color = BG_COLOR


def make_text(
    content: str,
    *,
    size: int = 28,
    color: str = TEXT_WHITE,
    weight: str = "NORMAL",
) -> Text:
    """Create crisp Pango Text without requiring a LaTeX installation."""
    return Text(content, font=FONT_NAME, font_size=size, color=color, weight="NORMAL", line_spacing=1.25)


def make_title(title: str, subtitle: str | None = None) -> VGroup:
    """Create a top-pinned title banner with optional muted subtitle."""
    t = make_text(title, size=36, color=TEXT_WHITE)
    if subtitle:
        s = make_text(subtitle, size=23, color=TEXT_MUTED)
        s.next_to(t, DOWN, buff=0.14)
        grp = VGroup(t, s)
    else:
        grp = VGroup(t)
    if grp.width > 13.0:
        grp.scale_to_fit_width(13.0)
    grp.to_edge(UP, buff=0.35)
    return grp


def make_caption(text: str, *, size: int = 26, color: str = TEXT_WHITE) -> VGroup:
    """Create a bottom-pinned caption with a dark backdrop pill for mobile legibility."""
    label = make_text(text, size=size, color=color)
    if label.width > 12.6:
        label.scale_to_fit_width(12.6)
    bg = BackgroundRectangle(
        label,
        color="#020617",
        fill_opacity=0.85,
        buff=0.16,
        corner_radius=0.1,
    )
    grp = VGroup(bg, label)
    grp.to_edge(DOWN, buff=0.28)
    return grp


def swap_caption(
    scene: Scene,
    current: VGroup | None,
    new_text: str,
    *,
    size: int = 26,
    color: str = TEXT_WHITE,
    run_time: float = 0.45,
) -> VGroup:
    """Fade out the previous caption (if any) and fade in the new caption."""
    nxt = make_caption(new_text, size=size, color=color)
    if current is not None:
        scene.play(FadeOut(current, run_time=run_time * 0.6), FadeIn(nxt, run_time=run_time))
    else:
        scene.play(FadeIn(nxt, run_time=run_time))
    return nxt
