"""
Phase 0 - Topic 4: Linear Algebra
=================================

Run:   python phase-0-foundations/code/04_linear_algebra.py

Matrix operations and eigenvalues with NumPy, and the key control link:
the eigenvalues of a state matrix A ARE the poles of the system.

Part A (DEMO)      - matrix ops, eigenvalues, eigenvalues == transfer-fn poles.
Part B (EXERCISES) - fill in the TODOs; self-check at the bottom.
"""

import numpy as np


# ----------------------------------------------------------------------
# Part A - DEMO
# ----------------------------------------------------------------------
def demo():
    print("=== DEMO: linear algebra ===")
    A = np.array([[0.0, 1.0], [-2.0, -3.0]])
    x = np.array([5.0, 6.0])
    print(f"A @ x            = {A @ x}")
    print(f"det(A)           = {np.linalg.det(A):.4f}")
    print(f"trace(A)         = {np.trace(A):.4f}")

    eigvals = np.linalg.eigvals(A)
    print(f"eigenvalues of A = {eigvals}")        # -1, -2

    # The eigenvalues of A equal the poles of the transfer function for the
    # same system.  A = [[0,1],[-a0,-a1]] is the companion form of
    # y'' + a1 y' + a0 y = u, whose poles are roots of s^2 + a1 s + a0.
    a1, a0 = 3.0, 2.0
    poles = np.roots([1, a1, a0])
    print(f"roots of s^2+3s+2 = {poles}")          # same -1, -2
    print(f"match            = {np.allclose(np.sort(eigvals), np.sort(poles))}")

    print(f"\nis A stable?     = {is_stable_reference(A)}")


def is_stable_reference(A):
    """Reference implementation used by the demo (yours is below)."""
    return bool(np.all(np.real(np.linalg.eigvals(A)) < 0))


# ----------------------------------------------------------------------
# Part B - EXERCISES
# ----------------------------------------------------------------------
def matmul(A, B):
    """Return the matrix product A @ B (use NumPy)."""
    # TODO
    raise NotImplementedError


def eigenvalues(A):
    """Return the eigenvalues of square matrix A as a NumPy array.
    Hint: np.linalg.eigvals."""
    # TODO
    raise NotImplementedError


def is_stable(A):
    """Return True if every eigenvalue of A has strictly negative real part
    (i.e. the state-space system x' = A x is asymptotically stable)."""
    # TODO
    raise NotImplementedError


def companion_poles(a1, a0):
    """For y'' + a1 y' + a0 y = u, return the poles (roots of s^2 + a1 s + a0)
    as a NumPy array. Hint: np.roots([1, a1, a0])."""
    # TODO
    raise NotImplementedError


# ----------------------------------------------------------------------
# Self-check
# ----------------------------------------------------------------------
def _check():
    ok = True

    try:
        A = np.array([[1, 1], [0, 1]])
        B = np.array([[1, 0], [1, 1]])
        assert np.array_equal(matmul(A, B), np.array([[2, 1], [1, 1]]))
        print("matmul         : PASS")
    except Exception as e:
        ok = False
        print(f"matmul         : FAIL ({e})")

    try:
        ev = np.sort(eigenvalues(np.array([[2.0, 0.0], [0.0, -5.0]])))
        assert np.allclose(ev, [-5.0, 2.0])
        print("eigenvalues    : PASS")
    except Exception as e:
        ok = False
        print(f"eigenvalues    : FAIL ({e})")

    try:
        assert is_stable(np.array([[0.0, 1.0], [-6.0, -5.0]])) is True   # -2,-3
        assert is_stable(np.array([[1.0, 0.0], [0.0, -3.0]])) is False   # +1
        print("is_stable      : PASS")
    except Exception as e:
        ok = False
        print(f"is_stable      : FAIL ({e})")

    try:
        p = np.sort(companion_poles(3.0, 2.0))
        assert np.allclose(p, [-2.0, -1.0])
        print("companion_poles: PASS")
    except Exception as e:
        ok = False
        print(f"companion_poles: FAIL ({e})")

    print("\nALL PASS" if ok else "\nSome checks failed - keep going!")


if __name__ == "__main__":
    demo()
    print("\n=== EXERCISE SELF-CHECK ===")
    _check()
