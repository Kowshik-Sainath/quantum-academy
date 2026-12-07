(function () {
  "use strict";

  function initPolarizerLab(el) {
    const P = window.QCAWidgetPhysics;
    if (!P || el.dataset.qcaInit === "1") return;
    el.dataset.qcaInit = "1";

    el.innerHTML = `
      <div class="qca-widget">
        <div class="qca-widget-header">
          <strong>Three-Polarizer Surprise Lab (Malus's Law)</strong>
          <span class="qca-widget-hint">Unpolarized beam enters P1 (50% passes), then optional P2, then P3</span>
        </div>
        <div class="qca-widget-body qca-grid-2">
          <div class="qca-svg-wrap">
            <svg viewBox="0 0 340 165" class="qca-svg" style="max-width:100%;" aria-label="Polarizer chain diagram">
              <line x1="12" y1="80" x2="328" y2="80" stroke="#94a3b8" stroke-width="2" />
              <g transform="translate(70,80)">
                <circle r="34" fill="rgba(245,158,11,0.12)" stroke="#f59e0b" stroke-width="2" />
                <line class="qca-pol-l1" x1="0" y1="-26" x2="0" y2="26" stroke="#f59e0b" stroke-width="3.2" />
                <text y="52" text-anchor="middle" class="qca-label">P1</text>
              </g>
              <g class="qca-pol-g2" transform="translate(170,80)">
                <circle r="34" fill="rgba(56,189,248,0.12)" stroke="#38bdf8" stroke-width="2" />
                <line class="qca-pol-l2" x1="0" y1="-26" x2="0" y2="26" stroke="#38bdf8" stroke-width="3.2" />
                <text y="52" text-anchor="middle" class="qca-label">P2</text>
              </g>
              <g transform="translate(270,80)">
                <circle r="34" fill="rgba(168,85,247,0.12)" stroke="#a855f7" stroke-width="2" />
                <line class="qca-pol-l3" x1="-26" y1="0" x2="26" y2="0" stroke="#a855f7" stroke-width="3.2" />
                <text y="52" text-anchor="middle" class="qca-label">P3</text>
              </g>
            </svg>
          </div>
          <div class="qca-controls">
            <label class="qca-slider-label">
              P1 angle: <strong class="qca-p1-txt">0°</strong>
              <input type="range" min="0" max="180" value="0" class="qca-p1" />
            </label>
            <label style="display:flex; align-items:center; gap:0.5rem; font-size:0.88rem; cursor:pointer;">
              <input type="checkbox" class="qca-p2-on" checked />
              Insert middle polarizer P2
            </label>
            <label class="qca-slider-label">
              P2 angle: <strong class="qca-p2-txt">45°</strong>
              <input type="range" min="0" max="180" value="45" class="qca-p2" />
            </label>
            <label class="qca-slider-label">
              P3 angle: <strong class="qca-p3-txt">90°</strong>
              <input type="range" min="0" max="180" value="90" class="qca-p3" />
            </label>
            <div class="qca-btn-row">
              <button type="button" class="qca-btn qca-pol-preset">0° → 45° → 90° Surprise</button>
            </div>
            <div class="qca-bar-row">
              <span>Output after P3: <strong class="qca-p3-out">12.5%</strong> of unpolarized input</span>
              <div class="qca-bar-bg"><div class="qca-bar-fill qca-p3-fill" style="width:12.5%; background:#38bdf8;"></div></div>
            </div>
          </div>
        </div>
      </div>
    `;

    const p1 = el.querySelector(".qca-p1");
    const p2 = el.querySelector(".qca-p2");
    const p3 = el.querySelector(".qca-p3");
    const p2On = el.querySelector(".qca-p2-on");

    function update() {
      const a1 = Number(p1.value);
      const a2 = Number(p2.value);
      const a3 = Number(p3.value);
      const on = p2On.checked;

      el.querySelector(".qca-p1-txt").textContent = `${a1}°`;
      el.querySelector(".qca-p2-txt").textContent = on ? `${a2}°` : "Removed";
      el.querySelector(".qca-p3-txt").textContent = `${a3}°`;
      p2.disabled = !on;
      el.querySelector(".qca-pol-g2").style.opacity = on ? "1" : "0.18";

      el.querySelector(".qca-pol-l1").setAttribute("transform", `rotate(${a1})`);
      el.querySelector(".qca-pol-l2").setAttribute("transform", `rotate(${a2})`);
      el.querySelector(".qca-pol-l3").setAttribute("transform", `rotate(${a3})`);

      const res = P.threePolarizerIntensities(a1, a2, a3, { middleInserted: on });
      const pct = res.i3 * 100;
      el.querySelector(".qca-p3-out").textContent = `${pct.toFixed(1)}%`;
      el.querySelector(".qca-p3-fill").style.width = `${Math.min(100, pct * 2).toFixed(1)}%`;
    }

    el.querySelector(".qca-pol-preset").addEventListener("click", () => {
      p1.value = "0";
      p2.value = "45";
      p3.value = "90";
      p2On.checked = true;
      update();
    });

    [p1, p2, p3].forEach((s) => s.addEventListener("input", update));
    p2On.addEventListener("change", update);
    update();
  }

  function boot() {
    document.querySelectorAll('[data-qca-widget="polarizer-lab"]').forEach(initPolarizerLab);
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(boot);
  } else {
    document.addEventListener("DOMContentLoaded", boot);
  }
})();
