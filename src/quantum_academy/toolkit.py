"""Core linear algebra and quantum mechanics math helpers for Module 1."""

from __future__ import annotations

from typing import Sequence, Union
import numpy as np
from numpy.typing import ArrayLike

ArrayInput = Union[ArrayLike, Sequence[complex]]


class QuantumMathToolkit:
    """Beginner-friendly quantum math engine built on NumPy.

    Every vector method accepts either 1-D arrays (shape ``(n,)``) or column
    vectors (shape ``(n, 1)``) and validates dimensions explicitly.
    """

    @staticmethod
    def _to_vector(state: ArrayInput, name: str = "state") -> np.ndarray:
        """Convert a 1-D or (n, 1) column-vector input into a 1-D complex128 array."""
        arr = np.asarray(state, dtype=np.complex128)
        if arr.ndim == 2 and arr.shape[1] == 1:
            arr = arr.reshape(-1)
        elif arr.ndim != 1:
            raise ValueError(
                f"{name} must be a 1-D vector or (n, 1) column vector; got shape {arr.shape}."
            )
        if arr.size == 0:
            raise ValueError(f"{name} must not be empty.")
        return arr

    @staticmethod
    def _to_square_matrix(matrix: ArrayInput, name: str = "matrix") -> np.ndarray:
        """Convert a 2-D square array input into a complex128 matrix."""
        arr = np.asarray(matrix, dtype=np.complex128)
        if arr.ndim != 2 or arr.shape[0] != arr.shape[1] or arr.shape[0] == 0:
            raise ValueError(
                f"{name} must be a non-empty square 2-D matrix; got shape {arr.shape}."
            )
        return arr

    @staticmethod
    def normalize_state(state: ArrayInput) -> np.ndarray:
        """Return a unit-norm copy of ``state`` as a 1-D complex128 vector."""
        vec = QuantumMathToolkit._to_vector(state)
        norm = float(np.linalg.norm(vec))
        if np.isclose(norm, 0.0):
            raise ValueError("Cannot normalize the zero vector.")
        return vec / norm

    @staticmethod
    def is_normalized(state: ArrayInput, atol: float = 1e-9) -> bool:
        """Return True if ``sum(|alpha_i|^2) == 1`` within ``atol``."""
        vec = QuantumMathToolkit._to_vector(state)
        norm_sq = float(np.real(np.vdot(vec, vec)))
        return bool(np.isclose(norm_sq, 1.0, atol=atol, rtol=0.0))

    @staticmethod
    def inner_product(bra_state: ArrayInput, ket_state: ArrayInput) -> complex:
        """Compute the Dirac inner product ``<bra_state | ket_state>``."""
        phi = QuantumMathToolkit._to_vector(bra_state, name="bra_state")
        psi = QuantumMathToolkit._to_vector(ket_state, name="ket_state")
        if phi.shape != psi.shape:
            raise ValueError(
                f"Vector dimensions must match: {phi.shape[0]} vs {psi.shape[0]}."
            )
        return complex(np.vdot(phi, psi))

    @staticmethod
    def outer_product(ket_state: ArrayInput, bra_state: ArrayInput) -> np.ndarray:
        """Compute the Dirac outer product ``|ket_state><bra_state|``."""
        psi = QuantumMathToolkit._to_vector(ket_state, name="ket_state")
        phi = QuantumMathToolkit._to_vector(bra_state, name="bra_state")
        return np.outer(psi, np.conj(phi))

    @staticmethod
    def tensor_product(*items: ArrayInput) -> np.ndarray:
        """Compute the left-to-right Kronecker tensor product of 2+ vectors or matrices."""
        if len(items) < 2:
            raise ValueError("tensor_product requires at least two inputs.")
        normalized_items: list[np.ndarray] = []
        for idx, item in enumerate(items):
            arr = np.asarray(item, dtype=np.complex128)
            if arr.ndim == 2 and arr.shape[1] == 1:
                arr = arr.reshape(-1)
            elif arr.ndim not in (1, 2) or arr.size == 0:
                raise ValueError(
                    f"Item {idx} must be a non-empty 1-D vector or 2-D matrix; got shape {arr.shape}."
                )
            normalized_items.append(arr)

        result = normalized_items[0]
        for nxt in normalized_items[1:]:
            result = np.kron(result, nxt)
        return result

    @staticmethod
    def born_probabilities(
        state: ArrayInput, *, require_normalized: bool = True, atol: float = 1e-9
    ) -> np.ndarray:
        """Return Born-rule measurement probabilities ``|alpha_i|^2`` for each basis state."""
        vec = QuantumMathToolkit._to_vector(state)
        if require_normalized and not QuantumMathToolkit.is_normalized(vec, atol=atol):
            raise ValueError("State must be normalized before computing Born probabilities.")
        return np.real(vec * np.conj(vec)).astype(np.float64)

    @staticmethod
    def measurement_probabilities(state: ArrayInput) -> dict[str, float]:
        """Return a mapping ``{bitstring: probability}`` for an n-qubit state."""
        vec = QuantumMathToolkit.normalize_state(state)
        n_qubits = int(np.log2(len(vec)))
        if 2**n_qubits != len(vec):
            raise ValueError(f"State length must be a power of 2; got {len(vec)}.")
        probs = QuantumMathToolkit.born_probabilities(vec, require_normalized=False)
        return {format(idx, f"0{n_qubits}b"): float(p) for idx, p in enumerate(probs)}

    @staticmethod
    def sample_measurements(
        state: ArrayInput, shots: int = 1000, seed: int | None = None
    ) -> dict[str, int]:
        """Simulate finite-shot measurements drawn from the Born distribution."""
        if shots <= 0:
            raise ValueError("shots must be a positive integer.")
        prob_dict = QuantumMathToolkit.measurement_probabilities(state)
        bitstrings = list(prob_dict.keys())
        probs = np.array(list(prob_dict.values()), dtype=np.float64)
        probs = probs / np.sum(probs)
        rng = np.random.default_rng(seed)
        draws = rng.choice(bitstrings, size=shots, p=probs)
        unique, counts = np.unique(draws, return_counts=True)
        result = {b: 0 for b in bitstrings}
        for b, cnt in zip(unique, counts):
            result[str(b)] = int(cnt)
        return result

    @staticmethod
    def marginal_probabilities(state: ArrayInput, target_qubit: int) -> dict[str, float]:
        """Return marginal ``{'0': p0, '1': p1}`` for ``target_qubit`` (0 = leftmost bit)."""
        prob_dict = QuantumMathToolkit.measurement_probabilities(state)
        n_qubits = len(next(iter(prob_dict)))
        if not 0 <= target_qubit < n_qubits:
            raise ValueError(
                f"target_qubit must be in [0, {n_qubits - 1}]; got {target_qubit}."
            )
        p0 = sum(p for bstr, p in prob_dict.items() if bstr[target_qubit] == "0")
        p1 = sum(p for bstr, p in prob_dict.items() if bstr[target_qubit] == "1")
        return {"0": float(p0), "1": float(p1)}

    @staticmethod
    def is_unitary(matrix: ArrayInput, atol: float = 1e-9) -> bool:
        """Return True if ``U^dagger @ U == I`` and ``U @ U^dagger == I`` within ``atol``."""
        mat = QuantumMathToolkit._to_square_matrix(matrix)
        identity = np.eye(mat.shape[0], dtype=np.complex128)
        dag = mat.conj().T
        return bool(
            np.allclose(dag @ mat, identity, atol=atol, rtol=0.0)
            and np.allclose(mat @ dag, identity, atol=atol, rtol=0.0)
        )

    @staticmethod
    def is_hermitian(matrix: ArrayInput, atol: float = 1e-9) -> bool:
        """Return True if ``H == H^dagger`` within ``atol``."""
        mat = QuantumMathToolkit._to_square_matrix(matrix)
        return bool(np.allclose(mat, mat.conj().T, atol=atol, rtol=0.0))

    @staticmethod
    def expectation_value(
        state: ArrayInput,
        observable: ArrayInput,
        *,
        require_normalized: bool = True,
        atol: float = 1e-9,
    ) -> Union[float, complex]:
        """Compute ``<state | observable | state>``.

        Returns a real ``float`` when ``observable`` is Hermitian, otherwise ``complex``.
        """
        vec = QuantumMathToolkit._to_vector(state)
        mat = QuantumMathToolkit._to_square_matrix(observable, name="observable")
        if mat.shape[0] != vec.shape[0]:
            raise ValueError(
                f"Dimension mismatch: state has length {vec.shape[0]}, "
                f"observable has shape {mat.shape}."
            )
        if require_normalized and not QuantumMathToolkit.is_normalized(vec, atol=atol):
            raise ValueError("State must be normalized before computing expectation_value.")
        val = complex(np.vdot(vec, mat @ vec))
        if QuantumMathToolkit.is_hermitian(mat, atol=atol):
            return float(np.real(val))
        return val

    @staticmethod
    def two_qubit_coefficient_matrix(state: ArrayInput) -> np.ndarray:
        """Reshape a 2-qubit state ``[c00, c01, c10, c11]`` into its 2x2 matrix."""
        vec = QuantumMathToolkit._to_vector(state)
        if vec.shape[0] != 4:
            raise ValueError(f"Expected a 4-element 2-qubit state; got length {vec.shape[0]}.")
        return vec.reshape((2, 2))

    @staticmethod
    def is_product_state_two_qubit(state: ArrayInput, atol: float = 1e-9) -> bool:
        """Return True if a 2-qubit state factors into ``|a> tensor |b>`` (matrix rank 1)."""
        coeff_matrix = QuantumMathToolkit.two_qubit_coefficient_matrix(state)
        singular_values = np.linalg.svd(coeff_matrix, compute_uv=False)
        rank = int(np.sum(singular_values > atol))
        return rank <= 1
