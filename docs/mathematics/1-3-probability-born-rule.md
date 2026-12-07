# Lesson 1.3: Probability & the Born Rule

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Lesson 1.1: Complex Numbers](1-1-complex-numbers.md), [Lesson 1.2: Linear Algebra](1-2-linear-algebra.md)
- **Estimated time:** 40–50 minutes
- **Learning objectives:**
    1. Apply the [Born rule](../resources/glossary.md#born-rule) \(P(i) = |\alpha_i|^2\) to convert complex amplitudes into outcome probabilities.
    2. Enforce [normalization](../resources/glossary.md#normalization) on raw state vectors and verify \(\sum |\alpha_i|^2 = 1\).
    3. Distinguish **global phase** (unobservable) from **relative phase** (controls interference).
    4. Explain why repeated measurement shots converge toward Born probabilities via the Law of Large Numbers.
    5. Compute the expectation value \(\langle\psi|O|\psi\rangle\) of an observable both via matrix multiplication and weighted eigenvalues.

</div>

---

## 1. From Amplitudes to Born Probabilities

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_3_born_rule_bars.png" aria-label="Animation converting complex amplitude arrows alpha = 0.8 and beta = 0.6i into 64% and 36% probability bars">
    <source src="../../assets/animations/1_3_born_rule_bars.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 13:</strong> Squaring the length of each complex amplitude turns arrows into Born probabilities summing to \(1.00\).</p>
</div>

**Summary / Transcript:** Starting with \(\alpha = 0.8\) (length \(0.8\)) and \(\beta = 0.6i\) (length \(0.6\)), squaring each arrow's length produces \(P(0) = 0.64\) (\(64\%\)) and \(P(1) = 0.36\) (\(36\%\)), which add cleanly to \(1.00\).

??? info "Show the Manim source (`BornRuleBars`)"
    View [`animations/lesson_1_3_probability.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_3_probability.py).

**Plain English:** Before measurement, amplitudes can point in any direction on the complex plane. When a detector measures a qubit in the computational basis, it ignores the arrow's overall direction and reads only the **squared length** of each amplitude.

**Math:** For a normalized state \(|\psi\rangle = \sum_i \alpha_i |i\rangle\):

\[
P(i) = |\langle i|\psi\rangle|^2 = |\alpha_i|^2 = \alpha_i \bar{\alpha}_i, \qquad \sum_i |\alpha_i|^2 = 1
\]

Notice why **global phase** \(e^{i\gamma}|\psi\rangle\) never affects measurement probabilities: \(|e^{i\gamma}\alpha_i|^2 = |e^{i\gamma}|^2 |\alpha_i|^2 = |\alpha_i|^2\).

---

## 2. Shot Convergence and the Law of Large Numbers

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_3_many_shots_converge.png" aria-label="Animation showing repeated measurement shots converging to theoretical 75% and 25% Born probabilities">
    <source src="../../assets/animations/1_3_many_shots_converge.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 14:</strong> As shot count climbs from 10 to 2,000, sampling noise shrinks and the histogram settles onto Born theory.</p>
</div>

**Summary / Transcript:** With 10 shots, random sampling fluctuations pull observed counts away from the dashed theoretical targets (`75%` vs. `25%`). Increasing to `50`, `250`, and `2,000` shots locks the measured bars closely onto theory.

??? info "Show the Manim source (`ManyShotsConverge`)"
    View [`animations/lesson_1_3_probability.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_3_probability.py).

### Interactive Widget: Born Rule & Shot Simulator

Adjust \(|\alpha|\) (normalization automatically updates \(|\beta|\)) and phases \(\varphi_\alpha, \varphi_\beta\), then click **Run N shots** to watch finite-shot fluctuations vs. theory.

<div data-qca-widget="born-rule"></div>
<noscript>
  <p><em>Interactive Born Rule & Shot Simulator requires JavaScript. Enable JavaScript to run simulated shots in-browser.</em></p>
</noscript>

!!! tip "Key idea: Expectation Values"
    When measuring a Hermitian observable \(O\) (such as Pauli \(Z\) with outcomes \(+1\) for \(|0\rangle\) and \(-1\) for \(|1\rangle\)), the average outcome over infinitely many shots is the **expectation value**:
    \[
    \langle O \rangle = \langle\psi|O|\psi\rangle = \sum_i \lambda_i P(\lambda_i)
    \]

!!! warning "Common misconception"
    **Myth:** *"Running 1,000 shots gives exact probabilities with zero error."*  
    **Reality:** Finite-shot sampling error scales roughly as \(1/\sqrt{N}\). Even at 1,000 shots, you should typically expect statistical fluctuations of a few percent around the true Born probabilities.

!!! example "Try it"
    In the Born Rule widget above, set \(|\alpha| = 0.71\) (`50%`/`50%`), keep \(|\alpha|\) fixed, and slide \(\varphi_\beta\) from `0°` to `180°`. Notice that computational-basis probabilities `P(0)` and `P(1)` do **not** change—phase only affects outcomes after further gates interfere the amplitudes!

---

## 3. Hands-On Lab: Born Rule & Shots in Qiskit

<div class="colab-link">
  <a href="https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/01c_probability_born_rule.ipynb" target="_blank" rel="noopener">
    <img src="../../assets/open-in-colab.svg" alt="Open in Colab">
  </a>
</div>

---

## 4. Quiz & Coding Challenges

### Quiz (Click to Reveal Answers)

??? question "1. If a raw state vector is `[1, 2j]`, what are its normalized Born probabilities?"
    Its squared norm is \(1^2 + |2i|^2 = 1 + 4 = 5\), so normalizing divides by \(\sqrt{5}\). The Born probabilities are \(1/5 = 20\%\) for `0` and \(4/5 = 80\%\) for `1`.

??? question "2. Does multiplying \(|+\rangle\) by \(-1 = e^{i\pi}\) change any measurement outcome?"
    No—multiplying the entire state vector by a constant unit-modulus number is a **global phase**, which disappears when taking \(|\alpha_i|^2\).

??? question "3. What is the difference between `0.5|0> + 0.5|1>` (Wait: unnormalized) and `(|0> + i|1>)/sqrt(2)`?"
    The first vector is **not normalized** (\(0.25 + 0.25 = 0.5 \neq 1\)) so it is not a valid quantum state. The second is valid and has Born probabilities `50%` and `50%` (with a relative phase of `i`).

??? question "4. If you quadruple the number of shots from `100` to `400`, roughly how much does sampling error shrink?"
    Because statistical error scales as \(1/\sqrt{N}\), quadrupling shots cuts typical sampling error roughly in **half** (\(\sqrt{4} = 2\)).

??? question "5. What is \(\langle + | Z | + \rangle\)?"
    In \(|+\rangle = (|0\rangle + |1\rangle)/\sqrt{2}\), `0` (eigenvalue `+1`) and `1` (eigenvalue `-1`) each occur `50%` of the time, so the average is \(0.5(+1) + 0.5(-1) = 0\).

### Coding Challenges

1. **Expectation value simulator:** Run `qc = QuantumCircuit(1, 1); qc.ry(np.pi/4, 0); qc.measure(0, 0)` on `AerSimulator` for 4,000 shots and compare the sample average of `(+1 for '0', -1 for '1')` against the exact formula \(\cos(\pi/4)\).
2. **Error scaling plot:** Measure `abs(observed_p0 - 0.5)` for a `H|0>` circuit across `shots = [20, 80, 320, 1280, 5120]` and plot it alongside \(1/\sqrt{\text{shots}}\).

---

## 5. Go Deeper *(Optional)*

- *(Optional)* **[IBM Quantum Learning — Basics of Quantum Information](https://learning.quantum.ibm.com/course/basics-of-quantum-information)**: Detailed coverage of projective measurements and Born probabilities.
- *(Optional)* **[3Blue1Brown — Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)**: Geometric background for projections and inner products.

---

## Next Lesson

Continue to **[Lesson 1.4: Supporting Math](1-4-supporting-math.md)**.
