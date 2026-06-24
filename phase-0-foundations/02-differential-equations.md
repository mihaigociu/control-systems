# Topic 2 — Differential Equations

## Why this matters for control

Every physical system — a motor, a circuit, a moving mass — obeys a **differential
equation** (ODE) relating its output to its input and their rates of change. Control theory
is, at heart, the study of how to *shape* the solutions of these ODEs. Before we move to the
slick `s`-domain (Laplace), you need to be fluent solving the ODEs directly so you trust
what the transforms are doing.

---

## Concepts

### 1. Order and linearity

- **Order** = the highest derivative present. A `mass-spring-damper` is 2nd order
  (`d²x/dt²`); an RC circuit is 1st order.
- **Linear** = the unknown and its derivatives appear only to the first power, no products,
  no nonlinear functions of them. Control theory is built on **linear, time-invariant
  (LTI)** systems: constant coefficients, no `t` multiplying the unknown.

General LTI form:
```
aₙ y⁽ⁿ⁾ + ... + a₁ y' + a₀ y = (input terms)
```

### 2. Homogeneous solution (natural response)

Set the input to zero. Guess `y = e^(st)`. Substituting turns the ODE into the
**characteristic equation** — a polynomial in `s`:

```
aₙ sⁿ + ... + a₁ s + a₀ = 0
```

Its roots are the **characteristic roots** (later: the **poles**). For each root `sᵢ` you
get a mode `e^(sᵢ t)`. The natural response is a sum of these modes.

> This is the punchline: **solving an ODE = finding roots of a polynomial in `s`.** That
> polynomial is exactly the denominator of the transfer function you'll build in Phase 1.

### 3. First-order systems

```
τ y' + y = K·u      →     y' + (1/τ) y = (K/τ) u
```
- `τ` = **time constant** (seconds). One characteristic root at `s = −1/τ`.
- Natural response: `y(t) = y(0)·e^(−t/τ)` — exponential decay.
- After `1τ` the response reaches 63% of a step change; after `~4–5τ` it's essentially settled.
- Bigger `τ` → slower system.

### 4. Second-order systems

The workhorse of control. Standard form:
```
y'' + 2ζωₙ y' + ωₙ² y = ωₙ² u
```
- `ωₙ` = **natural frequency** (rad/s) — how fast it wants to oscillate.
- `ζ` (zeta) = **damping ratio** (dimensionless) — how much oscillation is suppressed.

Characteristic equation: `s² + 2ζωₙ s + ωₙ² = 0`, roots `s = −ζωₙ ± ωₙ√(ζ²−1)`.

| Damping | `ζ` | Roots | Behavior |
|---------|-----|-------|----------|
| Undamped | `ζ = 0` | `±jωₙ` (imaginary) | pure oscillation, never settles |
| Underdamped | `0 < ζ < 1` | complex conjugate pair | decaying oscillation (overshoot) |
| Critically damped | `ζ = 1` | repeated real `−ωₙ` | fastest non-oscillating |
| Overdamped | `ζ > 1` | two distinct real | slow, no oscillation |

This single table explains most of the "feel" of control systems — and it's pure
complex-number geometry from Topic 1.

### 5. Forced response & superposition

Full solution = **homogeneous (natural)** + **particular (forced)**:
```
y(t) = y_natural(t) + y_forced(t)
```
The natural part dies out (if stable), leaving the steady-state forced part. Because the
system is *linear*, **superposition** holds: the response to a sum of inputs is the sum of
the responses. This is what makes the whole theory tractable.

---

## Worked Examples

### Example 1 — First-order decay
Solve `y' + 2y = 0`, `y(0) = 5`.

Characteristic equation: `s + 2 = 0` → `s = −2`. So `y(t) = C·e^(−2t)`. Apply `y(0)=5`:
`C = 5`. **`y(t) = 5e^(−2t)`**. Time constant `τ = 1/2 = 0.5 s`.

### Example 2 — Second-order, underdamped
Solve `y'' + 2y' + 5y = 0`, `y(0)=1`, `y'(0)=0`.

Characteristic eq: `s² + 2s + 5 = 0` → `s = (−2 ± √(4−20))/2 = −1 ± j2`.
Complex pair → underdamped. General real form:
```
y(t) = e^(−t)·(A·cos 2t + B·sin 2t)
```
Apply `y(0)=1`: `A = 1`. Differentiate and apply `y'(0)=0`:
`y' = −e^(−t)(A cos2t + B sin2t) + e^(−t)(−2A sin2t + 2B cos2t)`,
at `t=0`: `−A + 2B = 0` → `B = A/2 = 0.5`.
**`y(t) = e^(−t)(cos 2t + 0.5 sin 2t)`** — a decaying oscillation.

Match to standard form: `ωₙ² = 5` → `ωₙ = √5 ≈ 2.24`; `2ζωₙ = 2` → `ζ = 1/√5 ≈ 0.447`
(underdamped, as expected).

### Example 3 — Forced (step) response, 1st order
Solve `y' + y = 3`, `y(0) = 0` (a step input of size 3).

- Natural: root `s=−1` → `C·e^(−t)`.
- Particular (constant input → try constant `y=k`): `0 + k = 3` → `k = 3`.
- Total: `y = 3 + C·e^(−t)`. Apply `y(0)=0`: `C = −3`.
- **`y(t) = 3(1 − e^(−t))`** — the classic first-order step response rising to 3.

---

## Problems

1. Solve `y' + 4y = 0`, `y(0) = 2`. What is the time constant?
2. Solve `y' − 3y = 0`, `y(0) = 1`. Is this stable? Why or why not?
3. For `y'' + 6y' + 9y = 0`: find the roots and classify the damping.
4. For `y'' + 4y = 0`: find the roots and describe the motion.
5. For `y'' + 3y' + 2y = 0`, `y(0)=0`, `y'(0)=1`: solve completely (hint: distinct real roots).
6. Put `y'' + 8y' + 25y = 25u` in standard 2nd-order form; identify `ωₙ` and `ζ`. Is it under/critically/overdamped?
7. Solve the forced equation `y' + 5y = 10`, `y(0) = 0`. What is the steady-state value?
8. A first-order system has `τ = 0.25 s`. Roughly how long until it settles to within ~2% of a step change?

---

## Quiz

1. The order of an ODE is:
   - (a) the number of terms  (b) the highest derivative  (c) the largest coefficient  (d) the number of roots

2. For a stable continuous system, the characteristic roots must have:
   - (a) negative real parts  (b) positive real parts  (c) zero imaginary parts  (d) magnitude 1

3. A damping ratio `0 < ζ < 1` produces:
   - (a) pure oscillation  (b) decaying oscillation  (c) no oscillation  (d) exponential growth

4. The time constant `τ` of `y' + (1/τ)y = ...` corresponds to a root at:
   - (a) `s = τ`  (b) `s = −τ`  (c) `s = 1/τ`  (d) `s = −1/τ`

5. The complete solution of a linear ODE is:
   - (a) natural only  (b) forced only  (c) natural + forced  (d) natural × forced

6. Two repeated real characteristic roots indicate the system is:
   - (a) undamped  (b) underdamped  (c) critically damped  (d) overdamped

---

## Coding exercise

See [`code/02_differential_equations.py`](code/02_differential_equations.py): integrate ODEs
numerically with `scipy.integrate.solve_ivp`, plot first- and second-order responses, and
sweep the damping ratio `ζ` to *see* the under/critical/overdamped transition.

---

## Solutions to Problems

1. `s=−4` → `y = 2e^(−4t)`. `τ = 1/4 = 0.25 s`.
2. `s=+3` → `y = e^(3t)`. **Unstable** — positive root → grows without bound.
3. `s² + 6s + 9 = (s+3)² = 0` → repeated root `s = −3`. **Critically damped.**
4. `s² + 4 = 0` → `s = ±j2`. Pure imaginary → **undamped oscillation** at `ω=2` rad/s, never decays.
5. Roots of `s²+3s+2=0` are `s=−1, −2`. `y = A e^(−t)+B e^(−2t)`. `y(0)=0`→`A+B=0`. `y'(0)=1`→`−A−2B=1`. Solve: `A=1, B=−1`. **`y=e^(−t)−e^(−2t)`**.
6. `ωₙ²=25`→`ωₙ=5`. `2ζωₙ=8`→`ζ=8/10=0.8`. `0<ζ<1` → **underdamped**.
7. Natural `Ce^(−5t)`, particular `k`: `5k=10`→`k=2`. `y=2+Ce^(−5t)`, `y(0)=0`→`C=−2`. **`y=2(1−e^(−5t))`**, steady state **2**.
8. ~`4τ` to `5τ` → about `1.0–1.25 s` (2% ≈ 4τ).

## Answers to Quiz

1. (b)  2. (a)  3. (b)  4. (d)  5. (c)  6. (c)
