(function () {
  "use strict";

  function initComplexExplorer(el) {
    const M = window.QCAWidgetMath;
    if (!M || el.dataset.qcaInit === "1") return;
    el.dataset.qcaInit = "1";

    let z = M.c(1.5, 1.0);
    const size = 320;
    const half = size / 2;
    const scale = 52; // pixels per unit (range -3..3)

    el.innerHTML = `
      <div class="qca-widget">
        <div class="qca-widget-header">
          <strong>Interactive Complex Plane Explorer</strong>
          <span class="qca-widget-hint">Drag the gold handle z on the plane</span>
        </div>
        <div class="qca-widget-body qca-grid-2">
          <div class="qca-svg-wrap">
            <svg viewBox="0 0 ${size} ${size}" class="qca-svg" role="img" aria-label="Interactive complex plane">
              <defs>
                <marker id="qca-arrow-gold" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
                  <path d="M0,0 L0,6 L7,3 z" fill="#e69f00"></path>
                </marker>
                <marker id="qca-arrow-red" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto">
                  <path d="M0,0 L0,6 L6,3 z" fill="#d55e00"></path>
                </marker>
                <marker id="qca-arrow-purple" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto">
                  <path d="M0,0 L0,6 L6,3 z" fill="#cc79a7"></path>
                </marker>
              </defs>
              <g class="qca-grid-lines"></g>
              <line x1="0" y1="${half}" x2="${size}" y2="${half}" class="qca-axis"></line>
              <line x1="${half}" y1="0" x2="${half}" y2="${size}" class="qca-axis"></line>
              <circle cx="${half}" cy="${half}" r="${scale}" class="qca-unit-circle"></circle>
              <line class="qca-vec-conj" x1="${half}" y1="${half}" x2="${half}" y2="${half}" marker-end="url(#qca-arrow-red)"></line>
              <line class="qca-vec-sq" x1="${half}" y1="${half}" x2="${half}" y2="${half}" marker-end="url(#qca-arrow-purple)"></line>
              <line class="qca-vec-z" x1="${half}" y1="${half}" x2="${half}" y2="${half}" marker-end="url(#qca-arrow-gold)"></line>
              <circle class="qca-handle" cx="${half}" cy="${half}" r="9"></circle>
            </svg>
          </div>
          <div class="qca-readouts">
            <div class="qca-stat"><span class="qca-k">z = a + bi</span><span class="qca-v qca-val-z"></span></div>
            <div class="qca-stat"><span class="qca-k">Modulus |z|</span><span class="qca-v qca-val-mod"></span></div>
            <div class="qca-stat"><span class="qca-k">Angle θ</span><span class="qca-v qca-val-ang"></span></div>
            <div class="qca-stat"><span class="qca-k" style="color:#d55e00;">Conjugate z̄</span><span class="qca-v qca-val-conj"></span></div>
            <div class="qca-stat"><span class="qca-k" style="color:#cc79a7;">Squared z²</span><span class="qca-v qca-val-sq"></span></div>
            <div class="qca-stat"><span class="qca-k">|z|² = z · z̄</span><span class="qca-v qca-val-modsq"></span></div>
            <button type="button" class="qca-btn qca-reset">Reset z = 1.5 + 1.0i</button>
          </div>
        </div>
      </div>
    `;

    const svg = el.querySelector("svg");
    const gridG = el.querySelector(".qca-grid-lines");
    for (let i = -3; i <= 3; i += 1) {
      if (i === 0) continue;
      const p = half + i * scale;
      gridG.innerHTML += `<line x1="0" y1="${p}" x2="${size}" y2="${p}" class="qca-grid"></line>`;
      gridG.innerHTML += `<line x1="${p}" y1="0" x2="${p}" y2="${size}" class="qca-grid"></line>`;
    }

    const toPx = (cval) => ({
      x: half + cval.re * scale,
      y: half - cval.im * scale,
    });

    const vecZ = el.querySelector(".qca-vec-z");
    const vecConj = el.querySelector(".qca-vec-conj");
    const vecSq = el.querySelector(".qca-vec-sq");
    const handle = el.querySelector(".qca-handle");

    function render() {
      const zBar = M.cConj(z);
      const zSq = M.cMul(z, z);
      const pZ = toPx(z);
      const pC = toPx(zBar);
      const pS = toPx(zSq);

      vecZ.setAttribute("x2", pZ.x);
      vecZ.setAttribute("y2", pZ.y);
      handle.setAttribute("cx", pZ.x);
      handle.setAttribute("cy", pZ.y);

      vecConj.setAttribute("x2", pC.x);
      vecConj.setAttribute("y2", pC.y);

      vecSq.setAttribute("x2", Math.max(10, Math.min(size - 10, pS.x)));
      vecSq.setAttribute("y2", Math.max(10, Math.min(size - 10, pS.y)));

      el.querySelector(".qca-val-z").textContent = M.formatComplex(z);
      el.querySelector(".qca-val-mod").textContent = M.cModulus(z).toFixed(3);
      el.querySelector(".qca-val-ang").textContent = `${M.cPhaseDeg(z).toFixed(1)}°`;
      el.querySelector(".qca-val-conj").textContent = M.formatComplex(zBar);
      el.querySelector(".qca-val-sq").textContent = M.formatComplex(zSq);
      el.querySelector(".qca-val-modsq").textContent = M.cModulusSq(z).toFixed(3);
    }

    let dragging = false;
    function updateFromPointer(evt) {
      const rect = svg.getBoundingClientRect();
      const px = ((evt.clientX - rect.left) / rect.width) * size;
      const py = ((evt.clientY - rect.top) / rect.height) * size;
      const re = Math.max(-2.8, Math.min(2.8, (px - half) / scale));
      const im = Math.max(-2.8, Math.min(2.8, (half - py) / scale));
      z = M.c(Math.round(re * 20) / 20, Math.round(im * 20) / 20);
      render();
    }

    svg.addEventListener("pointerdown", (e) => {
      dragging = true;
      svg.setPointerCapture(e.pointerId);
      updateFromPointer(e);
    });
    svg.addEventListener("pointermove", (e) => {
      if (dragging) updateFromPointer(e);
    });
    svg.addEventListener("pointerup", () => {
      dragging = false;
    });
    el.querySelector(".qca-reset").addEventListener("click", () => {
      z = M.c(1.5, 1.0);
      render();
    });

    render();
  }

  function boot() {
    document.querySelectorAll('[data-qca-widget="complex-plane"]').forEach(initComplexExplorer);
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(boot);
  } else {
    document.addEventListener("DOMContentLoaded", boot);
  }
})();
