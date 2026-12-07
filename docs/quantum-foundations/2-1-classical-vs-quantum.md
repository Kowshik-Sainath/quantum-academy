# Lesson 2.1: Classical Probability vs. Quantum Amplitudes

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Module 1: Mathematics](../mathematics/module-1-overview.md)
- **Estimated time:** 35–45 minutes
- **Learning objectives:**
    1. Explain in plain English why classical non-negative probabilities can never cancel each other out.
    2. Compare a classical coin toss (`50/50`) with a **Hadamard quantum coin** (`100% |0⟩` on two applications).
    3. Compute output probability by adding complex [probability amplitudes](../resources/glossary.md#amplitude) first and squaring second (**amplitudes add, then you square**).
    4. Explain how turning a relative [phase](../resources/glossary.md#phase) slider turns constructive reinforcement into complete cancellation.

</div>

---

## 1. Why Probabilities Alone Cannot Explain Interference

**Visual intuition first:** Watch why positive numbers on a 1-D bar chart can only grow taller when combined, whereas 2-D arrows in the complex plane can point opposite ways and cancel to zero.

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.1 — Classical Probabilities Add; Quantum Amplitudes Interfere</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_1_probability_vs_amplitude.png" aria-label="Animation comparing 1-D positive probability bars that always sum positively with 2-D complex amplitude arrows that can reinforce or cancel to zero">
<source src="../../assets/animations/2_1_probability_vs_amplitude.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Classical probabilities satisfy \(p \ge 0\), so \(p_1 + p_2\) can never shrink. Quantum amplitudes live in \(\mathbb{C}\), so \(\psi_1 + \psi_2\) can reach \(0\) when opposing phases align head-to-tail.

</figcaption>
</figure>

??? note "Transcript & Manim source (`ProbabilityVsAmplitude`)"
    - **Walkthrough:** On the left, two positive probabilities (`0.25 + 0.25`) always stack to `0.50`. On the right, two complex amplitudes of length `0.5` first point along the same direction (summing to length `1.0`, probability `1.00`), then one rotates by `π` (`180°`) so their tip-to-tail sum collapses to zero (`P = 0.00`).
    - **Source:** [`animations/lesson_2_1.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_1.py)

**Plain English:** Suppose a system can reach an outcome via two distinct paths—Path 1 and Path 2. In ordinary probability theory, each path contributes a non-negative chance \(p_1 \ge 0\) and \(p_2 \ge 0\). If two routes are mutually exclusive, the total chance is \(p_1 + p_2\). Opening a second open route can *never* make an event less likely.

Quantum mechanics breaks that everyday intuition at a deeper level. Nature assigns each path a 2-D arrow—a **complex amplitude** \(\psi_1, \psi_2 \in \mathbb{C}\)—and obeys one golden rule:

> **Add the amplitudes first, then take the squared length:** \(P = |\psi_1 + \psi_2|^2\).

*(Physicist Richard Feynman often emphasized that the mystery of quantum interference captures the essential heart of quantum mechanics.)*

---

## 2. Classical Coin vs. Quantum Coin (`H · H = I`)

**Visual intuition first:** Compare flipping a fair classical coin twice with applying a Hadamard gate `H` twice to a qubit starting in `|0⟩`.

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.2 — Classical Coin vs. Hadamard Quantum Coin</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_1_coin_interference.png" aria-label="Probability tree comparison between two flips of a classical fair coin (50/50) and two applications of a Hadamard gate (100% return to |0>)">
<source src="../../assets/animations/2_1_coin_interference.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Two flips of a fair classical coin leave `50%` Heads / `50%` Tails. Applying the quantum Hadamard coin \(H\) twice brings \(|0\rangle\) back with `100%` certainty because the two paths reaching \(|1\rangle\) carry opposite signs.

</figcaption>
</figure>

??? note "Transcript & Manim source (`CoinInterference`)"
    - **Walkthrough:** The top tree tracks a classical coin: every branch has weight `+0.5`, so after two flips `P(H) = 0.25 + 0.25 = 50%` and `P(T) = 50%`. The bottom tree tracks a Hadamard gate `H`: `|0⟩` goes to `(|0⟩ + |1⟩)/√2`; the second `H` turns `|1⟩` into `(|0⟩ - |1⟩)/√2`, so the `|1⟩` amplitudes `+1/2` and `-1/2` cancel (`0%`), while the `|0⟩` amplitudes `+1/2` and `+1/2` add (`|1|^2 = 100%`).
    - **Source:** [`animations/lesson_2_1.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_1.py)

**Math:** Writing `H` as a \(2 \times 2\) unitary matrix:

\[
H = \frac{1}{\sqrt{2}}
\begin{pmatrix}
1 & 1 \\
1 & -1
\end{pmatrix},
\qquad
H|0\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}},
\qquad
H\bigl(H|0\rangle\bigr) = \left(\frac{1}{2} + \frac{1}{2}\right)|0\rangle + \left(\frac{1}{2} - \frac{1}{2}\right)|1\rangle = |0\rangle
\]

Notice why `H` is *not* merely "a coin that puts the qubit in a 50/50 random state." If it were just classical randomness, a second flip would stay 50/50. Instead, the negative sign (`-1`) on the `|1⟩ → |1⟩` branch lets interference steer the qubit deterministically back to `|0⟩`.

---

## 3. Turning the Phase Knob Smoothly

**Visual intuition first:** Watch how smoothly rotating one path's phase \(\varphi\) from \(0\) to \(2\pi\) sweeps the resulting probability from \(100\%\) down to \(0\%\) and back.

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.3 — Sweeping Relative Phase Sweeps Probability</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_1_phase_cancels_paths.png" aria-label="Animation sweeping the relative phase phi between two equal amplitudes from 0 to 2*pi while plotting P = cos^2(phi/2)">
<source src="../../assets/animations/2_1_phase_cancels_paths.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

As relative phase \(\varphi\) changes, the resultant amplitude trace \(\frac{1}{2}(1 + e^{i\varphi})\) shrinks smoothly to zero at \(\varphi = \pi\) and returns to full length at \(\varphi = 2\pi\).

</figcaption>
</figure>

??? note "Transcript & Manim source (`PhaseCancelsPaths`)"
    - **Walkthrough:** Left: two length-`0.5` phasors add tip-to-tail as the second arrow rotates counter-clockwise by angle `φ`. Right: the curve `P(φ) = cos²(φ/2)` drops from `1.00` at `φ = 0`, hits `0.50` at `φ = π/2` (perpendicular arrows), reaches `0.00` at `φ = π` (opposite arrows), and climbs back to `1.00` at `φ = 2π`.
    - **Source:** [`animations/lesson_2_1.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_1.py)

**Math:** Suppose two paths contribute equal magnitude \(1/2\) with relative phase \(\varphi\):

\[
P(\varphi) = \left|\frac{1}{2} + \frac{1}{2}e^{i\varphi}\right|^2
= \frac{1}{4}\bigl(1 + e^{i\varphi}\bigr)\bigl(1 + e^{-i\varphi}\bigr)
= \frac{1 + \cos\varphi}{2}
= \cos^2\!\left(\frac{\varphi}{2}\right)
\]

This exact cosine-squared formula appears everywhere in Module 2—in the [double-slit experiment](2-2-double-slit-interference.md), in [Malus's law and Mach-Zehnder interferometers](2-3-polarization-and-interferometers.md), and inside single-qubit rotation gates.

### Interactive Check: Test Two-Path Phase Interference

<div data-qca-widget="phase-interference"></div>
<noscript>
  <p><em>Interactive Phase Interference Explorer requires JavaScript. Enable JavaScript to adjust phases live.</em></p>
</noscript>

!!! warning "Common misconception"
    **Myth:** *"In a superposition, a quantum particle secretly chooses one path like a hidden coin flip, and we just don't know which."*  
    **Reality:** If the particle secretly chose Path 1 or Path 2 (each with probability \(0.5\)), the two outcomes could only add—never cancel to \(0\%\). Destructive interference proves both paths contribute simultaneously through their amplitudes unless something in the environment distinguishes which path was taken.

---

## 4. Code Quick-Check

```python
import numpy as np

# Compare classical sum vs quantum interference across phase differences
phis = np.array([0.0, np.pi / 2, np.pi, 2 * np.pi])
p1, p2 = 0.25, 0.25
classical_sum = np.full_like(phis, p1 + p2)

psi1 = np.sqrt(p1) * np.exp(1j * 0.0)
psi2 = np.sqrt(p2) * np.exp(1j * phis)
quantum_prob = np.abs(psi1 + psi2) ** 2

for phi, qc, cl in zip(phis, quantum_prob, classical_sum):
    print(f"phi={phi/np.pi:.2f}*pi -> quantum P={qc:.3f} vs classical P={cl:.3f}")
```

---

## 5. Quiz & Coding Challenges

### Quiz (Click to Reveal Answers)

??? question "1. Why can classical probabilities never produce destructive interference?"
    Because every classical probability satisfies \(p \ge 0\). Adding two non-negative numbers can never yield less than either term, so two routes can never cancel each other out.

??? question "2. What is the single fundamental rule linking quantum amplitudes to observed probabilities?"
    **Amplitudes add, then you square:** add the complex amplitudes of all indistinguishable paths reaching an outcome, then take the squared modulus \(|\sum_j \psi_j|^2\).

??? question "3. Why does applying the Hadamard gate `H` twice return `|0⟩` instead of leaving the qubit in a 50/50 mix?"
    The matrix entry \(H_{1,1} = -1/\sqrt{2}\) introduces a negative sign on the `|1⟩ → |1⟩` branch, causing the two paths to `|1⟩` (`+1/2` and `-1/2`) to cancel completely while the paths to `|0⟩` reinforce (`+1/2 + 1/2 = 1`).

??? question "4. Two equal-amplitude paths of magnitude `1/2` arrive perpendicular in the complex plane (\(\varphi = \pi/2\)). What is the resulting probability?"
    \(\left|\frac{1}{2} + \frac{i}{2}\right|^2 = \frac{1}{4} + \frac{1}{4} = 0.50\) (`50%`)—the cross-interference term \(2\text{Re}(\psi_1^*\psi_2)\) is zero when arrows are perpendicular.

??? question "5. What happens to `P(φ) = |0.5 + 0.5 e^{iφ}|²` if you multiply *both* amplitudes by an overall global phase `e^{iγ}`?"
    Nothing observable changes: \(|e^{i\gamma}(\psi_1 + \psi_2)|^2 = |e^{i\gamma}|^2|\psi_1 + \psi_2|^2 = |\psi_1 + \psi_2|^2\). Only the **relative phase** between paths controls interference.

### Coding Challenges

1. **Three-path cancellation:** Construct three equal-magnitude complex numbers `psi_1, psi_2, psi_3` of modulus `1/3` whose phases are `0`, `2*pi/3`, and `4*pi/3`. Verify in NumPy that `np.abs(psi_1 + psi_2 + psi_3)**2 < 1e-12`, whereas the incoherent sum is `3 * (1/9) = 1/3`.
2. **Hadamard sign swap:** Modify the `H` matrix by removing the minus sign (`[[1, 1], [1, 1]] / np.sqrt(2)`). Check whether `M @ M.conj().T` is still the identity matrix, and explain why losing that minus sign breaks unitarity.

---

## 6. Go Deeper *(Optional)*

- *(Optional)* **[Quantum Country](https://quantum.country/)**: Interactive spaced-repetition essays introducing qubits, amplitudes, and interference.
- *(Optional)* **[IBM Quantum Learning](https://learning.quantum.ibm.com)**: Single-system circuits and Hadamard interference experiments.
- *(Optional)* **[Manim Community Documentation](https://docs.manim.community/)**: Explore how the vector animations above are built in Python.

---

## Next Lesson

Continue to **[Lesson 2.2: The Double-Slit Experiment & Which-Path Erasure](2-2-double-slit-interference.md)**.
