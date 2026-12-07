# Lesson 1.1: Complex Numbers & Quantum Phase

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Module 0: Orientation](../getting-started/module-0-orientation.md), basic Python, high-school algebra
- **Estimated time:** 45–60 minutes
- **Learning objectives:**
    1. Picture any complex number \(z = a + bi\) as a 2-D arrow on the complex plane.
    2. Distinguish complex addition (tip-to-tail vectors) from complex multiplication (multiply lengths, add angles).
    3. Use the **complex conjugate** \(\bar{z}\) and **modulus squared** \(|z|^2 = z\bar{z}\) to convert amplitudes into real probabilities.
    4. Interpret **Euler's formula** \(e^{i\theta} = \cos\theta + i\sin\theta\) geometrically as a rotation around the unit circle.
    5. Explain how **relative phase** lets two equal-magnitude amplitudes interfere constructively or destructively.

</div>

---

## 1. The Complex Plane

**Visual intuition first:** Watch how a complex number maps directly to a 2-D arrow—horizontal for the real step, vertical for the imaginary step.

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_1_complex_plane.png" aria-label="Animation showing a + bi plotted as a 2-D arrow on the complex plane">
    <source src="../../assets/animations/1_1_complex_plane.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 1:</strong> Plotting \(z = 3 + 2i\) as an arrow on the complex plane with length \(|z|\) and angle \(\theta\).</p>
</div>

**Summary / Transcript:** Starting at the origin, walk \(a = 3\) units right along the horizontal Real axis and \(b = 2\) units up along the vertical Imaginary axis. Connecting the origin to \((3, 2)\) creates an arrow of length \(|z| = \sqrt{3^2 + 2^2} \approx 3.61\) tilted at angle \(\theta \approx 33.7^\circ\).

??? info "Show the Manim source (`ComplexPlane`)"
    View the full scene implementation in [`animations/lesson_1_1_complex.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_1_complex.py).

**Plain English:** Classical probabilities are one-dimensional numbers between `0` and `1`. Quantum [amplitudes](../resources/glossary.md#amplitude) live in two dimensions: they have both a size (*how big*) and a direction (*which way the arrow points*). A complex number is simply the compact 2-D coordinate system that tracks both at once.

**Math:** A complex number \(z \in \mathbb{C}\) is written in rectangular form as:

\[
z = a + bi, \quad i^2 = -1
\]

Its length ([modulus](../resources/glossary.md#modulus)) is \(|z| = \sqrt{a^2 + b^2}\), and its direction ([phase](../resources/glossary.md#phase)) is \(\theta = \operatorname{atan2}(b, a)\).

**Code:**

```python
import numpy as np

z = 3 + 2j  # Python uses 'j' for the imaginary unit i
print("Real:", z.real, "Imag:", z.imag)
print("Modulus |z|:", abs(z), "Angle (deg):", np.degrees(np.angle(z)))
```

---

## 2. Adding vs. Multiplying Complex Numbers

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_1_complex_add_multiply.png" aria-label="Animation comparing complex addition as tip-to-tail vectors and multiplication as scaling plus rotation">
    <source src="../../assets/animations/1_1_complex_add_multiply.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 2:</strong> Adding \(z_1 + z_2\) slides arrows tip-to-tail; multiplying \(z_1 \cdot z_2\) multiplies lengths and adds angles.</p>
</div>

**Summary / Transcript:** Two arrows \(z_1 = 2 + i\) and \(z_2 = 1 + 2i\) add by sliding \(z_2\) to the tip of \(z_1\), landing at \(3 + 3i\). Multiplying them instead multiplies their lengths (\(\sqrt{5}\cdot\sqrt{5} = 5\)) and adds their angles (\(26.6^\circ + 63.4^\circ = 90^\circ\)), landing straight up at \(0 + 5i\).

??? info "Show the Manim source (`ComplexAddMultiply`)"
    View [`animations/lesson_1_1_complex.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_1_complex.py).

**Plain English:**
- **Addition** combines two paths landing on the same state—arrows stack tip-to-tail, so opposing arrows can cancel!
- **Multiplication** models a quantum gate transforming an amplitude—scaling its length and rotating its phase angle.

**Math:**

\[
(a + bi) + (c + di) = (a + c) + (b + d)i
\]

\[
(a + bi)(c + di) = (ac - bd) + (ad + bc)i
\]

In polar form, if \(z_1 = r_1(\cos\theta_1 + i\sin\theta_1)\) and \(z_2 = r_2(\cos\theta_2 + i\sin\theta_2)\), then multiplying gives length \(r_1 r_2\) and angle \(\theta_1 + \theta_2\).

---

## 3. Complex Conjugate and Modulus Squared

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_1_conjugate_and_modulus.png" aria-label="Animation showing complex conjugate reflection across the real axis and z times z-bar landing on the real axis">
    <source src="../../assets/animations/1_1_conjugate_and_modulus.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 3:</strong> Flipping the sign of the imaginary part reflects \(z\) across the Real axis; multiplying \(z\bar{z}\) cancels angles to yield the real number \(|z|^2\).</p>
</div>

**Summary / Transcript:** \(z = 2 + 1.5i\) sits at \(+36.9^\circ\). Its conjugate \(\bar{z} = 2 - 1.5i\) sits symmetrically below the Real axis at \(-36.9^\circ\). When multiplied, their angles cancel (\(+36.9^\circ - 36.9^\circ = 0^\circ\)), giving the purely real number \(|z|^2 = 6.25\).

??? info "Show the Manim source (`ConjugateAndModulus`)"
    View [`animations/lesson_1_1_complex.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_1_complex.py).

**Plain English:** Lab detectors measure real probabilities, never complex numbers. Taking the [conjugate](../resources/glossary.md#conjugate) \(\bar{z}\) flips the angle upside down so that multiplying \(z \cdot \bar{z}\) always erases the angle and yields a non-negative real number \(|z|^2\).

**Math:**

\[
\bar{z} = a - bi, \qquad z\bar{z} = (a + bi)(a - bi) = a^2 + b^2 = |z|^2
\]

### Interactive Widget: Complex Plane Explorer

Drag the gold handle \(z\) across the plane to watch \(|z|\), angle \(\theta\), conjugate \(\bar{z}\), and \(z^2\) update live.

<div data-qca-widget="complex-plane"></div>
<noscript>
  <p><em>Interactive Complex Plane Explorer requires JavaScript. Enable JavaScript to drag \(z\) interactively, or run Lab 1.1 in Google Colab.</em></p>
</noscript>

---

## 4. Euler's Formula and Unit-Circle Rotations

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_1_euler_formula.png" aria-label="Animation tracing Euler's formula e^(i theta) around the unit circle to -1">
    <source src="../../assets/animations/1_1_euler_formula.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 4:</strong> As \(\theta\) grows, \(e^{i\theta}\) sweeps smoothly around the unit circle, landing at \(e^{i\pi} = -1\).</p>
</div>

**Summary / Transcript:** A radius-1 arrow starts at \(1 + 0i\) (\(\theta = 0\)), passes through \(0 + 1i\) at \(\theta = \pi/2\), and reaches \(-1 + 0i\) at \(\theta = \pi\), tracing \(\cos\theta\) horizontally and \(\sin\theta\) vertically.

??? info "Show the Manim source (`EulerFormula`)"
    View [`animations/lesson_1_1_complex.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_1_complex.py).

**Plain English:** Multiplying an amplitude by \(e^{i\theta}\) keeps its length unchanged and purely rotates its phase by \(\theta\) radians. Every pure phase shift in a quantum gate is an \(e^{i\theta}\) rotation.

**Math:**

\[
e^{i\theta} = \cos\theta + i\sin\theta, \qquad z = r e^{i\theta}
\]

At \(\theta = \pi\), we get Euler's identity: \(e^{i\pi} + 1 = 0\).

---

## 5. Phase vs. Magnitude: Why Interference Works

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_1_phase_vs_magnitude.png" aria-label="Animation showing two equal-magnitude amplitudes adding constructively at 0 degrees and cancelling destructively at 180 degrees">
    <source src="../../assets/animations/1_1_phase_vs_magnitude.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 5:</strong> Two amplitudes of identical magnitude \(0.5\) yield \(100\%\) probability when aligned and \(0\%\) when opposite.</p>
</div>

**Summary / Transcript:** Two length-\(0.5\) arrows aligned at \(0^\circ\) add to length \(1.0\) (\(100\%\) probability). Rotating the second arrow to \(180^\circ\) points it directly backward, cancelling the sum to \(0\) (\(0\%\) probability).

??? info "Show the Manim source (`PhaseVsMagnitude`)"
    View [`animations/lesson_1_1_complex.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_1_complex.py).

!!! tip "Key idea: Preparing Module 0's `H → H` result"
    In Module 0, applying `H` twice sent \(|0\rangle\) back to \(|0\rangle\) with \(100\%\) probability. That happened because the two paths to \(|1\rangle\) arrived with equal magnitude \(0.5\) and **opposite phases** (\(0^\circ\) and \(180^\circ\)), cancelling to \(0\)—while the two paths to \(|0\rangle\) arrived in phase and reinforced to \(1\).

### Interactive Widget: Phase Interference Explorer

Slide \(\varphi_1\) and \(\varphi_2\) (or click the presets) to watch two length-\(0.5\) amplitude arrows interfere.

<div data-qca-widget="phase-interference"></div>
<noscript>
  <p><em>Interactive Phase Interference Explorer requires JavaScript. Enable JavaScript to adjust phases live.</em></p>
</noscript>

!!! warning "Common misconception"
    **Myth:** *"Complex numbers mean quantum computers store infinite precision per qubit that we can read right out."*  
    **Reality:** A measurement still returns only a single `0` or `1` bit. What matters is that complex phases allow multiple computation paths to cancel out or reinforce *before* measurement.

!!! example "Try it"
    In the Phase Interference widget above, set \(\varphi_1 = 0^\circ\) and \(\varphi_2 = 90^\circ\). What probability do you get? Why is it \(50\%\) instead of \(0\%\) or \(100\%\)?

---

## 6. Hands-On Lab: Complex Numbers in Python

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

??? question "2. Why is \(z\bar{z}\) always a non-negative real number?"
    If \(z = a + bi\), then \(z\bar{z} = (a + bi)(a - bi) = a^2 + b^2 = |z|^2\). In polar form, \(r e^{i\theta} \cdot r e^{-i\theta} = r^2 e^0 = r^2 \ge 0\).

??? question "3. If two computational paths land on state \(|1\rangle\) with amplitudes \(0.5\) and \(-0.5\), what is the probability of measuring `1`?"
    First add the amplitudes: \(0.5 + (-0.5) = 0\). Then square the modulus: \(|0|^2 = 0\) (\(0\%\) probability—complete destructive interference).

??? question "4. Convert \(z = -1 + 0i\) into polar form \(r e^{i\theta}\)."
    Length \(r = 1\) and angle \(\theta = \pi\) radians (\(180^\circ\)), giving \(z = 1 \cdot e^{i\pi}\).

??? question "5. Does multiplying a single amplitude \(\alpha\) by \(e^{i\pi/3}\) change \(|\alpha|^2\)?"
    No. \(|e^{i\pi/3}\alpha|^2 = |e^{i\pi/3}|^2 |\alpha|^2 = 1 \cdot |\alpha|^2 = |\alpha|^2\). Only **relative** phase between two interfering paths changes probabilities.

### Coding Challenges

1. **Roots of unity:** Write a Python loop using `np.exp(2j * np.pi * k / 8)` for `k = 0..7` and plot the 8 points on the complex unit circle. Verify that their sum equals `0` (complete destructive interference across 8 symmetric phases!).
2. **Gate phase tracker:** Starting from amplitude `a = 1 + 0j`, multiply sequentially by `np.exp(1j * np.pi / 4)` 8 times, printing the angle in degrees at each step until it completes a full \(360^\circ\) cycle.

---

## 8. Go Deeper *(Optional)*

- *(Optional)* **[3Blue1Brown — Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)**: Visual series on vectors, transformations, and geometric intuition.
- *(Optional)* **[Manim Community Documentation](https://docs.manim.community/)**: Official guide to creating mathematical animations in Python.
- *(Optional)* **[IBM Quantum Learning](https://learning.quantum.ibm.com)**: Self-paced quantum information courses.

---

## Next Lesson

Continue to **[Lesson 1.2: Linear Algebra for Qubits](1-2-linear-algebra.md)**.
