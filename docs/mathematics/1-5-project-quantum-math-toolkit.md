# Lesson 1.5: Project — Building `QuantumMathToolkit`

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Lessons 1.1–1.4](module-1-overview.md)
- **Estimated time:** 45–60 minutes
- **Learning objectives:**
    1. Build an importable, type-hinted Python class (`QuantumMathToolkit`) that validates vector and matrix shapes consistently.
    2. Enforce and verify state normalization (`normalize_state`, `is_normalized`) and Born measurement probabilities (`born_probabilities`).
    3. Implement unitarity (`is_unitary`), Hermiticity (`is_hermitian`), and observable expectation values (`expectation_value`).
    4. Prove concretely why the Bell state \((|00\rangle + |11\rangle)/\sqrt{2}\) is entangled using the rank of its \(2 \times 2\) coefficient matrix.
    5. Cross-check your pure-NumPy toolkit directly against Qiskit's `Statevector` and handle Qiskit's qubit-ordering convention safely.

</div>

---

## 1. Project Overview

Everything you learned visually across Lessons 1.1–1.4 now comes together in a clean, tested Python package at `src/quantum_academy/toolkit.py` (with automated tests in `tests/test_toolkit.py`).

Instead of scattering ad-hoc NumPy calls across scripts, `QuantumMathToolkit` wraps all core operations behind consistent shape validation:

- Accepts both **1-D vectors** `(n,)` and **column vectors** `(n, 1)` cleanly.
- Rejects empty arrays, non-square operators, or mismatched dimensions with clear `ValueError` messages.
- Separates **real** expectation values for Hermitian observables from general complex values.

---

## 2. Core Toolkit API

=== "Normalization & Products"

    ```python
    from quantum_academy import QuantumMathToolkit
    import numpy as np

    kit = QuantumMathToolkit()
    ket_0 = np.array([1.0, 0.0], dtype=np.complex128)
    ket_1 = np.array([0.0, 1.0], dtype=np.complex128)
    ket_plus = kit.normalize_state([[1.0], [1.0]])  # Column input works too!

    assert kit.is_normalized(ket_plus)
    assert np.isclose(kit.inner_product(ket_0, ket_1), 0.0)
    proj_plus = kit.outer_product(ket_plus, ket_plus)
    ```

=== "Gates, Observables & Expectation Values"

    ```python
    H = np.array([[1, 1], [1, -1]], dtype=np.complex128) / np.sqrt(2)
    Z = np.array([[1, 0], [0, -1]], dtype=np.complex128)

    assert kit.is_unitary(H)
    assert kit.is_hermitian(Z)
    assert np.isclose(kit.expectation_value(ket_plus, Z), 0.0)
    assert np.isclose(kit.expectation_value(ket_0, Z), 1.0)
    ```

=== "Tensor Products & Entanglement Rank"

    ```python
    ket_01 = kit.tensor_product(ket_0, ket_1)  # [0, 1, 0, 0] -> index 1
    bell = (kit.tensor_product(ket_0, ket_0) + kit.tensor_product(ket_1, ket_1)) / np.sqrt(2)

    coeff_matrix = kit.two_qubit_coefficient_matrix(bell)
    assert np.linalg.matrix_rank(coeff_matrix) == 2
    assert not kit.is_product_state_two_qubit(bell)
    ```

---

## 3. The Three Module 1 Checkpoints

Your toolkit and test suite must pass these three concrete checkpoints:

### Checkpoint 1: Unitarity Check
Verify that valid quantum gates (`H`, `X`, `Z`) pass `is_unitary(...) == True`, while a non-unitary matrix such as `[[1, 1], [1, 1]]` returns `False`.

### Checkpoint 2: Concrete Entanglement Factoring Check
Any 2-qubit state \([c_{00}, c_{01}, c_{10}, c_{11}]^T\) can be reshaped into a \(2 \times 2\) matrix \(C = \begin{bmatrix} c_{00} & c_{01} \\ c_{10} & c_{11} \end{bmatrix}\).
If the state factors as \(|a\rangle \otimes |b\rangle\), then \(C = |a\rangle\langle b^*|\) has **matrix rank 1**.

For the Bell state \(|\Phi^+\rangle = \frac{1}{\sqrt{2}}(|00\rangle + |11\rangle)\):

\[
C = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
\]

This diagonal matrix has two linearly independent rows and columns, giving **rank 2**. Therefore, **no single-qubit product factorization \(|a\rangle \otimes |b\rangle\) exists**—the state is entangled.

### Checkpoint 3: `expectation_value` Extension
Verify that `expectation_value(state, observable)` returns real values for Hermitian observables:

- \(\langle + | Z | + \rangle = 0.0\)
- \(\langle + | X | + \rangle = 1.0\)
- \(\langle 0 | Z | 0 \rangle = 1.0\)

---

## 4. Qubit Ordering Gotcha: `np.kron` vs. Qiskit

!!! warning "Watch out for Qiskit's little-endian qubit indexing"
    Qiskit numbers circuit wires in **little-endian** order (`q_0` is the **rightmost** bit in bitstrings like `|q_1 q_0>`), whereas `np.kron(A, B)` reads **left-to-right**.

    - **`Statevector.from_label("0+")` and `Statevector.from_label("01")`:** Because Qiskit label strings put `q_1` on the left and `q_0` on the right (`"01"` means `q_1=0, q_0=1`), `Statevector.from_label("0+")` **matches** `np.kron(|0>, |+>)` and `Statevector.from_label("01")` **matches** `np.kron(|0>, |1>) = [0, 1, 0, 0]` (verified directly in Qiskit 2.5.2).
    - **Circuit operations (`qc.x(0)`):** If you apply `qc.x(0)` to a 2-qubit circuit starting in `|00>`, Qiskit flips the *rightmost* bit to produce `|01>` (index `1`), **not** `|10>` (index `2`)! Keep that convention in mind whenever comparing circuit `Statevector.from_instruction(qc)` against `np.kron`.

---

## 5. Hands-On Lab: Module 1 Capstone Notebook

Run all three checkpoints and the Qiskit `Statevector` cross-check in Google Colab:

<div class="colab-link">
  <a href="https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/01d_quantum_math_toolkit.ipynb" target="_blank" rel="noopener">
    <img src="../../assets/open-in-colab.svg" alt="Open in Colab">
  </a>
</div>

---

## 6. Quiz & Coding Challenges

### Quiz (Click to Reveal Answers)

??? question "1. Why does `QuantumMathToolkit` reshape `(n, 1)` column vectors to `(n,)` internally?"
    Consistent 1-D internal shapes prevent subtle NumPy broadcasting bugs (such as `(2, 1) * (2,)` accidentally creating a `(2, 2)` outer matrix instead of element-wise products).

??? question "2. What rank does the \(2 \times 2\) coefficient matrix of any separable (product) 2-qubit state have?"
    Rank `1` (because every row is a scalar multiple of \(|b\rangle\), so all rows are linearly dependent).

??? question "3. Why does `Statevector.from_label("01")` match `np.kron(|0>, |1>)` even though Qiskit circuits are little-endian?"
    In Qiskit label strings (`"q1 q0"`), the leftmost character is the most significant qubit (`q1`) and the rightmost is `q0`—which happens to match left-to-right `np.kron(q1, q0)` ordering.

??? question "4. If you pass an unnormalized vector to `born_probabilities(..., require_normalized=True)`, what should happen?"
    It should raise a `ValueError` rather than silently returning numbers that do not sum to `1`.

??? question "5. When `observable` is Hermitian, what type should `expectation_value` return?"
    A real `float` (discarding tiny `~1e-16j` floating-point rounding residuals).

### Coding Challenges

1. **Extend with `apply_gate`:** Add a `apply_gate(state, gate)` method to `QuantumMathToolkit` that checks `is_unitary(gate)` and dimension compatibility before returning `gate @ vec`.
2. **Verify `Statevector` endianness in a circuit:** Build `qc = QuantumCircuit(2); qc.x(0)` in Qiskit, inspect `Statevector.from_instruction(qc).data`, and confirm whether it equals `np.kron(|0>, |1>)` or `np.kron(|1>, |0>)`.

---

## 7. Go Deeper *(Optional)*

- *(Optional)* **[IBM Quantum Documentation — `Statevector` API](https://quantum.cloud.ibm.com/docs)**: Official Qiskit reference for statevector simulation and qubit ordering.
- *(Optional)* **[3Blue1Brown — Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)**: Full series recap of transformations, rank, and eigenbases.

---

## Next Module

!!! info "Module 2 — Coming Soon"
    **Module 2: Multi-Qubit Circuits, Tensor Products & Entanglement** is planned next. Check the [Learning Path](../index.md#learning-path) or review any Module 1 term in the [Glossary](../resources/glossary.md).
