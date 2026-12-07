# Lesson 1.4: Supporting Math — Binary Indexing, Reversibility, Trace & Gradient Descent

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Lesson 1.2: Linear Algebra](1-2-linear-algebra.md), [Lesson 1.3: Probability & the Born Rule](1-3-probability-born-rule.md)
- **Estimated time:** 35–45 minutes
- **Learning objectives:**
    1. Index multi-qubit computational basis states in binary from `0` to \(2^n - 1\) and quantify exponential memory scaling.
    2. Explain why classical gates like `AND` are irreversible while quantum circuits must embed Boolean functions into unitary oracles \(U_f |x\rangle|y\rangle = |x\rangle|y \oplus f(x)\rangle\).
    3. Use matrix [trace](../resources/glossary.md#trace) identities—cyclic permutation and \(\langle\psi|A|\psi\rangle = \operatorname{Tr}(A|\psi\rangle\langle\psi|)\).
    4. Describe how **multivariate gradient descent** updates circuit angles \(\theta_k^{(t+1)} = \theta_k^{(t)} - \eta \frac{\partial C}{\partial \theta_k}\) in variational algorithms (VQE / QML).

</div>

---

## 1. Binary Indexing & Exponential State Space

An \(n\)-qubit register spans \(2^n\) computational basis states indexed by \(n\)-bit binary strings from `0` to \(2^n - 1\):

\[
|0\rangle_2 = |00\rangle, \quad |1\rangle_2 = |01\rangle, \quad |2\rangle_2 = |10\rangle, \quad |3\rangle_2 = |11\rangle
\]

Every additional qubit **doubles** the state vector's dimension: storing just 50 qubits requires \(2^{50} \approx 1.12 \times 10^{15}\) complex numbers—roughly 18 petabytes of RAM on a classical supercomputer.

---

## 2. Boolean Algebra & Reversible Quantum Oracles

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.15 — Information-Erasing Classical Gates vs. Reversible Quantum Oracles</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_4_reversible_vs_irreversible.png" aria-label="Animation contrasting irreversible 3-to-1 AND gate with reversible 1-to-1 CNOT and quantum oracle mapping">
<source src="../../assets/animations/1_4_reversible_vs_irreversible.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Classical `AND` merges three distinct inputs onto `0` (losing history), whereas unitary quantum gates like `CNOT` and \(U_f\) map inputs 1-to-1 so \(U^\dagger\) always recovers the original state.

</figcaption>
</figure>

??? note "Transcript & Manim source (`ReversibleVsIrreversible`)"
    - **Walkthrough:** On top, inputs `00`, `01`, and `10` collapse irreversibly to `0` through `AND`. Below, `CNOT` and reversible oracle \(U_f|x\rangle|y\rangle = |x\rangle|y \oplus f(x)\rangle\) permute all four 2-bit states one-to-one so applying the gate backward recovers the input.
    - **Source:** [`animations/lesson_1_4_supporting.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_4_supporting.py)

Classical `AND` is irreversible because seeing output `0` leaves you unable to tell whether the input was `(0, 0)`, `(0, 1)`, or `(1, 0)`. Because every quantum gate is unitary (\(U^{-1} = U^\dagger\)), **every quantum gate must be [reversible](../resources/glossary.md#reversible-gate)**.

We embed any classical Boolean function \(f(x)\) into a reversible unitary oracle \(U_f\) using an ancilla target qubit and bitwise XOR (\(\oplus\)):

\[
U_f |x\rangle|y\rangle = |x\rangle|y \oplus f(x)\rangle
\]

Applying \(U_f\) twice restores the target unchanged because \(y \oplus f(x) \oplus f(x) = y\).

---

## 3. Trace Properties & Gradient Descent for Variational Algorithms

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.16 — Variational Gradient Descent Rolling Toward Minimum Energy</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_4_gradient_descent.png" aria-label="Synchronized animation showing gradient descent steering parameter theta from 0.5 to pi on C(theta) = cos(theta) while rotating |psi(theta)> to |1>">
<source src="../../assets/animations/1_4_gradient_descent.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Following the negative slope \(-dC/d\theta\) moves \(\theta\) from `0.50` to \(\pi\), driving \(C(\theta) = \langle\psi(\theta)|Z|\psi(\theta)\rangle\) to its minimum `-1` at state \(|1\rangle\).

</figcaption>
</figure>

??? note "Transcript & Manim source (`GradientDescentLandscape`)"
    - **Walkthrough:** Left: starting at \(\theta = 0.50\) on \(C(\theta) = \cos\theta\), the red tangent slope guides four gradient descent updates down to \(\theta = \pi\) (\(C = -1\)). Right: the synchronized qubit state vector rotates smoothly from near \(|0\rangle\) down to \(|1\rangle\).
    - **Source:** [`animations/lesson_1_4_supporting.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_4_supporting.py)

### Multivariate Gradient Descent (VQE & QML)

In hybrid variational quantum algorithms, a parameterized circuit \(U(\boldsymbol{\theta})\) prepares \(|\psi(\boldsymbol{\theta})\rangle\) and minimizes an expected energy cost \(C(\boldsymbol{\theta}) = \langle\psi(\boldsymbol{\theta})|H|\psi(\boldsymbol{\theta})\rangle\). A classical optimizer updates parameters using partial derivatives (obtained on hardware via the **parameter-shift rule**):

\[
\theta_k^{(t+1)} = \theta_k^{(t)} - \eta \frac{\partial C}{\partial \theta_k}
\]

### Essential Matrix Trace Identities

For any square matrix \(A \in \mathbb{C}^{n \times n}\), the **[trace](../resources/glossary.md#trace)** is the sum of its diagonal elements:

\[
\operatorname{Tr}(A) = \sum_{k=1}^{n} A_{kk}
\]

Two identities appear throughout quantum information:

1. **Cyclic property:** \(\operatorname{Tr}(ABC) = \operatorname{Tr}(CAB) = \operatorname{Tr}(BCA)\).
2. **Expectation value identity:** \(\langle\psi|A|\psi\rangle = \operatorname{Tr}(A|\psi\rangle\langle\psi|)\).

!!! warning "Common misconception"
    **Myth:** *"Gradient descent on any quantum circuit cost function always finds the global minimum."*  
    **Reality:** Variational cost surfaces are typically non-convex and can suffer from local minima or exponentially flat regions (*barren plateaus*), making circuit design and initialization critical.

---

## 4. Quiz & Coding Challenges

### Quiz (Click to Reveal Answers)

??? question "1. Why can a classical `AND` gate not serve directly as a quantum gate?"
    `AND` maps three distinct 2-bit inputs (`00`, `01`, `10`) to `0`, erasing information so no inverse matrix exists.

??? question "2. How does \(U_f|x\rangle|y\rangle = |x\rangle|y \oplus f(x)\rangle\) stay reversible?"
    Keeping input register \(|x\rangle\) intact ensures distinct inputs map to distinct outputs, and applying \(U_f\) a second time cancels \(f(x)\) via XOR (`U_f² = I`).

??? question "3. How does \(\langle\psi|A|\psi\rangle\) rewrite using the matrix trace?"
    \(\langle\psi|A|\psi\rangle = \operatorname{Tr}(A|\psi\rangle\langle\psi|)\), which generalizes directly to mixed-state density operators \(\operatorname{Tr}(A\rho)\).

??? question "4. What happens if the gradient-descent learning rate \(\eta\) is too large?"
    Updates overshoot the valley and can oscillate or diverge instead of settling at the minimum.

??? question "5. Roughly how many complex amplitudes describe a 50-qubit state?"
    \(2^{50} \approx 1.12 \times 10^{15}\) complex numbers.

### Coding Challenges

1. **Trace expectation identity:** For `psi = normalize([1, 2j])` and `Z = [[1, 0], [0, -1]]`, verify in NumPy that `(psi.conj().T @ Z @ psi)[0, 0]` equals `np.trace(Z @ (psi @ psi.conj().T))`.
2. **Gradient descent warmup:** Define \(|\psi(\theta)\rangle = [\cos(\theta/2), \sin(\theta/2)]^T\) and minimize \(C(\theta) = \langle\psi(\theta)|Z|\psi(\theta)\rangle\) starting from \(\theta = 0.5\) using finite differences and gradient descent; confirm \(\theta \to \pi\) and \(\langle Z\rangle \to -1\).

---

## 5. Go Deeper *(Optional)*

- *(Optional)* **[Manim Community Documentation](https://docs.manim.community/)**: Official guide to `Axes`, `ValueTracker`, and dynamic tangent lines.
- *(Optional)* **[IBM Quantum Documentation](https://quantum.cloud.ibm.com/docs)**: Parameterized circuits and variational estimators in Qiskit.

---

## Next Lesson

Put all of Module 1 into practice in **[Lesson 1.5: Project — Building `QuantumMathToolkit`](1-5-project-quantum-math-toolkit.md)**.
