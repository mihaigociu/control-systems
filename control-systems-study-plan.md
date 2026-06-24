# Control Systems Study Plan

A progressive, self-paced curriculum for learning control systems engineering — from
mathematical foundations through classical and modern control, with hands-on practice.

**Target duration:** ~16 weeks at ~8–10 hrs/week (adjust to your pace)
**Prerequisites:** Calculus, basic linear algebra, and some familiarity with complex numbers.

---

## How to use this plan

- Each phase builds on the previous one — don't skip the math foundations.
- For every topic, do: **(1)** read/watch, **(2)** work problems by hand, **(3)** simulate in code.
- Keep a notebook (paper or digital) of derivations and intuitions.
- Use MATLAB/Simulink **or** Python (`python-control`, `numpy`, `scipy`, `matplotlib`).

---

## Phase 0 — Mathematical Foundations (Weeks 1–2)

Refresh the math the rest of the course leans on.

- [ ] Complex numbers, poles & zeros, the complex plane
- [ ] Differential equations (1st/2nd order, linear ODEs)
- [ ] **Laplace transforms** — the core tool (transforms, inverse, partial fractions)
- [ ] Linear algebra: matrices, eigenvalues/eigenvectors, vector spaces
- [ ] Basic signals: step, impulse, ramp, sinusoid

**Milestone:** Solve a 2nd-order ODE both by hand and via Laplace transform.

---

## Phase 1 — System Modeling (Weeks 3–4)

- [ ] What is a system? Open-loop vs. closed-loop (feedback)
- [ ] **Transfer functions** and the `s`-domain
- [ ] Block diagrams and block-diagram reduction
- [ ] Modeling physical systems: mechanical (mass-spring-damper), electrical (RLC), electromechanical (DC motor)
- [ ] Linearization of nonlinear systems around an operating point

**Milestone:** Derive the transfer function of a DC motor and a mass-spring-damper.

---

## Phase 2 — System Response & Stability (Weeks 5–6)

- [ ] Time-domain response: transient vs. steady-state
- [ ] 1st-order response (time constant) and 2nd-order response
- [ ] Performance specs: rise time, settling time, overshoot, damping ratio (ζ), natural frequency (ωₙ)
- [ ] Poles, zeros, and how their location shapes the response
- [ ] **Stability:** BIBO stability, Routh–Hurwitz criterion
- [ ] Steady-state error and system type

**Milestone:** Predict overshoot/settling time from pole locations, then verify in simulation.

---

## Phase 3 — Classical Control Design (Weeks 7–10)

The heart of classical control.

- [ ] **PID control** — proportional, integral, derivative; intuition and tuning
- [ ] PID tuning methods (Ziegler–Nichols, manual tuning)
- [ ] **Root locus** — sketching and design
- [ ] **Frequency response:** Bode plots, gain/phase margins
- [ ] **Nyquist criterion** and stability margins
- [ ] Lead, lag, and lead-lag compensators
- [ ] Designing controllers to meet specs

**Milestone:** Design a PID controller for a plant to meet given overshoot and settling-time specs.

---

## Phase 4 — Modern / State-Space Control (Weeks 11–14)

- [ ] **State-space representation** (A, B, C, D matrices)
- [ ] Converting between transfer functions and state-space
- [ ] Solving the state equations; state transition matrix
- [ ] **Controllability and observability**
- [ ] Pole placement / full-state feedback
- [ ] **State observers** (Luenberger observer)
- [ ] Intro to **optimal control** (LQR) and **estimation** (Kalman filter)

**Milestone:** Stabilize an inverted pendulum using full-state feedback (pole placement or LQR).

---

## Phase 5 — Digital Control & Extensions (Weeks 15–16)

- [ ] Discrete-time systems and the **z-transform**
- [ ] Sampling, aliasing, zero-order hold
- [ ] Discretizing continuous controllers; digital PID
- [ ] Brief survey of advanced topics: nonlinear control, robust control (H∞), Model Predictive Control (MPC), adaptive control

**Milestone:** Implement a digital PID controller in code and run it on a simulated plant.

---

## Recommended Resources

### Textbooks
- **Norman Nise — *Control Systems Engineering*** — most accessible; great first book.
- **Katsuhiko Ogata — *Modern Control Engineering*** — thorough and rigorous.
- **Franklin, Powell & Emami-Naeini — *Feedback Control of Dynamic Systems*** — strong on design.
- **Åström & Murray — *Feedback Systems*** — free PDF online; excellent modern perspective.

### Video courses
- Brian Douglas — *Control Systems Lectures* (YouTube) — best intuition-building, free.
- MIT OpenCourseWare — *6.302 / 2.04A Systems and Controls*.
- Steve Brunton — *Control Bootcamp* (YouTube) — modern/state-space focus.

### Tools
- **MATLAB + Simulink + Control System Toolbox** (industry standard).
- **Python:** `python-control`, `scipy.signal`, `numpy`, `matplotlib` (free alternative).

---

## Hands-On Projects (do these alongside the phases)

1. **Cruise control** — model a car, design a PID to hold target speed (Phases 2–3).
2. **DC motor speed/position control** — classic plant, try PID and root locus (Phase 3).
3. **Inverted pendulum / cart-pole** — the canonical state-space challenge (Phase 4).
4. **Quadcopter altitude hold or thermostat** — full design + digital implementation (Phase 5).

---

## Progress Tracking

| Phase | Topic | Target Week | Done |
|-------|-------|-------------|------|
| 0 | Math foundations | 1–2 | ☐ |
| 1 | System modeling | 3–4 | ☐ |
| 2 | Response & stability | 5–6 | ☐ |
| 3 | Classical control design | 7–10 | ☐ |
| 4 | State-space / modern control | 11–14 | ☐ |
| 5 | Digital control & extensions | 15–16 | ☐ |

---

*Tip: Theory sticks when you simulate it. After every concept, build the smallest possible
model that demonstrates it and plot the response.*
