import assert from "node:assert/strict";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const P = require("../docs/javascripts/widgets/physics-core.js");

// 1. Double-slit fringe spacing & central bright/dark points
const lam = 550e-9;
const d = 0.12e-3;
const L = 1.2;
const dx = P.fringeSpacing(lam, L, d);
assert.ok(Math.abs(dx - 0.0055) < 1e-6);
assert.ok(Math.abs(P.twoSlitIntensity(0.0, lam, d, L, { visibility: 1.0 }) - 4.0) < 1e-9);
assert.ok(P.twoSlitIntensity(0.5 * dx, lam, d, L, { visibility: 1.0 }) < 1e-4);
assert.ok(Math.abs(P.twoSlitIntensity(0.5 * dx, lam, d, L, { visibility: 0.0 }) - 2.0) < 1e-9);

// 2. Three-polarizer surprise: 0 -> 90 is 0%, 0 -> 45 -> 90 is 12.5%
const blockedPol = P.threePolarizerIntensities(0, 45, 90, { middleInserted: false });
assert.ok(blockedPol.i3 < 1e-12);
const threePol = P.threePolarizerIntensities(0, 45, 90, { middleInserted: true });
assert.ok(Math.abs(threePol.i3 - 0.125) < 1e-12);

// 3. Mach-Zehnder open vs blocked
const mz0 = P.machZehnderProbabilities(0, false);
assert.ok(Math.abs(mz0.D0 - 1.0) < 1e-12 && Math.abs(mz0.D1) < 1e-12);
const mzPi = P.machZehnderProbabilities(Math.PI, false);
assert.ok(Math.abs(mzPi.D0) < 1e-12 && Math.abs(mzPi.D1 - 1.0) < 1e-12);
const mzBlk = P.machZehnderProbabilities(0, true);
assert.deepEqual(mzBlk, { D0: 0.25, D1: 0.25, absorbed: 0.5 });

// 4. Sequential Stern-Gerlach
const sgDirect = P.sternGerlachSequential([["Z", "+"], ["Z", "-"]]);
assert.ok(sgDirect.finalProb < 1e-12);
const sgErase = P.sternGerlachSequential([["Z", "+"], ["X", "+"], ["Z", "-"]]);
assert.ok(Math.abs(sgErase.finalProb - 0.25) < 1e-12);

// 5. Wavepacket Fourier uncertainty & tunnelling monotonicity
const wp = P.gaussianWavepacketWidths(0.4);
assert.ok(Math.abs(wp.product - 0.5) < 1e-12);
const tNarrow = P.rectangularBarrierTransmission(1.5, 3.0, 0.2);
const tWide = P.rectangularBarrierTransmission(1.5, 3.0, 0.6);
assert.ok(tNarrow > tWide && tWide > 0);

console.log("All Module 2 physics widget JS unit tests passed!");
