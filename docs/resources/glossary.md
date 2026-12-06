# Glossary

Quick, beginner-friendly definitions for every key term introduced in **Module 0**.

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
