# Lesson 2.2: The Double-Slit Experiment & Which-Path Erasure

<div class="lesson-meta" markdown>

- **Level:** Beginner
- **Prerequisites:** [Lesson 2.1: Classical vs. Quantum](2-1-classical-vs-quantum.md)
- **Estimated time:** 50–60 minutes
- **Learning objectives:**
    1. Contrast classical pellet addition \(I_1 + I_2\) against coherent wave interference \(|\psi_1 + \psi_2|^2\).
    2. Derive and compute fringe spacing \(\Delta x \approx \lambda L / d\) from physical path lengths \(r_1, r_2\).
    3. Describe how a finite slit width \(a\) shapes the overall **Fraunhofer** \(\operatorname{sinc}^2\) diffraction envelope.
    4. Explain single-particle buildup and why learning *which slit* a particle passed through drops [visibility](../resources/glossary.md#visibility) \(V \to 0\).

</div>

---

## 1. Classical Pellets vs. Quantum Waves

**Visual intuition first:** Watch what classical pellets fired through two slits predict on a detector screen—no dark cancellation bands appear anywhere.

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.4 — Classical Expectation: Pellet Distributions Add Without Cancelling</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_2_classical_pellets.png" aria-label="Animation showing classical pellets through slit 1 and slit 2 forming two overlapping smooth humps whose sum has no dark interference fringes">
<source src="../../assets/animations/2_2_classical_pellets.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Opening both slits for classical particles adds two positive distributions \(I_1(x) + I_2(x)\), so every point on the screen receives at least as many hits as with one slit alone.

</figcaption>
</figure>

??? note "Transcript & Manim source (`ClassicalPellets`)"
    - **Walkthrough:** Pellets passing through slit 1 create Gaussian band `I_1`; pellets through slit 2 create `I_2`. With both slits open, classical probabilities simply add (`I_total = I_1 + I_2`), never falling below `I_1` or `I_2`.
    - **Source:** [`animations/lesson_2_2.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_2.py)

Now watch what actually happens with electrons, photons, or atoms when nobody checks which slit they used:

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.5 — Physical Path Difference Creates Bright & Dark Fringes</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_2_wave_interference.png" aria-label="Animation tracing geometric rays r1 and r2 from two slits to a screen coordinate x, plotting the physical Fraunhofer sinc^2 times cos^2 intensity curve">
<source src="../../assets/animations/2_2_wave_interference.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Path difference \(r_2 - r_1\) changes smoothly across screen position \(x\), cycling relative phase \(k(r_2 - r_1)\) between bright constructive peaks and dark destructive troughs inside a single-slit \(\operatorname{sinc}^2\) envelope.

</figcaption>
</figure>

??? note "Transcript & Manim source (`WaveInterference`)"
    - **Walkthrough:** Rays from two slits separated by `d = 0.12 mm` meet on a screen `L = 1.2 m` away. At `x = 0`, `r_1 = r_2`, giving `4x` the single-slit peak. Moving outward until `r_2 - r_1 = λ/2` rotates the second amplitude by `180°`, cancelling intensity to zero even though both slits are open!
    - **Source:** [`animations/lesson_2_2.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_2.py)

---

## 2. Physical Model & Approximations

**Plain English:** Rather than using an unphysical phase guess like \(e^{\pm ikx}\) that ignores geometry, a real double-slit setup depends on four physical parameters: wavelength \(\lambda\), slit separation \(d\), slit width \(a\), and screen distance \(L\).

**Model & assumptions:** We use a scalar wave model in the **far-field (Fraunhofer) / narrow-slit regime** (\(L \gg d, a\)), assuming uniform monochromatic illumination across each slit. Let the two slit centers sit at \(x_1 = -d/2\) and \(x_2 = +d/2\). The exact Euclidean distance from slit \(j\) to screen point \(x\) is:

\[
r_1(x) = \sqrt{L^2 + \left(x + \frac{d}{2}\right)^2},
\qquad
r_2(x) = \sqrt{L^2 + \left(x - \frac{d}{2}\right)^2}
\]

With wavenumber \(k = 2\pi/\lambda\), each slit contributes a complex amplitude proportional to \(e^{i k r_j(x)}\) weighted by the square root of the finite-slit-width **Fraunhofer diffraction envelope** \(\operatorname{sinc}^2\!\left(\frac{a x}{\lambda L}\right)\) (where \(\operatorname{sinc}(u) = \frac{\sin(\pi u)}{\pi u}\)). Combining both slits with [visibility](../resources/glossary.md#visibility) \(V \in [0, 1]\) gives:

\[
I(x) = I_1(x) + I_2(x) + 2V\sqrt{I_1(x)I_2(x)}\cos\bigl(k[r_2(x) - r_1(x)]\bigr)
= 2 A^2 \operatorname{sinc}^2\!\left(\frac{a x}{\lambda L}\right)\Bigl[1 + V\cos\bigl(k[r_2(x) - r_1(x)]\bigr)\Bigr]
\]

For small angles (\(|x| \ll L\)), expanding the square root gives \(r_2(x) - r_1(x) \approx \frac{x d}{L}\), so bright constructive peaks appear whenever \(x d / L = m \lambda\), giving a constant **fringe spacing**:

\[
\Delta x \approx \frac{\lambda L}{d}
\]

- Wider slit separation \(d\) **compresses** fringes closer together.
- Longer wavelength \(\lambda\) or larger screen distance \(L\) **spreads** fringes farther apart.
- Larger slit width \(a\) narrows the outer \(\operatorname{sinc}^2\) diffraction envelope, causing **missing orders** whenever \(\Delta x_{\text{diff}} = \lambda L / a\) coincides with a two-slit peak.

---

## 3. One Particle at a Time & Which-Path Erasure

**Visual intuition first:** Sending particles one by one proves interference is **not** particles bumping into each other mid-flight. Each individual electron or photon still interferes with *itself* and clicks one tiny detector pixel!

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.6 — Single-Particle Buildup: Dots Build a Wave Pattern</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_2_single_particle_buildup.png" aria-label="Animation showing discrete single-particle detector dots accumulating at N=25, N=175, and N=675 until interference fringes emerge">
<source src="../../assets/animations/2_2_single_particle_buildup.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Every particle registers as one localized dot, yet after hundreds of independent runs the arrival density matches \(|\psi_1(x) + \psi_2(x)|^2\).

</figcaption>
</figure>

??? note "Transcript & Manim source (`SingleParticleBuildup`)"
    - **Walkthrough:** Using a seeded distribution drawn from `two_slit_intensity`, `25` hits look scattered, `175` hits hint at stripes, and `675+` hits carve sharp bright and dark interference bands.
    - **Source:** [`animations/lesson_2_2.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_2.py)

What happens if you place a tiny detector at the slits to learn *which slit* each particle used? As distinguishability grows, the interference **visibility** \(V = \frac{I_{\max} - I_{\min}}{I_{\max} + I_{\min}}\) drops from `1` toward `0`:

<figure class="qca-figure" markdown="1">
<div class="qca-figure-bar">
<span class="qca-figure-title">Figure 2.7 — Which-Path Information Destroys Interference (V: 1 → 0)</span>
<span class="qca-figure-tag">Visual Intuition</span>
</div>
<video controls preload="none" poster="../../assets/animations/2_2_which_path_erasure.png" aria-label="Animation smoothly sweeping visibility V from 1.0 down to 0.0 as double-slit fringes melt into the classical I1 + I2 envelope">
<source src="../../assets/animations/2_2_which_path_erasure.mp4" type="video/mp4">
Your browser does not support HTML5 video.
</video>
<figcaption class="qca-figcaption" markdown="1">

Full indistinguishability (`V = 1.00`) produces zero-intensity dark bands; complete which-path knowledge (`V = 0.00`) kills the cross term completely.

</figcaption>
</figure>

??? note "Transcript & Manim source (`WhichPathErasure`)"
    - **Walkthrough:** Sweeping `V` continuously from `1.00` to `0.45` and `0.00` shrinks the oscillatory `cos` cross term until the curve settles identically onto the smooth classical `I_1 + I_2` curve.
    - **Source:** [`animations/lesson_2_2.py`](https://github.com/Kowshik-Sainath/quantum-academy/blob/main/animations/lesson_2_2.py)

---

## 4. Interactive Widget: Double-Slit Fraunhofer Explorer

Adjust wavelength \(\lambda\), slit separation \(d\), slit width \(a\), screen distance \(L\), and which-path visibility \(V\) below. Notice how fringe spacing \(\Delta x \approx \lambda L / d\) reacts immediately and how \(V \to 0\) melts the fringes into the dashed classical curve.

<div data-qca-widget="double-slit"></div>
<noscript>
  <p><em>Interactive Double-Slit Explorer requires JavaScript. Enable JavaScript to adjust λ, d, a, L, and V live.</em></p>
</noscript>

!!! example "Try it"
    Set **Visibility \(V = 1.00\)**, then double **Slit separation \(d\)** from `0.12 mm` to `0.24 mm`. Does fringe spacing \(\Delta x\) double or cut in half? Verify on the readout!

---

## 5. Code & Hands-On Colab Lab

```python
import numpy as np

lam, d, a, L = 550e-9, 0.12e-3, 0.025e-3, 1.2
x = np.linspace(-0.015, 0.015, 1500)
k = 2 * np.pi / lam

r1 = np.sqrt(L**2 + (x + d / 2) ** 2)
r2 = np.sqrt(L**2 + (x - d / 2) ** 2)
env = np.sinc((a * x) / (lam * L)) ** 2
intensity_q = 2.0 * env * (1.0 + np.cos(k * (r2 - r1)))

print(f"Predicted fringe spacing: {(lam * L / d) * 1e3:.2f} mm")
print(f"Central peak intensity:   {np.max(intensity_q):.3f} (vs 2.000 classical)")
```

<div class="colab-link">
  <a href="https://colab.research.google.com/github/Kowshik-Sainath/quantum-academy/blob/main/notebooks/02a_double_slit.ipynb" target="_blank" rel="noopener">
    <img src="../../assets/open-in-colab.svg" alt="Open in Colab">
  </a>
</div>

---

## 6. Quiz & Coding Challenges

### Quiz (Click to Reveal Answers)

??? question "1. Why is `psi_A ~ exp(+ikx), psi_B ~ exp(-ikx)` an inadequate model for real double-slit fringes?"
    It ignores slit separation \(d\), screen distance \(L\), and slit width \(a\), so it cannot reproduce \(\Delta x \approx \lambda L / d\) or the finite-slit diffraction envelope.

??? question "2. If you move the detector screen twice as far away (`L -> 2L`), what happens to the fringe spacing \(\Delta x\)?"
    Since \(\Delta x \approx \lambda L / d\), doubling \(L\) doubles the fringe spacing on the screen.

??? question "3. At a dark fringe (`I = 0`), what happens if you cover one of the two slits?"
    The screen at that previously dark spot actually becomes **brighter**! Closing the second slit removes the cancelling negative amplitude, leaving \(I_1 > 0\).

??? question "4. What physical feature creates the overall `sinc²` decay envelope across wide angles?"
    The finite width \(a\) of each individual slit acts like a single-slit aperture diffracting waves by \(\operatorname{sinc}^2(ax / (\lambda L))\).

??? question "5. When particles are sent through the slits one by one, why do fringes still build up?"
    Each individual particle's quantum wave amplitude propagates through both slits simultaneously and interferes with itself before depositing a single localized dot drawn from \(|\psi_1 + \psi_2|^2\).

### Coding Challenges

1. **Fringe spacing solver:** Given `lam = 632.8e-9` (HeNe laser), `L = 2.0`, and measured fringe spacing `delta_x = 0.008` m, compute slit separation `d` and verify numerically using peak detection on `two_slit_intensity`.
2. **N-slit grating:** Extend the path-length sum to `N = 4` equally spaced slits and verify the coherent peak scales as \(N^2 = 16\) in the far field (`L = 10.0`).

---

## 7. Go Deeper *(Optional)*

- *(Optional)* **[Quantum Country](https://quantum.country/)**: Conceptual exploration of superposition and amplitude interference.
- *(Optional)* **[IBM Quantum Learning](https://learning.quantum.ibm.com)**: Exploring interference inside single-qubit quantum circuits.

---

## Next Lesson

Continue to **[Lesson 2.3: Polarization, Malus's Law & Mach-Zehnder Interferometers](2-3-polarization-and-interferometers.md)**.
