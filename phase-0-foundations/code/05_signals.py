"""
Phase 0 - Topic 5: Basic Signals
================================

Run:   python phase-0-foundations/code/05_signals.py

Generate the four standard test signals, build a pulse from two steps, and
use python-control to compute step & impulse responses of a sample system -
confirming impulse response == derivative of step response.

Part A (DEMO)      - plot signals; step vs impulse response of a system.
Part B (EXERCISES) - fill in the TODOs; self-check at the bottom.
"""

import control as ct
import matplotlib.pyplot as plt
import numpy as np


# ----------------------------------------------------------------------
# Part A - DEMO
# ----------------------------------------------------------------------
def demo():
    print("=== DEMO: basic signals ===")
    t = np.linspace(0, 5, 500)

    step = np.where(t >= 0, 1.0, 0.0)
    ramp = t.copy()
    sine = np.sin(2 * np.pi * 1.0 * t)
    pulse = unit_pulse_reference(t, 1.0, 3.0)

    fig, axs = plt.subplots(2, 2, figsize=(9, 6))
    axs[0, 0].plot(t, step);  axs[0, 0].set_title("unit step u(t)")
    axs[0, 1].plot(t, ramp);  axs[0, 1].set_title("unit ramp t")
    axs[1, 0].plot(t, sine);  axs[1, 0].set_title("sinusoid sin(2*pi*t)")
    axs[1, 1].plot(t, pulse); axs[1, 1].set_title("pulse u(t-1) .. u(t-3)")
    for ax in axs.flat:
        ax.grid(True, alpha=0.3)
    fig.tight_layout()
    fig.savefig("phase-0-foundations/code/05_signals.png", dpi=110)
    print("saved plot -> phase-0-foundations/code/05_signals.png")

    # Step vs impulse response of G(s) = 2/(s+2);  impulse = d/dt step.
    G = ct.tf([2], [1, 2])
    print(f"\nsample system G(s) = {G}")
    ts, ys = ct.step_response(G, T=np.linspace(0, 5, 500))
    ti, yi = ct.impulse_response(G, T=np.linspace(0, 5, 500))
    dstep = np.gradient(ys, ts)            # numeric derivative of step response
    print(f"max|d(step)/dt - impulse| = {np.max(np.abs(dstep - yi)):.3f}"
          "  (small -> impulse is the derivative of step)")

    fig2, ax = plt.subplots(figsize=(7, 4))
    ax.plot(ts, ys, label="step response")
    ax.plot(ti, yi, label="impulse response")
    ax.plot(ts, dstep, "--", label="d/dt step response")
    ax.set_xlabel("time (s)"); ax.set_ylabel("y(t)")
    ax.set_title("Step vs impulse response of 2/(s+2)")
    ax.legend(); ax.grid(True, alpha=0.3)
    fig2.tight_layout()
    fig2.savefig("phase-0-foundations/code/05_step_vs_impulse.png", dpi=110)
    print("saved plot -> phase-0-foundations/code/05_step_vs_impulse.png")


def unit_pulse_reference(t, t_on, t_off):
    """Reference used by the demo (your version is below)."""
    return np.where((t >= t_on) & (t < t_off), 1.0, 0.0)


# ----------------------------------------------------------------------
# Part B - EXERCISES
# ----------------------------------------------------------------------
def unit_step(t: np.ndarray) -> np.ndarray:
    """Return the unit step: 1.0 where t >= 0, else 0.0. Hint: np.where."""
    # TODO
    raise NotImplementedError


def unit_pulse(t: np.ndarray, t_on: float, t_off: float) -> np.ndarray:
    """Return a pulse of height 1 for t_on <= t < t_off, else 0.
    Conceptually u(t - t_on) - u(t - t_off)."""
    # TODO
    raise NotImplementedError


def steady_state_value(num, den) -> float:
    """Return the steady-state step-response value (DC gain) of the transfer
    function num/den. Use the Final Value Theorem: lim_{s->0} s * (1/s) * G(s)
    = G(0) = num(0)/den(0) = num[-1]/den[-1] (constant terms).
    Hint: ct.dcgain(ct.tf(num, den)) also works."""
    # TODO
    raise NotImplementedError


# ----------------------------------------------------------------------
# Self-check
# ----------------------------------------------------------------------
def _check():
    ok = True
    t = np.linspace(-2, 2, 9)   # -2,-1.5,...,2

    try:
        st = unit_step(t)
        assert st[t < 0].sum() == 0 and np.all(st[t >= 0] == 1.0)
        print("unit_step          : PASS")
    except Exception as e:
        ok = False
        print(f"unit_step          : FAIL ({e})")

    try:
        tt = np.linspace(0, 5, 11)   # step 0.5
        p = unit_pulse(tt, 1.0, 3.0)
        assert np.all(p[(tt >= 1) & (tt < 3)] == 1.0)
        assert np.all(p[(tt < 1) | (tt >= 3)] == 0.0)
        print("unit_pulse         : PASS")
    except Exception as e:
        ok = False
        print(f"unit_pulse         : FAIL ({e})")

    try:
        # G = 2/(s+2) -> DC gain G(0) = 2/2 = 1
        assert abs(steady_state_value([2], [1, 2]) - 1.0) < 1e-9
        # G = 6/(s+3) -> 6/3 = 2
        assert abs(steady_state_value([6], [1, 3]) - 2.0) < 1e-9
        print("steady_state_value : PASS")
    except Exception as e:
        ok = False
        print(f"steady_state_value : FAIL ({e})")

    print("\nALL PASS" if ok else "\nSome checks failed - keep going!")


if __name__ == "__main__":
    demo()
    print("\n=== EXERCISE SELF-CHECK ===")
    _check()
