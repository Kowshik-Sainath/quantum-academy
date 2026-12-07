# Lesson 1.4: Supporting Math — Reversibility & Optimization

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Lesson 1.2: Linear Algebra](1-2-linear-algebra.md), [Lesson 1.3: Probability & the Born Rule](1-3-probability-born-rule.md)
- **Estimated time:** 30–40 minutes
- **Learning objectives:**
    1. Explain why classical logic gates like `AND` are irreversible while quantum gates must be [reversible](../resources/glossary.md#reversible-gate).
    2. Show how `CNOT` and `Toffoli` preserve input information via one-to-one permutations.
    3. Visualize a parameterized quantum cost landscape \(C(\theta)\).
    4. Describe how **gradient descent** updates a circuit parameter \(\theta \leftarrow \theta - \eta \frac{dC}{d\theta}\) toward a minimum.
    5. Connect reversible gates and variational optimization to real NISQ algorithms (like VQE and QAOA).

</div>

---

## 1. Reversible vs. Irreversible Computation

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_4_reversible_vs_irreversible.png" aria-label="Animation contrasting many-to-one irreversible AND gate with one-to-one reversible CNOT gate">
    <source src="../../assets/animations/1_4_reversible_vs_irreversible.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 15:</strong> Classical <code>AND</code> erases input history; quantum <code>CNOT</code> maps every input state uniquely so it can always run backward.</p>
</div>

**Summary / Transcript:** Three distinct inputs (`00`, `01`, `10`) all collapse to `0` through a classical `AND` gate, making it impossible to recover the input from the output alone. By contrast, `CNOT` permutes the four 2-bit strings one-to-one (`00→00`, `01→01`, `10→11`, `11→10`), so applying `CNOT` again cleanly recovers the original input.

??? info "Show the Manim source (`ReversibleVsIrreversible`)"
    View [`animations/lesson_1_4_supporting.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_4_supporting.py).

**Plain English:** Every unitary matrix \(U\) has an exact inverse \(U^{-1} = U^\dagger\). Because all quantum gates (before measurement) are unitary, **every quantum gate must be reversible**: you can never merge two distinct basis states into one output. Even classical `AND` can be embedded reversibly using a 3-qubit **Toffoli (`CCX`)** gate, which flips a target qubit only when two control qubits are both `1`.

**Math:**

\[
\text{CNOT} = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{bmatrix}, \qquad \text{CNOT}^\dagger \cdot \text{CNOT} = I_4
\]

---

## 2. Cost Landscapes and Gradient Descent

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_4_gradient_descent.png" aria-label="Animation showing a gold ball rolling down a cost curve C(theta) via gradient descent updates">
    <source src="../../assets/animations/1_4_gradient_descent.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 16:</strong> Measuring the local slope \(dC/d\theta\) tells a classical optimizer how to tune quantum gate angles downhill toward the minimum cost.</p>
</div>

**Summary / Transcript:** Starting at \(\theta = -1.35\) on a curved cost landscape \(C(\theta)\), repeated gradient-descent updates \(\theta \leftarrow \theta - \eta \frac{dC}{d\theta}\) step the gold marker smoothly downhill into the valley near \(\theta \approx 0.72\).

??? info "Show the Manim source (`GradientDescentLandscape`)"
    View [`animations/lesson_1_4_supporting.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_4_supporting.py).

**Plain English:** Many near-term (NISQ) quantum algorithms—such as the **Variational Quantum Eigensolver (VQE)**—pair a tunable quantum circuit with a classical optimizer. The quantum circuit executes gates controlled by angles \(\theta\), measures a cost \(C(\theta)\) (such as a molecule's energy), and a classical optimizer nudges \(\theta\) downhill step by step.

**Math:** At step \(t\) with learning rate \(\eta > 0\):

\[
\theta_{t+1} = \theta_t - \eta \frac{dC}{d\theta}\Big|_{\theta=\theta_t}
\]

!!! tip "Key idea: Why derivatives still matter in quantum computing"
    Even though quantum circuits don't use backpropagation internally the way neural networks do, classical optimizers rely on derivatives (often measured on quantum hardware using the **parameter-shift rule**) to steer parameterized gates toward optimal solutions.

!!! warning "Common misconception"
    **Myth:** *"Gradient descent on a quantum cost function always finds the global minimum."*  
    **Reality:** Just like classical non-convex optimization, variational quantum landscapes can contain local minima and flat regions (*barren plateaus*), so initialization and ansatz design matter greatly.

!!! example "Try it"
    In Python, notice that `C(theta) = (1 + cos(theta)) / 2` equals the probability of measuring `1` after applying `Ry(theta)` to `|0>`. Where is its minimum, and what does a derivative of `0` at \(\theta = \pi\) mean?

---

## 3. Quiz & Coding Challenges

### Quiz (Click to Reveal Answers)

??? question "1. Why can a classical `AND` gate not be used directly as a quantum gate?"
    `AND` maps three distinct inputs (`00`, `01`, `10`) to the same output `0`, so it has no inverse and is not unitary.

??? question "2. How do we implement `AND` reversibly on a quantum computer?"
    Using the 3-qubit **Toffoli (`CCX`)** gate initialized with target qubit `|0>`: `(a, b, 0) → (a, b, a AND b)`. Keeping `a` and `b` makes the mapping one-to-one and unitary.

??? question "3. In \(\theta_{t+1} = \theta_t - \eta \frac{dC}{d\theta}\), what happens if the learning rate \(\eta\) is too large?"
    The parameter can overshoot the minimum and bounce wildly up the opposite wall instead of converging smoothly.

??? question "4. What is the inverse of the `CNOT` gate?"
    `CNOT` itself! Applying `CNOT` twice returns every basis state to its starting value (`CNOT² = I`).

??? question "5. Why do variational quantum algorithms combine quantum hardware with a classical optimizer?"
    The quantum processor prepares parameterized states and estimates cost expectation values, while a classical computer updates the parameters \(\theta\) across iterations.

### Coding Challenges

1. **Toffoli truth table check:** Write a Python script using NumPy or Qiskit to construct the \(8 \times 8\) Toffoli (`CCX`) permutation matrix and verify `CCX @ CCX == np.eye(8)` and `is_unitary(CCX)`.
2. **1-D gradient descent in Python:** Minimize `C(theta) = (theta - 0.9)**2 + 0.4 + 0.25 * np.sin(3 * theta)` starting from `theta = -1.35` using a finite-difference derivative `(C(theta + eps) - C(theta - eps)) / (2 * eps)` and `eta = 0.1` for 25 steps.

---

## 4. Go Deeper *(Optional)*

- *(Optional)* **[Manim Community Documentation](https://docs.manim.community/)**: Learn how `Axes.plot` and `ValueTracker` animate calculus concepts.
- *(Optional)* **[IBM Quantum Documentation](https://quantum.cloud.ibm.com/docs)**: Explore parameterized circuits and variational workflows in Qiskit.

---

## Next Lesson

Put all of Module 1 together in **[Lesson 1.5: Project — QuantumMathToolkit](1-5-project-quantum-math-toolkit.md)**.
