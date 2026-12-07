# Lesson 1.2: Linear Algebra for Qubits & Gates

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Lesson 1.1: Complex Numbers](1-1-complex-numbers.md)
- **Estimated time:** 60–75 minutes
- **Learning objectives:**
    1. Represent single-qubit states as normalized 2-D vectors and compute [inner](../resources/glossary.md#inner-product) and [outer products](../resources/glossary.md#outer-product).
    2. Visualize \(2 \times 2\) matrices—including the Hadamard gate—as transformations of 2-D space.
    3. Explain why quantum gates must be [unitary](../resources/glossary.md#unitary) (\(U^\dagger U = I\)) and why observables are [Hermitian](../resources/glossary.md#hermitian).
    4. Interpret [eigenvalues](../resources/glossary.md#eigenvalue) and eigenvectors geometrically, and know when to use `np.linalg.eigh` vs. `np.linalg.eig`.
    5. Construct multi-qubit states with the [tensor product](../resources/glossary.md#tensor-product) and test for entanglement using matrix rank.

</div>

---

## 1. Vectors as Quantum States

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_2_vectors_as_states.png" aria-label="Animation showing |0>, |1>, and normalized superposition states on the unit circle">
    <source src="../../assets/animations/1_2_vectors_as_states.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 6:</strong> Basis vectors \(|0\rangle\) and \(|1\rangle\) sit at right angles; every normalized qubit state lives on the unit circle.</p>
</div>

**Summary / Transcript:** \(|0\rangle = [1, 0]^T\) points along the horizontal axis and \(|1\rangle = [0, 1]^T\) points along the vertical axis. Sweeping an angle \(\theta\) traces \(\cos\theta|0\rangle + \sin\theta|1\rangle\) along the radius-1 circle, hitting \(|+\rangle\) at \(45^\circ\).

??? info "Show the Manim source (`VectorsAsStates`)"
    View [`animations/lesson_1_2_linear_algebra.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_2_linear_algebra.py).

**Plain English:** A qubit's state is a list of amplitudes—a **column vector**—whose squared lengths add up to `1` ([normalization](../resources/glossary.md#normalization)). In Dirac notation, a column vector is called a [ket](../resources/glossary.md#ket) \(|\psi\rangle\), and its conjugate-transpose row vector is called a [bra](../resources/glossary.md#bra) \(\langle\psi|\).

**Math:**

\[
|0\rangle = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \quad
|1\rangle = \begin{bmatrix} 0 \\ 1 \end{bmatrix}, \quad
|\psi\rangle = \alpha|0\rangle + \beta|1\rangle = \begin{bmatrix} \alpha \\ \beta \end{bmatrix}, \quad
\langle\psi| = \begin{bmatrix} \bar{\alpha} & \bar{\beta} \end{bmatrix}
\]

---

## 2. Inner Product and Projection Overlap

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_2_inner_product_overlap.png" aria-label="Animation showing vector projection for inner product and orthogonality at 90 degrees">
    <source src="../../assets/animations/1_2_inner_product_overlap.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 7:</strong> Dropping a perpendicular shadow from \(|\psi\rangle\) onto \(|\phi\rangle\) visualizes the inner product \(\langle\phi|\psi\rangle\).</p>
</div>

**Summary / Transcript:** The projection of \(|\psi\rangle\) onto \(|\phi\rangle\) shrinks smoothly as the angle opens toward \(90^\circ\), reaching \(\langle\phi|\psi\rangle = 0\) when the two states are orthogonal.

??? info "Show the Manim source (`InnerProductOverlap`)"
    View [`animations/lesson_1_2_linear_algebra.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_2_linear_algebra.py).

**Plain English:** The [inner product](../resources/glossary.md#inner-product) \(\langle\phi|\psi\rangle\) asks: *"How much of state \(|\psi\rangle\) points along state \(|\phi\rangle\)?"* Orthogonal states (`0` overlap) are cleanly distinguishable by a single measurement. Meanwhile, an [outer product](../resources/glossary.md#outer-product) \(|\psi\rangle\langle\phi|\) builds a matrix (such as the projector \(|0\rangle\langle 0|\)).

**Math:**

\[
\langle\phi|\psi\rangle = \bar{\phi}_0\psi_0 + \bar{\phi}_1\psi_1, \qquad
|\psi\rangle\langle\phi| = \begin{bmatrix} \psi_0\bar{\phi}_0 & \psi_0\bar{\phi}_1 \\ \psi_1\bar{\phi}_0 & \psi_1\bar{\phi}_1 \end{bmatrix}
\]

**Code:**

```python
import numpy as np

ket_0 = np.array([1, 0], dtype=np.complex128)
ket_plus = np.array([1, 1], dtype=np.complex128) / np.sqrt(2)
overlap = np.vdot(ket_0, ket_plus)  # np.vdot conjugates the first argument!
projector = np.outer(ket_plus, np.conj(ket_plus))
```

---

## 3. Matrices as Space Transformations

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_2_matrix_as_transformation.png" aria-label="Animation showing a 2x2 matrix deforming a 2-D grid, followed by Hadamard rotation and reflection">
    <source src="../../assets/animations/1_2_matrix_as_transformation.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 8:</strong> Any \(2\times 2\) matrix moves the basis arrows and transforms the entire coordinate grid; Hadamard acts as a rigid rotation/reflection.</p>
</div>

**Summary / Transcript:** A general matrix stretches and shears grid lines while keeping parallel lines parallel. Resetting and applying the Hadamard matrix \(H\) rigidly flips and rotates the grid without stretching any length.

??? info "Show the Manim source (`MatrixAsTransformation`)"
    View [`animations/lesson_1_2_linear_algebra.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_2_linear_algebra.py).

**Plain English:** Multiplying a state vector by a \(2\times 2\) matrix simply sends \(|0\rangle\) to the matrix's **first column** and \(|1\rangle\) to its **second column**.

---

## 4. Unitary Matrices Preserve Probability

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_2_unitary_preserves_length.png" aria-label="Side-by-side animation showing unitary Hadamard preserving the unit circle while a non-unitary matrix squashes it into an ellipse">
    <source src="../../assets/animations/1_2_unitary_preserves_length.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 9:</strong> Unitary gates preserve the unit circle (100% total probability); non-unitary matrices distort lengths.</p>
</div>

**Summary / Transcript:** Starting from identical radius-1 circles, the unitary Hadamard \(H\) leaves the circle untouched, whereas a non-unitary matrix squashes it into an ellipse—violating total probability \(= 1\).

??? info "Show the Manim source (`UnitaryPreservesLength`)"
    View [`animations/lesson_1_2_linear_algebra.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_2_linear_algebra.py).

**Math:** A matrix \(U\) is [unitary](../resources/glossary.md#unitary) if its conjugate transpose \(U^\dagger\) is its inverse:

\[
U^\dagger U = U U^\dagger = I
\]

### Interactive Widget: 2×2 Matrix & Unitarity Playground

Edit the 4 matrix entries (or click gate presets like `H`, `X`, `Z`, `S`, `Rot 45°`, or `Non-unitary`) to watch the grid, unit circle, and `Unitary?` status update live.

<div data-qca-widget="matrix-playground"></div>
<noscript>
  <p><em>Interactive Matrix Playground requires JavaScript. Enable JavaScript to test matrices visually, or run Lab 1.2 in Colab.</em></p>
</noscript>

---

## 5. Eigenvectors and Hermitian Observables

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_2_eigenvectors_survive.png" aria-label="Animation showing eigenvectors of Hadamard staying on their dashed span lines while |0> rotates off its span">
    <source src="../../assets/animations/1_2_eigenvectors_survive.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 10:</strong> Under \(H\), eigenvectors stay on their dashed lines (scaled by \(\pm 1\)) while \(|0\rangle\) swings away from its axis.</p>
</div>

**Summary / Transcript:** The teal (\(\lambda = +1\)) and purple (\(\lambda = -1\)) eigenvectors stay on their dashed span lines after \(H\) acts, while the gold vector \(|0\rangle\) rotates off the horizontal axis toward \(|+\rangle\).

??? info "Show the Manim source (`EigenvectorsSurviveTransform`)"
    View [`animations/lesson_1_2_linear_algebra.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_2_linear_algebra.py).

**Math:** An eigenvector \(|v\rangle\) of matrix \(A\) satisfies:

\[
A|v\rangle = \lambda|v\rangle
\]

Two fundamental facts govern quantum mechanics:

- **Hermitian observables** (\(A = A^\dagger\)) always have **real eigenvalues** (matching real physical measurement outcomes).
- **Unitary gates** (\(U^\dagger U = I\)) always have **eigenvalues of modulus 1** (\(|\lambda| = 1\), pure rotations on the unit circle).

!!! warning "Common misconception (NumPy `eig` vs. `eigh`)"
    In Python, calling `np.linalg.eig` on a unitary matrix does **not** guarantee orthonormal eigenvectors for degenerate (repeated) eigenvalues, so always use `np.linalg.eigh` for [Hermitian](../resources/glossary.md#hermitian) matrices.

---

## 6. Tensor Products and Exponential Space

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_2_tensor_product_build.png" aria-label="Animation building |0> tensor |1> = |01> and showing amplitude counts growing from 2 to 4 to 8">
    <source src="../../assets/animations/1_2_tensor_product_build.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 11:</strong> Combining qubits via the tensor product doubles the state-vector dimension at every step (\(2^n\)).</p>
</div>

**Summary / Transcript:** Taking \(|0\rangle \otimes |1\rangle\) builds the 4-entry vector \([0, 1, 0, 0]^T = |01\rangle\), while a bar chart shows the amplitude count doubling from `2` (1 qubit) to `4` (2 qubits) to `8` (3 qubits).

??? info "Show the Manim source (`TensorProductBuild`)"
    View [`animations/lesson_1_2_linear_algebra.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_2_linear_algebra.py).

---

## 7. Entangled States Cannot Factor

<div class="qca-video-card">
  <video controls preload="none" poster="../../assets/animations/1_2_entangled_not_product.png" aria-label="Animation comparing rank-1 product state |0+> against rank-2 entangled Bell state coefficient matrix">
    <source src="../../assets/animations/1_2_entangled_not_product.mp4" type="video/mp4">
    Your browser does not support HTML5 video.
  </video>
  <p class="qca-video-caption"><strong>Animation 12:</strong> Reshaping a 2-qubit state into a \(2\times 2\) matrix reveals why the Bell state (rank 2) cannot be written as \(|a\rangle \otimes |b\rangle\).</p>
</div>

**Summary / Transcript:** Product state \(|0+\rangle\) reshapes to a \(2\times 2\) matrix with one nonzero row (rank 1), whereas the Bell state \((|00\rangle + |11\rangle)/\sqrt{2}\) reshapes to \(\frac{1}{\sqrt{2}}\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}\), which has **rank 2**—proving no single-qubit factorization exists.

??? info "Show the Manim source (`EntangledNotAProduct`)"
    View [`animations/lesson_1_2_linear_algebra.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_1_2_linear_algebra.py).

!!! example "Try it"
    In the Matrix Playground above, switch between `H` and `Non-unitary`. Notice how `H` leaves the green dashed circle on top of the unit circle, while `Non-unitary` turns it into an orange tilted ellipse.

---

## 8. Hands-On Lab: Linear Algebra in Python

<div class="colab-link">
  <a href="https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/01b_linear_algebra.ipynb" target="_blank" rel="noopener">
    <img src="../../assets/open-in-colab.svg" alt="Open in Colab">
  </a>
</div>

---

## 9. Quiz & Coding Challenges

### Quiz (Click to Reveal Answers)

??? question "1. Why must quantum gates be unitary matrices?"
    Unitary matrices (\(U^\dagger U = I\)) preserve vector length, ensuring that the total probability across all basis states stays equal to `1` after every gate.

??? question "2. What does \(\langle\phi|\psi\rangle = 0\) tell you geometrically?"
    The two state vectors are orthogonal (at a \(90^\circ\) angle in complex Hilbert space), meaning they have zero overlap and are perfectly distinguishable by measurement in a basis containing them.

??? question "3. What is true about the eigenvalues of any Hermitian observable vs. any unitary gate?"
    Hermitian observables always have **real** eigenvalues, while unitary gates always have eigenvalues of **modulus 1** (\(|\lambda| = 1\)).

??? question "4. Why should you call `np.linalg.eigh` instead of `np.linalg.eig` on a Hermitian matrix?"
    `np.linalg.eigh` exploits Hermitian symmetry to return real eigenvalues and guaranteed orthonormal eigenvectors, whereas `np.linalg.eig` does not guarantee orthonormal eigenvectors when eigenvalues are degenerate.

??? question "5. How many complex amplitudes describe a 5-qubit state vector?"
    \(2^5 = 32\) complex amplitudes.

### Coding Challenges

1. **Orthonormal eigenbasis check:** Construct the 2-qubit Pauli operator \(Z \otimes Z\) using `np.kron`, compute its eigenvalues and eigenvectors with `np.linalg.eigh`, and verify `V.conj().T @ V == I`.
2. **Product vs. entangled test:** Build the state `0.5 * (|00> + |01> + |10> + |11>)` in NumPy, reshape it into a \(2 \times 2\) matrix, and compute `np.linalg.matrix_rank`. Is it a product state or entangled?

---

## 10. Go Deeper *(Optional)*

- *(Optional)* **[3Blue1Brown — Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)**: Especially Chapters 3–4 (Matrices as linear transformations) and Chapter 14 (Eigenvectors & eigenvalues).
- *(Optional)* **[Manim Community Documentation](https://docs.manim.community/)**: Official reference for `ApplyMatrix`, `NumberPlane`, and vector scenes.

---

## Next Lesson

Continue to **[Lesson 1.3: Probability & the Born Rule](1-3-probability-born-rule.md)**.
