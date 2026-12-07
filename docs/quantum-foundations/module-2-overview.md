# Module 2: Introduction to Quantum Mechanics (Visual-First)

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Module 0: Orientation](../getting-started/module-0-orientation.md), [Module 1: Mathematics](../mathematics/module-1-overview.md)
- **Estimated time:** 3.5–4.5 hours across 6 lessons + 2 short synthesis pages
- **Central principle:** **Amplitudes add, then you square.** Every experiment in quantum mechanics obeys this rule, and every quantum algorithm is a **programmable interferometer**.

</div>

---

## Why Start With Physics Experiments?

In Module 1 you learned the algebra of complex vectors and unitary matrices. Module 2 reveals **why nature uses that exact math**:

1. **Double-slit interference** shows that two ways of reaching the same outcome add as **complex waves** before you square them into probabilities.
2. **Polarization & Mach-Zehnder interferometers** turn interference into a clean two-state optical bench—an exact physical realization of `H · P(φ) · H`.
3. **Sequential Stern-Gerlach magnets** demonstrate that measuring along `X` resets prior certainty along `Z`, visualizing projective measurement and non-commuting bases.
4. **Wave packets & tunnelling** show that Heisenberg uncertainty is **wave geometry (Fourier transform)**, while barrier tunnelling powers Josephson junctions inside real superconducting qubits.

---

## Module 2 Learning Path

| Page | Topic | Interactive Tools | Est. Time |
| :--- | :--- | :--- | :--- |
| **[2.1 Classical vs. Quantum](2-1-classical-vs-quantum.md)** | Why positive probabilities can't cancel; quantum coins (`H·H = I`) | Phase Interference widget + 3 animations | 35–45 min |
| **[2.2 Double-Slit Interference](2-2-double-slit-interference.md)** | Path-length phases, Fraunhofer `sinc²`, single-particle buildup, which-path | Double-Slit Explorer + Colab `02a` | 50–60 min |
| **[2.3 Polarization & Interferometers](2-3-polarization-and-interferometers.md)** | Malus's law, 3-polarizer surprise, Mach-Zehnder & Qiskit `H·Rz(φ)·H` | Polarizer Lab + Mach-Zehnder Lab + Colab `02b`/`02c` | 50–60 min |
| **[2.4 Stern-Gerlach & Measurement](2-4-stern-gerlach-and-measurement.md)** | Discrete spin, `Z→X→Z` erasure, `θ` vs Bloch `2θ`, projectors | Stern-Gerlach Builder + Colab `02b` | 40–50 min |
| **[2.5 Uncertainty & Tunnelling](2-5-uncertainty-and-tunnelling.md)** | Fourier uncertainty, wave packets, barrier tunnelling, Josephson qubits | Uncertainty & Tunnelling Lab | 45–55 min |
| **[2.6 Project: Interference Simulator](2-6-project-interference-simulator.md)** | Unified Python suite, phase-swap test, 3-slit scaling & Qiskit sweep | Colab `02d` + `pytest` suite | 45–60 min |
| **[Decoherence Preview](decoherence-preview.md)** | Why environment entanglement erodes visibility `V → 0` | 1-page preview (links to future Noise module) | 10 min |
| **[Module 2 Recap](module-2-recap.md)** | 10 one-line takeaways & experiment-to-algorithm map | Mermaid synthesis diagram | 10 min |

---

## Pre-Rendered Manim Animation Index

Every Module 2 lesson introduces each concept visually before equations. You can preview all 18 animations inside the lessons or inspect their Python source in [`animations/`](https://github.com/Kowshik-Sainath/quantum-academy/tree/main/animations):

| Lesson | Animation Slug | Focus |
| :--- | :--- | :--- |
| 2.1 | `2_1_probability_vs_amplitude` | 1-D probability bars vs. 2-D complex amplitude arrows |
| 2.1 | `2_1_coin_interference` | Classical fair coin (`50/50`) vs. Hadamard coin (`100% |0⟩`) |
| 2.1 | `2_1_phase_cancels_paths` | Sweeping relative phase `φ` oscillates `P = cos²(φ/2)` |
| 2.2 | `2_2_classical_pellets` | Two classical slits add monotonically (`I₁ + I₂`) |
| 2.2 | `2_2_wave_interference` | Path-length difference `r₂ − r₁` creates Fraunhofer fringes |
| 2.2 | `2_2_single_particle_buildup` | Localized single hits accumulate into interference fringes |
| 2.2 | `2_2_which_path_erasure` | Visibility sweep `V: 1 → 0` erases fringes into classical sum |
| 2.3 | `2_3_malus_projection` | Polarizer vector projection `cos(θ)` and intensity `cos²(θ)` |
| 2.3 | `2_3_three_polarizers` | Inserting a `45°` polarizer between `0°` and `90°` restores `12.5%` |
| 2.3 | `2_3_mach_zehnder_open` | Open interferometer (`H·P(φ)·H`) sweeps output `D0 ↔ D1` |
| 2.3 | `2_3_mach_zehnder_blocked` | Blocked lower arm destroys interference (`25% / 25% / 50%`) |
| 2.4 | `2_4_stern_gerlach_discrete` | Classical continuous smear vs. quantized `+Z / -Z` spots |
| 2.4 | `2_4_sequential_sg_erases_z` | Inserting `SG-X` between `+Z` and `-Z` unlocks `25%` survival |
| 2.4 | `2_4_eigenstates_and_projectors` | Orthogonal basis projection and Born-rule probability |
| 2.5 | `2_5_fourier_uncertainty` | Real FFT pair: squeezing `Δx` widens `Δp` inversely |
| 2.5 | `2_5_gaussian_wavepacket_vs_eigenstate` | Infinite plane wave vs. localized Gaussian wave packet |
| 2.5 | `2_5_quantum_tunnelling` | Evanescent `e^(-κx)` decay inside a 1-D rectangular barrier |
| 2.5 | `2_5_hardware_and_superposition_preview` | Josephson `Al–AlOx–Al` junction & double-well qubit levels |

---

## Next Step

Start **[Lesson 2.1: Classical Probability vs. Quantum Amplitudes](2-1-classical-vs-quantum.md)**.
