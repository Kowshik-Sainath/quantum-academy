# Lesson 1.2: Linear Algebra — States, Gates, and Multi-Qubit Spaces

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Lesson 1.1: Complex Numbers](1-1-complex-numbers.md)
- **Estimated time:** 60–75 minutes
- **Learning objectives:**
    1. Represent quantum states in finite-dimensional complex Euclidean spaces \(\mathbb{C}^n\) using Dirac [kets](../resources/glossary.md#ket) and [bras](../resources/glossary.md#bra).
    2. Compute and distinguish [inner products](../resources/glossary.md#inner-product) (\(\langle\phi|\psi\rangle\), scalars) from [outer products](../resources/glossary.md#outer-product) (\(|\psi\rangle\langle\phi|\), rank-1 projectors and completeness relations).
    3. Classify the four core quantum operators—[Unitary](../resources/glossary.md#unitary), [Hermitian](../resources/glossary.md#hermitian), [Projector](../resources/glossary.md#projector), and [Density Operator](../resources/glossary.md#density-operator)—and their eigenvalue properties.
    4. Compute eigenvalues/eigenvectors, apply the **Spectral Theorem**, and choose `np.linalg.eigh` over `np.linalg.eig` for Hermitian matrices.
    5. Combine multi-qubit states and gates via the [tensor product](../resources/glossary.md#tensor-product) (\(\otimes\)), prove entanglement via matrix rank, and avoid Qiskit qubit-ordering pitfalls.

</div>

---

## 1. Dirac Notation: Kets, Bras, and Normalized State Vectors

Every discrete quantum register of dimension \(n\) lives in an \(n\)-dimensional complex vector space \(\mathbb{C}^n\) (a finite-dimensional Hilbert space). Pure quantum states are unit vectors in \(\mathbb{C}^n\).

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.6 — Normalizing a State Vector Onto the Unit Circle</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_2_vectors_as_states.png" aria-label="Animation normalizing vector [1.6, 1.2] onto the unit circle at [0.8, 0.6] alongside basis vectors |0> and |1>">
<source src="../../assets/animations/1_2_vectors_as_states.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Rescaling a raw vector by its Euclidean length puts it squarely on the unit circle (\(|0.8|^2 + |0.6|^2 = 1.00\)), making it a valid qubit state.

</figcaption>
</figure>

??? note "Transcript & Manim source (`VectorsAsStates`)"
    - **Walkthrough:** Basis states \(|0\rangle = [1, 0]^T\) and \(|1\rangle = [0, 1]^T\) sit along perpendicular unit axes. An unnormalized vector \([1.6, 1.2]^T\) has length `2`, sitting outside the unit circle; dividing by `2` shrinks it onto \([0.8, 0.6]^T\) on the unit circle.
    - **Source:** [`animations/lesson_1_2_linear_algebra.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_2_linear_algebra.py)

**Math:** In **bra-ket notation**:

- **Ket (\(|\psi\rangle\)):** A column vector in \(\mathbb{C}^n\). For a single qubit (\(n = 2\)), the computational basis vectors are:

\[
|0\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \qquad
|1\rangle = \begin{pmatrix} 0 \\ 1 \end{pmatrix}, \qquad
|\psi\rangle = \alpha|0\rangle + \beta|1\rangle = \begin{pmatrix} \alpha \\ \beta \end{pmatrix}
\]

- **Bra (\(\langle\psi|\)):** The **conjugate transpose (adjoint)** row vector \(|\psi\rangle^\dagger = (|\psi\rangle^T)^*\):

\[
\langle\psi| = |\psi\rangle^\dagger = \begin{pmatrix} \alpha^* & \beta^* \end{pmatrix}, \qquad
\langle 0| = \begin{pmatrix} 1 & 0 \end{pmatrix}, \qquad
\langle 1| = \begin{pmatrix} 0 & 1 \end{pmatrix}
\]

---

## 2. Inner Product vs. Outer Product

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.7 — Inner Product Projection & Orthogonality</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_2_inner_product_overlap.png" aria-label="Animation sweeping |psi> from 0 to 180 degrees relative to |phi> while projecting onto |phi>">
<source src="../../assets/animations/1_2_inner_product_overlap.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Dropping a perpendicular onto \(|\phi\rangle\) visualizes the inner product \(\langle\phi|\psi\rangle\): \(100\%\) overlap at \(0^\circ\), \(50\%\) at \(45^\circ\), and \(0\%\) (orthogonal) at \(90^\circ\).

</figcaption>
</figure>

??? note "Transcript & Manim source (`InnerProductOverlap`)"
    - **Walkthrough:** Sweeping \(|\psi\rangle\) from \(0^\circ\) through \(45^\circ\), \(90^\circ\), and \(180^\circ\) tracks both \(\langle\phi|\psi\rangle\) and \(|\langle\phi|\psi\rangle|^2\). At \(90^\circ\), the projection collapses to zero, marking orthogonal states.
    - **Source:** [`animations/lesson_1_2_linear_algebra.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_2_linear_algebra.py)

Putting a bra and ket in opposite orders creates two completely different mathematical objects:

1. **[Inner Product](../resources/glossary.md#inner-product) (\(\langle\phi|\psi\rangle\) — Bra-Ket \(\to\) Complex Scalar):** Measures geometric overlap between two states:

\[
\langle\phi|\psi\rangle = \begin{pmatrix} \phi_0^* & \phi_1^* \end{pmatrix} \begin{pmatrix} \psi_0 \\ \psi_1 \end{pmatrix} = \phi_0^*\psi_0 + \phi_1^*\psi_1 \in \mathbb{C}
\]

   - **Conjugate symmetry:** \(\langle\phi|\psi\rangle = \langle\psi|\phi\rangle^*\).
   - **Euclidean norm:** \(\||\psi\rangle\| = \sqrt{\langle\psi|\psi\rangle} = \sqrt{|\psi_0|^2 + |\psi_1|^2}\).
   - **Orthogonality:** \(|\phi\rangle \perp |\psi\rangle\) iff \(\langle\phi|\psi\rangle = 0\) (e.g., \(\langle 0|1\rangle = 0\), \(\langle +|-\rangle = 0\)). Orthogonal states are \(100\%\) distinguishable by a single measurement.

2. **[Outer Product](../resources/glossary.md#outer-product) (\(|\psi\rangle\langle\phi|\) — Ket-Bra \(\to\) Matrix Operator):** Builds an \(n \times n\) matrix:

\[
|\psi\rangle\langle\phi| = \begin{pmatrix} \psi_0 \\ \psi_1 \end{pmatrix} \begin{pmatrix} \phi_0^* & \phi_1^* \end{pmatrix} = \begin{pmatrix} \psi_0\phi_0^* & \psi_0\phi_1^* \\ \psi_1\phi_0^* & \psi_1\phi_1^* \end{pmatrix}
\]

   - **Projectors:** For a unit vector \(|\psi\rangle\), \(\Pi_\psi = |\psi\rangle\langle\psi|\) is a rank-1 projection operator satisfying \(\Pi_\psi^2 = \Pi_\psi\) and \(\Pi_\psi^\dagger = \Pi_\psi\).
   - **Completeness relation:** Summing projectors over any orthonormal basis gives the Identity matrix:

\[
|0\rangle\langle 0| + |1\rangle\langle 1| = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} + \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} = I
\]

---

## 3. Matrices as Space Transformations & Operator Classes

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.8 — 2×2 Matrices Transform Basis Vectors and Space</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_2_matrix_as_transformation.png" aria-label="3B1B-style grid animation showing a shear matrix deforming space followed by Hadamard rotating and reflecting space rigidly">
<source src="../../assets/animations/1_2_matrix_as_transformation.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

A \(2 \times 2\) matrix sends \(|0\rangle\) to its first column and \(|1\rangle\) to its second column while keeping grid lines parallel. Hadamard \(H\) maps \(|0\rangle \to |+\rangle\) and \(|1\rangle \to |-\rangle\) rigidly.

</figcaption>
</figure>

??? note "Transcript & Manim source (`MatrixAsTransformation`)"
    - **Walkthrough:** Basis vectors \(|0\rangle\), \(|1\rangle\), and a superposition \(|\psi\rangle = 0.8|0\rangle + 0.6|1\rangle\) ride along with a coordinate grid. A general shear stretches space, whereas the Hadamard matrix \(H\) acts as a rigid rotation/reflection.
    - **Source:** [`animations/lesson_1_2_linear_algebra.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_2_linear_algebra.py)

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.9 — Unitary Gates Preserve the Unit Circle; Non-Unitary Operators Distort It</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_2_unitary_preserves_length.png" aria-label="Side-by-side comparison of unitary Hadamard keeping all 8 state vectors on the unit circle while a non-unitary matrix squashes the circle into an ellipse">
<source src="../../assets/animations/1_2_unitary_preserves_length.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Unitary \(H\) keeps every arrow on the radius-1 circle (conserving total probability \(= 1\)); non-unitary \(M\) squashes the circle into an ellipse.

</figcaption>
</figure>

??? note "Transcript & Manim source (`UnitaryPreservesLength`)"
    - **Walkthrough:** Eight unit-length state arrows sit around the circle on both sides. Applying \(H\) on the left keeps every arrow length \(1\); applying a non-unitary matrix with eigenvalues `1` and `0.5` on the right collapses the circle into an ellipse.
    - **Source:** [`animations/lesson_1_2_linear_algebra.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_2_linear_algebra.py)

Applying gate \(A\) to state \(|\psi\rangle\) is matrix-vector multiplication \(|\psi'\rangle = A|\psi\rangle\). Gate multiplication is associative \((AB)C = A(BC)\) and generally **non-commutative** (\(AB \neq BA\), e.g. \(XZ = -ZX\)).

| Operator Class | Defining Condition | Eigenvalue Property | Role in Quantum Computing |
| :--- | :--- | :--- | :--- |
| **[Unitary](../resources/glossary.md#unitary) (\(U\))** | \(U^\dagger U = U U^\dagger = I\) (\(U^{-1} = U^\dagger\)) | All eigenvalues have modulus 1 (\(|\lambda_k| = 1\), \(\lambda_k = e^{i\theta_k}\)) | **Quantum gates:** reversible, norm-preserving evolution |
| **[Hermitian](../resources/glossary.md#hermitian) (\(H\))** | \(H^\dagger = H\) | All eigenvalues are strictly **real** (\(\lambda_k \in \mathbb{R}\)) | **Observables & Hamiltonians:** physical measurement quantities |
| **[Projector](../resources/glossary.md#projector) (\(\Pi\))** | \(\Pi^\dagger = \Pi\) and \(\Pi^2 = \Pi\) | Eigenvalues are strictly `0` or `1` | **Projective measurements:** collapses onto subspaces |
| **[Density Operator](../resources/glossary.md#density-operator) (\(\rho\))** | \(\rho^\dagger = \rho\), \(\rho \ge 0\) (PSD), \(\text{Tr}(\rho) = 1\) | Non-negative real eigenvalues summing to `1` | **General quantum states:** pure and noisy/mixed states |

### Interactive Widget: 2×2 Matrix & Unitarity Playground

<div data-qca-widget="matrix-playground"></div>
<noscript>
  <p><em>Interactive Matrix Playground requires JavaScript. Enable JavaScript to test matrices visually, or run Lab 1.2 in Colab.</em></p>
</noscript>

---

## 4. Eigenvalues, Eigenvectors & The Spectral Theorem

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.10 — Eigenvectors Stay on Their Own Span Lines</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_2_eigenvectors_survive.png" aria-label="Animation applying Pauli-X to 7 vectors: regular vectors rotate off their lines while eigenvectors |+> and |-> remain on their dashed span lines">
<source src="../../assets/animations/1_2_eigenvectors_survive.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Under Pauli-\(X\), \(|+\rangle\) stays fixed (\(\lambda = +1\)) and \(|-\rangle\) flips cleanly along its line (\(\lambda = -1\)), while \(|0\rangle\) swings onto \(|1\rangle\).

</figcaption>
</figure>

??? note "Transcript & Manim source (`EigenvectorsSurviveTransform`)"
    - **Walkthrough:** Pauli-\(X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}\) reflects space across the \(45^\circ\) diagonal. Regular vectors like \(|0\rangle\) leave their dashed lines, while eigenvectors \(|+\rangle\) and \(|-\rangle\) remain strictly on their respective span lines.
    - **Source:** [`animations/lesson_1_2_linear_algebra.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_2_linear_algebra.py)

A nonzero vector \(|v\rangle\) is an **eigenvector** of \(A\) with [eigenvalue](../resources/glossary.md#eigenvalue) \(\lambda \in \mathbb{C}\) when \(A|v\rangle = \lambda|v\rangle\), found by solving \(\det(A - \lambda I) = 0\).

!!! tip "Worked Example — Eigenvalues & Eigenvectors of Pauli-\(X\)"
    For \(X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}\):

    1. Solve \(\det(X - \lambda I) = \det\begin{pmatrix} -\lambda & 1 \\ 1 & -\lambda \end{pmatrix} = \lambda^2 - 1 = 0 \implies \lambda_1 = +1,\; \lambda_2 = -1\).
    2. For \(\lambda_1 = +1\): \(X|+\rangle = |+\rangle\), giving \(|+\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 1 \end{pmatrix}\).
    3. For \(\lambda_2 = -1\): \(X|-\rangle = -|-\rangle\), giving \(|-\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -1 \end{pmatrix}\).

**[Spectral Theorem](../resources/glossary.md#spectral-theorem):** Every normal matrix (including all Unitary and Hermitian operators) decomposes into orthogonal projectors weighted by its eigenvalues:

\[
A = \sum_{k=1}^{n} \lambda_k |v_k\rangle\langle v_k|
\]

For instance, \(Z = (+1)|0\rangle\langle 0| + (-1)|1\rangle\langle 1|\).

!!! warning "NumPy gotcha: `np.linalg.eig` vs. `np.linalg.eigh`"
    Hermitian observables have real eigenvalues and unitary eigenvalues have modulus `1`. However, `np.linalg.eig` on a unitary does not guarantee orthonormal eigenvectors for degenerate eigenvalues, so use `np.linalg.eigh` for Hermitian matrices.

---

## 5. Tensor Products (\(\otimes\)) & Entanglement Rank

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.11 — Kronecker Block Expansion & \(2^n\) State-Space Growth</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_2_tensor_product_build.png" aria-label="Animation showing Kronecker block expansion of |0> tensor |1> = |01> and amplitude counts doubling 2, 4, 8, 16">
<source src="../../assets/animations/1_2_tensor_product_build.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Taking \(|a\rangle \otimes |b\rangle\) scales the entire vector \(|b\rangle\) by each entry of \(|a\rangle\), doubling the state-vector dimension with every added qubit (\(2^n\)).

</figcaption>
</figure>

??? note "Transcript & Manim source (`TensorProductBuild`)"
    - **Walkthrough:** Forming \(|0\rangle \otimes |1\rangle\) places \(1 \cdot [0, 1]^T\) above \(0 \cdot [0, 1]^T\) to build \([0, 1, 0, 0]^T = |01\rangle\). A growing bar chart illustrates how 1, 2, 3, and 4 qubits require `2`, `4`, `8`, and `16` amplitudes—and 50 qubits already exceed \(10^{15}\) amplitudes.
    - **Source:** [`animations/lesson_1_2_linear_algebra.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_2_linear_algebra.py)

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 1.12 — Why Entangled Bell States Have Rank 2 and Cannot Factor</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/1_2_entangled_not_product.png" aria-label="Animation contrasting rank-1 matrix of separable state |0+> against rank-2 diagonal matrix of entangled Bell state |Phi+>">
<source src="../../assets/animations/1_2_entangled_not_product.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Reshaping a 2-qubit state into a \(2 \times 2\) matrix exposes entanglement: separable \(|0+\rangle\) has rank `1`, whereas Bell state \(|\Phi^+\rangle\) has rank `2`.

</figcaption>
</figure>

??? note "Transcript & Manim source (`EntangledNotAProduct`)"
    - **Walkthrough:** Matching \(|a\rangle \otimes |b\rangle = [a_0 b_0, a_0 b_1, a_1 b_0, a_1 b_1]^T\) to \([1/\sqrt{2}, 0, 0, 1/\sqrt{2}]^T\) fails: nonzero \(a_0 b_0\) and \(a_1 b_1\) force all four components nonzero, contradicting \(a_0 b_1 = 0\). Reshaping into a \(2\times 2\) matrix reveals rank 2.
    - **Source:** [`animations/lesson_1_2_linear_algebra.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_2_linear_algebra.py)

For two vectors \(|a\rangle, |b\rangle \in \mathbb{C}^2\) and gates \(U, V\):

\[
|a\rangle \otimes |b\rangle = \begin{pmatrix} a_0 b_0 \\ a_0 b_1 \\ a_1 b_0 \\ a_1 b_1 \end{pmatrix}, \qquad
U \otimes V = \begin{pmatrix} u_{00}V & u_{01}V \\ u_{10}V & u_{11}V \end{pmatrix}, \qquad
(U \otimes V)(|a\rangle \otimes |b\rangle) = (U|a\rangle) \otimes (V|b\rangle)
\]

> **Note on Qiskit's Qubit Ordering:** Many textbooks write \(|q_0\rangle \otimes |q_1\rangle\) left-to-right (big-endian), whereas Qiskit orders circuit wires right-to-left (`|q_{n-1} ... q_1 q_0>`) so `q_0` is the rightmost (least significant) bit.

---

## 6. Code & Hands-On Lab

```python
import numpy as np

ket_0 = np.array([[1], [0]], dtype=complex)
ket_1 = np.array([[0], [1]], dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
H = (1 / np.sqrt(2)) * np.array([[1, 1], [1, -1]], dtype=complex)

# 1. Non-commutativity & anti-commutator XZ + ZX = 0
print("XZ == ZX?:", np.allclose(X @ Z, Z @ X))
print("XZ + ZX == 0?:", np.allclose(X @ Z + Z @ X, np.zeros((2, 2))))

# 2. Spectral decomposition of Z = (+1)|0><0| + (-1)|1><1|
Z_spec = 1 * (ket_0 @ ket_0.conj().T) - 1 * (ket_1 @ ket_1.conj().T)
print("Spectral reconstruction matches Z?:", np.allclose(Z, Z_spec))

# 3. Two-qubit operator (H (x) X) acting on |01>
print("(H (x) X)|01> =\n", np.kron(H, X) @ np.kron(ket_0, ket_1))
```

<div class="colab-link">
  <a href="https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/01b_linear_algebra.ipynb" target="_blank" rel="noopener">
    <img src="../../assets/open-in-colab.svg" alt="Open in Colab">
  </a>
</div>

---

## 7. Quiz & Coding Challenges

### Quiz (Click to Reveal Answers)

??? question "1. Why must quantum gates be unitary (\(U^\dagger U = I\))?"
    Unitary operators preserve vector norms, ensuring that the sum of outcome probabilities across all basis states always stays equal to `1`.

??? question "2. Suppose matrix \(M\) has eigenvalues \(\lambda_1 = 1\) and \(\lambda_2 = 0.5\). Can \(M\) be a valid quantum gate?"
    **No.** Any unitary matrix must have eigenvalues with modulus \(|\lambda| = 1\). Here \(|\lambda_2| = 0.5 \neq 1\), so \(M\) shrinks vectors along its second eigenvector and fails to conserve probability.

??? question "3. How does the Spectral Theorem express a Hermitian observable like Pauli-\(Z\)?"
    \(Z = (+1)|0\rangle\langle 0| + (-1)|1\rangle\langle 1|\)—a sum of orthogonal rank-1 projectors weighted by its real eigenvalues.

??? question "4. Why prefer `np.linalg.eigh` over `np.linalg.eig` for Hermitian matrices?"
    `np.linalg.eigh` guarantees real eigenvalues and mutually orthonormal eigenvectors even when eigenvalues are degenerate, whereas `np.linalg.eig` does not guarantee orthonormal eigenvectors for degenerate eigenvalues.

??? question "5. How many complex numbers describe a 10-qubit state vector vs. a 30-qubit state vector?"
    \(2^{10} = 1{,}024\) complex amplitudes for 10 qubits, and \(2^{30} = 1{,}073{,}741{,}824\) (over 1 billion) amplitudes for 30 qubits.

### Coding Challenges

1. **Spectral check on \(X\):** Use `np.linalg.eigh(X)` to get eigenvalues and eigenvectors of Pauli-\(X\), then reconstruct `X` from \(\sum_k \lambda_k |v_k\rangle\langle v_k|\) and verify `np.allclose(X_reconstructed, X)`.
2. **Mixed-product identity:** Verify numerically for `U = H`, `V = X`, `a = |0>`, `b = |1>` that `np.kron(U, V) @ np.kron(a, b)` equals `np.kron(U @ a, V @ b)`.

---

## 8. Go Deeper *(Optional)*

- *(Optional)* **[3Blue1Brown — Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)**: Chapters 3–4 (linear transformations) and Chapter 14 (eigenvectors).
- *(Optional)* **[Manim Community Documentation](https://docs.manim.community/)**: Official reference for `ApplyMatrix` and coordinate spaces.

---

## Next Lesson

Continue to **[Lesson 1.3: Probability, Statistics & The Born Rule](1-3-probability-born-rule.md)**.
