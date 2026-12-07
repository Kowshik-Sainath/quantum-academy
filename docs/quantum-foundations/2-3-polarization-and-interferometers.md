# Lesson 2.3: Polarization, Malus's Law & Mach-Zehnder Interferometers

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Lesson 2.2: Double-Slit Interference](2-2-double-slit-interference.md)
- **Estimated time:** 50–60 minutes
- **Learning objectives:**
    1. Derive **Malus's law** (\(I = I_0 \cos^2\theta\)) from vector projection followed by squaring.
    2. Explain why inserting a middle `45°` polarizer between crossed `0°` and `90°` polarizers increases transmission from `0%` to `12.5%` (unpolarized input).
    3. Map every optical component of a **Mach-Zehnder interferometer** onto Qiskit quantum gates: `BS1 → H`, `phase shifter → P(φ)` or `Rz(φ)`, `BS2 → H`.
    4. Compute open-arm interference (`cos²(φ/2)` / `sin²(φ/2)`) vs. blocked-arm which-path outcomes (`25% / 25%` + `50%` absorbed) and see why quantum algorithms act as **programmable interferometers**.

</div>

---

## 1. Polarization & Malus's Law (Project, Then Square)

**Visual intuition first:** A linear [polarizer](../resources/glossary.md#polarizer) acts like an optical basis filter—it keeps only the electric-field amplitude component aligned with its axis, and observed intensity equals that projected length squared.

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.8 — Malus's Law: Project Amplitude, Then Square</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_3_malus_projection.png" aria-label="Animation projecting a vertical polarization amplitude vector onto a rotating polarizer axis theta and tracing I = cos^2(theta)">
<source src="../../assets/animations/2_3_malus_projection.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Amplitude scales as \(\cos\theta\), so photon transmission probability scales as \(\cos^2\theta\) (**Malus's law**). At \(45^\circ\), amplitude is \(1/\sqrt{2}\) and probability is \(50\%\).

</figcaption>
</figure>

??? note "Transcript & Manim source (`MalusProjection`)"
    - **Walkthrough:** Left: incoming vertically polarized arrow (`0°`) projects perpendicularly onto a dashed polarizer axis rotating from `0°` to `90°`. Right: the transmitted curve plots `I(θ) = cos²(θ)` hitting `0.50` at `45°` and `0.00` at `90°`.
    - **Source:** [`animations/lesson_2_3.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_3.py)

**Plain English:** Unpolarized light carries every polarization equally, so the first linear polarizer always passes **50%** of the intensity (`I₁ = 0.5 I₀`) and resets the transmitted photons into a pure polarization along axis \(\theta_1\). A second polarizer tilted at angle \(\theta_2\) projects that vector onto the new axis by factor \(\cos(\theta_2 - \theta_1)\), so intensity multiplies by:

\[
I_2 = I_1 \cos^2(\theta_2 - \theta_1) \qquad (\text{Malus's law})
\]

Notice for single photons: a photon cannot split into `30%` of a photon! Instead, each photon is either transmitted whole (with probability \(\cos^2\Delta\theta\), now polarized along \(\theta_2\)) or absorbed.

---

## 2. The Three-Polarizer Surprise

**Visual intuition first:** Two crossed polarizers (`0°` followed by `90°`) block 100% of light (`0%` exits). Watch what happens when you slip a **third** polarizer tilted at `45°` *between* them!

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.9 — Inserting a 45° Middle Filter Lets 12.5% Through</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_3_three_polarizers.png" aria-label="Animation showing 0 deg followed by 90 deg blocking all light, then inserting a 45 deg polarizer in the middle restores 12.5% output">
<source src="../../assets/animations/2_3_three_polarizers.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Adding a filter **increases** transmitted light because each polarizer projects and *re-prepares* the photon state along the new axis: \(0.5 \times \cos^2 45^\circ \times \cos^2 45^\circ = 0.125\) (`12.5%`).

</figcaption>
</figure>

??? note "Transcript & Manim source (`ThreePolarizers`)"
    - **Walkthrough:** `P1 (0°)` passes `50%` of unpolarized light; `P3 (90°)` blocks `100%` of it (`0%` out). Sliding `P2 (45°)` into the gap projects `0° → 45°` (`25%` intensity) and then `45° → 90°` (`12.5%` of original unpolarized input, or `25%` of `P1`'s output).
    - **Source:** [`animations/lesson_2_3.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_3.py)

### Interactive Widget: Three-Polarizer Surprise Lab

<div data-qca-widget="polarizer-lab"></div>
<noscript>
  <p><em>Interactive Three-Polarizer Lab requires JavaScript. Enable JavaScript to insert/remove P2 and adjust filter angles live.</em></p>
</noscript>

---

## 3. Mach-Zehnder Interferometer = `H · P(φ) · H`

**Visual intuition first:** Watch how a [Mach-Zehnder interferometer](../resources/glossary.md#mach-zehnder-interferometer) turns relative path phase directly into a programmable photon switch between detector `D0` and detector `D1`.

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.10 — Open Mach-Zehnder Interferometer (H · P(φ) · H)</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_3_mach_zehnder_open.png" aria-label="Animation of an open Mach-Zehnder optical bench sweeping phase shift phi from 0 to 2*pi while detector bars D0 and D1 oscillate cleanly between 100% and 0%">
<source src="../../assets/animations/2_3_mach_zehnder_open.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

At \(\varphi = 0\), \(100\%\) of photons exit into `D0`; at \(\varphi = \pi\), \(H \cdot Z \cdot H = X\) flips the routing deterministically into `D1`.

</figcaption>
</figure>

??? note "Transcript & Manim source (`MachZehnderOpen`)"
    - **Walkthrough:** Input state `|0⟩` enters Beam Splitter 1 (`H`), splits across top and bottom paths, accumulates relative phase `φ` in the lower arm, and recombines at Beam Splitter 2 (`H`). Live probability bars trace `P(D0) = cos²(φ/2)` and `P(D1) = sin²(φ/2)` across `0 → π → 2π`.
    - **Source:** [`animations/lesson_2_3.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_3.py)

Now drop an opaque blocker into the lower arm to learn whether the photon took the lower route:

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.11 — Blocked Lower Arm: Which-Path Knowledge Kills Interference</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_3_mach_zehnder_blocked.png" aria-label="Animation dropping a red absorber into the lower arm of a Mach-Zehnder interferometer, fixing outcomes at 25% D0, 25% D1, and 50% absorbed">
<source src="../../assets/animations/2_3_mach_zehnder_blocked.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

When the lower arm is blocked, `50%` of photons are absorbed there; the surviving `50%` reach `BS2` along the upper arm alone and split `50/50`, giving `25% D0`, `25% D1`, `50%` absorbed regardless of \(\varphi\).

</figcaption>
</figure>

??? note "Transcript & Manim source (`MachZehnderBlocked`)"
    - **Walkthrough:** With the lower path blocked, amplitude in the bottom arm vanishes (`50%` probability absorbed). No second path remains to interfere at `BS2`, freezing detector bars at `D0 = 25%`, `D1 = 25%`, `Blocked = 50%`.
    - **Source:** [`animations/lesson_2_3.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_3.py)

**Math & Qiskit connection:** Let `|0⟩` represent the upper/horizontal path and `|1⟩` represent the lower/vertical path. Using `BS1 = H`, phase shifter `P(φ) = diag(1, e^{iφ})`, and `BS2 = H`:

\[
|\psi_{\text{out}}\rangle = H P(\varphi) H |0\rangle
= e^{i\varphi/2}\cos\!\left(\frac{\varphi}{2}\right)|0\rangle - i e^{i\varphi/2}\sin\!\left(\frac{\varphi}{2}\right)|1\rangle
\]

Squaring magnitudes gives **exact** detector probabilities:

\[
P(D_0) = \cos^2\!\left(\frac{\varphi}{2}\right),
\qquad
P(D_1) = \sin^2\!\left(\frac{\varphi}{2}\right)
\]

What if a hardware library uses `Rz(φ) = diag(e^{-iφ/2}, e^{+iφ/2})` instead of `P(φ)`? Since `P(φ) = e^{+iφ/2} Rz(φ)`, **`H · Rz(φ) · H` and `H · P(φ) · H` differ only by an unobservable global phase `e^{+iφ/2}`**—they give identical detector probabilities for every `φ`!

!!! tip "Every Quantum Algorithm Is a Programmable Interferometer"
    At `φ = 0`, `H · I · H = I` routes `|0⟩ → |0⟩`. At `φ = π`, `H · Z · H = X` routes `|0⟩ → |1⟩`. Larger quantum algorithms (Deutsch-Jozsa, Grover, Quantum Phase Estimation) replace the single phase dial `φ` with a multi-qubit **oracle** that writes phases onto computational paths before final Hadamards steer amplitudes toward the answer.

### Interactive Widget: Mach-Zehnder Optical Bench

<div data-qca-widget="mach-zehnder"></div>
<noscript>
  <p><em>Interactive Mach-Zehnder Lab requires JavaScript. Enable JavaScript to sweep φ and toggle the arm block live.</em></p>
</noscript>

---

## 4. Code & Hands-On Colab Notebooks

```python
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import numpy as np

for phi in [0.0, np.pi / 2, np.pi]:
    qc_p = QuantumCircuit(1); qc_p.h(0); qc_p.p(phi, 0); qc_p.h(0)
    qc_rz = QuantumCircuit(1); qc_rz.h(0); qc_rz.rz(phi, 0); qc_rz.h(0)
    sv_p, sv_rz = Statevector.from_instruction(qc_p), Statevector.from_instruction(qc_rz)
    assert sv_p.equiv(sv_rz)  # identical up to global phase
    print(f"phi={phi:.2f} -> probs={sv_p.probabilities_dict()}")
```

<div class="colab-link" style="display:flex; flex-wrap:wrap; gap:0.75rem;">
  <a href="https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/02b_polarization_and_stern_gerlach.ipynb" target="_blank" rel="noopener">
    <img src="../../assets/open-in-colab.svg" alt="Open Lab 02b (Polarization & SG) in Colab">
  </a>
  <a href="https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/02c_mach_zehnder_qiskit.ipynb" target="_blank" rel="noopener">
    <img src="../../assets/open-in-colab.svg" alt="Open Lab 02c (Mach-Zehnder Qiskit) in Colab">
  </a>
</div>

---

## 5. Quiz & Coding Challenges

### Quiz (Click to Reveal Answers)

??? question "1. Unpolarized light of intensity `I₀ = 1.0` passes through a `0°` polarizer and then a `30°` polarizer. What fraction exits?"
    The first polarizer transmits `0.5`, and Malus's law gives `0.5 * cos²(30°) = 0.5 * 0.75 = 0.375` (`37.5%`).

??? question "2. Why does inserting a `45°` polarizer between `0°` and `90°` polarizers increase output from `0%` to `12.5%`?"
    Each polarizer is not a passive sieve that remembers prior history—it **projects** photons onto its transmission axis. After passing `45°`, photons exist in an equal superposition of `0°` and `90°`, allowing `cos²(45°) = 50%` of the `45°` beam to pass `90°`.

??? question "3. In Qiskit, why do `H · P(φ) · H` and `H · Rz(φ) · H` give identical detector probabilities?"
    Because `P(φ) = e^{iφ/2} Rz(φ)`: they differ only by a global phase factor `e^{iφ/2}`, which vanishes when taking squared moduli.

??? question "4. What happens in a Mach-Zehnder interferometer at `φ = π/2`?"
    \(P(D_0) = \cos^2(\pi/4) = 0.50\) and \(P(D_1) = \sin^2(\pi/4) = 0.50\)—an equal 50/50 split between the detectors.

??? question "5. When the lower arm is blocked (`arm_blocked = True`), why do `D0` and `D1` each get `25%` instead of `50%`?"
    Because `50%` of the input photons hit the blocker in the lower arm and are absorbed. The remaining `50%` arrive along the upper arm alone and split `50/50` at `BS2`, giving `0.5 * 0.5 = 25%` at each detector.

### Coding Challenges

1. **N-polarizer staircase:** Write a Python function dividing `90°` into `N` equal polarizer steps of `90° / N` each (after an initial `0°` polarized state). Compute survival probability for `N = 1, 5, 20, 100` and observe it approach `100%` (the discrete **Quantum Zeno effect**!).
2. **Which-path tagger in Qiskit:** Add a second qubit `q[1]` initialized to `|0⟩` and place `qc.cx(0, 1)` between `H` and `P(φ)` in `mz_circuit_p`. Verify `Statevector.from_instruction(qc).probabilities([0])` equals `[0.5, 0.5]` for any `φ`.

---

## 6. Go Deeper *(Optional)*

- *(Optional)* **[Quantum Country](https://quantum.country/)**: Intuition for single-qubit gates as interferometric rotations.
- *(Optional)* **[IBM Quantum Learning](https://learning.quantum.ibm.com)**: Single-qubit gate identities (`H`, `P`, `Rz`, `Z`) in Qiskit.

---

## Next Lesson

Continue to **[Lesson 2.4: Stern-Gerlach & Quantum Measurement](2-4-stern-gerlach-and-measurement.md)**.
