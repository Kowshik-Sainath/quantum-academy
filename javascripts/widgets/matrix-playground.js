(function () {
  "use strict";

  const PRESETS = {
    H: ["0.7071", "0.7071", "0.7071", "-0.7071"],
    X: ["0", "1", "1", "0"],
    Z: ["1", "0", "0", "-1"],
    S: ["1", "0", "0", "i"],
    R45: ["0.7071", "-0.7071", "0.7071", "0.7071"],
    BAD: ["1.3", "0.5", "0", "0.6"],
  };

  function initMatrixPlayground(el) {
    const M = window.QCAWidgetMath;
    if (!M || el.dataset.qcaInit === "1") return;
    el.dataset.qcaInit = "1";

    const size = 280;
    const half = size / 2;
    const scale = 68;

    el.innerHTML = `
      <div class="qca-widget">
        <div class="qca-widget-header">
          <strong>2×2 Matrix & Unitarity Playground</strong>
          <span class="qca-unitary-badge"></span>
        </div>
        <div class="qca-widget-body qca-grid-2">
          <div class="qca-svg-wrap">
            <svg viewBox="0 0 ${size} ${size}" class="qca-svg" role="img" aria-label="2x2 matrix grid and unit circle transform">
              <g class="qca-transformed-grid"></g>
              <line x1="0" y1="${half}" x2="${size}" y2="${half}" class="qca-axis"></line>
              <line x1="${half}" y1="0" x2="${half}" y2="${size}" class="qca-axis"></line>
              <circle cx="${half}" cy="${half}" r="${scale}" class="qca-unit-circle"></circle>
              <polygon class="qca-transformed-circle" fill="none" stroke-width="2.5"></polygon>
              <line class="qca-e0" x1="${half}" y1="${half}" x2="${half}" y2="${half}" stroke="#56b4e9" stroke-width="3"></line>
              <line class="qca-e1" x1="${half}" y1="${half}" x2="${half}" y2="${half}" stroke="#009e73" stroke-width="3"></line>
            </svg>
          </div>
          <div class="qca-controls">
            <div class="qca-mat-grid">
              <input type="text" class="qca-m00" value="0.7071" aria-label="row 0 col 0">
              <input type="text" class="qca-m01" value="0.7071" aria-label="row 0 col 1">
              <input type="text" class="qca-m10" value="0.7071" aria-label="row 1 col 0">
              <input type="text" class="qca-m11" value="-0.7071" aria-label="row 1 col 1">
            </div>
            <div class="qca-btn-row">
              <button type="button" class="qca-btn" data-preset="H">H</button>
              <button type="button" class="qca-btn" data-preset="X">X</button>
              <button type="button" class="qca-btn" data-preset="Z">Z</button>
              <button type="button" class="qca-btn" data-preset="S">S (complex)</button>
              <button type="button" class="qca-btn" data-preset="R45">Rot 45°</button>
              <button type="button" class="qca-btn" data-preset="BAD">Non-unitary</button>
            </div>
            <p class="qca-note">Note: the 2-D grid plots the real part of each transformed basis vector; the unitarity check evaluates full complex <code>U†U = I</code>.</p>
          </div>
        </div>
      </div>
    `;

    const inputs = [
      el.querySelector(".qca-m00"),
      el.querySelector(".qca-m01"),
      el.querySelector(".qca-m10"),
      el.querySelector(".qca-m11"),
    ];

    function render() {
      const vals = inputs.map((inp) => M.parseComplex(inp.value));
      const valid = vals.every((v) => Number.isFinite(v.re) && Number.isFinite(v.im));
      const badge = el.querySelector(".qca-unitary-badge");

      if (!valid) {
        badge.textContent = "Invalid number";
        badge.className = "qca-unitary-badge qca-badge-no";
        return;
      }

      const mat = [
        [vals[0], vals[1]],
        [vals[2], vals[3]],
      ];
      const unitary = M.isUnitary2(mat, 1e-3);
      badge.textContent = unitary ? "Unitary? YES (U†U = I)" : "Unitary? NO";
      badge.className = `qca-unitary-badge ${unitary ? "qca-badge-yes" : "qca-badge-no"}`;

      const toRealPt = (x, y) => {
        const out = M.matApply2(mat, [M.c(x, 0), M.c(y, 0)]);
        return `${(half + out[0].re * scale).toFixed(1)},${(half - out[1].re * scale).toFixed(1)}`;
      };

      const gridG = el.querySelector(".qca-transformed-grid");
      let lines = "";
      for (let g = -2; g <= 2; g += 1) {
        lines += `<polyline points="${toRealPt(-2, g)} ${toRealPt(2, g)}" class="qca-tgrid"></polyline>`;
        lines += `<polyline points="${toRealPt(g, -2)} ${toRealPt(g, 2)}" class="qca-tgrid"></polyline>`;
      }
      gridG.innerHTML = lines;

      const pts = [];
      for (let k = 0; k < 64; k += 1) {
        const ang = (k / 64) * 2 * Math.PI;
        pts.push(toRealPt(Math.cos(ang), Math.sin(ang)));
      }
      const poly = el.querySelector(".qca-transformed-circle");
      poly.setAttribute("points", pts.join(" "));
      poly.setAttribute("stroke", unitary ? "#009e73" : "#d55e00");

      const e0 = M.matApply2(mat, [M.c(1, 0), M.c(0, 0)]);
      const e1 = M.matApply2(mat, [M.c(0, 0), M.c(1, 0)]);
      el.querySelector(".qca-e0").setAttribute("x2", half + e0[0].re * scale);
      el.querySelector(".qca-e0").setAttribute("y2", half - e0[1].re * scale);
      el.querySelector(".qca-e1").setAttribute("x2", half + e1[0].re * scale);
      el.querySelector(".qca-e1").setAttribute("y2", half - e1[1].re * scale);
    }

    inputs.forEach((inp) => inp.addEventListener("input", render));
    el.querySelectorAll("[data-preset]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const p = PRESETS[btn.dataset.preset];
        inputs.forEach((inp, idx) => {
          inp.value = p[idx];
        });
        render();
      });
    });

    render();
  }

  function boot() {
    document.querySelectorAll('[data-qca-widget="matrix-playground"]').forEach(initMatrixPlayground);
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(boot);
  } else {
    document.addEventListener("DOMContentLoaded", boot);
  }
})();
