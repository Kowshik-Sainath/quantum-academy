# Module 0: Orientation

<div class="lesson-meta" markdown>

- **Level:** Absolute Beginner (no prior quantum physics required)
- **Prerequisites:** Basic Python (variables, loops, functions) and high-school algebra
- **Estimated time:** 45–60 minutes (reading + visual lab + Colab notebook)
- **Learning objectives:**
    1. Explain the difference between a classical **bit** and a **qubit** in plain English and basic math.
    2. Describe how **superposition**, **interference**, and **entanglement** work together in quantum computation—and why entanglement cannot send faster-than-light messages.
    3. Distinguish between **quantum supremacy**, **quantum utility**, and **quantum advantage**, as well as the limitations of the **NISQ** era.
    4. Build and observe quantum interference visually in **Quirk** (`H` followed by `H`).
    5. Simulate a classical coin flip, a quantum coin flip, and double-Hadamard interference in Python using **Qiskit** and **Google Colab**.

</div>

---

## 1. Classical Computing: Where Everything Starts

Every smartphone, laptop, and cloud server you have ever used is a **classical computer**. Under the hood, all data—text, images, Python scripts, neural networks—is broken down into sequences of [bits](../resources/glossary.md#bit) (`0` or `1`).

Physically, a bit corresponds to a tiny electrical signal inside a silicon chip, such as a low voltage (`0`) or a high voltage (`1`). Classical computers process these bits using **logic gates** (`NOT`, `AND`, `OR`, `XOR`) that flip or combine `0`s and `1`s deterministically.

Even when Python generates a "random" coin flip with `random.choice(["0", "1"])`, the computer is actually running a deterministic mathematical formula (a *pseudo-random number generator*) seeded from a starting number. Classical physics and classical bits are completely definite at every step.

---

## 2. Bits vs. Qubits

A **quantum bit**, or [qubit](../resources/glossary.md#qubit), is the fundamental unit of quantum information.

**Plain English first:** While a classical bit must be strictly `0` *or* `1` at any moment, a qubit can exist in a [superposition](../resources/glossary.md#superposition)—a weighted blend of both `0` and `1` at the same time—until you measure it. When you [measure](../resources/glossary.md#measurement) the qubit, you still only ever get a single classical outcome: `0` or `1`. What makes a qubit special is *how* the weights behind `0` and `1` behave before measurement.

**Now the math:** In quantum notation (called *bra-ket* or *Dirac* notation), we write the two standard [basis states](../resources/glossary.md#basis-state) as \(|0\rangle\) and \(|1\rangle\). A general single-qubit state \(|\psi\rangle\) is written as:

\[
|\psi\rangle = \alpha|0\rangle + \beta|1\rangle
\]

Here, \(\alpha\) and \(\beta\) are complex numbers called [probability amplitudes](../resources/glossary.md#amplitude) (not ordinary probabilities!). When you measure the qubit in the standard basis:

- You observe **`0`** with probability \(|\alpha|^2\).
- You observe **`1`** with probability \(|\beta|^2\).
- Because the probabilities must add up to 100%, the amplitudes always satisfy \(|\alpha|^2 + |\beta|^2 = 1\).

For example, the equal superposition created by a [Hadamard gate (`H`)](../resources/glossary.md#hadamard-gate) acting on \(|0\rangle\) is:

\[
|+\rangle = \frac{1}{\sqrt{2}}|0\rangle + \frac{1}{\sqrt{2}}|1\rangle
\]

Each outcome has probability \(\left(\frac{1}{\sqrt{2}}\right)^2 = \frac{1}{2} = 50\%\).

<div class="diagram-container">
<svg viewBox="0 0 680 210" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Comparison between a classical bit and a qubit">
  <rect x="10" y="10" width="310" height="190" rx="12" fill="#1e293b" stroke="#475569" stroke-width="2"/>
  <text x="165" y="40" fill="#f8fafc" font-family="sans-serif" font-size="16" font-weight="bold" text-anchor="middle">Classical Bit</text>
  <rect x="70" y="70" width="75" height="65" rx="8" fill="#3b82f6"/>
  <text x="107" y="110" fill="#ffffff" font-family="monospace" font-size="24" font-weight="bold" text-anchor="middle">0</text>
  <text x="165" y="109" fill="#94a3b8" font-family="sans-serif" font-size="15" font-weight="bold" text-anchor="middle">OR</text>
  <rect x="185" y="70" width="75" height="65" rx="8" fill="#64748b"/>
  <text x="222" y="110" fill="#ffffff" font-family="monospace" font-size="24" font-weight="bold" text-anchor="middle">1</text>
  <text x="165" y="172" fill="#cbd5e1" font-family="sans-serif" font-size="13" text-anchor="middle">Always definitely 0 or definitely 1</text>

  <rect x="360" y="10" width="310" height="190" rx="12" fill="#1e293b" stroke="#14b8a6" stroke-width="2"/>
  <text x="515" y="40" fill="#f8fafc" font-family="sans-serif" font-size="16" font-weight="bold" text-anchor="middle">Qubit (Before Measurement)</text>
  <circle cx="515" cy="103" r="46" fill="none" stroke="#14b8a6" stroke-width="2.5"/>
  <ellipse cx="515" cy="103" rx="46" ry="15" fill="none" stroke="#14b8a6" stroke-width="1.2" stroke-dasharray="4 3"/>
  <line x1="515" y1="103" x2="548" y2="78" stroke="#f59e0b" stroke-width="3" stroke-linecap="round"/>
  <circle cx="548" cy="78" r="4" fill="#f59e0b"/>
  <text x="515" y="51" fill="#5eead4" font-family="monospace" font-size="13" font-weight="bold" text-anchor="middle">|0&gt;</text>
  <text x="515" y="162" fill="#5eead4" font-family="monospace" font-size="13" font-weight="bold" text-anchor="middle">|1&gt;</text>
  <text x="515" y="185" fill="#cbd5e1" font-family="sans-serif" font-size="12.5" text-anchor="middle">Superposition: alpha|0&gt; + beta|1&gt;</text>
</svg>
</div>

---

## 3. What Quantum Computing Is—and Why Quantum Mechanics?

**Quantum computing** uses controllable physical quantum systems—such as superconducting circuits, trapped ions, neutral atoms, or photons—to encode information in qubits and transform it with sequences of [quantum gates](../resources/glossary.md#quantum-gate) arranged into a [quantum circuit](../resources/glossary.md#quantum-circuit).

Why do we need quantum mechanics instead of just building faster classical chips? Three quantum phenomena work together:

1. **Superposition:** A single qubit holds amplitudes for both \(|0\rangle\) and \(|1\rangle\). With \(n\) qubits, the system is described by \(2^n\) complex amplitudes simultaneously (for example, \(50\) qubits span \(2^{50} \approx 1.12 \times 10^{15}\) basis states).
2. **[Interference](../resources/glossary.md#interference):** Because amplitudes can be **positive, negative, or complex**, different computational paths can add together (*constructive interference*) or cancel each other out (*destructive interference*). Good quantum algorithms steer amplitudes so that wrong answers cancel and right answers reinforce.
3. **[Entanglement](../resources/glossary.md#entanglement):** Two or more qubits can be coupled so their joint state cannot be broken down into separate individual qubit states. Measuring entangled qubits produces correlations between outcomes that cannot be explained by any classical local model or pre-shared classical coin flips.

!!! note "Entanglement cannot send messages"
    Measuring one qubit of an entangled pair reveals a correlation with its partner when you compare both results later, **not** a signal you can control. Entanglement **cannot** be used to send messages or transmit information faster than light.

!!! warning "Common misconception"
    **Myth:** *"A quantum computer is fast because it puts all answers in superposition, evaluates them in parallel, and reads out the right one."*

    **Reality:** Quantum speedup comes from **interference**, not from trying all answers at once. When you measure a superposition of \(2^n\) states, you only ever receive **one** random result—just like pulling one ticket out of a hat. A quantum algorithm only beats a classical one when it uses quantum interference to cancel the amplitudes of wrong answers and boost the probability of measuring the right answer.

!!! tip "Key idea: Amplitudes vs. Probabilities"
    Classical probabilities are always non-negative (`0` to `1`), so adding two ways to reach an outcome can only *increase* its probability. Quantum **amplitudes** can carry opposite signs (`+` and `-`). That single difference is why applying two coin flips classically stays 50/50 random, whereas applying two Hadamard gates (`H` then `H`) in a quantum circuit cancels the \(|1\rangle\) path back to **100% \(|0\rangle\)**.

---

## 4. Classical vs. Quantum Computing at a Glance

| Dimension | Classical Computing | Quantum Computing |
| :--- | :--- | :--- |
| **Basic unit** | [Bit](../resources/glossary.md#bit) (`0` or `1`) | [Qubit](../resources/glossary.md#qubit) (\(\alpha|0\rangle + \beta|1\rangle\)) |
| **State of \(n\) units** | One definite \(n\)-bit string at a time | Linear combination of up to \(2^n\) basis states |
| **Operations** | Boolean logic gates (`AND`, `OR`, `NOT`) | Reversible unitary [quantum gates](../resources/glossary.md#quantum-gate) (`H`, `X`, `CNOT`) |
| **How randomness behaves** | Probabilities (`>= 0`) only add up | Complex amplitudes can interfere and cancel out |
| **Intermediate readout** | Read any bit anytime without disturbing it | [Measurement](../resources/glossary.md#measurement) collapses superposition to a single bitstring |
| **Hardware sensitivity** | Extremely robust; errors are rare | Sensitive to [decoherence](../resources/glossary.md#decoherence) and control noise |
| **Best suited for** | Everyday software, databases, graphics, general AI | Quantum simulation, specific structured math & search speedups |

---

## 5. What Quantum Computers Can and Cannot Do

Quantum computers are **not** universal replacements for laptops or GPUs. They are specialized co-processors suited to problems whose mathematical structure can exploit interference and entanglement.

### Where quantum computers shine (expected speedups)
- **Simulating quantum physics and chemistry:** Modeling molecules, chemical reactions, and quantum materials natively—problems whose classical memory cost grows exponentially with particle count.
- **Factoring and cryptography-related math:** Shor's algorithm factors large integers exponentially faster than the best known classical algorithms (assuming large, fault-tolerant quantum computers).
- **Unstructured search & amplitude amplification:** Grover's algorithm offers a *quadratic* speedup (for example, roughly \(\sqrt{N}\) steps instead of \(N\) steps) for searching an unstructured space.
- **Structured linear algebra and sampling:** Certain matrix inversion, differential equation, and sampling tasks under specific input assumptions.

### What quantum computers cannot do
- **Replace classical computers for everyday tasks:** Word processing, web servers, relational databases, and video rendering gain nothing from qubits.
- **Magically solve NP-complete problems overnight:** Quantum computers are **not** believed to turn arbitrary hard optimization or scheduling problems (like the Traveling Salesperson Problem) into easy polynomial-time tasks.
- **Read out all \(2^n\) superposition values at once:** Measurement always yields a single \(n\)-bit string per [shot](../resources/glossary.md#shot).
- **Communicate faster than light:** Entanglement produces non-classical correlations, never superluminal messaging.

---

## 6. Supremacy vs. Utility vs. Advantage

News headlines often blur three distinct milestones. Knowing the difference helps you read quantum announcements critically:

1. **[Quantum Supremacy](../resources/glossary.md#quantum-supremacy)** *(coined by John Preskill, 2012)*: Demonstrating a programmable quantum processor performing **any** well-defined computational task—even an artificial benchmark like random circuit sampling with no direct commercial application—faster than the best known classical supercomputers.
2. **[Quantum Utility](../resources/glossary.md#quantum-utility):** Using noisy quantum hardware—typically combined with classical error-mitigation techniques—to compute scientifically meaningful quantities (such as physical expectation values) at scales where exact brute-force classical simulation is intractable.
3. **[Quantum Advantage](../resources/glossary.md#quantum-advantage):** Solving a **practically useful** real-world problem measurably faster, cheaper, or more accurately than the best competing classical algorithm and hardware.

---

## 7. The NISQ Era

In 2018, physicist John Preskill coined the term **[NISQ](../resources/glossary.md#nisq)** (**Noisy Intermediate-Scale Quantum**) to describe the current generation of quantum processors.

- **Intermediate-Scale:** Modern NISQ devices typically contain roughly tens to a few hundred physical qubits (and newer roadmaps are pushing toward the thousand-qubit range)—large enough that brute-force classical statevector simulation becomes impractical around 50+ qubits.
- **Noisy:** Physical qubits interact with their environment, causing [decoherence](../resources/glossary.md#decoherence). Two-qubit gate error rates are typically around ~0.1% to ~1% depending on hardware technology (superconducting qubits, trapped ions, or neutral atoms), and qubit lifetimes typically range from tens of microseconds to milliseconds depending on the platform.
- **No full fault tolerance yet:** Full quantum error correction requires encoding one reliable *logical* qubit across roughly dozens to thousands of noisy *physical* qubits. Until large-scale error correction matures, NISQ circuits are typically limited to relatively shallow depths—roughly hundreds to around a thousand gate operations—before noise washes out the signal.

---

## 8. Real-World Applications (Today and Long-Term)

- **Chemistry & Materials Science:** Designing better catalysts (such as modeling biological nitrogen fixation), next-generation battery electrolytes, and novel superconductors. *(Primary impact is expected at fault-tolerant scale, with early hybrid experiments active today.)*
- **Cybersecurity & Post-Quantum Cryptography:** Because fault-tolerant Shor's algorithm would break widely used RSA and elliptic-curve encryption, governments and industry are actively deploying **post-quantum cryptography** on classical hardware today.
- **Optimization & Finance:** Exploring hybrid quantum-classical heuristics (such as QAOA) for portfolio optimization, routing, and scheduling—still an active research frontier where classical heuristics remain strong competition.
- **Fundamental Physics:** Simulating lattice gauge theories, non-equilibrium dynamics, and quantum phase transitions that are difficult to probe classically.

---

## 9. Explore Visually in Quirk

Before writing Python code, let's *see* quantum interference happen live in your browser using **[Quirk](https://algassert.com/quirk)**.

!!! example "Try it: Watch `H` then `H` undo randomness"
    1. Open **[Quirk](https://algassert.com/quirk)** in a new tab.
    2. Notice the horizontal qubit wires at the top. By default, every wire begins in the **Off** state (\(|0\rangle\)).
    3. Look at the **Chance** display on the right side of the top wire (or drag a green **Chance** display box from the **Displays** palette onto the top wire). Right now it reads **0%** chance of **On** (meaning **100% Off**).
    4. *(Optional)* Also drag a **Bloch** sphere display onto the wire just after the Chance display to watch the qubit's 3D state arrow.
    5. From the gate toolbox, drag a **Hadamard gate (`H`)** onto the top wire to the *left* of the display.
       - **Observe:** The **Chance** display immediately shifts to **50%** (halfway between Off and On), and the Bloch arrow points horizontally to the equator (`+X`). You just built a quantum coin flip!
    6. Now drag a **second `H` gate** onto the same top wire, right after the first `H` gate and still to the left of the display.
       - **Observe:** The **Chance** display snaps back to **0% On (100% Off)**!

    **Pause and reflect:** If you flip a fair classical coin, and then flip it a second time, you do *not* get Heads 100% of the time—you still get 50/50. In Quirk, two Hadamard gates in a row deterministically return the qubit to `Off` because the amplitudes for \(|1\rangle\) interfere destructively and cancel out!

---

## 10. Hands-On Lab: Classical vs. Quantum Coin Flip Simulator

Now let's run the same experiment in Python using Qiskit and Qiskit Aer!

### Launch in Google Colab (Zero Setup)

<div class="colab-link">
  <a href="https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/00_coin_flip_simulator.ipynb" target="_blank" rel="noopener">
    <img src="../../assets/open-in-colab.svg" alt="Open in Colab">
  </a>
</div>

*(See [How to Use This Course](how-to-use-this-course.md) if this is your first time launching a GitHub notebook in Colab.)*

### Key Notebook Code Explained Line-by-Line

Explore each stage of `notebooks/00_coin_flip_simulator.ipynb` using the tabs below:

=== "1. Classical Coin Flip"

    ```python
    import random

    SEED = 42
    SHOTS = 1000
    random.seed(SEED)

    classical_counts = {"0": 0, "1": 0}
    for _ in range(SHOTS):
        outcome = random.choice(["0", "1"])
        classical_counts[outcome] += 1

    print("Classical coin flip counts:", classical_counts)
    ```

    **Line-by-line breakdown:**
    - `import random`: Loads Python's built-in pseudo-random number generator.
    - `SEED = 42` / `SHOTS = 1000`: Fixes our seed for reproducibility and sets the number of simulated coin tosses (`1,000`).
    - `random.seed(SEED)`: Ensures Python generates the exact same pseudo-random sequence every time you run the cell.
    - `classical_counts = {"0": 0, "1": 0}`: Creates a dictionary to tally Heads (`"0"`) and Tails (`"1"`), matching Qiskit's bitstring output format.
    - `for _ in range(SHOTS):` / `random.choice(["0", "1"])`: Simulates 1,000 independent coin tosses and increments the matching counter.

=== "2. Quantum Coin Flip (1x H)"

    ```python
    from qiskit import QuantumCircuit, transpile
    from qiskit_aer import AerSimulator

    simulator = AerSimulator()

    qc_single = QuantumCircuit(1, 1)
    qc_single.h(0)
    qc_single.measure(0, 0)

    compiled_single = transpile(qc_single, simulator)
    job_single = simulator.run(compiled_single, shots=SHOTS, seed_simulator=SEED)
    quantum_counts = job_single.result().get_counts()

    print("Quantum coin flip counts (1x H):", quantum_counts)
    ```

    **Line-by-line breakdown:**
    - `from qiskit import QuantumCircuit, transpile`: Imports `QuantumCircuit` to build circuits and `transpile` to adapt circuits for a target backend.
    - `from qiskit_aer import AerSimulator`: Imports Qiskit's high-speed local quantum simulator.
    - `qc_single = QuantumCircuit(1, 1)`: Allocates **1 qubit** (starting in \(|0\rangle\)) and **1 classical bit** to store the measurement result.
    - `qc_single.h(0)`: Applies a Hadamard gate to qubit `0`, placing it in \(\frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)\).
    - `qc_single.measure(0, 0)`: Measures qubit `0` and writes the classical outcome (`0` or `1`) into classical bit `0`.
    - `transpile(qc_single, simulator)`: Compiles the circuit into operations supported by `AerSimulator`.
    - `simulator.run(..., shots=SHOTS, seed_simulator=SEED)`: Executes the circuit 1,000 times with a reproducible simulator seed.
    - `job_single.result().get_counts()`: Retrieves the dictionary of measured bitstring counts (for example, `{'0': ..., '1': ...}`).

=== "3. Double Hadamard (Interference)"

    ```python
    qc_double = QuantumCircuit(1, 1)
    qc_double.h(0)
    qc_double.h(0)
    qc_double.measure(0, 0)

    compiled_double = transpile(qc_double, simulator)
    job_double = simulator.run(compiled_double, shots=SHOTS, seed_simulator=SEED)
    double_counts = job_double.result().get_counts()

    print("Double-Hadamard counts (H -> H):", double_counts)
    ```

    **Line-by-line breakdown:**
    - `qc_double = QuantumCircuit(1, 1)`: Creates a fresh 1-qubit, 1-classical-bit circuit starting at \(|0\rangle\).
    - First `qc_double.h(0)`: Moves \(|0\rangle \to \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)\).
    - Second `qc_double.h(0)`: Applies `H` again *before* any measurement. The \(|1\rangle\) amplitudes cancel destructively while the \(|0\rangle\) amplitudes add constructively, returning the qubit to \(|0\rangle\).
    - `qc_double.measure(0, 0)`: Measures qubit `0` into classical bit `0`.
    - `transpile` / `simulator.run` / `get_counts()`: Runs 1,000 shots and prints `{'0': 1000}`—100% `"0"`!

=== "4. Verification Checks"

    ```python
    classical_p0 = classical_counts.get("0", 0) / SHOTS
    quantum_p0 = quantum_counts.get("0", 0) / SHOTS
    double_zero_count = double_counts.get("0", 0)
    double_one_count = double_counts.get("1", 0)

    assert abs(classical_p0 - 0.5) <= 0.10
    assert abs(quantum_p0 - 0.5) <= 0.10
    assert double_zero_count == SHOTS
    assert double_one_count == 0
    print("All checks passed!")
    ```

    **Line-by-line breakdown:**
    - `classical_p0` / `quantum_p0`: Converts raw counts into fractions between `0.0` and `1.0`.
    - `assert abs(... - 0.5) <= 0.10`: Confirms both single coin flips land within ±10% of `0.50` across 1,000 shots.
    - `assert double_zero_count == SHOTS` and `assert double_one_count == 0`: Strictly verifies that `H -> H` interference produces `"0"` on every single shot (`1000/1000`).

---

## 11. Experiment Challenges

Once you have run the Colab notebook top-to-bottom, try these three experiments:

1. **Sampling noise vs. shot count:** Change `SHOTS` to `10`, `100`, and `10000` in the single-Hadamard circuit. How close does `quantum_counts['0'] / SHOTS` get to `0.500` as `SHOTS` grows? Does `double_counts` ever deviate from 100% `"0"`, even at `SHOTS = 10`?
2. **Measure in the middle (breaking interference):** Create a circuit with `qc.h(0)`, then `qc.measure(0, 0)`, then `qc.h(0)`, then `qc.measure(0, 0)`. Predict the result *before* running it! Why does measuring between the two Hadamards destroy the 100% `"0"` interference?
3. **Flip first with `X`:** In Quirk or Qiskit, apply a Pauli-`X` gate (`qc.x(0)`, the quantum `NOT` gate) before `H -> H`. What do you observe, and why?

---

## 12. Quiz: Check Your Understanding

Test yourself on the core ideas from Module 0. Click each question to reveal the answer.

??? question "1. If a qubit is in the state \(\frac{\sqrt{3}}{2}|0\rangle + \frac{1}{2}|1\rangle\), what is the probability of measuring `1`?"
    The probability is the squared magnitude of the \(|1\rangle\) amplitude:

    \[
    \left|\frac{1}{2}\right|^2 = \frac{1}{4} = 25\%.
    \]

    *(Check: \(\left(\frac{\sqrt{3}}{2}\right)^2 + \left(\frac{1}{2}\right)^2 = \frac{3}{4} + \frac{1}{4} = 1\).)*

??? question "2. Why is it inaccurate to say 'quantum computers are fast because they try all answers at once'?"
    Even though a quantum register can hold amplitudes across many basis states in superposition, a measurement only ever returns **one** classical outcome. Without **quantum interference** carefully engineered to cancel wrong computational paths and reinforce right ones, measuring a uniform superposition is no better than picking a random guess.

??? question "3. Why does applying two Hadamard gates (`H` then `H`) give 100% `0` instead of a 50/50 split?"
    Quantum gates transform **probability amplitudes**, which can be positive or negative. After the first `H`, the qubit is in \(\frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)\). Applying the second `H` maps \(|0\rangle \to \frac{|0\rangle + |1\rangle}{\sqrt{2}}\) and \(|1\rangle \to \frac{|0\rangle - |1\rangle}{\sqrt{2}}\). The \(|1\rangle\) terms carry opposite signs (`+` and `-`) and cancel out via **destructive interference**, while the \(|0\rangle\) terms add constructively back to \(|0\rangle\).

??? question "4. Can two people use an entangled pair of qubits to send secret messages faster than light?"
    **No.** Entanglement creates correlations between measurement outcomes that cannot be explained classically, but each person's local measurement outcome still looks completely 50/50 random on its own. You cannot steer your partner's measurement outcome to encode a `0` or `1` signal, so entanglement cannot transmit information faster than light.

??? question "5. How do quantum supremacy, quantum utility, and quantum advantage differ?"
    - **Quantum supremacy:** Outperforming classical supercomputers on *any* well-defined task, even a contrived benchmark with no practical use.
    - **Quantum utility:** Using noisy quantum hardware (typically with error mitigation) to produce scientifically meaningful calculations beyond brute-force classical simulation.
    - **Quantum advantage:** Solving a **practically useful** real-world problem measurably faster, cheaper, or more accurately than the best classical methods.

---

## 13. Mini-Project Extension: Quantum Shot-Convergence Analyzer

Ready to write a little extra Python? Add a new section at the bottom of your Colab copy of `00_coin_flip_simulator.ipynb` to build a **Shot-Convergence Analyzer**:

1. Loop over `shot_list = [10, 50, 100, 500, 1000, 5000, 10000]`.
2. For each `n_shots`, run the single-Hadamard circuit (`qc_single`) on `AerSimulator(seed_simulator=42)`.
3. Record the absolute error from the ideal 50% probability: `error = abs(counts.get("0", 0) / n_shots - 0.5)`.
4. Plot `n_shots` (x-axis, log scale via `plt.xscale("log")`) against `error` (y-axis).
5. Compare your curve against \(1 / \sqrt{N}\)—the classic statistical scaling law for Monte Carlo / quantum shot sampling!

---

## 14. Go Deeper *(Optional)*

If you would like extra reading or background beyond Module 0:

- *(Optional)* **[IBM Quantum Learning — Basics of Quantum Information](https://learning.quantum.ibm.com/course/basics-of-quantum-information)**: Structured mathematical lessons on quantum states, circuits, and entanglement.
- *(Optional)* **[John Preskill (2018) — Quantum Computing in the NISQ era and beyond](https://arxiv.org/abs/1801.00862)**: The landmark paper that introduced the term "NISQ" and outlined realistic near-term expectations.
- *(Optional)* **[IBM Quantum Documentation](https://quantum.cloud.ibm.com/docs)**: Official Qiskit reference guides and circuit tutorials.
- *(Optional)* **[Quirk Quantum Circuit Simulator](https://algassert.com/quirk)**: Experiment freely with gates, displays, and multi-qubit states in your browser.

---

## Next Module

!!! info "Module 1 — Coming Soon"
    **Module 1: Single-Qubit States, Bloch Sphere & Pauli/Hadamard Gates** is currently planned and will be added next. Check the [Learning Path](../index.md#learning-path) for upcoming modules, or explore the [Glossary](../resources/glossary.md) and [Interactive Tools](../resources/tools.md) in the meantime.
