# Module 1: Mathematics Required for Quantum Computing

<div class="lesson-meta" markdown>

- **Level:** Beginner-Friendly (visual-first, no prior linear algebra proof background required)
- **Prerequisites:** [Module 0: Orientation](../getting-started/module-0-orientation.md), basic Python, and high-school algebra
- **Estimated total time:** 3.5–4.5 hours across all 5 lessons + capstone project
- **Module goal:** Build genuine geometric intuition—before memorizing any matrix formulas—for complex phase, linear transformations, unitarity, entanglement rank, the Born rule, and variational optimization, then package everything into a tested Python `QuantumMathToolkit`.

</div>

---

## How Module 1 Teaches

Every concept in this module follows a strict **visual-first sequence**:

1. **See it move:** Watch a short 30–90 second Manim animation showing the geometry.
2. **Understand it in plain English:** Connect the visual motion to quantum behavior.
3. **Read the math:** Write the exact equation now that the symbols have a clear picture behind them.
4. **Play & code:** Test the idea with an in-browser interactive widget and a zero-setup Google Colab notebook.

---

## Module 1 Learning Path

| Lesson | Topic | Estimated Time | Interactive Lab / Widget |
| :--- | :--- | :--- | :--- |
| **[1.1 Complex Numbers & Phase](1-1-complex-numbers.md)** | Complex plane, polar rotation, conjugates, Euler's formula, phase interference | 45–60 min | Complex Plane Explorer, Phase Interference Widget, [Lab 1.1](https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/01a_complex_numbers.ipynb) |
| **[1.2 Linear Algebra for Qubits](1-2-linear-algebra.md)** | State vectors, inner/outer products, unitary transforms, eigenvalues, tensor products, entanglement rank | 60–75 min | 2×2 Matrix Playground, [Lab 1.2](https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/01b_linear_algebra.ipynb) |
| **[1.3 Probability & the Born Rule](1-3-probability-born-rule.md)** | Amplitudes to probabilities, normalization, global phase, shot convergence, expectation values | 40–50 min | Born Rule & Shot Simulator, [Lab 1.3](https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/01c_probability_born_rule.ipynb) |
| **[1.4 Supporting Math](1-4-supporting-math.md)** | Reversible logic (`CNOT` vs. `AND`), cost landscapes, gradient descent preview | 30–40 min | Visual walkthrough + challenges |
| **[1.5 Project: QuantumMathToolkit](1-5-project-quantum-math-toolkit.md)** | Build & test a reusable NumPy quantum toolkit, verify Bell entanglement rank, cross-check Qiskit | 45–60 min | [Lab 1.5 Project](https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/01d_quantum_math_toolkit.ipynb) |

---

## Complete Animation Index (16 Scenes)

All animations live in `animations/` and can be viewed inline inside each lesson:

1. **Lesson 1.1 — Complex Numbers**
   - [1. `ComplexPlane`](1-1-complex-numbers.md#1-the-complex-plane) — Plotting \(a + bi\) as a 2-D arrow
   - [2. `ComplexAddMultiply`](1-1-complex-numbers.md#2-adding-vs-multiplying-complex-numbers) — Tip-to-tail addition vs. scale-and-rotate multiplication
   - [3. `ConjugateAndModulus`](1-1-complex-numbers.md#3-complex-conjugate-and-modulus-squared) — Reflection across the real axis and \(|z|^2 = z\bar{z}\)
   - [4. `EulerFormula`](1-1-complex-numbers.md#4-eulers-formula-and-unit-circle-rotations) — Traveling the unit circle to \(e^{i\pi} = -1\)
   - [5. `PhaseVsMagnitude`](1-1-complex-numbers.md#5-phase-vs-magnitude-why-interference-works) — Constructive vs. destructive interference
2. **Lesson 1.2 — Linear Algebra**
   - [6. `VectorsAsStates`](1-2-linear-algebra.md#1-vectors-as-quantum-states) — Unit circle normalization for \(|0\rangle, |1\rangle, \alpha|0\rangle + \beta|1\rangle\)
   - [7. `InnerProductOverlap`](1-2-linear-algebra.md#2-inner-product-and-projection-overlap) — Projection overlap \(\langle\phi|\psi\rangle\) and orthogonality
   - [8. `MatrixAsTransformation`](1-2-linear-algebra.md#3-matrices-as-space-transformations) — Grid deformation and Hadamard rotation/reflection
   - [9. `UnitaryPreservesLength`](1-2-linear-algebra.md#4-unitary-matrices-preserve-probability) — Unit circle preserved vs. non-unitary squash
   - [10. `EigenvectorsSurviveTransform`](1-2-linear-algebra.md#5-eigenvectors-and-hermitian-observables) — Eigenvectors staying on their span
   - [11. `TensorProductBuild`](1-2-linear-algebra.md#6-tensor-products-and-exponential-space) — Building \(|0\rangle \otimes |1\rangle\) and \(2^n\) scaling
   - [12. `EntangledNotAProduct`](1-2-linear-algebra.md#7-entangled-states-cannot-factor) — Why rank-2 matrices cannot factor into single qubits
3. **Lesson 1.3 — Probability & Born Rule**
   - [13. `BornRuleBars`](1-3-probability-born-rule.md#1-from-amplitudes-to-born-probabilities) — Amplitude arrows to squared-magnitude bars
   - [14. `ManyShotsConverge`](1-3-probability-born-rule.md#2-shot-convergence-and-the-law-of-large-numbers) — Repeated shots converging to theory
4. **Lesson 1.4 — Supporting Math**
   - [15. `ReversibleVsIrreversible`](1-4-supporting-math.md#1-reversible-vs-irreversible-computation) — Classical `AND` vs. reversible `CNOT`
   - [16. `GradientDescentLandscape`](1-4-supporting-math.md#2-cost-landscapes-and-gradient-descent) — Ball rolling down a variational cost curve

---

[Start Lesson 1.1: Complex Numbers](1-1-complex-numbers.md){ .md-button .md-button--primary }
