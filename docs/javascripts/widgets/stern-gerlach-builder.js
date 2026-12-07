(function () {
  "use strict";

  function initSternGerlachBuilder(el) {
    const P = window.QCAWidgetPhysics;
    if (!P || el.dataset.qcaInit === "1") return;
    el.dataset.qcaInit = "1";

    el.innerHTML = `
      <div class="qca-widget">
        <div class="qca-widget-header">
          <strong>Sequential Stern-Gerlach Filter Builder</strong>
          <span class="qca-widget-hint">Input beam enters Stage 1 in |+Z⟩ (or toggle unpolarized source)</span>
        </div>
        <div class="qca-widget-body" style="display:flex; flex-direction:column; gap:0.85rem;">
          <div class="qca-btn-row" style="flex-wrap:wrap;">
            <button type="button" class="qca-btn qca-sg-pre" data-s1="Z+" data-s2="Z-" data-s3="none">Preset: Z+ → Z− (0%)</button>
            <button type="button" class="qca-btn qca-sg-pre" data-s1="Z+" data-s2="X+" data-s3="Z-">Preset: Z+ → X+ → Z− (25%)</button>
            <button type="button" class="qca-btn qca-sg-pre" data-s1="Z+" data-s2="X+" data-s3="X+">Preset: Z+ → X+ → X+ (50%)</button>
            <label style="display:flex; align-items:center; gap:0.4rem; font-size:0.85rem; margin-left:auto; cursor:pointer;">
              <input type="checkbox" class="qca-sg-unpol" />
              Unpolarized input (× 0.5 at Stage 1)
            </label>
          </div>
          <div class="qca-grid-2" style="grid-template-columns: repeat(3, minmax(0, 1fr));">
            <div class="qca-stat" style="flex-direction:column; align-items:stretch; gap:0.35rem;">
              <span class="qca-k">Stage 1 Filter</span>
              <select class="qca-sg-s1">
                <option value="Z+" selected>Z (+)</option>
                <option value="Z-">Z (−)</option>
                <option value="X+">X (+)</option>
                <option value="X-">X (−)</option>
                <option value="Y+">Y (+)</option>
                <option value="Y-">Y (−)</option>
              </select>
              <span class="qca-v qca-sg-p1">100.0%</span>
            </div>
            <div class="qca-stat" style="flex-direction:column; align-items:stretch; gap:0.35rem;">
              <span class="qca-k">Stage 2 Filter</span>
              <select class="qca-sg-s2">
                <option value="Z+">Z (+)</option>
                <option value="Z-">Z (−)</option>
                <option value="X+" selected>X (+)</option>
                <option value="X-">X (−)</option>
                <option value="Y+">Y (+)</option>
                <option value="Y-">Y (−)</option>
              </select>
              <span class="qca-v qca-sg-p2">50.0%</span>
            </div>
            <div class="qca-stat" style="flex-direction:column; align-items:stretch; gap:0.35rem;">
              <span class="qca-k">Stage 3 Filter</span>
              <select class="qca-sg-s3">
                <option value="none">Bypass</option>
                <option value="Z+">Z (+)</option>
                <option value="Z-" selected>Z (−)</option>
                <option value="X+">X (+)</option>
                <option value="X-">X (−)</option>
                <option value="Y+">Y (+)</option>
                <option value="Y-">Y (−)</option>
              </select>
              <span class="qca-v qca-sg-p3">50.0%</span>
            </div>
          </div>
          <div class="qca-bar-row">
            <span>Total survival probability: <strong class="qca-sg-total">25.0%</strong></span>
            <div class="qca-bar-bg"><div class="qca-bar-fill qca-sg-fill" style="width:25%; background:#14b8a6;"></div></div>
          </div>
        </div>
      </div>
    `;

    const s1 = el.querySelector(".qca-sg-s1");
    const s2 = el.querySelector(".qca-sg-s2");
    const s3 = el.querySelector(".qca-sg-s3");
    const unpol = el.querySelector(".qca-sg-unpol");

    function parseOpt(val) {
      return [val[0], val[1]];
    }

    function update() {
      const stages = [parseOpt(s1.value), parseOpt(s2.value)];
      if (s3.value !== "none") stages.push(parseOpt(s3.value));

      const res = P.sternGerlachSequential(stages);
      const factor = unpol.checked ? 0.5 : 1.0;

      const p1Disp = res.stages[0].prob * factor * 100;
      el.querySelector(".qca-sg-p1").textContent = `Pass: ${p1Disp.toFixed(1)}%`;
      el.querySelector(".qca-sg-p2").textContent = `Pass: ${(res.stages[1].prob * 100).toFixed(1)}%`;
      el.querySelector(".qca-sg-p3").textContent =
        s3.value === "none" ? "Bypassed (100%)" : `Pass: ${(res.stages[2].prob * 100).toFixed(1)}%`;

      const tot = res.finalProb * factor * 100;
      el.querySelector(".qca-sg-total").textContent = `${tot.toFixed(1)}%`;
      el.querySelector(".qca-sg-fill").style.width = `${tot.toFixed(1)}%`;
    }

    el.querySelectorAll(".qca-sg-pre").forEach((btn) => {
      btn.addEventListener("click", () => {
        s1.value = btn.dataset.s1;
        s2.value = btn.dataset.s2;
        s3.value = btn.dataset.s3;
        update();
      });
    });

    [s1, s2, s3].forEach((sel) => sel.addEventListener("change", update));
    unpol.addEventListener("change", update);
    update();
  }

  function boot() {
    document.querySelectorAll('[data-qca-widget="stern-gerlach"]').forEach(initSternGerlachBuilder);
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(boot);
  } else {
    document.addEventListener("DOMContentLoaded", boot);
  }
})();
