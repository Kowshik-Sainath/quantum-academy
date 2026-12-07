"""Unit tests for QuantumMathToolkit and Qiskit Statevector cross-checks."""

import sys
from pathlib import Path
import numpy as np
import pytest
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from quantum_academy.toolkit import QuantumMathToolkit  # noqa: E402


KET_0 = np.array([1.0, 0.0], dtype=np.complex128)
KET_1 = np.array([0.0, 1.0], dtype=np.complex128)
KET_PLUS = np.array([1.0, 1.0], dtype=np.complex128) / np.sqrt(2.0)

H_GATE = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=np.complex128) / np.sqrt(2.0)
X_GATE = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
Z_GATE = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)


def test_normalization_and_column_vector_handling():
    raw_1d = [3.0, 4.0j]
    raw_col = np.array([[3.0], [4.0j]])

    norm_1d = QuantumMathToolkit.normalize_state(raw_1d)
    norm_col = QuantumMathToolkit.normalize_state(raw_col)

    assert norm_1d.shape == (2,)
    assert norm_col.shape == (2,)
    assert np.allclose(norm_1d, norm_col)
    assert QuantumMathToolkit.is_normalized(norm_1d)
    assert not QuantumMathToolkit.is_normalized(raw_1d)

    with pytest.raises(ValueError):
        QuantumMathToolkit.normalize_state([0.0, 0.0])
    with pytest.raises(ValueError):
        QuantumMathToolkit.is_normalized(np.eye(2))


def test_inner_and_outer_products():
    # <0|1> == 0, <+|0> == 1/sqrt(2)
    assert np.isclose(QuantumMathToolkit.inner_product(KET_0, KET_1), 0.0)
    assert np.isclose(QuantumMathToolkit.inner_product(KET_PLUS, KET_0), 1.0 / np.sqrt(2.0))

    # Conjugate linearity in the first argument: <i|0| | 1|1> == -i * 0 = 0, <i|0| | |0>> == -i
    assert np.isclose(QuantumMathToolkit.inner_product([1j, 0.0], KET_0), -1j)

    # Outer product |+><+| is a projector (P^2 == P) and Hermitian
    proj_plus = QuantumMathToolkit.outer_product(KET_PLUS, KET_PLUS)
    assert proj_plus.shape == (2, 2)
    assert np.allclose(proj_plus @ proj_plus, proj_plus)
    assert QuantumMathToolkit.is_hermitian(proj_plus)

    # Accepts column vectors cleanly
    col_0 = KET_0.reshape(2, 1)
    assert np.isclose(QuantumMathToolkit.inner_product(col_0, KET_0), 1.0)


def test_unitarity_and_hermiticity():
    assert QuantumMathToolkit.is_unitary(H_GATE)
    assert QuantumMathToolkit.is_unitary(X_GATE)
    assert QuantumMathToolkit.is_unitary(Z_GATE)

    non_unitary = np.array([[1.0, 1.0], [1.0, 1.0]], dtype=np.complex128)
    assert not QuantumMathToolkit.is_unitary(non_unitary)

    assert QuantumMathToolkit.is_hermitian(Z_GATE)
    assert QuantumMathToolkit.is_hermitian(H_GATE)
    s_gate = np.array([[1.0, 0.0], [0.0, 1.0j]], dtype=np.complex128)
    assert QuantumMathToolkit.is_unitary(s_gate)
    assert not QuantumMathToolkit.is_hermitian(s_gate)


def test_tensor_product_ordering_and_entanglement_rank():
    # |0> tensor |1> = |01> = index 1
    ket_01 = QuantumMathToolkit.tensor_product(KET_0, KET_1)
    assert ket_01.shape == (4,)
    assert np.allclose(ket_01, [0.0, 1.0, 0.0, 0.0])
    assert QuantumMathToolkit.is_product_state_two_qubit(ket_01)

    # Bell state (|00> + |11>) / sqrt(2) has rank-2 coefficient matrix => entangled
    bell = np.array([1.0, 0.0, 0.0, 1.0], dtype=np.complex128) / np.sqrt(2.0)
    coeff = QuantumMathToolkit.two_qubit_coefficient_matrix(bell)
    assert np.linalg.matrix_rank(coeff) == 2
    assert not QuantumMathToolkit.is_product_state_two_qubit(bell)


def test_born_probabilities_and_expectation_value():
    probs = QuantumMathToolkit.born_probabilities(KET_PLUS)
    assert np.allclose(probs, [0.5, 0.5])
    assert np.isclose(np.sum(probs), 1.0)

    # <+|Z|+> == 0.0, <0|Z|0> == 1.0, <1|Z|1> == -1.0, <+|X|+> == 1.0
    assert np.isclose(QuantumMathToolkit.expectation_value(KET_PLUS, Z_GATE), 0.0)
    assert np.isclose(QuantumMathToolkit.expectation_value(KET_0, Z_GATE), 1.0)
    assert np.isclose(QuantumMathToolkit.expectation_value(KET_1, Z_GATE), -1.0)
    assert np.isclose(QuantumMathToolkit.expectation_value(KET_PLUS, X_GATE), 1.0)


def test_qiskit_statevector_cross_check():
    # Statevector.from_label("0+") reads left-to-right just like kron(|0>, |+>)
    toolkit_0_plus = QuantumMathToolkit.tensor_product(KET_0, KET_PLUS)
    qiskit_0_plus = Statevector.from_label("0+").data
    assert np.allclose(toolkit_0_plus, qiskit_0_plus)

    # Statevector.from_label("01") -> index 1, matching kron(|0>, |1>)
    toolkit_01 = QuantumMathToolkit.tensor_product(KET_0, KET_1)
    qiskit_01 = Statevector.from_label("01").data
    assert np.allclose(toolkit_01, qiskit_01)

    # Bell state from Qiskit circuit vs toolkit Bell vector
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    qiskit_bell = Statevector.from_instruction(qc).data
    toolkit_bell = (
        QuantumMathToolkit.tensor_product(KET_0, KET_0)
        + QuantumMathToolkit.tensor_product(KET_1, KET_1)
    ) / np.sqrt(2.0)
    assert np.allclose(toolkit_bell, qiskit_bell)
