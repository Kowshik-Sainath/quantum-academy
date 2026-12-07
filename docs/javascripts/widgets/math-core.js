(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) {
    module.exports = api;
  }
  if (root) {
    root.QCAWidgetMath = api;
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  function c(re, im = 0) {
    return { re: Number(re), im: Number(im) };
  }

  function cAdd(a, b) {
    return { re: a.re + b.re, im: a.im + b.im };
  }

  function cSub(a, b) {
    return { re: a.re - b.re, im: a.im - b.im };
  }

  function cMul(a, b) {
    return {
      re: a.re * b.re - a.im * b.im,
      im: a.re * b.im + a.im * b.re,
    };
  }

  function cConj(z) {
    return { re: z.re, im: -z.im };
  }

  function cModulusSq(z) {
    return z.re * z.re + z.im * z.im;
  }

  function cModulus(z) {
    return Math.hypot(z.re, z.im);
  }

  function cPhaseRad(z) {
    return Math.atan2(z.im, z.re);
  }

  function cPhaseDeg(z) {
    return (cPhaseRad(z) * 180) / Math.PI;
  }

  function cFromPolar(r, rad) {
    return { re: r * Math.cos(rad), im: r * Math.sin(rad) };
  }

  function formatComplex(z, decimals = 2) {
    const re = Math.abs(z.re) < 1e-9 ? 0 : z.re;
    const im = Math.abs(z.im) < 1e-9 ? 0 : z.im;
    const sign = im >= 0 ? "+" : "-";
    return `${re.toFixed(decimals)} ${sign} ${Math.abs(im).toFixed(decimals)}i`;
  }

  function parseComplex(str) {
    if (typeof str === "number") return c(str, 0);
    if (typeof str !== "string") return c(NaN, NaN);
    const cleaned = str.replace(/\s+/g, "").toLowerCase();
    if (!cleaned) return c(NaN, NaN);
    if (cleaned === "i") return c(0, 1);
    if (cleaned === "-i") return c(0, -1);
    if (!cleaned.includes("i")) {
      const val = Number(cleaned);
      return Number.isFinite(val) ? c(val, 0) : c(NaN, NaN);
    }
    const match = cleaned.match(/^([+-]?(?:\d+\.?\d*|\.\d+))?([+-](?:\d+\.?\d*|\.\d+)?)i$/);
    if (!match) {
      const pure = cleaned.match(/^([+-]?(?:\d+\.?\d*|\.\d+)?)i$/);
      if (!pure) return c(NaN, NaN);
      const coef = pure[1] === "" || pure[1] === "+" ? 1 : pure[1] === "-" ? -1 : Number(pure[1]);
      return c(0, coef);
    }
    const rePart = match[1] ? Number(match[1]) : 0;
    const imStr = match[2];
    const imPart = imStr === "+" ? 1 : imStr === "-" ? -1 : Number(imStr);
    return Number.isFinite(rePart) && Number.isFinite(imPart) ? c(rePart, imPart) : c(NaN, NaN);
  }

  function matApply2(m, vec) {
    return [
      cAdd(cMul(m[0][0], vec[0]), cMul(m[0][1], vec[1])),
      cAdd(cMul(m[1][0], vec[0]), cMul(m[1][1], vec[1])),
    ];
  }

  function matDag2(m) {
    return [
      [cConj(m[0][0]), cConj(m[1][0])],
      [cConj(m[0][1]), cConj(m[1][1])],
    ];
  }

  function matMul2(a, b) {
    return [
      [
        cAdd(cMul(a[0][0], b[0][0]), cMul(a[0][1], b[1][0])),
        cAdd(cMul(a[0][0], b[0][1]), cMul(a[0][1], b[1][1])),
      ],
      [
        cAdd(cMul(a[1][0], b[0][0]), cMul(a[1][1], b[1][0])),
        cAdd(cMul(a[1][0], b[0][1]), cMul(a[1][1], b[1][1])),
      ],
    ];
  }

  function isUnitary2(m, tol = 1e-4) {
    const prod = matMul2(matDag2(m), m);
    return (
      Math.abs(prod[0][0].re - 1) <= tol &&
      Math.abs(prod[0][0].im) <= tol &&
      Math.abs(prod[1][1].re - 1) <= tol &&
      Math.abs(prod[1][1].im) <= tol &&
      Math.abs(prod[0][1].re) <= tol &&
      Math.abs(prod[0][1].im) <= tol &&
      Math.abs(prod[1][0].re) <= tol &&
      Math.abs(prod[1][0].im) <= tol
    );
  }

  function simulateShots(p0, shots, rng = Math.random) {
    let c0 = 0;
    let c1 = 0;
    for (let i = 0; i < shots; i += 1) {
      if (rng() < p0) c0 += 1;
      else c1 += 1;
    }
    return { c0, c1, p0Obs: c0 / shots, p1Obs: c1 / shots };
  }

  return {
    c,
    cAdd,
    cSub,
    cMul,
    cConj,
    cModulusSq,
    cModulus,
    cPhaseRad,
    cPhaseDeg,
    cFromPolar,
    formatComplex,
    parseComplex,
    matApply2,
    matDag2,
    matMul2,
    isUnitary2,
    simulateShots,
  };
});
