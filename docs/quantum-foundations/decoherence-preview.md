# Decoherence Preview: Why Interference Fades in Real Hardware

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Lessons 2.2–2.4](module-2-overview.md)
- **Estimated time:** 10 minutes
- **Core idea:** [Decoherence](../resources/glossary.md#decoherence) is not magic wave erasure—it is **unwanted which-path entanglement** with the surrounding environment.

</div>

---

## 1. The Environment as an Accidental Which-Path Detector

In Lesson 2.2, placing a detector near the double-slit screen lowered interference **visibility** from \(V = 1\) toward \(V = 0\). In Lesson 2.3, blocking one Mach-Zehnder arm fixed detectors at `25% / 25%` regardless of phase \(\varphi\).

Inside a real superconducting or trapped-ion quantum processor, **nobody needs to intentionally insert a detector**. Stray microwave photons, vibrating lattice phonons, or fluctuating magnetic fields can collide with a qubit and carry away a tiny imprint of whether the qubit was in `|0⟩` or `|1⟩`:

\[
\bigl(\alpha|0\rangle + \beta|1\rangle\bigr) \otimes |E_{\text{init}}\rangle
\;\longrightarrow\;
\alpha|0\rangle \otimes |E_0\rangle + \beta|1\rangle \otimes |E_1\rangle
\]

- When the environment states overlap completely (\(\langle E_0 | E_1 \rangle = 1\)), the environment learned **nothing** about the qubit's state, and interference visibility stays `V = 1.0`.
- As stray interactions push \(|E_0\rangle\) and \(|E_1\rangle\) toward orthogonal states (\(\langle E_0 | E_1 \rangle \to 0\)), the environment now holds a record of *which path* the qubit took.
- Ignoring (tracing out) the environment removes the cross term proportional to \(\langle E_0 | E_1 \rangle\), leaving only classical probabilities `|α|²` and `|β|²`: **visibility \(V = |\langle E_0 | E_1 \rangle| \to 0\)**!

---

## 2. Two Timescales to Remember (`T₁` and `T₂`)

| Timescale | Physical Mechanism | Double-Slit / MZ Analogy |
| :--- | :--- | :--- |
| **Energy relaxation (`T₁`)** | Qubit leaks energy to environment (`|1⟩ → |0⟩`) | One slit / arm gradually loses photons (absorption) |
| **Dephasing (`T₂`)** | Relative phase between `|0⟩` and `|1⟩` randomizes / gets tagged (`V → 0`) | Random jitter or which-path sensor washes out interference fringes |

*(Because any energy loss also disrupts phase, real hardware obeys \(T_2 \le 2T_1\).)*

---

## Where We Study This Next

You will see the exact density-matrix equations, noise channels, and error-mitigation techniques in a **future Noise, Decoherence & Error Mitigation module** once you have mastered multi-qubit circuits and entanglement in **Module 3**.

Continue now to the **[Module 2 Recap & Algorithm Map](module-2-recap.md)**.
