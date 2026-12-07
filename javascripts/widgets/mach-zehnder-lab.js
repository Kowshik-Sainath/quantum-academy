(function () {
  "use strict";

  function initMachZehnderLab(el) {
    const P = window.QCAWidgetPhysics;
    if (!P || el.dataset.qcaInit === "1") return;
    el.dataset.qcaInit = "1";

    el.innerHTML = `
      <div class="qca-widget">
        <div class="qca-widget-header">
          <strong>Mach-Zehnder Interferometer Lab (H · P(φ) · H)</strong>
          <span class="qca-widget-hint">Toggle the lower-arm block to see which-path knowledge destroy interference</span>
        </div>
        <div class="qca-widget-body qca-grid-2">
          <div class="qca-svg-wrap">
            <svg viewBox="0 0 340 190" class="qca-svg" style="max-width:100%;" aria-label="Mach-Zehnder optical bench">
              <line x1="16" y1="138" x2="88" y2="138" stroke="#f59e0b" stroke-width="2.8" />
              <line x1="88" y1="138" x2="88" y2="50" stroke="#f59e0b" stroke-width="2.5" />
              <line x1="88" y1="50" x2="225" y2="50" stroke="#f59e0b" stroke-width="2.5" />
              <line x1="88" y1="138" x2="225" y2="138" class="qca-mz-lo1" stroke="#14b8a6" stroke-width="2.5" />
              <line x1="225" y1="138" x2="225" y2="50" class="qca-mz-lo2" stroke="#14b8a6" stroke-width="2.5" />
              <line x1="225" y1="50" x2="310" y2="50" stroke="#38bdf8" stroke-width="2.8" />
              <line x1="225" y1="50" x2="225" y2="14" stroke="#a855f7" stroke-width="2.8" />
              <!-- Mirrors & Beam splitters -->
              <line x1="74" y1="152" x2="102" y2="124" stroke="#38bdf8" stroke-width="4" />
              <line x1="211" y1="64" x2="239" y2="36" stroke="#38bdf8" stroke-width="4" />
              <line x1="74" y1="64" x2="102" y2="36" stroke="#94a3b8" stroke-width="4" />
              <line x1="211" y1="152" x2="239" y2="124" stroke="#94a3b8" stroke-width="4" />
              <!-- Phase & blocker -->
              <rect x="136" y="124" width="38" height="28" rx="4" fill="rgba(168,85,247,0.22)" stroke="#a855f7" stroke-width="1.8" />
              <text x="155" y="142" text-anchor="middle" class="qca-label" style="fill:#a855f7">φ</text>
              <rect class="qca-mz-blocker" x="184" y="122" width="16" height="32" rx="2" fill="#ef4444" opacity="0" />
              <text x="18" y="128" class="qca-label">|0⟩ in</text>
              <text x="64" y="170" class="qca-label">BS1 (H)</text>
              <text x="242" y="42" class="qca-label">BS2 (H)</text>
              <text x="314" y="54" class="qca-label" style="fill:#38bdf8">D0</text>
              <text x="234" y="18" class="qca-label" style="fill:#a855f7">D1</text>
            </svg>
          </div>
          <div class="qca-controls">
            <label class="qca-slider-label">
              Phase shift φ: <strong class="qca-mz-phi-txt">0° (0.00 rad)</strong>
              <input type="range" min="0" max="360" value="0" class="qca-mz-phi" />
            </label>
            <label style="display:flex; align-items:center; gap:0.5rem; font-size:0.88rem; cursor:pointer;">
              <input type="checkbox" class="qca-mz-block" />
              Block lower arm (which-path detector)
            </label>
            <div class="qca-btn-row">
              <button type="button" class="qca-btn qca-mz-pre" data-deg="0">φ = 0°</button>
              <button type="button" class="qca-btn qca-mz-pre" data-deg="90">φ = 90°</button>
              <button type="button" class="qca-btn qca-mz-pre" data-deg="180">φ = 180° (π)</button>
            </div>
            <div class="qca-bar-row">
              <span>Detector D0: <strong class="qca-mz-d0">100.0%</strong></span>
              <div class="qca-bar-bg"><div class="qca-bar-fill qca-mz-f0" style="width:100%; background:#38bdf8;"></div></div>
            </div>
            <div class="qca-bar-row">
              <span>Detector D1: <strong class="qca-mz-d1">0.0%</strong></span>
              <div class="qca-bar-bg"><div class="qca-bar-fill qca-mz-f1" style="width:0%; background:#a855f7;"></div></div>
            </div>
            <div class="qca-bar-row">
              <span>Absorbed in arm: <strong class="qca-mz-abs">0.0%</strong></span>
              <div class="qca-bar-bg"><div class="qca-bar-fill qca-mz-fab" style="width:0%; background:#ef4444;"></div></div>
            </div>
          </div>
        </div>
      </div>
    `;

    const phiSlider = el.querySelector(".qca-mz-phi");
    const blockChk = el.querySelector(".qca-mz-block");

    function update() {
      const deg = Number(phiSlider.value);
      const rad = (deg * Math.PI) / 180;
      const blocked = blockChk.checked;

      el.querySelector(".qca-mz-phi-txt").textContent = `${deg}° (${rad.toFixed(2)} rad)`;
      el.querySelector(".qca-mz-blocker").setAttribute("opacity", blocked ? "0.95" : "0");
      el.querySelector(".qca-mz-lo2").setAttribute("stroke-dasharray", blocked ? "4 4" : "");
      el.querySelector(".qca-mz-lo2").setAttribute("opacity", blocked ? "0.35" : "1");

      const probs = P.machZehnderProbabilities(rad, blocked);
      el.querySelector(".qca-mz-d0").textContent = `${(probs.D0 * 100).toFixed(1)}%`;
      el.querySelector(".qca-mz-d1").textContent = `${(probs.D1 * 100).toFixed(1)}%`;
      el.querySelector(".qca-mz-abs").textContent = `${(probs.absorbed * 100).toFixed(1)}%`;
      el.querySelector(".qca-mz-f0").style.width = `${(probs.D0 * 100).toFixed(1)}%`;
      el.querySelector(".qca-mz-f1").style.width = `${(probs.D1 * 100).toFixed(1)}%`;
      el.querySelector(".qca-mz-fab").style.width = `${(probs.absorbed * 100).toFixed(1)}%`;
    }

    el.querySelectorAll(".qca-mz-pre").forEach((btn) => {
      btn.addEventListener("click", () => {
        phiSlider.value = btn.dataset.deg;
        update();
      });
    });
    phiSlider.addEventListener("input", update);
    blockChk.addEventListener("change", update);
    update();
  }

  function boot() {
    document.querySelectorAll('[data-qca-widget="mach-zehnder"]').forEach(initMachZehnderLab);
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(boot);
  } else {
    document.addEventListener("DOMContentLoaded", boot);
  }
})();
