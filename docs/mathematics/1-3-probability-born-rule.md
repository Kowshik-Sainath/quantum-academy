# Lesson 1.3: Probability, Statistics & The Born Rule

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Lesson 1.1: Complex Numbers](1-1-complex-numbers.md), [Lesson 1.2: Linear Algebra](1-2-linear-algebra.md)
- **Estimated time:** 45–55 minutes
- **Learning objectives:**
    1. Apply the [Born rule](../resources/glossary.md#born-rule) for both computational-basis states (\(P(x) = |\langle x|\psi\rangle|^2\)) and projective measurements (\(\text{Tr}(\Pi_a |\psi\rangle\langle\psi|)\)).
    2. Compute expected value \(\mathbb{E}[M] = \langle\psi|M|\psi\rangle\), variance, and standard deviation for quantum observables.
    3. Quantify finite-shot sampling noise using the \(1/\sqrt{N}\) scaling law (Central Limit Theorem / Hoeffding bound).
    4. Compute marginal probabilities and renormalized conditional post-measurement states for partial measurements on multi-qubit registers.
    5. Simulate shot convergence interactively in-browser and in Qiskit.

</div>

---

## 1. The Born Rule: From Amplitudes to Probabilities

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.13 — Squaring Amplitude Lengths Into Born Probabilities</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_3_born_rule_bars.png" aria-label="Animation turning complex amplitudes 0.8 and 0.6i into geometric squares of areas 0.64 and 0.36 that sum to 100%">
<source src="../../assets/animations/1_3_born_rule_bars.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Measurement squares each amplitude's length—area \(|\alpha|^2 = 0.64\) plus area \(|\beta|^2 = 0.36\) fills \(100\%\) total probability.

</figcaption>
</figure>

??? note "Transcript & Manim source (`BornRuleBars`)"
    - **Walkthrough:** Starting from \(\alpha = 0.8\) and \(\beta = 0.6i\), literal geometric squares drawn on each arrow's length have areas `0.64` and `0.36`, transforming into probability bars `64%` and `36%` summing to `1.00`.
    - **Source:** [`animations/lesson_1_3_probability.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_3_probability.py)

When an \(n\)-qubit register is measured in the computational basis, it outputs a classical bitstring \(x \in \{0, 1\}^n\) drawn from a discrete probability distribution satisfying \(p(x) \ge 0\) and \(\sum_x p(x) = 1\).

For any normalized state \(|\psi\rangle = \sum_{x \in \{0,1\}^n} c_x |x\rangle\), the **Born Rule** defines outcome probabilities:

\[
P(x) = |\langle x|\psi\rangle|^2 = |c_x|^2
\]

More generally, for a **projective measurement** specified by orthogonal projectors \(\{\Pi_a\}\) obeying \(\sum_a \Pi_a = I\), the probability of outcome \(a\) is:

\[
P(a) = \langle\psi|\Pi_a|\psi\rangle = \operatorname{Tr}(\Pi_a |\psi\rangle\langle\psi|)
\]

---

## 2. Expectation Value, Variance, and \(1/\sqrt{N}\) Shot Noise

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.14 — Repeated Shots Converging Along the \(1/\sqrt{N}\) Curve</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_3_many_shots_converge.png" aria-label="Two-panel animation showing measurement histograms at 20, 100, 1000, and 10000 shots converging onto 20%/80% alongside the 1/sqrt(N) error curve">
<source src="../../assets/animations/1_3_many_shots_converge.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

As shots grow from `20` to `10,000`, observed frequencies settle onto Born theory and statistical error decays as \(1/\sqrt{N}\).

</figcaption>
</figure>

??? note "Transcript & Manim source (`ManyShotsConverge`)"
    - **Walkthrough:** On the left, simulated counts for \(P(0)=20\%, P(1)=80\%\) settle toward the dashed Born-rule targets as shots increase (`20 → 100 → 1,000 → 10,000`). On the right, sampling error drops along the \(1/\sqrt{N}\) scaling curve (`4×` shots cuts error in half).
    - **Source:** [`animations/lesson_1_3_probability.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_3_probability.py)

For a Hermitian observable \(M\) with real eigenvalues \(m_x\) (such as Pauli-\(Z\), which maps \(|0\rangle \mapsto +1\) and \(|1\rangle \mapsto -1\)):

- **Expected Value (Mean):**

\[
\mathbb{E}[M] = \langle\psi|M|\psi\rangle = \sum_x m_x P(x)
\]

- **Variance & Standard Deviation:**

\[
\operatorname{Var}(M) = \mathbb{E}[M^2] - (\mathbb{E}[M])^2, \qquad \sigma = \sqrt{\operatorname{Var}(M)}
\]

- **Finite-Shot Sampling Error:** Real quantum hardware cannot inspect \(\alpha\) or \(\beta\) directly; it estimates probabilities by repeating the circuit for \(N\) **shots**. By the Central Limit Theorem and Hoeffding's inequality, statistical error shrinks at rate:

\[
\epsilon \propto \frac{1}{\sqrt{N}}
\]

To cut shot noise in **half**, you must run **\(4\times\) as many shots**.

### Interactive Widget: Born Rule & Shot Simulator

<div data-qca-widget="born-rule"></div>
<noscript>
  <p><em>Interactive Born Rule & Shot Simulator requires JavaScript. Enable JavaScript to simulate shots live.</em></p>
</noscript>

---

## 3. Conditional Probability & Partial Measurements

In a 2-qubit state \(|\psi\rangle = c_{00}|00\rangle + c_{01}|01\rangle + c_{10}|10\rangle + c_{11}|11\rangle\), suppose we measure **only the first qubit**:

- The marginal probability of observing `0` on the first qubit is \(P(q_{\text{left}} = 0) = |c_{00}|^2 + |c_{01}|^2\).
- Conditioned on observing `0`, the unmeasured second qubit collapses to the renormalized state:

\[
|\psi_{\text{right} \mid \text{left}=0}\rangle = \frac{c_{00}|0\rangle + c_{01}|1\rangle}{\sqrt{|c_{00}|^2 + |c_{01}|^2}}
\]

!!! warning "Common misconception"
    **Myth:** *"Running 1,000 shots eliminates randomness and gives exact amplitudes."*  
    **Reality:** Even 1,000 shots typically carry ~1–3% sampling noise, and computational-basis measurements never reveal global phase or relative phase directly without rotating into another basis first.

---

## 4. Code & Hands-On Lab

```python
import numpy as np

# State |psi> = sqrt(0.2)|0> + sqrt(0.8)*e^(i*pi/4)|1>
psi = np.array([[np.sqrt(0.2)], [np.sqrt(0.8) * np.exp(1j * np.pi / 4)]])
Z = np.array([[1, 0], [0, -1]], dtype=complex)

exact_exp_Z = float(np.real((psi.conj().T @ Z @ psi)[0, 0]))
print(f"Exact <Z> = {exact_exp_Z:.4f}")

probs = np.abs(psi.flatten()) ** 2
rng = np.random.default_rng(42)
for shots in [100, 1_000, 100_000]:
    outcomes = rng.choice([+1, -1], size=shots, p=probs)
    est = float(np.mean(outcomes))
    print(f"Shots={shots:6d} | Est <Z>={est:+.4f} | Error={abs(est - exact_exp_Z):.4f}")
```

<div class="colab-link">
  <a href="https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/01c_probability_born_rule.ipynb" target="_blank" rel="noopener">
    <img src="../../assets/open-in-colab.svg" alt="Open in Colab">
  </a>
</div>

---

## 5. Quiz & Coding Challenges

### Quiz (Click to Reveal Answers)

??? question "1. For \(|\psi\rangle = \sqrt{0.2}|0\rangle + \sqrt{0.8}e^{i\pi/4}|1\rangle\), what is \(\langle\psi|Z|\psi\rangle\)?"
    \(\mathbb{E}[Z] = (+1)(0.2) + (-1)(0.8) = -0.6\).

??? question "2. If your simulation has a statistical error of \(\pm 0.04\) at `1,000` shots, approximately how many shots reduce the error to \(\pm 0.01\)?"
    Cutting error by a factor of `4` requires \(4^2 = 16\times\) as many shots—about **16,000 shots**.

??? question "3. What is the variance \(\operatorname{Var}(Z)\) of measuring \(Z\) on \(|+\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)\)?"
    Since \(Z^2 = I\), \(\mathbb{E}[Z^2] = 1\) and \(\mathbb{E}[Z] = 0\), giving \(\operatorname{Var}(Z) = 1 - 0^2 = 1\) (\(\sigma = 1\)).

??? question "4. In \(|\Phi^+\rangle = \frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)\), if measuring the first qubit yields `0`, what is the post-measurement state of the second qubit?"
    Only \(c_{00} = 1/\sqrt{2}\) survives (`c01 = 0`), so renormalizing gives \(|0\rangle\) with `100%` certainty.

??? question "5. Does adding a global phase \(e^{i\gamma}\) alter \(\langle\psi|M|\psi\rangle\)?"
    No. \((e^{-i\gamma}\langle\psi|) M (e^{i\gamma}|\psi\rangle) = e^0 \langle\psi|M|\psi\rangle = \langle\psi|M|\psi\rangle\).

### Coding Challenges

1. **Variance verification:** Compute \(\operatorname{Var}(Z) = \langle\psi|Z^2|\psi\rangle - \langle\psi|Z|\psi\rangle^2\) in NumPy for \(|\psi\rangle = \sqrt{0.2}|0\rangle + \sqrt{0.8}|1\rangle\) and compare with `np.var` over `50,000` simulated shots.
2. **Partial measurement collapse:** Write a Python function that takes a 2-qubit state `[c00, c01, c10, c11]` and outcome `0` or `1` on the first qubit and returns the normalized 1-qubit post-measurement state.

---

## 6. Go Deeper *(Optional)*

- *(Optional)* **[IBM Quantum Learning — Basics of Quantum Information](https://learning.quantum.ibm.com/course/basics-of-quantum-information)**: Projective measurements and state collapse.
- *(Optional)* **[3Blue1Brown — Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)**: Geometric intuition behind projections.

---

## Next Lesson

Continue to **[Lesson 1.4: Supporting Math — Reversibility, Trace & Optimization](1-4-supporting-math.md)**.
