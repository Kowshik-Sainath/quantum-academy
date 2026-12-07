(function () {
  "use strict";

  function initPhaseInterference(el) {
    const M = window.QCAWidgetMath;
    if (!M || el.dataset.qcaInit === "1") return;
    el.dataset.qcaInit = "1";

    const size = 280;
    const half = size / 2;
    const scale = 105;

    el.innerHTML = `
      <div class="qca-widget">
        <div class="qca-widget-header">
          <strong>Phase Interference Explorer</strong>
          <span class="qca-widget-hint">Adjust the phases of two length-0.5 amplitudes</span>
        </div>
        <div class="qca-widget-body qca-grid-2">
          <div class="qca-svg-wrap">
            <svg viewBox="0 0 ${size} ${size}" class="qca-svg" role="img" aria-label="Phase interference vector sum">
              <defs>
                <marker id="qca-int-b" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L6,3 z" fill="#56b4e9"></path></marker>
                <marker id="qca-int-t" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto"><path d="M0,0 L0,6 L6,3 z" fill="#009e73"></path></marker>
                <marker id="qca-int-g" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L0,6 L7,3 z" fill="#e69f00"></path></marker>
              </defs>
              <line x1="0" y1="${half}" x2="${size}" y2="${half}" class="qca-axis"></line>
              <line x1="${half}" y1="0" x2="${half}" y2="${size}" class="qca-axis"></line>
              <circle cx="${half}" cy="${half}" r="${scale}" class="qca-unit-circle"></circle>
              <line class="qca-a1" x1="${half}" y1="${half}" x2="${half}" y2="${half}" marker-end="url(#qca-int-b)"></line>
              <line class="qca-a2" x1="${half}" y1="${half}" x2="${half}" y2="${half}" marker-end="url(#qca-int-t)"></line>
              <line class="qca-asum" x1="${half}" y1="${half}" x2="${half}" y2="${half}" marker-end="url(#qca-int-g)"></line>
            </svg>
          </div>
          <div class="qca-controls">
            <label class="qca-slider-label">
              Phase φ₁: <strong class="qca-p1-txt">0°</strong>
              <input type="range" min="0" max="360" value="0" class="qca-p1-slider">
            </label>
            <label class="qca-slider-label">
              Phase φ₂: <strong class="qca-p2-txt">0°</strong>
              <input type="range" min="0" max="360" value="0" class="qca-p2-slider">
            </label>
            <div class="qca-btn-row">
              <button type="button" class="qca-btn qca-preset-const">Constructive (0°, 0°)</button>
              <button type="button" class="qca-btn qca-preset-dest">Destructive (0°, 180°)</button>
            </div>
            <div class="qca-stat"><span class="qca-k">Resultant Sum a₁ + a₂</span><span class="qca-v qca-sum-txt"></span></div>
            <div class="qca-stat"><span class="qca-k">Probability |a₁ + a₂|²</span><span class="qca-v qca-prob-txt"></span></div>
            <div class="qca-bar-bg"><div class="qca-bar-fill"></div></div>
          </div>
        </div>
      </div>
    `;

    const s1 = el.querySelector(".qca-p1-slider");
    const s2 = el.querySelector(".qca-p2-slider");

    function render() {
      const deg1 = Number(s1.value);
      const deg2 = Number(s2.value);
      el.querySelector(".qca-p1-txt").textContent = `${deg1}°`;
      el.querySelector(".qca-p2-txt").textContent = `${deg2}°`;

      const a1 = M.cFromPolar(0.5, (deg1 * Math.PI) / 180);
      const a2 = M.cFromPolar(0.5, (deg2 * Math.PI) / 180);
      const sum = M.cAdd(a1, a2);
      const prob = M.cModulusSq(sum);

      const p1 = { x: half + a1.re * scale, y: half - a1.im * scale };
      const pSum = { x: half + sum.re * scale, y: half - sum.im * scale };

      const l1 = el.querySelector(".qca-a1");
      l1.setAttribute("x2", p1.x);
      l1.setAttribute("y2", p1.y);

      const l2 = el.querySelector(".qca-a2");
      l2.setAttribute("x1", p1.x);
      l2.setAttribute("y1", p1.y);
      l2.setAttribute("x2", pSum.x);
      l2.setAttribute("y2", pSum.y);

      const lSum = el.querySelector(".qca-asum");
      lSum.setAttribute("x2", pSum.x);
      lSum.setAttribute("y2", pSum.y);

      el.querySelector(".qca-sum-txt").textContent = M.formatComplex(sum);
      el.querySelector(".qca-prob-txt").textContent = `${(prob * 100).toFixed(1)}%`;
      el.querySelector(".qca-bar-fill").style.width = `${Math.min(100, prob * 100).toFixed(1)}%`;
    }

    s1.addEventListener("input", render);
    s2.addEventListener("input", render);
    el.querySelector(".qca-preset-const").addEventListener("click", () => {
      s1.value = 0;
      s2.value = 0;
      render();
    });
    el.querySelector(".qca-preset-dest").addEventListener("click", () => {
      s1.value = 0;
      s2.value = 180;
      render();
    });

    render();
  }

  function boot() {
    document.querySelectorAll('[data-qca-widget="phase-interference"]').forEach(initPhaseInterference);
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(boot);
  } else {
    document.addEventListener("DOMContentLoaded", boot);
  }
})();
