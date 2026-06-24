# Topic 5 — Basic Signals

## Why this matters for control

To test and compare control systems we poke them with **standard test signals** and watch
the response. The step, impulse, ramp, and sinusoid aren't arbitrary — each one probes a
different property (steady-state error, natural dynamics, tracking, frequency response).
They're also the simplest Laplace transforms (Topic 3), so they make the `s`-domain math
clean. Knowing each signal's shape *and* its transform is the vocabulary for every plot
you'll read in this course.

---

## Concepts

### 1. The four standard test signals

| Signal | `f(t)`, `t ≥ 0` | Laplace `F(s)` | Probes... |
|--------|------------------|----------------|-----------|
| **Unit impulse** `δ(t)` | spike at `t=0`, area 1 | `1` | natural response / system "fingerprint" |
| **Unit step** `u(t)` | jumps 0→1 at `t=0`, stays 1 | `1/s` | transient + steady-state error |
| **Unit ramp** `r(t) = t` | rises linearly | `1/s²` | ability to track a moving target |
| **Sinusoid** `sin(ωt)` | oscillation | `ω/(s²+ω²)` | frequency response (Bode, Phase 3) |

### 2. The unit step `u(t)`

The most-used test input. `u(t) = 0` for `t<0`, `= 1` for `t≥0`. The **step response** is
the single most important plot in control — from it you read rise time, overshoot, settling
time, and steady-state error (all formalized in Phase 2).

### 3. The unit impulse `δ(t)`

An idealized infinitely-tall, infinitely-thin spike with **area = 1**. Properties:
- It's the **derivative of the step**: `δ(t) = d/dt u(t)`. (And the step is the integral of the impulse.)
- **Sifting property:** `∫ f(t)·δ(t−a) dt = f(a)`.
- The **impulse response** `h(t)` fully characterizes an LTI system: any output is the
  *convolution* of the input with `h(t)`. Its Laplace transform is the transfer function itself.

### 4. The unit ramp `r(t) = t`

A constantly increasing input. Used to test whether a system can **follow a moving
reference** (e.g., can a tracking antenna keep up with a target moving at constant speed?).
A nonzero gap left at steady state is the **ramp (velocity) error**.

### 5. Sinusoids and frequency response

Feed `sin(ωt)` into a *stable LTI* system and, after transients die, the output is a
sinusoid **at the same frequency** but scaled in amplitude and shifted in phase:
```
input  A·sin(ωt)  →  output  A·|G(jω)|·sin(ωt + ∠G(jω))
```
- `|G(jω)|` = **gain** at frequency `ω`
- `∠G(jω)` = **phase shift** at frequency `ω`

Sweeping `ω` and plotting gain & phase gives the **Bode plot** (Phase 3). This "same
frequency, changed amplitude/phase" fact is a direct consequence of linearity + Euler's
formula (Topic 1).

### 6. Building signals by combination (linearity)

Because systems are linear, you can build complex inputs from these primitives and add the
responses (superposition):
- A pulse = step up at `t=0` minus step at `t=T`: `u(t) − u(t−T)` (uses the time-delay
  property `e^(−sT)/s`).
- The relationships among them: **impulse → (integrate) → step → (integrate) → ramp.**
  Each integration is a `×(1/s)` in the `s`-domain — which is exactly why their transforms
  are `1`, `1/s`, `1/s²`.

---

## Worked Examples

### Example 1 — Transforms of test signals
- Step of height 5: `5·u(t)` → `5/s`.
- Ramp of slope 3: `3t` → `3/s²`.
- `2·δ(t)` → `2`.
- `sin(10t)` → `10/(s²+100)`.

### Example 2 — A rectangular pulse
A pulse of height 1 from `t=0` to `t=2`: `f(t) = u(t) − u(t−2)`.
Laplace: `F(s) = 1/s − e^(−2s)/s = (1 − e^(−2s))/s` (using the time-delay property).

### Example 3 — Step vs. impulse relationship
The step response of a system is `y_step(t) = 2(1 − e^(−t))`. The **impulse** response is
its derivative: `y_impulse(t) = d/dt[2(1−e^(−t))] = 2e^(−t)`. (Differentiating the input
δ = d/dt step ⇒ differentiate the output too — superposition again.)

### Example 4 — Sinusoidal steady state
A system has `G(jω)` with `|G(j2)| = 0.5` and `∠G(j2) = −30°`. Input `sin(2t)` →
steady-state output `0.5·sin(2t − 30°)`: half the amplitude, lagging by 30°.

---

## Problems

1. Write the Laplace transform of a step of height 7.
2. Write the Laplace transform of `4t` (ramp).
3. Write the Laplace transform of `3·δ(t) + 2·u(t)`.
4. Express a pulse of height 2 lasting from `t=0` to `t=5` in terms of steps, and give its Laplace transform.
5. What signal is the derivative of the unit step? What is the integral of the unit step?
6. A stable system has `|G(j5)| = 2`, `∠G(j5) = −90°`. Give the steady-state response to `sin(5t)`.
7. Which test signal best probes a system's ability to track a target moving at constant velocity? Why?
8. The impulse response of a system is `h(t) = 4e^(−2t)`. What is its transfer function `G(s)`? (Hint: `G(s) = L{h(t)}`.)

---

## Quiz

1. The Laplace transform of the unit step is:
   - (a) `1`  (b) `1/s`  (c) `1/s²`  (d) `ω/(s²+ω²)`

2. The unit impulse `δ(t)` is the ____ of the unit step:
   - (a) integral  (b) derivative  (c) square  (d) inverse

3. The Laplace transform of the unit ramp `t` is:
   - (a) `1/s`  (b) `1/s²`  (c) `s`  (d) `1`

4. Feeding a sinusoid into a stable LTI system gives a steady-state output that is:
   - (a) a different frequency  (b) the same frequency, possibly different amplitude/phase
   - (c) a constant  (d) a ramp

5. The function that fully characterizes an LTI system (its Laplace transform is the transfer function) is the:
   - (a) step response  (b) ramp response  (c) impulse response  (d) sinusoid

6. A unit pulse from 0 to T can be written as:
   - (a) `u(t) + u(t−T)`  (b) `u(t) − u(t−T)`  (c) `u(t)·u(t−T)`  (d) `δ(t) − δ(t−T)`

---

## Coding exercise

See [`code/05_signals.py`](code/05_signals.py): generate and plot all four test signals,
build a pulse from two steps, and use `python-control` to compute and plot the **step** and
**impulse** responses of a sample system — confirming the derivative relationship from
Example 3.

---

## Solutions to Problems

1. `7/s`.
2. `4/s²`.
3. `3 + 2/s`.
4. `2[u(t) − u(t−5)]` → `2(1 − e^(−5s))/s`.
5. Derivative of the unit step = **unit impulse** `δ(t)`. Integral of the unit step = **unit ramp** `t` (for `t≥0`).
6. `2·sin(5t − 90°)` — amplitude doubled, lagging 90° (i.e. `−2cos(5t)`).
7. The **ramp** — it's a constant-velocity reference; the steady-state gap reveals the velocity (ramp) error.
8. `G(s) = L{4e^(−2t)} = 4/(s+2)`.

## Answers to Quiz

1. (b)  2. (b)  3. (b)  4. (b)  5. (c)  6. (b)
