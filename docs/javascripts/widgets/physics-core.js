(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) {
    module.exports = api;
  }
  if (root) {
    root.QCAWidgetPhysics = api;
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  const ELECTRON_MASS_SI = 9.1093837015e-31;
  const HBAR_SI = 1.054571817e-34;
  const EV_TO_JOULE = 1.602176634e-19;

  function sincNormalized(u) {
    if (Math.abs(u) < 1e-12) return 1.0;
    const pu = Math.PI * u;
    return Math.sin(pu) / pu;
  }

  function fringeSpacing(wavelength, screenDistance, slitSeparation) {
    if (wavelength <= 0 || screenDistance <= 0 || slitSeparation <= 0) {
      throw new Error("wavelength, screenDistance, and slitSeparation must be positive.");
    }
    return (wavelength * screenDistance) / slitSeparation;
  }

  function singleSlitEnvelope(x, wavelength, slitWidth, screenDistance) {
    if (slitWidth <= 0) return 1.0;
    const u = (slitWidth * x) / (wavelength * screenDistance);
    const s = sincNormalized(u);
    return s * s;
  }

  function twoSlitIntensity(x, wavelength, slitSeparation, screenDistance, opts = {}) {
    const slitWidth = opts.slitWidth ?? 0.0;
    const visibility = opts.visibility ?? 1.0;
    const phaseOffset = opts.phaseOffset ?? 0.0;
    const amp = opts.perSlitAmplitude ?? 1.0;
    if (visibility < 0 || visibility > 1) {
      throw new Error("visibility must be in [0, 1].");
    }

    const k = (2 * Math.PI) / wavelength;
    const r1 = Math.hypot(screenDistance, x + 0.5 * slitSeparation);
    const r2 = Math.hypot(screenDistance, x - 0.5 * slitSeparation);
    const env = singleSlitEnvelope(x, wavelength, slitWidth, screenDistance);
    const a2 = amp * amp * env;
    const delta = k * (r2 - r1) + phaseOffset;
    return 2 * a2 * (1 + visibility * Math.cos(delta));
  }

  function malusLaw(angleRad, initialIntensity = 1.0) {
    const c = Math.cos(angleRad);
    return initialIntensity * c * c;
  }

  function threePolarizerIntensities(theta1Deg, theta2Deg, theta3Deg, opts = {}) {
    const unpolarizedInput = opts.unpolarizedInput ?? 1.0;
    const middleInserted = opts.middleInserted ?? true;
    const i1 = 0.5 * unpolarizedInput;
    const t1 = (theta1Deg * Math.PI) / 180;
    const t2 = (theta2Deg * Math.PI) / 180;
    const t3 = (theta3Deg * Math.PI) / 180;
    if (!middleInserted) {
      const i3 = malusLaw(t3 - t1, i1);
      return { i1, i2: i1, i3 };
    }
    const i2 = malusLaw(t2 - t1, i1);
    const i3 = malusLaw(t3 - t2, i2);
    return { i1, i2, i3 };
  }

  function machZehnderProbabilities(phiRad, armBlocked = false) {
    if (armBlocked) {
      return { D0: 0.25, D1: 0.25, absorbed: 0.5 };
    }
    const c = Math.cos(phiRad / 2);
    const s = Math.sin(phiRad / 2);
    return { D0: c * c, D1: s * s, absorbed: 0.0 };
  }

  function cMul(a, b) {
    return { re: a.re * b.re - a.im * b.im, im: a.re * b.im + a.im * b.re };
  }

  function cInnerSq(ket, state) {
    // |<ket|state>|^2
    const t0 = {
      re: ket[0].re * state[0].re + ket[0].im * state[0].im,
      im: ket[0].re * state[0].im - ket[0].im * state[0].re,
    };
    const t1 = {
      re: ket[1].re * state[1].re + ket[1].im * state[1].im,
      im: ket[1].re * state[1].im - ket[1].im * state[1].re,
    };
    const re = t0.re + t1.re;
    const im = t0.im + t1.im;
    return re * re + im * im;
  }

  function sgEigenket(axis, sign) {
    const s2 = 1 / Math.SQRT2;
    const ax = axis.toUpperCase();
    if (ax === "Z") {
      return sign === "+" ? [{ re: 1, im: 0 }, { re: 0, im: 0 }] : [{ re: 0, im: 0 }, { re: 1, im: 0 }];
    }
    if (ax === "X") {
      return sign === "+"
        ? [{ re: s2, im: 0 }, { re: s2, im: 0 }]
        : [{ re: s2, im: 0 }, { re: -s2, im: 0 }];
    }
    if (ax === "Y") {
      return sign === "+"
        ? [{ re: s2, im: 0 }, { re: 0, im: s2 }]
        : [{ re: s2, im: 0 }, { re: 0, im: -s2 }];
    }
    throw new Error(`Unsupported Stern-Gerlach axis: ${axis}`);
  }

  function sternGerlachSequential(stages, initialState = null) {
    let state = initialState || [{ re: 1, im: 0 }, { re: 0, im: 0 }];
    const norm = Math.hypot(state[0].re, state[0].im, state[1].re, state[1].im);
    state = [
      { re: state[0].re / norm, im: state[0].im / norm },
      { re: state[1].re / norm, im: state[1].im / norm },
    ];
    let cumulative = 1.0;
    const stageResults = [];
    for (const [axis, sign] of stages) {
      const ket = sgEigenket(axis, sign);
      const prob = cInnerSq(ket, state);
      cumulative *= prob;
      stageResults.push({ axis: axis.toUpperCase(), sign, prob, cumulative });
      if (prob > 1e-12) {
        state = ket;
      }
    }
    return { stages: stageResults, finalProb: cumulative, finalState: state };
  }

  function gaussianWavepacketWidths(sigmaX) {
    if (sigmaX <= 0) throw new Error("sigmaX must be positive.");
    const sigmaK = 0.5 / sigmaX;
    return { sigmaX, sigmaK, product: sigmaX * sigmaK };
  }

  function rectangularBarrierTransmission(energyEv, barrierEv, widthNm) {
    if (widthNm < 0 || barrierEv < 0 || energyEv < 0) {
      throw new Error("energyEv, barrierEv, and widthNm must be non-negative.");
    }
    if (energyEv === 0) return 0.0;
    if (widthNm === 0 || barrierEv === 0) return 1.0;

    const E = energyEv * EV_TO_JOULE;
    const V0 = barrierEv * EV_TO_JOULE;
    const a = widthNm * 1e-9;

    if (E < V0) {
      const kappa = Math.sqrt(2 * ELECTRON_MASS_SI * (V0 - E)) / HBAR_SI;
      const sh = Math.sinh(kappa * a);
      const denom = 1 + ((V0 * V0) / (4 * E * (V0 - E))) * sh * sh;
      return 1 / denom;
    }
    if (E > V0) {
      const q = Math.sqrt(2 * ELECTRON_MASS_SI * (E - V0)) / HBAR_SI;
      const s = Math.sin(q * a);
      const denom = 1 + ((V0 * V0) / (4 * E * (E - V0))) * s * s;
      return 1 / denom;
    }
    return 1 / (1 + (ELECTRON_MASS_SI * V0 * a * a) / (2 * HBAR_SI * HBAR_SI));
  }

  return {
    fringeSpacing,
    singleSlitEnvelope,
    twoSlitIntensity,
    malusLaw,
    threePolarizerIntensities,
    machZehnderProbabilities,
    sternGerlachSequential,
    gaussianWavepacketWidths,
    rectangularBarrierTransmission,
  };
});
