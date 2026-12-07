(function () {
  "use strict";

  function initUncertaintyTunnellingLab(el) {
    const P = window.QCAWidgetPhysics;
    if (!P || el.dataset.qcaInit === "1") return;
    el.dataset.qcaInit = "1";

    el.innerHTML = `
      <div class="qca-widget">
        <div class="qca-widget-header">
          <strong>Fourier Uncertainty & Quantum Tunnelling Explorer</strong>
          <span class="qca-widget-hint">Wave-packet position-momentum tradeoff & 1-D rectangular barrier transmission</span>
        </div>
        <div class="qca-widget-body qca-grid-2">
          <div>
            <div style="font-weight:600; font-size:0.9rem; margin-bottom:0.4rem;">1. Wave-Packet Uncertainty (Δx · Δp = 0.50 ħ)</div>
            <svg viewBox="0 0 320 135" class="qca-svg" style="max-width:100%;" aria-label="Position vs momentum Gaussian distributions">
              <line x1="16" y1="112" x2="150" y2="112" class="qca-axis" />
              <line x1="170" y1="112" x2="304" y2="112" class="qca-axis" />
              <path class="qca-ut-psix" fill="none" stroke="#38bdf8" stroke-width="2.4" />
              <path class="qca-ut-phik" fill="none" stroke="#f59e0b" stroke-width="2.4" />
              <text x="83" y="128" text-anchor="middle" class="qca-label" style="fill:#38bdf8">|ψ(x)|² (Position)</text>
              <text x="237" y="128" text-anchor="middle" class="qca-label" style="fill:#f59e0b">|φ(k)|² (Momentum)</text>
            </svg>
            <label class="qca-slider-label" style="margin-top:0.5rem;">
              Position spread σ_x: <strong class="qca-ut-sx-txt">1.00</strong> (σ_k = <span class="qca-ut-sk-txt">0.50</span>)
              <input type="range" min="30" max="200" value="100" class="qca-ut-sx" />
            </label>
          </div>
          <div>
            <div style="font-weight:600; font-size:0.9rem; margin-bottom:0.4rem;">2. Rectangular Barrier Tunnelling (Electron)</div>
            <svg viewBox="0 0 320 135" class="qca-svg" style="max-width:100%;" aria-label="Barrier tunnelling amplitude">
              <line x1="14" y1="70" x2="306" y2="70" class="qca-axis" />
              <rect class="qca-ut-box" x="115" y="20" width="40" height="96" fill="rgba(245,158,11,0.2)" stroke="#f59e0b" stroke-width="1.5" />
              <path class="qca-ut-wave" fill="none" stroke="#14b8a6" stroke-width="2.3" />
              <text x="160" y="128" text-anchor="middle" class="qca-label">Incident → Evanescent e^(-κx) → Transmitted</text>
            </svg>
            <label class="qca-slider-label" style="margin-top:0.4rem;">
              Energy E: <strong class="qca-ut-e-txt">1.8 eV</strong> (V₀ = <strong class="qca-ut-v-txt">3.0 eV</strong>)
              <input type="range" min="5" max="29" value="18" class="qca-ut-e" />
            </label>
            <label class="qca-slider-label">
              Barrier width a: <strong class="qca-ut-a-txt">0.25 nm</strong>
              <input type="range" min="5" max="80" value="25" class="qca-ut-a" />
            </label>
            <div class="qca-stat"><span class="qca-k">Transmission T</span><span class="qca-v qca-ut-t-txt">15.1%</span></div>
          </div>
        </div>
      </div>
    `;

    const sSx = el.querySelector(".qca-ut-sx");
    const sE = el.querySelector(".qca-ut-e");
    const sA = el.querySelector(".qca-ut-a");

    function update() {
      const sx = Number(sSx.value) / 100;
      const w = P.gaussianWavepacketWidths(sx);
      el.querySelector(".qca-ut-sx-txt").textContent = sx.toFixed(2);
      el.querySelector(".qca-ut-sk-txt").textContent = w.sigmaK.toFixed(2);

      const xPts = [];
      const kPts = [];
      const invNormX = 1 / Math.sqrt(2 * Math.PI * sx * sx);
      const invNormK = 1 / Math.sqrt(2 * Math.PI * w.sigmaK * w.sigmaK);
      for (let i = 0; i <= 80; i++) {
        const u = -3.6 + (7.2 * i) / 80;
        const px = 16 + (i / 80) * 134;
        const valX = Math.min(1.3, invNormX * Math.exp(-(u * u) / (2 * sx * sx)));
        const pyX = 112 - valX * 68;
        xPts.push(`${i === 0 ? "M" : "L"}${px.toFixed(1)},${pyX.toFixed(1)}`);

        const k = -3.6 + (7.2 * i) / 80;
        const pk = 170 + (i / 80) * 134;
        const valK = Math.min(1.3, invNormK * Math.exp(-(k * k) / (2 * w.sigmaK * w.sigmaK)));
        const pyK = 112 - valK * 68;
        kPts.push(`${i === 0 ? "M" : "L"}${pk.toFixed(1)},${pyK.toFixed(1)}`);
      }
      el.querySelector(".qca-ut-psix").setAttribute("d", xPts.join(" "));
      el.querySelector(".qca-ut-phik").setAttribute("d", kPts.join(" "));

      // Tunnelling
      const eEv = Number(sE.value) / 10;
      const v0Ev = 3.0;
      const aNm = Number(sA.value) / 100;
      const T = P.rectangularBarrierTransmission(eEv, v0Ev, aNm);
      el.querySelector(".qca-ut-e-txt").textContent = `${eEv.toFixed(1)} eV`;
      el.querySelector(".qca-ut-a-txt").textContent = `${aNm.toFixed(2)} nm`;
      el.querySelector(".qca-ut-t-txt").textContent = T >= 0.001 ? `${(T * 100).toFixed(2)}%` : `${(T * 100).toExponential(2)}%`;

      const boxW = 14 + (aNm / 0.8) * 72;
      const boxStart = 115;
      const boxEnd = boxStart + boxW;
      el.querySelector(".qca-ut-box").setAttribute("width", boxW.toFixed(1));

      const kappaVis = 5.12 * Math.sqrt(Math.max(0.05, v0Ev - eEv));
      const tAmp = Math.sqrt(T);
      const wPts = [];
      for (let i = 0; i <= 120; i++) {
        const px = 14 + (i / 120) * 292;
        let yVal = 0;
        if (px < boxStart) {
          yVal = 36 * Math.cos((px - boxStart) * 0.22);
        } else if (px <= boxEnd) {
          const fracNm = ((px - boxStart) / boxW) * aNm;
          yVal = 36 * Math.exp(-kappaVis * fracNm);
        } else {
          yVal = 36 * tAmp * Math.cos((px - boxEnd) * 0.22);
        }
        wPts.push(`${i === 0 ? "M" : "L"}${px.toFixed(1)},${(70 - yVal).toFixed(1)}`);
      }
      el.querySelector(".qca-ut-wave").setAttribute("d", wPts.join(" "));
    }

    [sSx, sE, sA].forEach((inp) => inp.addEventListener("input", update));
    update();
  }

  function boot() {
    document.querySelectorAll('[data-qca-widget="uncertainty-tunnelling"]').forEach(initUncertaintyTunnellingLab);
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(boot);
  } else {
    document.addEventListener("DOMContentLoaded", boot);
  }
})();
