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
   - [1. `ComplexPlane`](1-1-complex-numbers.md#1-why-does-quantum-computing-need-complex-numbers) — Expanding from 1-D probabilities to the 2-D complex plane
   - [2. `ComplexAddMultiply`](1-1-complex-numbers.md#2-cartesian-representation-basic-arithmetic) — Tip-to-tail parallelogram addition vs. scale-and-rotate multiplication
   - [3. `ConjugateAndModulus`](1-1-complex-numbers.md#3-conjugates-modulus-and-division) — Reflection across the real axis and \(|z|^2 = z^*z\)
   - [4. `EulerFormula`](1-1-complex-numbers.md#4-polar-form-eulers-formula) — Synchronized unit circle and \(\cos\theta, \sin\theta\) waves ending at \(e^{i\pi} = -1\)
   - [5. `PhaseVsMagnitude`](1-1-complex-numbers.md#5-normalization-global-vs-relative-phase-and-interference) — Live interference probability curve from \(100\%\) to \(0\%\)
2. **Lesson 1.2 — Linear Algebra**
   - [6. `VectorsAsStates`](1-2-linear-algebra.md#1-dirac-notation-kets-bras-and-normalized-state-vectors) — Normalizing vectors onto the unit circle
   - [7. `InnerProductOverlap`](1-2-linear-algebra.md#2-inner-product-vs-outer-product) — Projection overlap \(\langle\phi|\psi\rangle\) and orthogonality
   - [8. `MatrixAsTransformation`](1-2-linear-algebra.md#3-matrices-as-space-transformations-operator-classes) — 3B1B grid transformation and Hadamard rotation/reflection
   - [9. `UnitaryPreservesLength`](1-2-linear-algebra.md#3-matrices-as-space-transformations-operator-classes) — Unitary \(H\) preserving all 8 unit vectors vs. non-unitary squash
   - [10. `EigenvectorsSurviveTransform`](1-2-linear-algebra.md#4-eigenvalues-eigenvectors-the-spectral-theorem) — Eigenvectors staying on their own span lines under Pauli-\(X\)
   - [11. `TensorProductBuild`](1-2-linear-algebra.md#5-tensor-products-otimes-entanglement-rank) — Kronecker block expansion and \(2^n\) scaling
   - [12. `EntangledNotAProduct`](1-2-linear-algebra.md#5-tensor-products-otimes-entanglement-rank) — Rank-2 Bell matrix vs. rank-1 separable state
3. **Lesson 1.3 — Probability & Born Rule**
   - [13. `BornRuleBars`](1-3-probability-born-rule.md#1-the-born-rule-from-amplitudes-to-probabilities) — Geometric squared-length areas summing to `1.00`
   - [14. `ManyShotsConverge`](1-3-probability-born-rule.md#2-expectation-value-variance-and-1sqrtn-shot-noise) — Repeated shots converging along the \(1/\sqrt{N}\) error curve
4. **Lesson 1.4 — Supporting Math**
   - [15. `ReversibleVsIrreversible`](1-4-supporting-math.md#2-boolean-algebra-reversible-quantum-oracles) — Classical `AND` vs. reversible `CNOT` and oracle \(U_f\)
   - [16. `GradientDescentLandscape`](1-4-supporting-math.md#3-trace-properties-gradient-descent-for-variational-algorithms) — Variational gradient descent steering \(|\psi(\theta)\rangle \to |1\rangle\)

---

[Start Lesson 1.1: Complex Numbers](1-1-complex-numbers.md){ .md-button .md-button--primary }
