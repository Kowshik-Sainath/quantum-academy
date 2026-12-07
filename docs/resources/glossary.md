# Glossary

Quick, beginner-friendly definitions for key terms introduced in **Module 0** and **Module 1**.

---

### Amplitude (Probability Amplitude) {#amplitude}
A complex number (often written as \(\alpha\) or \(\beta\)) attached to a quantum basis state. Unlike ordinary probabilities, amplitudes can be positive, negative, or complex, allowing different computational paths to cancel out or reinforce each other. The probability of measuring a state equals the squared magnitude of its amplitude (for example, \(|\alpha|^2\)).

### Basis State {#basis-state}
One of the fundamental, cleanly distinguishable states of a quantum system that correspond to classical outcomes upon measurement. For a single qubit in the standard (computational) basis, the two basis states are \(|0\rangle\) and \(|1\rangle\).

### Bit {#bit}
The basic unit of classical information. A classical bit is always in one of two definite states: `0` or `1` (often physically represented by low or high voltage in a transistor).

### Decoherence {#decoherence}
The process by which a fragile quantum state loses its delicate phase relationships (and thus its superposition and interference behavior) due to unintended interactions with its surrounding environment, such as stray heat, electromagnetic fields, or material defects.

### Entanglement {#entanglement}
A uniquely quantum correlation between two or more qubits where the joint state cannot be described as independent individual states. Measuring entangled qubits produces statistical correlations that cannot be explained by any classical local model. **Important:** Entanglement cannot be used to send messages or transmit information faster than light.

### Hadamard Gate (`H`) {#hadamard-gate}
A fundamental single-qubit quantum gate that maps the basis state \(|0\rangle\) to an equal superposition \(\frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)\) and \(|1\rangle\) to \(\frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)\). Applying `H` twice in a row returns the qubit to its original state (\(H^2 = I\)) through interference.

### Interference {#interference}
The combination of probability amplitudes from different computational paths. When amplitudes have the same phase (for example, both positive), they add together (**constructive interference**), making an outcome more likely. When they have opposite phases (for example, positive and negative), they cancel out (**destructive interference**), making an outcome less likely or impossible.

### Measurement {#measurement}
The operation that reads out a qubit into a classical bit (`0` or `1`). For a qubit in superposition \(\alpha|0\rangle + \beta|1\rangle\), measurement yields `0` with probability \(|\alpha|^2\) and `1` with probability \(|\beta|^2\), collapsing the qubit to the observed basis state.

### NISQ (Noisy Intermediate-Scale Quantum) {#nisq}
A term coined by physicist John Preskill (2018) describing today's era of quantum processors: devices with roughly tens to a few hundred physical qubits that experience hardware noise and do **not** yet have full fault-tolerant quantum error correction.

### Quantum Advantage {#quantum-advantage}
The milestone where a quantum computer solves a **practically useful** real-world problem measurably faster, cheaper, or more accurately than the best available classical algorithms and hardware.

### Quantum Circuit {#quantum-circuit}
A sequence of quantum gates and measurements applied to one or more qubits over time, analogous to a sequence of logic gates in classical computing.

### Quantum Gate {#quantum-gate}
A reversible operation that transforms the quantum state of one or more qubits (for example, rotating a qubit's state or creating superposition/entanglement). Mathematically, quantum gates are unitary transformations.

### Quantum Supremacy {#quantum-supremacy}
A term coined by John Preskill (2012) for the milestone where a programmable quantum device performs *any* well-defined computational task—even a contrived benchmark with no direct commercial use—faster than the best known classical supercomputers.

### Quantum Utility {#quantum-utility}
Using noisy quantum processors—typically alongside classical post-processing and error mitigation—to compute scientifically meaningful results or accurate expectation values at a scale that is difficult to verify with brute-force classical simulation.

### Qubit {#qubit}
Short for *quantum bit*, the basic unit of quantum information. Unlike a classical bit that must be `0` or `1`, a qubit can exist in a superposition \(\alpha|0\rangle + \beta|1\rangle\) of both basis states until measured.

### Shot {#shot}
A single execution and measurement of a quantum circuit. Because quantum measurement produces probabilistic outcomes, circuits are typically run for many shots (for example, 1,000 shots) to estimate outcome probabilities.

### Superposition {#superposition}
The quantum-mechanical property allowing a qubit (or multi-qubit register) to exist in a linear combination of multiple basis states simultaneously, such as \(\alpha|0\rangle + \beta|1\rangle\), with complex probability amplitudes \(\alpha\) and \(\beta\) satisfying \(|\alpha|^2 + |\beta|^2 = 1\).


---

## Module 1 Terms

### Born Rule {#born-rule}
The fundamental rule connecting quantum amplitudes to lab measurements: for a normalized state \(|\psi\rangle = \sum_i \alpha_i |i\rangle\), the probability of measuring basis state \(|i\rangle\) is \(P(i) = |\alpha_i|^2\).

### Bra {#bra}
Written as \(\langle\psi|\), a bra is the conjugate-transpose row vector corresponding to a ket \(|\psi\rangle\): if \(|\psi\rangle = \begin{bmatrix} \alpha \\ \beta \end{bmatrix}\), then \(\langle\psi| = \begin{bmatrix} \bar{\alpha} & \bar{\beta} \end{bmatrix}\).

### Conjugate (Complex Conjugate) {#conjugate}
Denoted \(\bar{z}\) or \(z^*\), the complex conjugate of \(z = a + bi\) flips the sign of the imaginary part to \(a - bi\). Geometrically, it reflects \(z\) across the real axis so that \(z\bar{z} = |z|^2\) is purely real.

### Eigenvalue {#eigenvalue}
A scalar \(\lambda\) associated with a nonzero eigenvector \(|v\rangle\) such that \(A|v\rangle = \lambda|v\rangle\). Hermitian observables always have real eigenvalues (possible measurement results), while unitary gates always have eigenvalues with modulus \(|\lambda| = 1\).

### Expectation Value {#expectation-value}
Written \(\langle O \rangle = \langle\psi|O|\psi\rangle\), the theoretical average outcome you obtain if you prepare \(|\psi\rangle\) and measure observable \(O\) over infinitely many shots.

### Global Phase {#global-phase}
An overall factor \(e^{i\gamma}\) multiplying an entire quantum state vector \(|\psi\rangle\). Because \(|e^{i\gamma}\alpha_i|^2 = |\alpha_i|^2\), global phase has no observable effect on any measurement.

### Hermitian {#hermitian}
A square matrix \(H\) equal to its own conjugate transpose (\(H = H^\dagger\)). Hermitian matrices represent measurable physical observables and always have real eigenvalues.

### Inner Product {#inner-product}
Written \(\langle\phi|\psi\rangle\), the dot product between a bra \(\langle\phi|\) and a ket \(|\psi\rangle\) equal to \(\sum_i \bar{\phi}_i \psi_i\). It measures overlap between two quantum states; when \(\langle\phi|\psi\rangle = 0\), the states are orthogonal.

### Ket {#ket}
Written as \(|\psi\rangle\), a ket denotes a column vector representing a quantum state in Dirac notation (for example, \(|0\rangle = [1, 0]^T\) and \(|1\rangle = [0, 1]^T\)).

### Modulus {#modulus}
Written \(|z|\), the length (magnitude) of a complex number \(z = a + bi\), equal to \(\sqrt{a^2 + b^2}\). The squared modulus \(|z|^2\) gives the Born-rule probability.

### Normalization {#normalization}
The requirement that the squared moduli of a quantum state's amplitudes sum to `1` (\(\sum_i |\alpha_i|^2 = 1\)), ensuring total probability equals `100%`.

### Outer Product {#outer-product}
Written \(|\psi\rangle\langle\phi|\), the matrix formed by multiplying a column vector (ket) on the left by a row vector (bra) on the right. For example, \(|0\rangle\langle 0| = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}\) is a projection matrix.

### Phase {#phase}
The angle \(\theta\) of a complex number \(z = r e^{i\theta}\) in the complex plane. While global phase is unobservable, **relative phase** between amplitudes drives constructive and destructive quantum interference.

### Relative Phase {#relative-phase}
The phase difference between distinct basis-state amplitudes within the same superposition (such as the minus sign in \(|-\rangle = \frac{1}{\sqrt{2}}(|0\rangle - |1\rangle)\)), which determines how paths interfere when subsequent gates act.

### Reversible Gate {#reversible-gate}
A logic or quantum operation whose input can always be uniquely recovered from its output (a one-to-one mapping). Every unitary quantum gate (such as `X`, `H`, or `CNOT`) is reversible with inverse \(U^\dagger\).

### Tensor Product {#tensor-product}
Denoted \(\otimes\), the operation that combines smaller quantum state spaces or operators into a larger composite system (for example, \(|0\rangle \otimes |1\rangle = |01\rangle\)), causing state-vector dimension to grow as \(2^n\) for \(n\) qubits.

### Unitary {#unitary}
A square matrix \(U\) whose inverse equals its conjugate transpose (\(U^\dagger U = U U^\dagger = I\)). Unitary transformations preserve vector lengths and total probability, making them the valid quantum gates on closed qubit systems.


### Density Operator {#density-operator}
A positive semidefinite Hermitian matrix \(\rho\) with unit trace (\(\operatorname{Tr}(\rho) = 1\)) that represents any general quantum state, including both pure states (\(\rho = |\psi\rangle\langle\psi|\)) and noisy statistical mixtures.

### Projector {#projector}
A Hermitian operator \(\Pi\) satisfying \(\Pi^2 = \Pi\), whose eigenvalues are strictly `0` or `1`. A rank-1 projector \(|\psi\rangle\langle\psi|\) projects any state onto the direction of \(|\psi\rangle\).

### Spectral Theorem {#spectral-theorem}
The theorem stating that any normal matrix (including all Hermitian observables and unitary gates) can be written as a sum of orthogonal projectors weighted by its eigenvalues: \(A = \sum_k \lambda_k |v_k\rangle\langle v_k|\).

### Trace {#trace}
Written \(\operatorname{Tr}(A)\), the sum of the diagonal entries of a square matrix \(A\). It obeys the cyclic identity \(\operatorname{Tr}(ABC) = \operatorname{Tr}(CAB)\) and gives expectation values via \(\langle\psi|A|\psi\rangle = \operatorname{Tr}(A|\psi\rangle\langle\psi|)\).
