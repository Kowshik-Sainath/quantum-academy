# Lesson 2.4: Stern-Gerlach & Quantum Measurement

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Lesson 2.3: Polarization & Interferometers](2-3-polarization-and-interferometers.md)
- **Estimated time:** 40–50 minutes
- **Learning objectives:**
    1. Contrast classical continuous magnetic deflection with **discrete spin quantization** (`+Z` and `-Z`).
    2. Compute transmission through sequential Stern-Gerlach filters (`Z → X → Z`) using `2×2` [projectors](../resources/glossary.md#projector) and explain why `X` measurement erases prior `Z` certainty.
    3. Distinguish polarization angle \(\theta\) (`cos² θ`, orthogonal at `90°`) from spin-1/2 Bloch angle \(\alpha\) (`cos²(α/2)`, orthogonal at `180°`).
    4. State the standard Born-rule & state-update formalism neutrally while noting that quantum interpretations differ on physical collapse.

</div>

---

## 1. Two Discrete Spots Instead of a Continuous Band

**Visual intuition first:** In 1922, Otto Stern and Walther Gerlach fired neutral silver atoms through an inhomogeneous magnetic field (`SG-Z`). Instead of a continuous vertical smear, every atom landed cleanly in **only two spots**.

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.12 — Stern-Gerlach: Classical Smear vs. Two Discrete Spots</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_4_stern_gerlach_discrete.png" aria-label="Animation contrasting classical continuous vertical magnet deflection against the actual quantum observation of only two discrete +Z and -Z spots">
<source src="../../assets/animations/2_4_stern_gerlach_discrete.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Classically, randomly tilted atomic magnets should paint a continuous vertical band. Experimentally, silver atoms deflect to only two discrete outcomes—the exact origin of a physical [qubit](../resources/glossary.md#qubit) (`|+Z⟩ ≡ |0⟩` and `|-Z⟩ ≡ |1⟩`).

</figcaption>
</figure>

??? note "Transcript & Manim source (`SternGerlachDiscrete`)"
    - **Walkthrough:** Top row: classical randomly oriented dipoles fan smoothly across the detector screen. Bottom row: silver atoms emerging from an `SG-Z` magnet split sharply into only `+Z` (`|0⟩`) and `-Z` (`|1⟩`) beams with empty space between them.
    - **Source:** [`animations/lesson_2_4.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_4.py)

---

## 2. Sequential Filters: Measuring `X` Erases Certainty About `Z`

**Visual intuition first:** Watch what happens when you cascade Stern-Gerlach filters. Sending `|+Z⟩` atoms straight into a `-Z` filter blocks `100%` of them (`0%` survives). Inserting an `X+` filter in between unlocks **`25%` survival** through `-Z`!

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.13 — Measuring X Resets Prior Z Knowledge</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_4_sequential_sg_erases_z.png" aria-label="Animation showing Z+ followed by Z- gives 0% transmission, then inserting an X+ filter between them allows 25% of |+Z> atoms to exit -Z">
<source src="../../assets/animations/2_4_sequential_sg_erases_z.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Passing `|+Z⟩` through `SG-X (+)` prepares `|+X⟩ = (|+Z⟩ + |-Z⟩)/√2`, erasing memory of the earlier `Z` measurement so `25%` of the `|+Z⟩` beam (`12.5%` from an unpolarized oven) now exits `|-Z⟩`.

</figcaption>
</figure>

??? note "Transcript & Manim source (`SequentialSGErasesZ`)"
    - **Walkthrough:** `|+Z⟩` atoms entering `SG-Z (-Z)` have `0%` chance of exiting. Slipping an `SG-X (+X)` filter between them selects `|+X⟩` (`50%` survival), which is a 50/50 superposition of `|+Z⟩` and `|-Z⟩`—so `50% × 50% = 25%` now exits `-Z`!
    - **Source:** [`animations/lesson_2_4.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_4.py)

---

## 3. Orthogonal Projection, Collapse & the Factor-of-2 Angle Rule

**Visual intuition first:** Every measurement device defines an orthonormal basis `{|u₀⟩, |u₁⟩}` (its [eigenstates](../resources/glossary.md#eigenstate)). Watch the standard measurement rule geometrically: project the state vector onto each basis axis, square the length for probability, and update the state to that eigenstate.

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.14 — Measurement Rule: Orthogonal Projection & Born Rule</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_4_eigenstates_and_projectors.png" aria-label="Animation projecting a state vector |psi> orthogonally onto orthonormal basis vectors |u0> and |u1>, showing squared lengths as probabilities">
<source src="../../assets/animations/2_4_eigenstates_and_projectors.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Projecting \(|\psi\rangle\) with \(P_i = |u_i\rangle\langle u_i|\) gives probability \(p_i = |\langle u_i|\psi\rangle|^2\) and updated post-measurement state \(P_i|\psi\rangle/\sqrt{p_i} = |u_i\rangle\).

</figcaption>
</figure>

??? note "Transcript & Manim source (`EigenstatesAndProjectors`)"
    - **Walkthrough:** Given basis `{|u₀⟩, |u₁⟩}`, dashed orthogonal drops from `|ψ⟩` give `|<u₀|ψ>|²` and `|<u₁|ψ>|²`. When `u₀` is observed, the standard state-update rule replaces `|ψ⟩` with normalized `P₀|ψ⟩ = |u₀⟩`.
    - **Source:** [`animations/lesson_2_4.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_4.py)

**Plain English & Measurement Rule:** In the standard formalism of quantum mechanics, observing an outcome associated with eigenstate `|u_i⟩` occurs with probability `p_i = |⟨u_i|ψ⟩|²`, and afterward the state is updated to `|u_i⟩` (**state collapse** / projection rule). *(Quantum interpretations differ on what happens physically during collapse—for example, whether collapse is a physical discontinuity, an apparent branching via environment entanglement, or an update of an observer's information—and all standard interpretations yield identical experimental predictions for sequential filters.)*

### Crucial Geometry Comparison: Polarization `θ` vs. Spin-1/2 `α`

Why do horizontal and vertical polarizers sit **`90°` apart** in physical space, whereas `+Z` and `-Z` spins sit **`180°` apart** in physical space?

| Physical System | Orthogonal States in 3-D Space | Transmission Law | `45°` Rotation Result | `90°` Rotation Result |
| :--- | :--- | :--- | :--- | :--- |
| **Linear Polarizer** (angle \(\theta\)) | `0°` and `90°` | \(\cos^2(\theta)\) | `50%` | `0%` (orthogonal!) |
| **Stern-Gerlach / Bloch Sphere** (angle \(\alpha\)) | `0°` (`+Z`) and `180°` (`-Z`) | \(\cos^2(\alpha / 2)\) | `cos²(22.5°) ≈ 85.4%` | `cos²(45°) = 50%` (`X` basis!) |

Notice the shared mathematics! Both live on a 2-D complex state space (a qubit): for spin-1/2 (and the Bloch sphere), physical rotation angle \(\alpha\) maps to Hilbert-space angle \(\alpha/2\), which is why rotating an `SG` magnet by `90°` takes you from `Z` to the mutually unbiased `X` basis rather than `-Z`.

### Interactive Widget: Sequential Stern-Gerlach Builder

<div data-qca-widget="stern-gerlach"></div>
<noscript>
  <p><em>Interactive Stern-Gerlach Builder requires JavaScript. Enable JavaScript to test Z, X, Y filter chains live.</em></p>
</noscript>

---

## 4. Code & Hands-On Lab

```python
import numpy as np

ket_z_plus = np.array([1.0, 0.0], dtype=complex)
ket_x_plus = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2.0)
ket_z_minus = np.array([0.0, 1.0], dtype=complex)

# Project |+Z> -> |+X> -> |-Z>
p_stage2 = np.abs(np.vdot(ket_x_plus, ket_z_plus)) ** 2
p_stage3 = np.abs(np.vdot(ket_z_minus, ket_x_plus)) ** 2
print(f"Stage probs from |+Z>: X+ = {p_stage2:.3f}, then Z- = {p_stage3:.3f}, combined = {p_stage2*p_stage3:.3f}")
```

<div class="colab-link">
  <a href="https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/02b_polarization_and_stern_gerlach.ipynb" target="_blank" rel="noopener">
    <img src="../../assets/open-in-colab.svg" alt="Open Lab 02b in Colab">
  </a>
</div>

---

## 5. Quiz & Coding Challenges

### Quiz (Click to Reveal Answers)

??? question "1. What did the 1922 Stern-Gerlach experiment prove about atomic magnetic moments?"
    Angular momentum along any measurement axis (`Z`, `X`, or `Y`) is **quantized** into discrete values (`+1` or `-1` for spin-1/2 silver atoms) rather than taking a continuous range.

??? question "2. Unpolarized atoms enter `SG-Z (+Z) → SG-X (+X) → SG-Z (-Z)`. What fraction exits the final `-Z` port?"
    `0.5 × 0.5 × 0.5 = 0.125` (`12.5%`, or `1/8`). If the beam already starts in `|+Z⟩`, the fraction is `0.25` (`25%`).

??? question "3. If you follow `SG-X (+X)` directly with another `SG-X (+X)` without any `Z` magnet in between, what fraction passes the second `SG-X (+X)`?"
    `100%` of the atoms that exited the first `SG-X (+X)`! Repeating the same measurement axis yields the same outcome deterministically.

??? question "4. If you rotate a Stern-Gerlach magnet by `90°` from `+Z` (into `+X`), what is the transmission probability for `|+Z⟩` atoms? What if you rotate a linear polarizer by `90°`?"
    Spin-1/2 `SG`: `cos²(90°/2) = 50%`. Linear polarizer: `cos²(90°) = 0%`.

??? question "5. Why do physicists say `Z` and `X` spin observables do not commute (`[Z, X] ≠ 0`)?"
    Measuring `Z` projects the state onto `{|+Z⟩, |-Z⟩}` while measuring `X` projects onto `{|+X⟩, |-X⟩}`. They have no common eigenstates, so performing `Z` then `X` prepares a different state from performing `X` then `Z`, making certainty in both simultaneously impossible.

### Coding Challenges

1. **Bloch-axis survival formula:** Write a function `sg_tilt_prob(alpha_deg)` returning `np.cos(np.deg2rad(alpha_deg) / 2)**2` and verify it agrees with `stern_gerlach_sequential` at `0°` (`+Z`), `90°` (`+X`), and `180°` (`-Z`).
2. **Y-basis vs X-basis interference:** In Python, initialize `|+Y⟩ = [1, 1j]/sqrt(2)` and verify `P(+X) = 0.5` and `P(+Z) = 0.5`. Explain why `|+Y⟩` produces the exact same `Z` and `X` probabilities as `|+X⟩` or `|-X⟩` yet differs physically (detectable via an `SG-Y` magnet!).

---

## 6. Go Deeper *(Optional)*

- *(Optional)* **[Quantum Country](https://quantum.country/)**: Projective measurement bases and state vectors.
- *(Optional)* **[IBM Quantum Learning](https://learning.quantum.ibm.com)**: Measuring qubits in the `X`, `Y`, and `Z` bases using Qiskit.

---

## Next Lesson

Continue to **[Lesson 2.5: Uncertainty Principle, Wave Packets & Quantum Tunnelling](2-5-uncertainty-and-tunnelling.md)**.
