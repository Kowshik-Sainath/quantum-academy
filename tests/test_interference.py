"""Unit tests for Module 2 interference, polarization, Stern-Gerlach, MZ, and tunnelling."""

import sys
from pathlib import Path
import numpy as np
import pytest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantum_academy.interference import (  # noqa: E402
    fringe_spacing,
    mach_zehnder_probabilities,
    malus_law,
    n_slit_intensity,
    rectangular_barrier_transmission,
    single_slit_envelope,
    stern_gerlach_sequential,
    three_polarizer_intensities,
    two_slit_intensity,
)


def test_double_slit_fringe_spacing_and_visibility():
    wavelength = 500e-9
    slit_sep = 1e-4
    screen_dist = 2.0
    expected_dx = fringe_spacing(wavelength, screen_dist, slit_sep)
    assert np.isclose(expected_dx, 0.01)

    x = np.linspace(-0.025, 0.025, 4001)
    coherent = two_slit_intensity(
        x, wavelength, slit_sep, screen_dist, slit_width=0.0, visibility=1.0
    )
    incoherent = two_slit_intensity(
        x, wavelength, slit_sep, screen_dist, slit_width=0.0, visibility=0.0
    )

    # V=0 gives classical sum of intensities (2.0 everywhere when envelope=1)
    assert np.allclose(incoherent, 2.0)

    # V=1 gives constructive peak 4.0 at x=0 and near-zero minima at +/- dx/2
    mid = len(x) // 2
    assert np.isclose(coherent[mid], 4.0, atol=1e-3)

    # Measure peak-to-peak spacing around central region
    pos_mask = (x > 0.004) & (x < 0.016)
    first_peak_x = x[pos_mask][np.argmax(coherent[pos_mask])]
    assert np.isclose(first_peak_x, expected_dx, rtol=0.02)

    # Envelope reduces off-axis peaks when slit_width > 0
    with_env = two_slit_intensity(
        x, wavelength, slit_sep, screen_dist, slit_width=2e-5, visibility=1.0
    )
    env_only = single_slit_envelope(x, wavelength, 2e-5, screen_dist)
    assert np.allclose(with_env, coherent * env_only)


def test_n_slit_central_peak_scaling():
    x = np.array([0.0])
    # Far-field parameters: d = 5e-5, L = 2.0, lambda = 500e-9
    i3_coh = n_slit_intensity(x, 3, 500e-9, 5e-5, 2.0, visibility=1.0)[0]
    i3_incoh = n_slit_intensity(x, 3, 500e-9, 5e-5, 2.0, visibility=0.0)[0]
    assert np.isclose(i3_incoh, 3.0)
    assert np.isclose(i3_coh, 9.0, rtol=1e-2)


def test_malus_and_three_polarizers():
    assert np.isclose(malus_law(0.0), 1.0)
    assert np.isclose(malus_law(np.pi / 4), 0.5)
    assert np.isclose(malus_law(np.pi / 2), 0.0)

    # 0 -> 90 blocks all post-first light
    i1, i2, _ = three_polarizer_intensities(0.0, np.pi / 2, np.pi / 2)
    assert np.isclose(i1, 0.5) and np.isclose(i2, 0.0)

    # 0 -> 45 -> 90 passes 25% of post-first-polarizer intensity (0.125 / 0.5 = 0.25)
    i1, i2, i3 = three_polarizer_intensities(0.0, np.pi / 4, np.pi / 2)
    assert np.isclose(i1, 0.5)
    assert np.isclose(i2, 0.25)
    assert np.isclose(i3, 0.125)
    assert np.isclose(i3 / i1, 0.25)


def test_stern_gerlach_sequential_fractions():
    # Z(+) -> X(+) -> Z(-): 1/2 at final stage, 1/8 of initial unpolarized beam
    stage_p, cum_f, final_state = stern_gerlach_sequential(
        [("Z", "+"), ("X", "+"), ("Z", "-")]
    )
    assert np.allclose(stage_p, [0.5, 0.5, 0.5])
    assert np.allclose(cum_f, [0.5, 0.25, 0.125])
    assert np.allclose(final_state, [0.0, 1.0])

    # Repeat Z(+) -> Z(+) gives conditional probability 1.0 at second analyzer
    stage_rep, cum_rep, _ = stern_gerlach_sequential([("Z", "+"), ("Z", "+")])
    assert np.allclose(stage_rep, [0.5, 1.0])
    assert np.allclose(cum_rep, [0.5, 0.5])


def test_mach_zehnder_and_qiskit_cross_check():
    p_zero = mach_zehnder_probabilities(0.0)
    assert np.isclose(p_zero["D0"], 1.0) and np.isclose(p_zero["D1"], 0.0)

    p_pi = mach_zehnder_probabilities(np.pi)
    assert np.isclose(p_pi["D0"], 0.0) and np.isclose(p_pi["D1"], 1.0)

    p_blocked = mach_zehnder_probabilities(0.37, arm_blocked=True)
    assert p_blocked == {"D0": 0.25, "D1": 0.25, "absorbed": 0.5}

    # Cross-check against Qiskit H - Rz(phi) - H (differs from H - P(phi) - H by global phase e^{-i phi/2})
    for phi in np.linspace(0, 2 * np.pi, 9):
        qc_rz = QuantumCircuit(1)
        qc_rz.h(0)
        qc_rz.rz(float(phi), 0)
        qc_rz.h(0)
        sv_rz = Statevector.from_instruction(qc_rz)

        qc_p = QuantumCircuit(1)
        qc_p.h(0)
        qc_p.p(float(phi), 0)
        qc_p.h(0)
        sv_p = Statevector.from_instruction(qc_p)

        # Global phase difference e^{-i phi/2}: sv_rz == exp(-i*phi/2) * sv_p
        assert np.allclose(sv_rz.data, np.exp(-1j * phi / 2.0) * sv_p.data)

        probs_qiskit = sv_rz.probabilities_dict()
        mz = mach_zehnder_probabilities(float(phi))
        assert np.isclose(probs_qiskit.get("0", 0.0), mz["D0"])
        assert np.isclose(probs_qiskit.get("1", 0.0), mz["D1"])


def test_rectangular_barrier_transmission_decreases_with_width():
    # Dimensionless units: E = 1.0, V0 = 2.0, mass = 0.5, hbar = 1.0
    widths = [0.2, 0.6, 1.2, 2.0]
    transmissions = [
        rectangular_barrier_transmission(1.0, 2.0, w, mass=0.5, hbar=1.0)
        for w in widths
    ]
    assert all(0.0 < t < 1.0 for t in transmissions)
    assert all(transmissions[i] > transmissions[i + 1] for i in range(len(transmissions) - 1))

    # Zero width -> transmission 1.0
    assert np.isclose(rectangular_barrier_transmission(1.0, 2.0, 0.0, mass=0.5, hbar=1.0), 1.0)
