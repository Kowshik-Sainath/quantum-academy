(function () {
  "use strict";

  function initDoubleSlitExplorer(el) {
    const P = window.QCAWidgetPhysics;
    if (!P || el.dataset.qcaInit === "1") return;
    el.dataset.qcaInit = "1";

    el.innerHTML = `
      <div class="qca-widget">
        <div class="qca-widget-header">
          <strong>Double-Slit Fraunhofer Interference Explorer</strong>
          <span class="qca-widget-hint">Far-field path-length model with finite-slit sinc² envelope</span>
        </div>
        <div class="qca-widget-body qca-grid-2">
          <div class="qca-svg-wrap" style="flex-direction:column; gap:0.5rem; align-items:stretch;">
            <svg viewBox="0 0 360 200" class="qca-svg" style="max-width:100%;" aria-label="Double-slit intensity plot">
              <line x1="28" y1="172" x2="346" y2="172" class="qca-axis" />
              <line x1="28" y1="16" x2="28" y2="172" class="qca-axis" />
              <path class="qca-ds-classical" fill="none" stroke="#f59e0b" stroke-width="1.8" stroke-dasharray="5 4" />
              <path class="qca-ds-quantum" fill="none" stroke="#38bdf8" stroke-width="2.6" />
              <text x="187" y="192" text-anchor="middle" class="qca-label">Screen x (−18 mm to +18 mm)</text>
              <text x="34" y="26" class="qca-label" style="fill:#38bdf8">Quantum I(x)</text>
              <text x="235" y="26" class="qca-label" style="fill:#f59e0b">— Classical I₁+I₂</text>
            </svg>
            <div class="qca-ds-band" style="height:26px; border-radius:4px; border:1px solid var(--md-default-fg-color--lightest);"></div>
          </div>
          <div class="qca-controls">
            <label class="qca-slider-label">
              Wavelength λ: <strong class="qca-ds-lam-txt">550 nm</strong>
              <input type="range" min="400" max="700" value="550" class="qca-ds-lam" />
            </label>
            <label class="qca-slider-label">
              Slit separation d: <strong class="qca-ds-d-txt">0.12 mm</strong>
              <input type="range" min="6" max="30" value="12" class="qca-ds-d" />
            </label>
            <label class="qca-slider-label">
              Slit width a: <strong class="qca-ds-a-txt">0.025 mm</strong>
              <input type="range" min="0" max="80" value="25" class="qca-ds-a" />
            </label>
            <label class="qca-slider-label">
              Screen distance L: <strong class="qca-ds-l-txt">1.2 m</strong>
              <input type="range" min="5" max="25" value="12" class="qca-ds-l" />
            </label>
            <label class="qca-slider-label">
              Which-path visibility V: <strong class="qca-ds-v-txt">1.00</strong>
              <input type="range" min="0" max="100" value="100" class="qca-ds-v" />
            </label>
            <div class="qca-stat"><span class="qca-k">Fringe spacing Δx ≈ λL/d</span><span class="qca-v qca-ds-dx">5.50 mm</span></div>
          </div>
        </div>
      </div>
    `;

    const sLam = el.querySelector(".qca-ds-lam");
    const sD = el.querySelector(".qca-ds-d");
    const sA = el.querySelector(".qca-ds-a");
    const sL = el.querySelector(".qca-ds-l");
    const sV = el.querySelector(".qca-ds-v");

    function update() {
      const lamNm = Number(sLam.value);
      const dMm = Number(sD.value) / 100;
      const aUm = Number(sA.value);
      const lM = Number(sL.value) / 10;
      const vis = Number(sV.value) / 100;

      const lam = lamNm * 1e-9;
      const d = dMm * 1e-3;
      const a = aUm * 1e-6;

      el.querySelector(".qca-ds-lam-txt").textContent = `${lamNm} nm`;
      el.querySelector(".qca-ds-d-txt").textContent = `${dMm.toFixed(2)} mm`;
      el.querySelector(".qca-ds-a-txt").textContent = `${(aUm / 1000).toFixed(3)} mm`;
      el.querySelector(".qca-ds-l-txt").textContent = `${lM.toFixed(1)} m`;
      el.querySelector(".qca-ds-v-txt").textContent = vis.toFixed(2);

      const dxMm = P.fringeSpacing(lam, lM, d) * 1e3;
      el.querySelector(".qca-ds-dx").textContent = `${dxMm.toFixed(2)} mm`;

      const nPts = 200;
      const xMax = 0.018;
      const ptsQ = [];
      const ptsC = [];
      const stops = [];
      for (let i = 0; i <= nPts; i++) {
        const frac = i / nPts;
        const x = -xMax + 2 * xMax * frac;
        const iq = P.twoSlitIntensity(x, lam, d, lM, { slitWidth: a, visibility: vis });
        const ic = P.twoSlitIntensity(x, lam, d, lM, { slitWidth: a, visibility: 0.0 });
        const px = 28 + frac * (346 - 28);
        const pyQ = 172 - (iq / 4.2) * 146;
        const pyC = 172 - (ic / 4.2) * 146;
        ptsQ.push(`${i === 0 ? "M" : "L"}${px.toFixed(1)},${pyQ.toFixed(1)}`);
        ptsC.push(`${i === 0 ? "M" : "L"}${px.toFixed(1)},${pyC.toFixed(1)}`);
        if (i % 5 === 0) {
          const alpha = Math.min(1, iq / 4.0);
          stops.push(`rgba(56, 189, 248, ${alpha.toFixed(2)}) ${(frac * 100).toFixed(1)}%`);
        }
      }
      el.querySelector(".qca-ds-quantum").setAttribute("d", ptsQ.join(" "));
      el.querySelector(".qca-ds-classical").setAttribute("d", ptsC.join(" "));
      el.querySelector(".qca-ds-band").style.background = `linear-gradient(to right, ${stops.join(", ")})`;
    }

    [sLam, sD, sA, sL, sV].forEach((inp) => inp.addEventListener("input", update));
    update();
  }

  function boot() {
    document.querySelectorAll('[data-qca-widget="double-slit"]').forEach(initDoubleSlitExplorer);
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(boot);
  } else {
    document.addEventListener("DOMContentLoaded", boot);
  }
})();
