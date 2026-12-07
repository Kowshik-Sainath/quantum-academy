# Module 2 Recap: Ten Takeaways & The Experiment-to-Algorithm Map

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Goal:** Lock in the core physical principles of Module 2 and see how every experiment turns directly into a quantum gate or algorithm pattern.

</div>

---

## Ten One-Line Takeaways

1. **Amplitudes add, then you square:** probabilities come from \(|\sum_j \psi_j|^2\), never from adding probabilities directly when paths are indistinguishable.
2. **Relative phase steers outcomes:** turning \(\varphi\) between two equal amplitudes sweeps interference smoothly from `100%` (`φ = 0`) to `0%` (`φ = π`).
3. **Global phase is invisible:** multiplying the whole state by \(e^{i\gamma}\) (like `P(φ)` vs. `Rz(φ)` in `H · gate · H`) leaves all measurement statistics unchanged.
4. **Double-slit geometry matters:** fringe spacing follows \(\Delta x \approx \lambda L / d\) inside a finite-slit-width Fraunhofer \(\operatorname{sinc}^2\) diffraction envelope.
5. **Single particles still interfere:** dots land one at a time, yet their collective pattern traces the self-interfering probability wave.
6. **Which-path knowledge kills fringes:** any physical record distinguishing paths drives interference visibility \(V \to 0\), restoring classical `I₁ + I₂`.
7. **Filters project, not sieve:** inserting a `45°` middle polarizer between crossed `0°` and `90°` polarizers boosts output from `0%` to `12.5%` (`25%` after `P1`).
8. **Incompatible measurements erase memory:** measuring spin along `X` resets prior `Z` certainty (`SG-Z+ → SG-X+ → SG-Z−` passes `25%` instead of `0%`).
9. **Uncertainty is wave geometry:** \(\Delta x\,\Delta p \ge \hbar/2\) follows directly from Fourier transforms linking localized wave packets to wide wavelength spectra.
10. **Tunnelling powers real qubits:** evanescent `e^(-κx)` barrier leakage lets Cooper pairs tunnel across Josephson junctions (`~1 nm` oxide) to form superconducting `|0⟩ / |1⟩` levels.

---

## From Physics Experiments to Quantum Gates & Algorithms

Every experiment in Module 2 maps cleanly onto a building block of quantum computation:

```mermaid
flowchart LR
    DS["Double-Slit Path Phase"] --> PS["Phase Gates P(phi), Rz(phi), Z"]
    POL["Polarizers & Stern-Gerlach"] --> PROJ["Projective Measurement (Z, X, Y Bases)"]
    MZ["Mach-Zehnder H - P(phi) - H"] --> QALG["Oracle + Hadamard Interference (Deutsch, Grover, QPE)"]
    WP["Fourier Wave Packets"] --> QFT["Quantum Fourier Transform (QFT)"]
    TUN["Josephson Barrier Tunnelling"] --> HW["Superconducting Qubit Hardware"]
    DEC["Which-Path Leakage (V -> 0)"] --> NOISE["Decoherence & Error Mitigation (Future Module)"]
```

---

## What's Next: Module 3 — Coming Soon

!!! info "Module 3 — Planned Next"
    **Module 3: Multi-Qubit Circuits, Tensor Products & Entanglement** will connect single-qubit interference to **two-qubit entanglement (Bell states, CNOT, no-signalling correlations)** and **quantum oracles**. Return to the [Course Home](../index.md#learning-path) or review terms in the [Glossary](../resources/glossary.md).
