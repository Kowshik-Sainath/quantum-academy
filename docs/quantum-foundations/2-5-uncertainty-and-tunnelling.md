# Lesson 2.5: Uncertainty Principle, Wave Packets & Quantum Tunnelling

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Lesson 2.4: Stern-Gerlach & Measurement](2-4-stern-gerlach-and-measurement.md)
- **Estimated time:** 45–55 minutes
- **Learning objectives:**
    1. Explain **Heisenberg's uncertainty principle** (\(\Delta x\,\Delta p \ge \hbar/2\)) as **wave geometry** (a Fourier transform tradeoff), not clumsy measurement hardware.
    2. Contrast an infinite momentum [eigenstate](../resources/glossary.md#eigenstate) against a localized Gaussian **wave packet**.
    3. Describe **quantum tunnelling** via exponential wave decay \(e^{-\kappa x}\) inside a finite rectangular barrier and list its dependence on barrier width and height.
    4. Connect barrier tunnelling to **Josephson junctions** and double-well energy splitting inside real superconducting qubits.

</div>

---

## 1. Uncertainty Is Wave Geometry (Fourier Tradeoff)

**Visual intuition first:** Every localized [wave packet](../resources/glossary.md#wave-packet) \(\psi(x)\) is built by adding pure momentum waves \(\phi(k)\) via a **Fourier transform**. Watch what happens to the momentum spectrum in real time when you squeeze position spread \(\Delta x\) narrower!

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.15 — Heisenberg Uncertainty via Exact NumPy Fourier Transform</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_5_fourier_uncertainty.png" aria-label="Animation showing a Gaussian position probability |psi(x)|^2 being squeezed narrower while its exact FFT momentum distribution |phi(k)|^2 widens inversely">
<source src="../../assets/animations/2_5_fourier_uncertainty.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Because \(\psi(x)\) and \(\phi(p)\) are Fourier transforms of one another, squeezing position uncertainty \(\Delta x\) forces momentum uncertainty \(\Delta p = \hbar\,\Delta k\) to expand so that \(\Delta x\,\Delta p \ge \hbar/2\).

</figcaption>
</figure>

??? note "Transcript & Manim source (`FourierUncertainty`)"
    - **Walkthrough:** Left: position density `|ψ(x)|²` computed directly from a normalized Gaussian packet. Right: exact `np.fft.fft` momentum spectrum `|φ(k)|²`. As `Δx` shrinks from `1.60` down to `0.32`, `Δp/ħ` expands inversely to keep `Δx · Δp = 0.50 ħ`.
    - **Source:** [`animations/lesson_2_5.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_5.py)

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.16 — Pure Momentum Wave vs. Localized Wave Packet</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_5_gaussian_wavepacket_vs_eigenstate.png" aria-label="Comparison between an infinitely extended single-frequency plane wave cos(k0*x) and a localized Gaussian wave packet formed by superposing many wavelengths">
<source src="../../assets/animations/2_5_gaussian_wavepacket_vs_eigenstate.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

A single wavelength \(e^{ik_0 x}\) has exact momentum \(p_0 = \hbar k_0\) but spreads everywhere; localizing a particle requires mixing a spread \(\Delta k\) of wavelengths that interfere constructively inside one region and cancel in the tails.

</figcaption>
</figure>

??? note "Transcript & Manim source (`WavepacketVsEigenstate`)"
    - **Walkthrough:** Top panel: a pure momentum eigenstate oscillates forever with zero position localization. Bottom panel: summing neighboring wavevectors produces a crisp localized pulse bounded by a Gaussian envelope.
    - **Source:** [`animations/lesson_2_5.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_5.py)

**Plain English:** Heisenberg's uncertainty relation is **not** a complaint about sloppy laboratory instruments bumping an electron during measurement. Even an untouched particle has *no simultaneously sharp position and sharp momentum* because "position" and "momentum" are complementary wave descriptions—just as a short musical clap (`small Δt`) necessarily spans a wide band of sound frequencies (`large Δf`).

\[
\Delta x \, \Delta p \ge \frac{\hbar}{2}
\]

---

## 2. Quantum Tunnelling Across a Barrier

**Visual intuition first:** What happens when a particle wave with energy \(E\) meets a potential barrier of height \(V_0 > E\) and thin width \(a\)? Classically, it rebounds with `0%` transmission. Quantum mechanically, the wave turns into an exponentially decaying **evanescent tail** inside the barrier—and if the barrier is thin enough, a nonzero amplitude leaks out the far side!

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.17 — Quantum Tunnelling: Analytic 1-D Rectangular Barrier</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_5_quantum_tunnelling.png" aria-label="Animation of an electron wave meeting a rectangular potential barrier with E < V0, showing exponential decay exp(-kappa*x) inside and nonzero transmitted amplitude outside">
<source src="../../assets/animations/2_5_quantum_tunnelling.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Inside the forbidden region (\(0 \le x \le a\)), the amplitude decays as \(e^{-\kappa x}\), so widening the barrier causes transmission probability \(T\) to drop exponentially.

</figcaption>
</figure>

??? note "Transcript & Manim source (`QuantumTunnelling`)"
    - **Walkthrough:** Using the exact analytic 1-D rectangular-barrier formula for a `1.6 eV` electron hitting a `3.0 eV` barrier, the wave decays smoothly across width `a`. Sweeping `a` from `0.25 nm` to `0.60 nm` crushes transmission `T` exponentially; thinning to `0.15 nm` boosts transmission dramatically.
    - **Source:** [`animations/lesson_2_5.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_5.py)

**Math:** For a particle of mass \(m\) and energy \(E < V_0\) encountering a rectangular barrier of width \(a\):

\[
\kappa = \frac{\sqrt{2m(V_0 - E)}}{\hbar},
\qquad
T = \left[1 + \frac{V_0^2}{4E(V_0 - E)}\sinh^2(\kappa a)\right]^{-1}
\]

Notice why **tunnelling** is exponentially sensitive to width \(a\) and height \(V_0 - E\): doubling barrier thickness multiplies \(\kappa a\) by `2`, dropping \(T \sim e^{-2\kappa a}\) by many orders of magnitude!

---

## 3. From Barrier Tunnelling to Real Superconducting Qubits

**Visual intuition first:** Why do quantum hardware engineers care about tunnelling? Because superconducting processors rely on **Josephson junctions**—two aluminum layers separated by an insulating oxide barrier roughly `1–2 nm` thick—where Cooper pairs tunnel coherently!

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.18 — Josephson Junctions & Double-Well Qubit Splitting</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_5_hardware_and_superposition_preview.png" aria-label="Two-panel schematic linking a superconducting Josephson junction Al-AlOx-Al tunnel barrier to symmetric |0> and antisymmetric |1> energy levels in a double-well potential">
<source src="../../assets/animations/2_5_hardware_and_superposition_preview.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Coherent tunnelling across an `~1 nm` oxide barrier creates nonlinear energy levels (and splits symmetric vs. antisymmetric double-well modes), letting hardware address a clean two-level `|0⟩ / |1⟩` qubit.

</figcaption>
</figure>

??? note "Transcript & Manim source (`HardwareTunnellingAndSuperposition`)"
    - **Walkthrough:** Left: `Al – AlOx – Al` Josephson junction schematic with Cooper pairs tunnelling across the thin oxide layer. Right: double-well potential where tunnel coupling lifts degeneracy into symmetric (`|0⟩`) and antisymmetric (`|1⟩`) states.
    - **Source:** [`animations/lesson_2_5.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_5.py)

### Interactive Widget: Uncertainty & Tunnelling Explorer

<div data-qca-widget="uncertainty-tunnelling"></div>
<noscript>
  <p><em>Interactive Uncertainty & Tunnelling Explorer requires JavaScript. Enable JavaScript to adjust packet width σ_x, energy E, and barrier width a live.</em></p>
</noscript>

---

## 4. Code Quick-Check

```python
import numpy as np
from math import sinh

def tunnel_prob(E_eV: float, V0_eV: float, a_nm: float) -> float:
    m_e, hbar, eV = 9.1093837015e-31, 1.054571817e-34, 1.602176634e-19
    E, V0, a = E_eV * eV, V0_eV * eV, a_nm * 1e-9
    kappa = np.sqrt(2 * m_e * (V0 - E)) / hbar
    return 1.0 / (1.0 + (V0**2 / (4 * E * (V0 - E))) * sinh(kappa * a) ** 2)

for w in [0.1, 0.3, 0.6]:
    print(f"width={w:.1f} nm -> transmission T = {tunnel_prob(1.5, 3.0, w)*100:.3f}%")
```

---

## 5. Quiz & Coding Challenges

### Quiz (Click to Reveal Answers)

??? question "1. Why is Heisenberg's uncertainty principle NOT just caused by imperfect microscopes bumping particles?"
    Because position and momentum wavefunctions are Fourier-transform pairs. A tightly localized wave packet *mathematically requires* a wide superposition of wavelengths (`Δk`), so even an undisturbed state satisfies \(\Delta x\,\Delta p \ge \hbar/2\).

??? question "2. If you squeeze a Gaussian wave packet's position width \(\Delta x\) down to one-quarter of its size, what happens to its minimum momentum spread \(\Delta p\)?"
    It grows by a factor of **4** so that \(\Delta x\,\Delta p = \hbar/2\) remains satisfied.

??? question "3. Inside a rectangular barrier where \(E < V_0\), does the wave amplitude oscillate or decay?"
    It **decays exponentially** as \(e^{-\kappa x}\) (an evanescent wave), rather than oscillating sinusoidally.

??? question "4. If you double a thick barrier's width `a`, does transmission `T` drop by half or exponentially?"
    **Exponentially!** Because \(\sinh^2(\kappa a) \approx \frac{1}{4}e^{2\kappa a}\) for \(\kappa a \gg 1\), doubling `a` squares the attenuation factor.

??? question "5. What everyday & quantum hardware devices rely directly on quantum tunnelling?"
    Scanning tunnelling microscopes (STM), modern NAND flash memory tunnel oxides, nuclear alpha decay / stellar fusion, and **Josephson junctions** in superconducting quantum processors.

### Coding Challenges

1. **Numerical FFT uncertainty verification:** Create a 1-D grid `xs = np.linspace(-10, 10, 2048)`, build a normalized Gaussian `psi` for `sigma_x = 0.5`, take `np.fft.fftshift(np.fft.fft(psi))`, compute both numerical standard deviations `std_x` and `std_k`, and assert `std_x * std_k >= 0.49`.
2. **Tunnel resonance above the barrier (`E > V0`):** Modify `tunnel_prob` for `E > V0` (replacing `kappa` with `q = sqrt(2*m*(E - V0))/hbar` and `sinh` with `sin`) and find an energy `E > V0` where `T == 1.0` (**Ramsauer-Townsend transmission resonance** when `q*a = n*pi`!).

---

## 6. Go Deeper *(Optional)*

- *(Optional)* **[Quantum Country](https://quantum.country/)**: Intuition for quantum state representation and wave interference.
- *(Optional)* **[IBM Quantum Learning](https://learning.quantum.ibm.com)**: Exploring real superconducting qubit hardware built from Josephson junctions.

---

## Next Lesson

Continue to **[Lesson 2.6: Project — Unified Quantum Interference Simulator](2-6-project-interference-simulator.md)**.
