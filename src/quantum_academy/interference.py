"""Physical wave, interference, polarization, Stern-Gerlach, Mach-Zehnder, and tunnelling models for Module 2."""

from __future__ import annotations

from typing import Literal, Sequence
import numpy as np
from numpy.typing import ArrayLike

BasisName = Literal["Z", "X", "Y"]
OutcomeSign = Literal["+", "-"]

# Reduced Planck constant (J*s) and electron mass (kg)
HBAR_SI = 1.054571817e-34
ELECTRON_MASS_SI = 9.1093837015e-31


def fringe_spacing(wavelength: float, screen_distance: float, slit_separation: float) -> float:
    """Return the far-field two-slit fringe spacing ``lambda * L / d``.

    All lengths must be positive and use consistent units (e.g., meters).
    """
    if wavelength <= 0 or screen_distance <= 0 or slit_separation <= 0:
        raise ValueError("wavelength, screen_distance, and slit_separation must all be positive.")
    return float(wavelength * screen_distance / slit_separation)


def single_slit_envelope(
    x: ArrayLike,
    wavelength: float,
    slit_width: float,
    screen_distance: float,
) -> np.ndarray:
    """Compute the Fraunhofer single-slit diffraction envelope ``sinc^2(a * sin(theta) / lambda)``.

    Returns ones everywhere when ``slit_width == 0`` (ideal point-slit limit).
    """
    if wavelength <= 0 or screen_distance <= 0 or slit_width < 0:
        raise ValueError("wavelength and screen_distance must be positive; slit_width must be >= 0.")
    x_arr = np.asarray(x, dtype=np.float64)
    if slit_width == 0.0:
        return np.ones_like(x_arr, dtype=np.float64)
    sin_theta = x_arr / np.sqrt(screen_distance**2 + x_arr**2)
    # np.sinc(u) = sin(pi * u) / (pi * u)
    return np.sinc((slit_width * sin_theta) / wavelength) ** 2


def two_slit_intensity(
    x: ArrayLike,
    wavelength: float,
    slit_separation: float,
    screen_distance: float,
    *,
    slit_width: float = 0.0,
    visibility: float = 1.0,
    phase_offset: float = 0.0,
    per_slit_amplitude: float = 1.0,
) -> np.ndarray:
    """Compute screen intensity for a double-slit interferometer using exact path lengths.

    Approximations: scalar waves, paraxial/far-field Fraunhofer single-slit envelope
    (``sinc^2`` factor), and equal amplitude ``per_slit_amplitude`` from each slit at
    ``y = +/- slit_separation / 2``.

    With ``per_slit_amplitude = 1.0`` (one slit alone gives central intensity ``1.0``):
    - ``visibility = 0`` yields the classical incoherent sum ``2.0 * envelope``.
    - ``visibility = 1`` yields coherent interference with constructive peak ``4.0 * envelope``
      (4x one slit alone, 2x the incoherent two-slit sum).
    """
    if not 0.0 <= visibility <= 1.0:
        raise ValueError(f"visibility must be in [0, 1]; got {visibility}.")
    if wavelength <= 0 or slit_separation <= 0 or screen_distance <= 0 or per_slit_amplitude < 0:
        raise ValueError("Invalid positive physical parameter in two_slit_intensity.")

    x_arr = np.asarray(x, dtype=np.float64)
    r1 = np.sqrt(screen_distance**2 + (x_arr - slit_separation / 2.0) ** 2)
    r2 = np.sqrt(screen_distance**2 + (x_arr + slit_separation / 2.0) ** 2)
    k = 2.0 * np.pi / wavelength

    psi1 = per_slit_amplitude * np.exp(1j * k * r1)
    psi2 = per_slit_amplitude * np.exp(1j * (k * r2 + phase_offset))

    envelope = single_slit_envelope(x_arr, wavelength, slit_width, screen_distance)
    incoherent = np.abs(psi1) ** 2 + np.abs(psi2) ** 2
    cross_term = 2.0 * np.real(np.conj(psi1) * psi2)
    return envelope * (incoherent + visibility * cross_term)


def n_slit_intensity(
    x: ArrayLike,
    n_slits: int,
    wavelength: float,
    slit_separation: float,
    screen_distance: float,
    *,
    slit_width: float = 0.0,
    visibility: float = 1.0,
    per_slit_amplitude: float = 1.0,
) -> np.ndarray:
    """Compute intensity for ``n_slits`` evenly spaced slits.

    With ``per_slit_amplitude = 1.0`` (one slit gives ``1``), the incoherent sum is ``N``
    and the coherent constructive peak in the far field approaches ``N^2`` (e.g., 9 vs 3 for 3 slits).
    """
    if n_slits < 1:
        raise ValueError("n_slits must be >= 1.")
    if not 0.0 <= visibility <= 1.0:
        raise ValueError(f"visibility must be in [0, 1]; got {visibility}.")
    if wavelength <= 0 or slit_separation <= 0 or screen_distance <= 0:
        raise ValueError("wavelength, slit_separation, and screen_distance must be positive.")

    x_arr = np.asarray(x, dtype=np.float64)
    k = 2.0 * np.pi / wavelength
    offsets = (np.arange(n_slits, dtype=np.float64) - (n_slits - 1) / 2.0) * slit_separation

    total_amp = np.zeros_like(x_arr, dtype=np.complex128)
    for y_j in offsets:
        r_j = np.sqrt(screen_distance**2 + (x_arr - y_j) ** 2)
        total_amp += per_slit_amplitude * np.exp(1j * k * r_j)

    envelope = single_slit_envelope(x_arr, wavelength, slit_width, screen_distance)
    coherent = np.abs(total_amp) ** 2
    incoherent = np.full_like(x_arr, n_slits * (per_slit_amplitude**2), dtype=np.float64)
    return envelope * (visibility * coherent + (1.0 - visibility) * incoherent)


def malus_law(angle_rad: float, initial_intensity: float = 1.0) -> float:
    """Return transmitted intensity ``I_0 * cos^2(theta)`` for linearly polarized light."""
    if initial_intensity < 0:
        raise ValueError("initial_intensity must be non-negative.")
    return float(initial_intensity * (np.cos(angle_rad) ** 2))


def three_polarizer_intensities(
    theta1_rad: float,
    theta2_rad: float,
    theta3_rad: float,
    unpolarized_input: float = 1.0,
) -> tuple[float, float, float]:
    """Return intensities ``(I1, I2, I3)`` after three sequential linear polarizers.

    Unpolarized input drops by 1/2 after the first polarizer, then follows Malus's law.
    """
    if unpolarized_input < 0:
        raise ValueError("unpolarized_input must be non-negative.")
    i1 = 0.5 * unpolarized_input
    i2 = malus_law(theta2_rad - theta1_rad, i1)
    i3 = malus_law(theta3_rad - theta2_rad, i2)
    return (float(i1), float(i2), float(i3))


def _basis_eigenstate(axis: BasisName, outcome: OutcomeSign) -> np.ndarray:
    """Return the normalized 2-D eigenstate for Stern-Gerlach basis X, Y, or Z."""
    s2 = 1.0 / np.sqrt(2.0)
    table = {
        ("Z", "+"): np.array([1.0, 0.0], dtype=np.complex128),
        ("Z", "-"): np.array([0.0, 1.0], dtype=np.complex128),
        ("X", "+"): np.array([s2, s2], dtype=np.complex128),
        ("X", "-"): np.array([s2, -s2], dtype=np.complex128),
        ("Y", "+"): np.array([s2, 1.0j * s2], dtype=np.complex128),
        ("Y", "-"): np.array([s2, -1.0j * s2], dtype=np.complex128),
    }
    key = (axis, outcome)
    if key not in table:
        raise ValueError(f"Unsupported analyzer specification: {key}")
    return table[key]


def stern_gerlach_sequential(
    stages: Sequence[tuple[BasisName, OutcomeSign]],
    *,
    initial_state: ArrayLike | None = None,
) -> tuple[list[float], list[float], np.ndarray]:
    """Simulate a chain of Stern-Gerlach analyzers via 2x2 projectors ``|e><e|``.

    When ``initial_state`` is ``None``, the incoming beam is treated as an unpolarized
    50/50 classical mixture, so the first analyzer transmits 0.5 into its kept branch.

    Returns ``(stage_probabilities, cumulative_fractions, final_state)``.
    """
    if len(stages) == 0:
        raise ValueError("stages must contain at least one (axis, outcome) pair.")

    stage_probs: list[float] = []
    cum_fractions: list[float] = []
    cum = 1.0
    state: np.ndarray | None = None

    if initial_state is not None:
        vec = np.asarray(initial_state, dtype=np.complex128).reshape(-1)
        if vec.shape != (2,):
            raise ValueError(f"initial_state must have length 2; got shape {vec.shape}.")
        norm = float(np.linalg.norm(vec))
        if np.isclose(norm, 0.0):
            raise ValueError("initial_state cannot be the zero vector.")
        state = vec / norm

    for idx, (axis, outcome) in enumerate(stages):
        eigen = _basis_eigenstate(axis, outcome)
        projector = np.outer(eigen, np.conj(eigen))
        if idx == 0 and state is None:
            # Unpolarized mixture rho = I / 2 gives Tr(P * I / 2) = 0.5
            p_stage = 0.5
        else:
            assert state is not None
            rho = np.outer(state, np.conj(state))
            p_stage = float(np.real(np.trace(projector @ rho)))
        cum *= p_stage
        stage_probs.append(p_stage)
        cum_fractions.append(cum)
        state = eigen

    assert state is not None
    return stage_probs, cum_fractions, state


def mach_zehnder_probabilities(phi_rad: float, *, arm_blocked: bool = False) -> dict[str, float]:
    """Return output probabilities ``{'D0': p0, 'D1': p1, 'absorbed': p_abs}``.

    Unblocked: BS1 (H) -> phase phi -> BS2 (H) yields ``cos^2(phi/2)`` at D0 and
    ``sin^2(phi/2)`` at D1. Blocking one arm removes interference and absorbs 50%
    at the blocker, sending 25% to D0 and 25% to D1.
    """
    if arm_blocked:
        return {"D0": 0.25, "D1": 0.25, "absorbed": 0.5}
    p0 = float(np.cos(phi_rad / 2.0) ** 2)
    p1 = float(np.sin(phi_rad / 2.0) ** 2)
    return {"D0": p0, "D1": p1, "absorbed": 0.0}


def rectangular_barrier_transmission(
    energy: float,
    barrier_height: float,
    barrier_width: float,
    *,
    mass: float = ELECTRON_MASS_SI,
    hbar: float = HBAR_SI,
) -> float:
    """Analytic 1-D stationary-wave transmission probability through a rectangular barrier.

    Valid for a piecewise-constant barrier of height ``V0`` and width ``a`` with
    incident particle energy ``E > 0``.
    """
    if energy <= 0 or barrier_height < 0 or barrier_width < 0 or mass <= 0 or hbar <= 0:
        raise ValueError("Invalid physical parameter for rectangular_barrier_transmission.")
    if barrier_height == 0.0 or barrier_width == 0.0:
        return 1.0

    if np.isclose(energy, barrier_height, rtol=1e-12, atol=0.0):
        denom = 1.0 + (mass * barrier_height * (barrier_width**2)) / (2.0 * (hbar**2))
        return float(1.0 / denom)

    if energy < barrier_height:
        kappa = np.sqrt(2.0 * mass * (barrier_height - energy)) / hbar
        denom = 1.0 + ((barrier_height**2) * (np.sinh(kappa * barrier_width) ** 2)) / (
            4.0 * energy * (barrier_height - energy)
        )
        return float(1.0 / denom)

    k2 = np.sqrt(2.0 * mass * (energy - barrier_height)) / hbar
    denom = 1.0 + ((barrier_height**2) * (np.sin(k2 * barrier_width) ** 2)) / (
        4.0 * energy * (energy - barrier_height)
    )
    return float(1.0 / denom)
