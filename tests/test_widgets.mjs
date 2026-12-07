import assert from "node:assert/strict";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const M = require("../docs/javascripts/widgets/math-core.js");

// 1. Complex multiplication: (2 + i) * (1 + 2i) = 0 + 5i
const z1 = M.c(2, 1);
const z2 = M.c(1, 2);
const prod = M.cMul(z1, z2);
assert.ok(Math.abs(prod.re - 0) < 1e-9);
assert.ok(Math.abs(prod.im - 5) < 1e-9);

// 2. Conjugate & modulus: z * conj(z) == |z|^2 == 25 for 3 - 4i
const z3 = M.c(3, -4);
const z3Bar = M.cConj(z3);
assert.equal(z3Bar.re, 3);
assert.equal(z3Bar.im, 4);
assert.equal(M.cModulus(z3), 5);
const zzBar = M.cMul(z3, z3Bar);
assert.equal(zzBar.re, 25);
assert.equal(zzBar.im, 0);

// 3. Parse complex helper
const parsedI = M.parseComplex("i");
assert.equal(parsedI.re, 0);
assert.equal(parsedI.im, 1);
const parsedNeg = M.parseComplex("-0.7071");
assert.ok(Math.abs(parsedNeg.re + 0.7071) < 1e-6);

// 4. Unitary check: H, X, Z, S true; [[1,1],[1,1]] false
const s2 = 1 / Math.sqrt(2);
const H = [
  [M.c(s2), M.c(s2)],
  [M.c(s2), M.c(-s2)],
];
const X = [
  [M.c(0), M.c(1)],
  [M.c(1), M.c(0)],
];
const Z = [
  [M.c(1), M.c(0)],
  [M.c(0), M.c(-1)],
];
const S = [
  [M.c(1), M.c(0)],
  [M.c(0), M.c(0, 1)],
];
const BAD = [
  [M.c(1), M.c(1)],
  [M.c(1), M.c(1)],
];

assert.equal(M.isUnitary2(H), true);
assert.equal(M.isUnitary2(X), true);
assert.equal(M.isUnitary2(Z), true);
assert.equal(M.isUnitary2(S), true);
assert.equal(M.isUnitary2(BAD), false);

// 5. Phase interference check: 0.5 + 0.5*exp(i*pi) == 0
const a1 = M.cFromPolar(0.5, 0);
const a2 = M.cFromPolar(0.5, Math.PI);
assert.ok(M.cModulusSq(M.cAdd(a1, a2)) < 1e-12);

console.log("All widget math JS unit tests passed!");
