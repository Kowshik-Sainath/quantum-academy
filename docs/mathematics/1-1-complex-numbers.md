# Lesson 1.1: Complex Numbers — The Language of Quantum Amplitudes

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Module 0: Orientation](../getting-started/module-0-orientation.md), basic Python, high-school algebra
- **Estimated time:** 50–60 minutes
- **Learning objectives:**
    1. Explain why classical non-negative probabilities cannot cancel out, and how **complex probability amplitudes** enable interference.
    2. Perform exact arithmetic (addition, subtraction, multiplication, and division) with complex numbers in **Cartesian form** \(z = a + bi\).
    3. Compute the **complex conjugate** \(z^*\) and **modulus squared** \(|z|^2 = z^*z\) to extract real probabilities from amplitudes.
    4. Convert between Cartesian and **polar (Euler) form** \(z = r e^{i\theta}\) and connect key phase angles to standard quantum gates (`I`, `T`, `S`, `Z`).
    5. Distinguish unobservable **global phase** from physically measurable **relative phase** both visually and in NumPy.

</div>

---

## 1. Why Does Quantum Computing Need Complex Numbers?

**Visual intuition first:** Watch how classical probabilities live on a one-dimensional segment, whereas quantum amplitudes live in a two-dimensional plane carrying both length and phase angle.

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.1 — From 1-D Probabilities to the 2-D Complex Plane</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_1_complex_plane.png" aria-label="Animation expanding from a 1-D real line into the 2-D complex plane and plotting z = 3 + 2i with modulus and phase angle">
<source src="../../assets/animations/1_1_complex_plane.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

A complex number \(z = a + bi\) maps horizontally by \(a\) and vertically by \(b\), encoding both arrow length \(|z|\) and angle \(\theta\) in a single number.

</figcaption>
</figure>

??? note "Transcript & Manim source (`ComplexPlane`)"
    - **Walkthrough:** Starting from the 1-D real number line, we introduce the perpendicular imaginary axis to form the 2-D complex plane. Stepping \(a = 3\) units right and \(b = 2\) units up places \(z = 3 + 2i\) at radius \(|z| = \sqrt{3^2 + 2^2} = \sqrt{13} \approx 3.61\) and angle \(\theta = \operatorname{atan2}(2, 3) \approx 33.7^\circ\).
    - **Source:** [`animations/lesson_1_1_complex.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_1_complex.py)

**Plain English:** In classical probability theory, every outcome carries a non-negative real number \(p \in [0, 1]\), and probabilities across all outcomes add up to `1`:

\[
\sum_{x} p(x) = 1
\]

Because classical probabilities are never negative, combining two ways to reach an outcome can only *increase* its chance—probabilities can never cancel each other out.

Quantum mechanics works one layer deeper. Instead of assigning probabilities directly, a quantum system assigns a complex [probability amplitude](../resources/glossary.md#amplitude) \(\alpha \in \mathbb{C}\) to each basis state. Every amplitude carries two pieces of information at once:

1. **Magnitude (\(r = |\alpha|\)):** Controls how likely an outcome is upon [measurement](../resources/glossary.md#measurement) (\(P = |\alpha|^2\)).
2. **[Phase](../resources/glossary.md#phase) (\(\theta = \arg(\alpha)\)):** Acts like the crest or trough of a wave. When two computational paths arrive at the same state, their complex amplitudes add *before* squaring. Opposing phases (`+1` and `-1`) cancel to zero (**destructive interference**), while matching phases reinforce (**constructive interference**).

---

## 2. Cartesian Representation & Basic Arithmetic

**Visual intuition first:** See the geometric difference between adding two complex numbers (tip-to-tail parallelogram) and multiplying them (multiplying lengths and adding angles).

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.2 — Addition (Tip-to-Tail) vs. Multiplication (Scale + Rotate)</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_1_complex_add_multiply.png" aria-label="Animation showing complex addition via tip-to-tail vectors and multiplication via scaling and angle addition">
<source src="../../assets/animations/1_1_complex_add_multiply.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Adding \(z_1 + z_2\) stacks arrows tip-to-tail; multiplying \(z_1 \cdot z_2\) multiplies their lengths and adds their phase angles.

</figcaption>
</figure>

??? note "Transcript & Manim source (`ComplexAddMultiply`)"
    - **Walkthrough:** Vectors \(z_1 = 2 + i\) and \(z_2 = 1 + 2i\) add along a symmetric parallelogram to \(3 + 3i\). Multiplying \(z_1\) by \(i\) rotates it cleanly by \(+90^\circ\) to \(-1 + 2i\), and multiplying \(z_1 \cdot z_2\) scales length \(\sqrt{5}\cdot\sqrt{5} = 5\) while adding angles \(26.6^\circ + 63.4^\circ = 90^\circ\) to land at \(0 + 5i\).
    - **Source:** [`animations/lesson_1_1_complex.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_1_complex.py)

**Math:** The imaginary unit \(i\) is defined by:

\[
i^2 = -1 \qquad (\text{written as } \texttt{1j} \text{ in Python})
\]

Any complex number \(z \in \mathbb{C}\) in **Cartesian (rectangular) form** is:

\[
z = a + bi
\]

where \(a = \text{Re}(z) \in \mathbb{R}\) is the real part and \(b = \text{Im}(z) \in \mathbb{R}\) is the imaginary part. Given \(z_1 = a + bi\) and \(z_2 = c + di\):

- **Addition & subtraction:** Combine real and imaginary components separately:

\[
(a + bi) \pm (c + di) = (a \pm c) + (b \pm d)i
\]

- **Multiplication:** Distribute and substitute \(i^2 = -1\):

\[
(a + bi)(c + di) = ac + adi + bci + bdi^2 = (ac - bd) + (ad + bc)i
\]

!!! tip "Worked Example — Cartesian Multiplication"
    Let \(z_1 = 2 + 3i\) and \(z_2 = 1 - 4i\). Expanding term by term:

    \[
    z_1 \cdot z_2 = (2)(1) + (2)(-4i) + (3i)(1) + (3i)(-4i) = 2 - 8i + 3i - 12(-1) = 14 - 5i.
    \]

---

## 3. Conjugates, Modulus, and Division

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.3 — Complex Conjugate Reflection & Squared Modulus</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_1_conjugate_and_modulus.png" aria-label="Animation reflecting z across the real axis to z* and multiplying z by z* to obtain |z|^2 on the real axis">
<source src="../../assets/animations/1_1_conjugate_and_modulus.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Conjugating \(z\) mirrors it across the Real axis so \(z \cdot z^*\) cancels opposite angles and produces the non-negative real number \(|z|^2\).

</figcaption>
</figure>

??? note "Transcript & Manim source (`ConjugateAndModulus`)"
    - **Walkthrough:** \(z = 2 + 1.5i\) sits at \(+36.9^\circ\) above the Real axis, while its conjugate \(z^* = 2 - 1.5i\) mirrors below at \(-36.9^\circ\). Multiplying \(z \cdot z^*\) adds the opposite angles to \(0^\circ\), landing on the positive Real axis at \(|z|^2 = 6.25\).
    - **Source:** [`animations/lesson_1_1_complex.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_1_complex.py)

**Plain English & Math:**

- **[Complex Conjugate](../resources/glossary.md#conjugate) (\(z^*\) or \(\overline{z}\)):** Negate the imaginary part to reflect across the real axis:

\[
z^* = a - bi
\]

Notice that conjugation distributes across sums and products: \((z_1 + z_2)^* = z_1^* + z_2^*\) and \((z_1 z_2)^* = z_1^* z_2^*\).

- **[Modulus](../resources/glossary.md#modulus) (\(|z|\)):** The Euclidean distance from \((0, 0)\) to \((a, b)\):

\[
|z| = \sqrt{z \cdot z^*} = \sqrt{(a + bi)(a - bi)} = \sqrt{a^2 + b^2}
\]

Squaring removes the root, guaranteeing a non-negative real probability weight:

\[
|z|^2 = z^* z = a^2 + b^2 \ge 0
\]

- **Division:** Multiply top and bottom by the denominator's conjugate so the denominator becomes a real number:

\[
\frac{z_1}{z_2} = \frac{z_1 z_2^*}{z_2 z_2^*} = \frac{z_1 z_2^*}{|z_2|^2}
\]

### Interactive Widget: Complex Plane Explorer

Drag the gold handle \(z\) across the plane to inspect \(a+bi\), \(|z|\), angle \(\theta\), conjugate \(\bar{z}\), \(z^2\), and \(|z|^2\) live.

<div data-qca-widget="complex-plane"></div>
<noscript>
  <p><em>Interactive Complex Plane Explorer requires JavaScript. Enable JavaScript to drag \(z\) live, or run Lab 1.1 in Colab.</em></p>
</noscript>

---

## 4. Polar Form & Euler's Formula

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.4 — Synchronized Unit Circle & Wave View of Euler's Formula</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_1_euler_formula.png" aria-label="Synchronized animation tracing e^(i theta) on the unit circle alongside cos(theta) and sin(theta) waves ending at e^(i pi) = -1">
<source src="../../assets/animations/1_1_euler_formula.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

As \(\theta\) increases, \(e^{i\theta}\) sweeps around the unit circle while its real and imaginary projections trace \(\cos\theta\) and \(\sin\theta\), passing \(T\) (\(\pi/4\)), \(S\) (\(\pi/2\)), and \(Z\) (\(\pi\)).

</figcaption>
</figure>

??? note "Transcript & Manim source (`EulerFormula`)"
    - **Walkthrough:** On the left, a unit-length arrow sweeps counter-clockwise from \(\theta = 0\) through \(\pi/4\), \(\pi/2\), and \(\pi\). On the right, synchronized waves trace \(\cos\theta\) (horizontal projection) and \(\sin\theta\) (vertical projection), culminating at \(e^{i\pi} = -1\) (\(e^{i\pi} + 1 = 0\)).
    - **Source:** [`animations/lesson_1_1_complex.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_1_complex.py)

**Plain English & Math:** Writing a complex number by radius \(r = |z|\) and angle \(\theta = \operatorname{atan2}(b, a)\) gives \(a = r\cos\theta\) and \(b = r\sin\theta\). Using **Euler's formula**:

\[
e^{i\theta} = \cos\theta + i\sin\theta
\]

every complex number takes the compact **polar form** \(z = r e^{i\theta}\). Multiplication becomes effortless:

\[
z_1 z_2 = (r_1 e^{i\theta_1})(r_2 e^{i\theta_2}) = (r_1 r_2) e^{i(\theta_1 + \theta_2)}
\]

Multiplying any amplitude by \(e^{i\theta}\) rotates it counter-clockwise by \(\theta\) radians without changing its magnitude.

### Key Phase Angles in Quantum Gates

| Angle \(\theta\) | Polar Form \(e^{i\theta}\) | Cartesian Form | Quantum Gate Connection |
| :--- | :--- | :--- | :--- |
| \(0\) | \(e^{i \cdot 0}\) | \(1\) | Identity (`I`) |
| \(\pi/4\) | \(e^{i\pi/4}\) | \(\frac{1 + i}{\sqrt{2}}\) | `T` gate (\(\pi/8\) gate) |
| \(\pi/2\) | \(e^{i\pi/2}\) | \(i\) | `S` gate (Phase gate) |
| \(\pi\) | \(e^{i\pi}\) | \(-1\) | Pauli-`Z` gate (Phase flip) |
| \(-\pi/2\) | \(e^{-i\pi/2}\) | \(-i\) | `S†` gate |

---

## 5. Normalization, Global vs. Relative Phase, and Interference

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.5 — Relative Phase Sweeping Probability Between 100% and 0%</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_1_phase_vs_magnitude.png" aria-label="Synchronized animation showing two length-0.5 amplitudes interfering as relative phase sweeps from 0 to 360 degrees alongside the cos-squared probability curve">
<source src="../../assets/animations/1_1_phase_vs_magnitude.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Two equal-magnitude amplitudes (\(0.5\)) align constructively at \(\varphi = 0^\circ\) (\(100\%\) probability) and cancel completely at \(\varphi = 180^\circ\) (\(0\%\) probability).

</figcaption>
</figure>

??? note "Transcript & Manim source (`PhaseVsMagnitude`)"
    - **Walkthrough:** On the left, two length-\(0.5\) arrows add tip-to-tail as relative phase \(\varphi\) sweeps from \(0^\circ\) to \(360^\circ\). On the right, the curve \(P(\varphi) = |0.5 + 0.5 e^{i\varphi}|^2\) drops smoothly from \(100\%\) at \(0^\circ\) to \(0\%\) at \(180^\circ\) and climbs back to \(100\%\) at \(360^\circ\).
    - **Source:** [`animations/lesson_1_1_complex.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_1_complex.py)

A single-qubit state \(|\psi\rangle = \alpha|0\rangle + \beta|1\rangle\) must obey the [normalization](../resources/glossary.md#normalization) rule:

\[
|\alpha|^2 + |\beta|^2 = 1
\]

- **[Global Phase](../resources/glossary.md#global-phase):** Multiplying the entire state by \(e^{i\gamma}\) produces \(|\psi'\rangle = e^{i\gamma}|\psi\rangle\). Since \(|e^{i\gamma}\alpha|^2 = |e^{i\gamma}|^2 |\alpha|^2 = 1 \cdot |\alpha|^2\), global phase is **completely unobservable** by any measurement.
- **[Relative Phase](../resources/glossary.md#relative-phase):** The phase difference *between* \(\alpha\) and \(\beta\)—such as \(|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)\) vs. \(|-\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)\)—is physically observable via interference and subsequent gates (like `H`).

### Interactive Widget: Phase Interference Explorer

<div data-qca-widget="phase-interference"></div>
<noscript>
  <p><em>Interactive Phase Interference Explorer requires JavaScript. Enable JavaScript to adjust phases live.</em></p>
</noscript>

!!! warning "Common misconception"
    **Myth:** *"Complex numbers let a qubit store infinitely many bits of data we can read out directly."*  
    **Reality:** Measuring a qubit still yields only one classical bit (`0` or `1`). Complex phases matter because they let amplitudes from different computational paths interfere *before* measurement.

!!! example "Try it"
    In the Phase Interference widget above, set \(\varphi_1 = 0^\circ\) and \(\varphi_2 = 90^\circ\). Why do two perpendicular arrows of length \(0.5\) produce \(50\%\) probability?

---

## 6. Code & Hands-On Lab

```python
import numpy as np

# 1. Cartesian & Polar arithmetic
z1 = 3 + 4j
z2 = 1 - 2j
print("z1 * z2 =", z1 * z2, "| z1 / z2 =", z1 / z2)
print("Modulus |z1| =", np.abs(z1), "| Phase (rad) =", np.angle(z1))

# 2. Verify Euler's Identity: e^(i*pi) + 1 = 0
print("Euler residual:", np.abs(np.exp(1j * np.pi) + 1))

# 3. Normalize an arbitrary raw state
raw_alpha, raw_beta = 2 + 1j, -1 + 3j
norm = np.sqrt(np.abs(raw_alpha) ** 2 + np.abs(raw_beta) ** 2)
alpha, beta = raw_alpha / norm, raw_beta / norm
print(f"P(0)={np.abs(alpha)**2:.4f}, P(1)={np.abs(beta)**2:.4f}")
```

<div class="colab-link">
  <a href="https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/01a_complex_numbers.ipynb" target="_blank" rel="noopener">
    <img src="../../assets/open-in-colab.svg" alt="Open in Colab">
  </a>
</div>

---

## 7. Quiz & Coding Challenges

### Quiz (Click to Reveal Answers)

??? question "1. What is the geometric effect of multiplying any complex number \(z\) by \(i = e^{i\pi/2}\)?"
    It keeps the length \(|z|\) unchanged and rotates \(z\) counter-clockwise by \(90^\circ\) (\(\pi/2\) radians) around the origin.

??? question "2. Compute \((2 + 3i)(1 - 4i)\) by hand."
    \(2(1) + 2(-4i) + 3i(1) + 3i(-4i) = 2 - 8i + 3i - 12(-1) = 14 - 5i\).

??? question "3. If two computational paths land on state \(|1\rangle\) with amplitudes \(0.5\) and \(-0.5\), what is the probability of measuring `1`?"
    First add the amplitudes: \(0.5 + (-0.5) = 0\). Then square the modulus: \(|0|^2 = 0\) (\(0\%\) probability).

??? question "4. Which quantum gate applies a phase of \(e^{i\pi/4}\) to \(|1\rangle\), and which applies \(e^{i\pi/2} = i\)?"
    The `T` gate applies \(e^{i\pi/4}\) and the `S` gate applies \(e^{i\pi/2} = i\) (while Pauli-`Z` applies \(e^{i\pi} = -1\)).

??? question "5. Can any measurement distinguish \(\frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)\) from \(\frac{e^{i\pi/3}}{\sqrt{2}}(|0\rangle + |1\rangle)\)?"
    **No.** They differ only by an overall global phase \(e^{i\pi/3}\), which disappears when taking squared moduli and leaves all measurement statistics identical.

### Coding Challenges

1. **Roots of unity:** Write a Python loop using `np.exp(2j * np.pi * k / 8)` for `k = 0..7`, plot the 8 points on the complex unit circle, and verify their sum equals `0`.
2. **Division by conjugation:** Implement `complex_div(z1, z2)` without using Python's `/` operator on complex numbers—compute `(z1 * np.conj(z2)) / (np.real(z2 * np.conj(z2)))` and verify it matches `z1 / z2`.

---

## 8. Go Deeper *(Optional)*

- *(Optional)* **[3Blue1Brown — Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)**: Geometric intuition for rotations and transformations.
- *(Optional)* **[Manim Community Documentation](https://docs.manim.community/)**: Official reference for building mathematical animations in Python.
- *(Optional)* **[IBM Quantum Learning](https://learning.quantum.ibm.com)**: Self-paced quantum information courses.

---

## Next Lesson

Continue to **[Lesson 1.2: Linear Algebra for Qubits & Gates](1-2-linear-algebra.md)**.
