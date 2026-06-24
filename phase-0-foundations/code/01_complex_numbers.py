"""
Phase 0 - Topic 1: Complex Numbers & the Complex Plane
======================================================

Run:   python phase-0-foundations/code/01_complex_numbers.py

Part A (DEMO)      - read & run; shows the ideas in code.
Part B (EXERCISES) - fill in the TODOs, then run; the self-check at the
                     bottom reports pass/fail.

Python uses `1j` for the imaginary unit (engineers' `j`).
"""

import cmath
import math

import matplotlib.pyplot as plt
import numpy as np


# ----------------------------------------------------------------------
# Part A - DEMO
# ----------------------------------------------------------------------
def demo():
    print("=== DEMO: complex numbers ===")
    s = -1 + 1j * math.sqrt(3)
    print(f"s            = {s}")
    print(f"real part    = {s.real}")
    print(f"imag part    = {s.imag}")
    print(f"magnitude r  = {abs(s):.4f}")                  # -> 2.0
    print(f"angle (deg)  = {math.degrees(cmath.phase(s)):.2f}")  # -> 120 deg

    # polar <-> rectangular
    r, theta = cmath.polar(s)              # (magnitude, angle in radians)
    back = cmath.rect(r, theta)            # rebuild from polar
    print(f"rebuilt      = {back:.4f}")

    # multiplication adds angles, multiplies magnitudes
    a, b = 2 + 3j, 1 - 4j
    print(f"(2+3j)(1-4j) = {a * b}")       # -> (14-5j)

    plot_poles([-1 + 2j, -1 - 2j, 0.5 + 3j])


def plot_poles(poles):
    """Plot poles on the complex plane with the stability boundary."""
    poles = np.array(poles)
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.axhline(0, color="gray", lw=0.8)
    ax.axvline(0, color="red", lw=1.2, label="stability boundary (Re=0)")
    ax.scatter(poles.real, poles.imag, marker="x", s=120, color="blue")
    for p in poles:
        ax.annotate(f"{p:.1f}", (p.real, p.imag),
                    textcoords="offset points", xytext=(8, 6))
    ax.set_xlabel("Real (sigma)")
    ax.set_ylabel("Imag (omega)")
    ax.set_title("Poles on the complex plane (left of red line = stable)")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig("phase-0-foundations/code/01_poles.png", dpi=110)
    print("saved plot -> phase-0-foundations/code/01_poles.png")


# ----------------------------------------------------------------------
# Part B - EXERCISES  (replace `raise NotImplementedError` with your code)
# ----------------------------------------------------------------------
def to_polar(s: complex) -> tuple[float, float]:
    """Return (magnitude, angle_in_degrees) of complex number s.
    Hint: abs(s) and cmath.phase(s) (radians -> math.degrees)."""
    # TODO
    raise NotImplementedError


def from_polar(magnitude: float, angle_deg: float) -> complex:
    """Build a complex number from magnitude and angle in degrees.
    Hint: cmath.rect(magnitude, radians)."""
    # TODO
    raise NotImplementedError


def classify_pole(s: complex) -> str:
    """Classify a pole. Return one of:
        'unstable'                     if Re(s) > 0
        'marginally stable'            if Re(s) == 0
        'stable, oscillatory'          if Re(s) < 0 and Im(s) != 0
        'stable, non-oscillatory'      if Re(s) < 0 and Im(s) == 0
    """
    # TODO
    raise NotImplementedError


# ----------------------------------------------------------------------
# Self-check
# ----------------------------------------------------------------------
def _check():
    ok = True

    try:
        r, deg = to_polar(3 + 4j)
        assert abs(r - 5.0) < 1e-9 and abs(deg - 53.130102) < 1e-3
        print("to_polar           : PASS")
    except Exception as e:
        ok = False
        print(f"to_polar           : FAIL ({e})")

    try:
        z = from_polar(5, 30)
        assert abs(z - (4.330127 + 2.5j)) < 1e-4
        print("from_polar         : PASS")
    except Exception as e:
        ok = False
        print(f"from_polar         : FAIL ({e})")

    try:
        assert classify_pole(2 + 1j) == "unstable"
        assert classify_pole(0 + 2j) == "marginally stable"
        assert classify_pole(-1 + 2j) == "stable, oscillatory"
        assert classify_pole(-3 + 0j) == "stable, non-oscillatory"
        print("classify_pole      : PASS")
    except Exception as e:
        ok = False
        print(f"classify_pole      : FAIL ({e})")

    print("\nALL PASS" if ok else "\nSome checks failed - keep going!")


if __name__ == "__main__":
    demo()
    print("\n=== EXERCISE SELF-CHECK ===")
    _check()
