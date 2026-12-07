# Lesson 2.6: Project — Unified Quantum Interference Simulator

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Lessons 2.1–2.5](module-2-overview.md) and [`QuantumMathToolkit`](../mathematics/1-5-project-quantum-math-toolkit.md)
- **Estimated time:** 45–60 minutes
- **Learning objectives:**
    1. Assemble all five physical interference experiments (`two_slit_intensity`, `n_slit_intensity`, `malus_law`, `stern_gerlach_sequential`, `mach_zehnder_probabilities`, and `rectangular_barrier_transmission`) into a unified Python package [`quantum_academy.interference`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/src/quantum_academy/interference.py).
    2. Validate analytical laws with quantitative checks: **phase-inversion swap** (\(\varphi \to \varphi + \pi\)), **visibility sweep** (\(V \in [0, 1]\)), **3-slit \(N^2\) scaling**, and **barrier-width monotonicity**.
    3. Cross-check the optical Mach-Zehnder model against Qiskit's `H · Rz(φ) · H` circuit using both exact `Statevector` and shot-based `AerSimulator`.

</div>

---

## 1. Architecture of the Interference Suite

Every physical simulation in [`src/quantum_academy/interference.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/src/quantum_academy/interference.py) obeys the exact same rule from Lesson 2.1:

\[
P(\text{outcome}) = \left|\sum_{\text{paths } j} \psi_j\right|^2
\]

| Function in `quantum_academy.interference` | Physical System | Key Verification Invariant |
| :--- | :--- | :--- |
| `fringe_spacing`, `two_slit_intensity` | Far-field double-slit + Fraunhofer `sinc²` | Numerical spacing matches \(\lambda L / d\); `V = 0` gives classical `I₁ + I₂` |
| `n_slit_intensity` | `N`-slit diffraction grating | Coherent far-field peak scales as \(N^2\) vs. incoherent \(N\) |
| `malus_law`, `three_polarizer_intensities` | Polarizer stack (`0° → 45° → 90°`) | Middle `45°` filter lifts output from `0%` to `12.5%` (unpolarized input) |
| `stern_gerlach_sequential` | Non-commuting `Z, X, Y` spin filters | `|+Z⟩ → |+X⟩ → |-Z⟩` gives `0.25` (`0.125` unpolarized); `|+Z⟩ → |-Z⟩` gives `0.0` |
| `mach_zehnder_probabilities` | Open & blocked optical interferometer | \(\varphi \to \varphi + \pi\) swaps `D0 ↔ D1`; blocked arm locks `25% / 25% / 50%` |
| `rectangular_barrier_transmission` | 1-D electron tunnelling (`E < V₀` & `E ≥ V₀`) | Strictly decreases exponentially with barrier width `a` for `E < V₀` |

---

## 2. Capstone Validation Highlights

### A. Phase-Inversion Swap Check
In a Mach-Zehnder interferometer, adding \(\pi\) radians to one arm exchanges constructive and destructive interference at the two output ports:

\[
P_{\text{D0}}(\varphi + \pi) = \cos^2\!\left(\frac{\varphi + \pi}{2}\right) = \sin^2\!\left(\frac{\varphi}{2}\right) = P_{\text{D1}}(\varphi)
\]

### B. Visibility Sweep (`V = 0 → 1`) & 3-Slit Extension (`N²` Peak)
Sweeping `visibility` smoothly interpolates from a purely classical mixture (`V = 0`, no cross term) to full quantum coherence (`V = 1`). Extending from 2 slits to 3 slits raises the coherent center peak from \(2^2 = 4\) to \(3^2 = 9\) single-slit units while sharpening the primary fringes.

### C. Qiskit `H · Rz(φ) · H` vs. `AerSimulator` Shots
Running `QuantumCircuit(1)` with `qc.h(0); qc.rz(phi, 0); qc.h(0)` reproduces `mach_zehnder_probabilities(phi)` to floating-point precision in `Statevector` and within binomial shot noise (`±1/√N_shots`) on `AerSimulator`.

---

## 3. Run the Capstone Suite Locally or in Colab

```bash
pytest -v tests/test_interference.py
```

```python
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from quantum_academy.interference import (
    fringe_spacing,
    mach_zehnder_probabilities,
    n_slit_intensity,
    rectangular_barrier_transmission,
    stern_gerlach_sequential,
    three_polarizer_intensities,
)

# 1. Phase-inversion swap check
for phi in [0.0, 0.4, np.pi / 2]:
    a = mach_zehnder_probabilities(phi)
    b = mach_zehnder_probabilities(phi + np.pi)
    assert np.isclose(a["D0"], b["D1"]) and np.isclose(a["D1"], b["D0"])

# 2. Qiskit H-Rz(phi)-H equivalence
qc = QuantumCircuit(1); qc.h(0); qc.rz(1.1, 0); qc.h(0)
probs = Statevector.from_instruction(qc).probabilities_dict()
assert np.isclose(probs["0"], mach_zehnder_probabilities(1.1)["D0"])

# 3. 3-slit coherent peak == 9 in far field
assert np.isclose(n_slit_intensity([0.0], 3, 550e-9, 0.12e-3, 10.0)[0], 9.0, rtol=1e-3)
print("All inline capstone checks passed!")
```

<div class="colab-link">
  <a href="https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/02d_interference_simulator_project.ipynb" target="_blank" rel="noopener">
    <img src="../../assets/open-in-colab.svg" alt="Open Capstone Lab 02d in Colab">
  </a>
</div>

---

## 4. Quiz & Extension Challenges

### Quiz (Click to Reveal Answers)

??? question "1. Why does replacing `P(φ)` with `Rz(φ)` leave `H · gate · H` detector statistics unchanged?"
    Because `P(φ) = e^{iφ/2} Rz(φ)`, differing solely by an unobservable global phase factor.

??? question "2. How does the peak coherent intensity of `N` equally illuminated slits scale relative to `N` classical incoherent slits?"
    Coherently as \(N^2\) (versus \(N\) classically), because the amplitudes sum to \(N A\) before squaring.

??? question "3. What happens when `visibility` drops from `1.0` to `0.0` in `two_slit_intensity`?"
    The interference cross-term `2 * Re(conj(psi1) * psi2)` shrinks linearly to zero, smoothly reducing the oscillating pattern to the classical sum `I₁ + I₂`.

??? question "4. In `stern_gerlach_sequential`, why do we renormalize the state vector after each projective stage?"
    Conditional on surviving stage `k`, the particle has a `100%` probability of remaining in that eigenket entering stage `k + 1`; tracking `cumulative` records the unconditional fraction surviving all stages so far.

??? question "5. Why does `rectangular_barrier_transmission` switch from `sinh` (`E < V₀`) to `sin` (`E > V₀`)?"
    For `E < V₀`, the spatial wavenumber is imaginary (`iκ`), turning plane-wave oscillations into decaying exponentials (`sinh`); for `E > V₀`, the wavenumber `q` is real, yielding oscillatory transmission with unit-transmission resonances at `q·a = nπ`.

### Extension Challenges

1. **Visibility estimator from shots:** Sample `2000` photons from `two_slit_intensity(..., visibility=0.75)` on `[-dx, dx]`, histogram the hits, and recover an empirical visibility estimate `(I_max - I_min) / (I_max + I_min)`.
2. **Wave-packet animation sweep:** Animate a Gaussian wave packet hitting a barrier numerically (or plot its transmitted fraction vs. `a`) and verify exponential attenuation matches `rectangular_barrier_transmission`.

---

## Next Step

Read the short **[Decoherence Preview](decoherence-preview.md)** to see what happens when real quantum hardware leaks which-path information to its surroundings.
