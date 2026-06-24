"""
Phase 0 - Topic 3: Laplace Transforms  (the Phase 0 milestone)
==============================================================

Run:   python phase-0-foundations/code/03_laplace_transforms.py

We use SymPy for *symbolic* Laplace transforms, partial fractions, and
inverse transforms - then confirm the capstone 2nd-order ODE solution
numerically and plot it.

Part A (DEMO)      - symbolic transforms + the milestone ODE solved in s-domain.
Part B (EXERCISES) - fill in the TODOs; self-check at the bottom.
"""

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

t, s = sp.symbols("t s", positive=True)


# ----------------------------------------------------------------------
# Part A - DEMO
# ----------------------------------------------------------------------
def demo():
    print("=== DEMO: Laplace transforms (SymPy) ===")

    # Forward transforms
    for expr in [sp.exp(-3 * t), sp.sin(4 * t), t]:
        F = sp.laplace_transform(expr, t, s, noconds=True)
        print(f"L{{{expr}}} = {sp.simplify(F)}")

    # Inverse via partial fractions:  6 / ((s+1)(s+3))
    Y = 6 / ((s + 1) * (s + 3))
    print(f"\napart(Y)        = {sp.apart(Y, s)}")
    y = sp.inverse_laplace_transform(Y, s, t)
    print(f"inverse L{{Y}}    = {sp.simplify(y)}")     # 3 e^-t - 3 e^-3t

    milestone()


def milestone():
    """Solve y'' + 2y' + 5y = 0, y(0)=1, y'(0)=0 in the s-domain,
    invert, and compare to the numeric integration."""
    print("\n--- MILESTONE: 2nd-order ODE via Laplace ---")
    Y = sp.symbols("Y")
    y0, yp0 = 1, 0
    # (s^2 Y - s*y0 - yp0) + 2(s Y - y0) + 5 Y = 0
    eq = sp.Eq((s**2 * Y - s * y0 - yp0) + 2 * (s * Y - y0) + 5 * Y, 0)
    Ysol = sp.solve(eq, Y)[0]
    print(f"Y(s)            = {sp.simplify(Ysol)}")          # (s+2)/(s^2+2s+5)
    y_t = sp.inverse_laplace_transform(Ysol, s, t)
    y_t = sp.simplify(y_t)
    print(f"y(t)            = {y_t}")                        # e^-t (cos2t + 0.5 sin2t)

    # numeric check
    f = sp.lambdify(t, y_t, "numpy")
    tt = np.linspace(0, 6, 400)
    closed = f(tt)
    hand = np.exp(-tt) * (np.cos(2 * tt) + 0.5 * np.sin(2 * tt))
    print(f"max|sympy - hand| = {np.max(np.abs(closed - hand)):.2e}")

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(tt, closed, label="Laplace solution (SymPy)")
    ax.plot(tt, hand, "--", label="hand solution")
    ax.set_xlabel("time (s)")
    ax.set_ylabel("y(t)")
    ax.set_title("Milestone: y'' + 2y' + 5y = 0, y(0)=1, y'(0)=0")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig("phase-0-foundations/code/03_milestone.png", dpi=110)
    print("saved plot -> phase-0-foundations/code/03_milestone.png")


# ----------------------------------------------------------------------
# Part B - EXERCISES
# ----------------------------------------------------------------------
def laplace_of(expr):
    """Return the Laplace transform F(s) of a SymPy expression in t.
    Hint: sp.laplace_transform(expr, t, s, noconds=True)."""
    # TODO
    raise NotImplementedError


def inverse_laplace_of(F):
    """Return the inverse Laplace transform f(t) of a SymPy expression in s.
    Hint: sp.inverse_laplace_transform(F, s, t)."""
    # TODO
    raise NotImplementedError


def final_value(F):
    """Apply the Final Value Theorem: return lim_{s->0} s*F(s).
    Hint: sp.limit(s * F, s, 0)."""
    # TODO
    raise NotImplementedError


# ----------------------------------------------------------------------
# Self-check
# ----------------------------------------------------------------------
def _check():
    ok = True

    try:
        F = laplace_of(sp.exp(-3 * t))
        assert sp.simplify(F - 1 / (s + 3)) == 0
        print("laplace_of           : PASS")
    except Exception as e:
        ok = False
        print(f"laplace_of           : FAIL ({e})")

    try:
        f = inverse_laplace_of(6 / ((s + 1) * (s + 3)))
        expected = 3 * sp.exp(-t) - 3 * sp.exp(-3 * t)
        assert sp.simplify(f - expected) == 0
        print("inverse_laplace_of   : PASS")
    except Exception as e:
        ok = False
        print(f"inverse_laplace_of   : FAIL ({e})")

    try:
        # step response of 1st-order system: Y = 3 / (s(s+1)) -> settles at 3
        fv = final_value(3 / (s * (s + 1)))
        assert sp.simplify(fv - 3) == 0
        print("final_value          : PASS")
    except Exception as e:
        ok = False
        print(f"final_value          : FAIL ({e})")

    print("\nALL PASS" if ok else "\nSome checks failed - keep going!")


if __name__ == "__main__":
    demo()
    print("\n=== EXERCISE SELF-CHECK ===")
    _check()
