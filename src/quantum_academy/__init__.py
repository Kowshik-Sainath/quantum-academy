"""Quantum Computing Academy math and physics simulation package."""

from quantum_academy.interference import (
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
from quantum_academy.toolkit import QuantumMathToolkit

__all__ = [
    "QuantumMathToolkit",
    "fringe_spacing",
    "single_slit_envelope",
    "two_slit_intensity",
    "n_slit_intensity",
    "malus_law",
    "three_polarizer_intensities",
    "stern_gerlach_sequential",
    "mach_zehnder_probabilities",
    "rectangular_barrier_transmission",
]
