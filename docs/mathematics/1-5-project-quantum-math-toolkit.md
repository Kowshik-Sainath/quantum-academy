# Lesson 1.5: Project — Building `QuantumMathToolkit`

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Lessons 1.1–1.4](module-1-overview.md)
- **Estimated time:** 45–60 minutes
- **Learning objectives:**
    1. Build an importable, type-hinted Python engine ([`QuantumMathToolkit`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/src/quantum_academy/toolkit.py)) that validates vector and matrix shapes consistently.
    2. Enforce normalization, compute inner/outer/tensor products, and verify unitarity (`is_unitary`) and Hermiticity (`is_hermitian`).
    3. Implement Born-rule probability dictionaries (`measurement_probabilities`), finite-shot sampling (`sample_measurements`), marginal qubit probabilities (`marginal_probabilities`), and observable expectation values (`expectation_value`).
    4. Prove concretely why the Bell state \((|00\rangle + |11\rangle)/\sqrt{2}\) is entangled via the rank-2 structure of its \(2 \times 2\) coefficient matrix.
    5. Cross-validate your NumPy toolkit directly against Qiskit's `Statevector` and `Operator` classes.

</div>

---

## 1. Project Architecture

Everything across Lessons 1.1–1.4 comes together in a clean, tested Python package at `src/quantum_academy/toolkit.py` with automated tests in `tests/test_toolkit.py`:

- Accepts both **1-D vectors** `(n,)` and **column vectors** `(n, 1)` cleanly.
- Rejects empty arrays, non-square matrices, or dimension mismatches with explicit `ValueError` checks.
- Returns real `float` expectation values for Hermitian observables and provides both full bitstring distributions (`measurement_probabilities`), finite-shot sampling (`sample_measurements`), and single-qubit marginals (`marginal_probabilities`).

=== "Normalization & Dirac Products"

    ```python
    from quantum_academy import QuantumMathToolkit
    import numpy as np

    kit = QuantumMathToolkit()
    ket_0 = np.array([1.0, 0.0], dtype=np.complex128)
    ket_1 = np.array([0.0, 1.0], dtype=np.complex128)
    ket_plus = kit.normalize_state([[1.0], [1.0]])  # Column vector accepted

    assert kit.is_normalized(ket_plus)
    assert np.isclose(kit.inner_product(ket_0, ket_1), 0.0)
    proj_plus = kit.outer_product(ket_plus, ket_plus)
    ```

=== "Gates, Observables & Sampling"

    ```python
    S = np.array([[1, 0], [0, 1j]], dtype=np.complex128)
    Z = np.array([[1, 0], [0, -1]], dtype=np.complex128)

    assert kit.is_unitary(S) and not kit.is_hermitian(S)
    assert kit.is_hermitian(Z)
    assert np.isclose(kit.expectation_value(ket_plus, Z), 0.0)

    init_state = kit.tensor_product(ket_0, ket_plus)
    final_state = kit.tensor_product(S, Z) @ init_state
    print("Probabilities:", kit.measurement_probabilities(final_state))
    print("1,000 Shots:", kit.sample_measurements(final_state, shots=1000, seed=42))
    ```

=== "Qiskit `Statevector` & `Operator` Cross-Check"

    ```python
    from qiskit.quantum_info import Operator, Statevector

    gate_op = kit.tensor_product(S, Z)
    qk_state = Statevector.from_label("0+").evolve(Operator(gate_op))
    assert np.allclose(final_state, qk_state.data)
    ```

---

## 2. The Three Module 1 Checkpoints

### Checkpoint 1: Unitarity Check
Verify that `H`, `X`, `Z`, and `S` pass `is_unitary(...) == True`, while a non-unitary matrix like `[[1, 1], [1, 1]]` returns `False`.

### Checkpoint 2: Concrete Entanglement Factoring Check
Reshape any 2-qubit state \([c_{00}, c_{01}, c_{10}, c_{11}]^T\) into its \(2 \times 2\) coefficient matrix \(C = \begin{pmatrix} c_{00} & c_{01} \\ c_{10} & c_{11} \end{pmatrix}\). Any product state \(|a\rangle \otimes |b\rangle\) produces a **rank-1** matrix.

For the Bell state \(|\Phi^+\rangle = \frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)\):

\[
C = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}
\]

This diagonal matrix has two linearly independent rows and columns (**rank 2**), proving algebraically and numerically that **no single-qubit factorization \(|a\rangle \otimes |b\rangle\) exists**.

### Checkpoint 3: `expectation_value` Extension
Verify that `expectation_value(state, observable)` returns real values for Hermitian observables:

- \(\langle + | Z | + \rangle = 0.0\)
- \(\langle + | X | + \rangle = 1.0\)
- \(\langle 0 | Z | 0 \rangle = 1.0\)

---

## 3. Qubit Ordering Gotcha: `np.kron` vs. Qiskit

!!! warning "Watch out for Qiskit's little-endian circuit indexing"
    Qiskit numbers circuit wires in **little-endian** order (`q_0` is the **rightmost** bit in `|q_{n-1}...q_1 q_0>`), whereas `np.kron` multiplies **left-to-right**:

    - **`Statevector.from_label("0+")` and `Statevector.from_label("01")`:** Because Qiskit label strings write the most significant qubit on the left (`q_1`) and `q_0` on the right, `Statevector.from_label("0+")` **matches** `np.kron(|0>, |+>)` and `Statevector.from_label("01")` **matches** `np.kron(|0>, |1>) = [0, 1, 0, 0]` (verified in Qiskit 2.5.2).
    - **Circuit operations (`qc.x(0)`):** Applying `qc.x(0)` to a 2-qubit circuit starting at `|00>` flips the *rightmost* bit to give `|01>` (index `1`), **not** `|10>` (index `2`).

---

## 4. Hands-On Lab: Module 1 Capstone Notebook

<div class="colab-link">
  <a href="https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/01d_quantum_math_toolkit.ipynb" target="_blank" rel="noopener">
    <img src="../../assets/open-in-colab.svg" alt="Open in Colab">
  </a>
</div>

---

## 5. Quiz & Coding Challenges

### Quiz (Click to Reveal Answers)

??? question "1. Why does `QuantumMathToolkit` normalize `(n, 1)` column vectors to `(n,)` internally?"
    Consistent 1-D vector shapes prevent accidental NumPy broadcasting (such as `(2, 1) * (2,)` producing a `(2, 2)` matrix instead of element-wise multiplication).

??? question "2. What rank does the \(2\times 2\) coefficient matrix of any product state \(|a\rangle \otimes |b\rangle\) have?"
    Rank `1` (unless the vector is zero), because both rows are scalar multiples of \(|b\rangle\).

??? question "3. Why does `Statevector.from_label("01")` match `np.kron(|0>, |1>)` while `qc.x(0)` flips index `1`?"
    Label strings place `q_1` on the left and `q_0` on the right (`"q1 q0"`), matching `np.kron(q1, q0)`, while circuit wire `0` corresponds to that rightmost bit `q_0`.

??? question "4. If `sample_measurements` runs with `shots=1000` and `seed=42`, what guarantees reproducibility?"
    Passing `seed` to `np.random.default_rng(seed)` initializes a deterministic generator so repeated runs yield identical counts.

??? question "5. What happens if you pass a non-Hermitian matrix like `S` to `expectation_value`?"
    `QuantumMathToolkit.expectation_value` preserves general complex expectations (or raises an error if restricted strictly to Hermitian observables).

### Coding Challenges

1. **Prove entanglement algebraically & numerically:** Show that solving `a0*b0 = 1/sqrt(2)`, `a1*b1 = 1/sqrt(2)`, `a0*b1 = 0`, `a1*b0 = 0` has no solution, and verify `np.linalg.matrix_rank(bell.reshape(2, 2)) == 2`.
2. **Marginal probabilities test:** Use `kit.marginal_probabilities(bell, target_qubit=0)` and `target_qubit=1` to confirm both individual qubits of a Bell pair look `50%/50%` random on their own.
3. **Gradient descent warmup:** Minimize \(C(\theta) = \langle\psi(\theta)|Z|\psi(\theta)\rangle\) for \(|\psi(\theta)\rangle = [\cos(\theta/2), \sin(\theta/2)]^T\) starting at \(\theta = 0.5\) using finite differences and verify \(\theta \to \pi\) and \(\langle Z\rangle \to -1\).

---

## 6. Go Deeper *(Optional)*

- *(Optional)* **[IBM Quantum Documentation — `Statevector` & `Operator`](https://quantum.cloud.ibm.com/docs)**: Official Qiskit quantum info API docs.
- *(Optional)* **[3Blue1Brown — Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)**: Geometric intuition behind linear operators and eigenvalues.

---

## Next Module

!!! info "Module 2 — Coming Soon"
    **Module 2: Multi-Qubit Circuits, Tensor Products & Entanglement** is planned next. Check the [Learning Path](../index.md#learning-path) or browse the [Glossary](../resources/glossary.md).
