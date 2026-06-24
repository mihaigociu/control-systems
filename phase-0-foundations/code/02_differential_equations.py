"""
Phase 0 - Topic 2: Differential Equations
==========================================

Run:   python phase-0-foundations/code/02_differential_equations.py

We integrate ODEs numerically with scipy.integrate.solve_ivp and compare
against the closed-form (hand) solutions from the notes.

Part A (DEMO)      - first- and second-order responses, plus a damping sweep.
Part B (EXERCISES) - fill in the TODOs; self-check at the bottom.
"""

import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


# ----------------------------------------------------------------------
# Part A - DEMO
# ----------------------------------------------------------------------
def demo():
    print("=== DEMO: differential equations ===")

    # First order:  y' + 2y = 0, y(0) = 5   ->   y = 5 e^(-2t)
    t = np.linspace(0, 3, 300)
    sol = solve_ivp(lambda t, y: -2 * y, [0, 3], [5], t_eval=t)
    closed_form = 5 * np.exp(-2 * t)
    err = np.max(np.abs(sol.y[0] - closed_form))
    print(f"1st-order max error vs closed form: {err:.2e}")

    # Second order: y'' + 2y' + 5y = 0, y(0)=1, y'(0)=0
    # state x = [y, y'];  x' = [y', y''] = [x2, -5 x1 - 2 x2]
    def second_order(t, x):
        y, yd = x
        return [yd, -5 * y - 2 * yd]

    sol2 = solve_ivp(second_order, [0, 6], [1, 0], t_eval=np.linspace(0, 6, 400))
    cf2 = np.exp(-sol2.t) * (np.cos(2 * sol2.t) + 0.5 * np.sin(2 * sol2.t))
    err2 = np.max(np.abs(sol2.y[0] - cf2))
    print(f"2nd-order max error vs closed form: {err2:.2e}")

    damping_sweep()


def damping_sweep():
    """Show under/critical/overdamped step responses of
    y'' + 2*zeta*wn*y' + wn^2 y = wn^2 * (step), for wn = 1."""
    wn = 1.0
    t = np.linspace(0, 14, 600)
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for zeta, label in [(0.0, "zeta=0 (undamped)"),
                        (0.3, "zeta=0.3 (underdamped)"),
                        (1.0, "zeta=1 (critically damped)"),
                        (2.0, "zeta=2 (overdamped)")]:
        def f(t, x, z=zeta):
            y, yd = x
            return [yd, wn**2 * 1.0 - 2 * z * wn * yd - wn**2 * y]
        s = solve_ivp(f, [0, 14], [0, 0], t_eval=t)
        ax.plot(s.t, s.y[0], label=label)
    ax.axhline(1.0, color="gray", ls="--", lw=0.8)
    ax.set_xlabel("time (s)")
    ax.set_ylabel("y(t)")
    ax.set_title("Step response vs damping ratio (wn = 1)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig("phase-0-foundations/code/02_damping_sweep.png", dpi=110)
    print("saved plot -> phase-0-foundations/code/02_damping_sweep.png")


# ----------------------------------------------------------------------
# Part B - EXERCISES
# ----------------------------------------------------------------------
def first_order_response(tau: float, y0: float, t: np.ndarray) -> np.ndarray:
    """Closed-form natural response of tau*y' + y = 0, y(0)=y0.
    Return the array y(t) = y0 * exp(-t/tau)."""
    # TODO
    raise NotImplementedError


def classify_damping(zeta: float) -> str:
    """Return 'undamped', 'underdamped', 'critically damped', or 'overdamped'
    for a 2nd-order system with damping ratio zeta (assume zeta >= 0)."""
    # TODO
    raise NotImplementedError


def wn_zeta_from_coeffs(a1: float, a0: float) -> tuple[float, float]:
    """Given y'' + a1*y' + a0*y = ... , return (wn, zeta).
    Standard form: s^2 + 2*zeta*wn*s + wn^2.  So wn = sqrt(a0), zeta = a1/(2*wn)."""
    # TODO
    raise NotImplementedError


# ----------------------------------------------------------------------
# Self-check
# ----------------------------------------------------------------------
def _check():
    ok = True
    t = np.linspace(0, 2, 50)

    try:
        y = first_order_response(0.5, 4.0, t)
        assert np.allclose(y, 4.0 * np.exp(-t / 0.5))
        print("first_order_response : PASS")
    except Exception as e:
        ok = False
        print(f"first_order_response : FAIL ({e})")

    try:
        assert classify_damping(0.0) == "undamped"
        assert classify_damping(0.5) == "underdamped"
        assert classify_damping(1.0) == "critically damped"
        assert classify_damping(3.0) == "overdamped"
        print("classify_damping     : PASS")
    except Exception as e:
        ok = False
        print(f"classify_damping     : FAIL ({e})")

    try:
        wn, zeta = wn_zeta_from_coeffs(8.0, 25.0)  # -> wn=5, zeta=0.8
        assert abs(wn - 5.0) < 1e-9 and abs(zeta - 0.8) < 1e-9
        print("wn_zeta_from_coeffs  : PASS")
    except Exception as e:
        ok = False
        print(f"wn_zeta_from_coeffs  : FAIL ({e})")

    print("\nALL PASS" if ok else "\nSome checks failed - keep going!")


if __name__ == "__main__":
    demo()
    print("\n=== EXERCISE SELF-CHECK ===")
    _check()
