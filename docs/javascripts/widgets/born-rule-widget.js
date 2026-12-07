(function () {
  "use strict";

  function initBornRuleWidget(el) {
    const M = window.QCAWidgetMath;
    if (!M || el.dataset.qcaInit === "1") return;
    el.dataset.qcaInit = "1";

    el.innerHTML = `
      <div class="qca-widget">
        <div class="qca-widget-header">
          <strong>Born Rule & Shot Simulator</strong>
          <span class="qca-widget-hint">Normalization |α|² + |β|² = 1 is enforced automatically</span>
        </div>
        <div class="qca-widget-body qca-grid-2">
          <div class="qca-controls">
            <label class="qca-slider-label">
              |α| magnitude: <strong class="qca-mag-txt">0.71</strong> (|β| = <span class="qca-magb-txt">0.71</span>)
              <input type="range" min="0" max="100" value="71" class="qca-mag-slider">
            </label>
            <label class="qca-slider-label">
              Phase φ_α: <strong class="qca-pa-txt">0°</strong>
              <input type="range" min="0" max="360" value="0" class="qca-pa-slider">
            </label>
            <label class="qca-slider-label">
              Phase φ_β: <strong class="qca-pb-txt">0°</strong>
              <input type="range" min="0" max="360" value="0" class="qca-pb-slider">
            </label>
            <div class="qca-stat"><span class="qca-k">State |ψ⟩</span><span class="qca-v qca-state-txt"></span></div>
            <div class="qca-btn-row">
              <label>Shots:
                <select class="qca-shots-select">
                  <option value="10">10</option>
                  <option value="100" selected>100</option>
                  <option value="1000">1000</option>
                  <option value="5000">5000</option>
                </select>
              </label>
              <button type="button" class="qca-btn qca-run-shots">Run N shots</button>
            </div>
          </div>
          <div class="qca-bars">
            <div class="qca-bar-row">
              <span>Theory P(0) = <strong class="qca-th0"></strong></span>
              <div class="qca-bar-bg"><div class="qca-bar-fill qca-fill-th0"></div></div>
            </div>
            <div class="qca-bar-row">
              <span>Theory P(1) = <strong class="qca-th1"></strong></span>
              <div class="qca-bar-bg"><div class="qca-bar-fill qca-fill-th1"></div></div>
            </div>
            <hr class="qca-sep">
            <div class="qca-bar-row">
              <span>Simulated 0: <strong class="qca-obs0"></strong></span>
              <div class="qca-bar-bg"><div class="qca-bar-fill qca-fill-obs0"></div></div>
            </div>
            <div class="qca-bar-row">
              <span>Simulated 1: <strong class="qca-obs1"></strong></span>
              <div class="qca-bar-bg"><div class="qca-bar-fill qca-fill-obs1"></div></div>
            </div>
          </div>
        </div>
      </div>
    `;

    const magSlider = el.querySelector(".qca-mag-slider");
    const paSlider = el.querySelector(".qca-pa-slider");
    const pbSlider = el.querySelector(".qca-pb-slider");
    const shotsSelect = el.querySelector(".qca-shots-select");

    function updateTheoryAndRun() {
      const magA = Number(magSlider.value) / 100;
      const magB = Math.sqrt(Math.max(0, 1 - magA * magA));
      const p0 = magA * magA;
      const p1 = magB * magB;

      const pa = Number(paSlider.value);
      const pb = Number(pbSlider.value);

      el.querySelector(".qca-mag-txt").textContent = magA.toFixed(2);
      el.querySelector(".qca-magb-txt").textContent = magB.toFixed(2);
      el.querySelector(".qca-pa-txt").textContent = `${pa}°`;
      el.querySelector(".qca-pb-txt").textContent = `${pb}°`;

      const alpha = M.cFromPolar(magA, (pa * Math.PI) / 180);
      const beta = M.cFromPolar(magB, (pb * Math.PI) / 180);
      el.querySelector(".qca-state-txt").textContent = `(${M.formatComplex(alpha)})|0⟩ + (${M.formatComplex(beta)})|1⟩`;

      el.querySelector(".qca-th0").textContent = `${(p0 * 100).toFixed(1)}%`;
      el.querySelector(".qca-th1").textContent = `${(p1 * 100).toFixed(1)}%`;
      el.querySelector(".qca-fill-th0").style.width = `${(p0 * 100).toFixed(1)}%`;
      el.querySelector(".qca-fill-th1").style.width = `${(p1 * 100).toFixed(1)}%`;

      const shots = Number(shotsSelect.value);
      const sim = M.simulateShots(p0, shots);
      el.querySelector(".qca-obs0").textContent = `${sim.c0}/${shots} (${(sim.p0Obs * 100).toFixed(1)}%)`;
      el.querySelector(".qca-obs1").textContent = `${sim.c1}/${shots} (${(sim.p1Obs * 100).toFixed(1)}%)`;
      el.querySelector(".qca-fill-obs0").style.width = `${(sim.p0Obs * 100).toFixed(1)}%`;
      el.querySelector(".qca-fill-obs1").style.width = `${(sim.p1Obs * 100).toFixed(1)}%`;
    }

    magSlider.addEventListener("input", updateTheoryAndRun);
    paSlider.addEventListener("input", updateTheoryAndRun);
    pbSlider.addEventListener("input", updateTheoryAndRun);
    shotsSelect.addEventListener("change", updateTheoryAndRun);
    el.querySelector(".qca-run-shots").addEventListener("click", updateTheoryAndRun);

    updateTheoryAndRun();
  }

  function boot() {
    document.querySelectorAll('[data-qca-widget="born-rule"]').forEach(initBornRuleWidget);
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(boot);
  } else {
    document.addEventListener("DOMContentLoaded", boot);
  }
})();
