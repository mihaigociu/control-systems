# Topic 1 — Complex Numbers & the Complex Plane

## Why this matters for control

Control engineering lives in the **complex plane**. When we analyze a system we factor its
behavior into **poles** and **zeros**, which are complex numbers. The *location* of a pole
in the complex plane tells you instantly whether a system is stable, how fast it responds,
and whether it oscillates. Master complex numbers now and the rest of the course becomes
geometry.

---

## Concepts

### 1. Definition

A complex number is `s = σ + jω`, where:
- `σ` (sigma) is the **real part**, written `Re(s)`
- `ω` (omega) is the **imaginary part**, written `Im(s)`
- `j = √(−1)` (engineers use `j`, not `i`, to avoid clashing with electric current)

We use the symbol `s` deliberately — it's the same `s` that appears in Laplace transforms
and transfer functions.

### 2. The complex plane

Plot `s = σ + jω` as the point `(σ, ω)`:
- **Horizontal axis** = real part `σ`
- **Vertical axis** = imaginary part `ω`

The single most important fact in the whole course:

> A continuous-time system is **stable** if and only if **all its poles lie in the
> left half-plane** (`σ < 0`). Poles on the imaginary axis → marginally stable;
> poles in the right half-plane → unstable.

### 3. Two representations

**Rectangular:** `s = σ + jω`

**Polar:** `s = r·(cos θ + j·sin θ) = r·e^(jθ)` (Euler's formula)

where:
- **Magnitude** (modulus): `r = |s| = √(σ² + ω²)`
- **Angle** (argument): `θ = atan2(ω, σ)`  — use `atan2`, not plain `atan`, to get the quadrant right

Convert back: `σ = r·cos θ`, `ω = r·sin θ`.

### 4. Euler's formula

`e^(jθ) = cos θ + j·sin θ`

This is the bridge between exponentials and oscillations — exactly why poles with an
imaginary part produce oscillatory (sinusoidal) responses. A pole at `σ + jω` contributes a
time response that behaves like `e^(σt)·cos(ωt)`:
- `σ < 0` → the envelope `e^(σt)` decays → oscillation dies out (stable)
- `ω` → the frequency of oscillation
- `σ > 0` → growing envelope → unstable

### 5. Arithmetic

| Operation | Rule |
|-----------|------|
| Add/subtract | Add/subtract real and imaginary parts separately |
| Multiply (rect.) | `(a+jb)(c+jd) = (ac − bd) + j(ad + bc)` |
| Multiply (polar) | Multiply magnitudes, **add** angles |
| Divide (polar) | Divide magnitudes, **subtract** angles |
| Conjugate | `s* = σ − jω` (flip the sign of the imaginary part) |
| `|s|²` | `s · s* = σ² + ω²` |

**Tip:** addition is easy in rectangular form; multiplication/division are easy in polar
form. Switch representations to suit the operation.

---

## Worked Examples

### Example 1 — Rectangular to polar
Convert `s = −1 + j√3` to polar form.

- `r = √((−1)² + (√3)²) = √(1 + 3) = √4 = 2`
- `θ = atan2(√3, −1)`. The point is in the **second quadrant** (negative real, positive
  imaginary), so `θ = 180° − 60° = 120°` (= `2π/3` rad).
- Result: `s = 2·e^(j·120°)`.

Because `σ = −1 < 0`, a pole here lies in the left half-plane → it corresponds to a
**stable, oscillatory** mode.

### Example 2 — Complex multiplication
Compute `(2 + j3)(1 − j4)`.

`= 2·1 + 2·(−j4) + j3·1 + j3·(−j4)`
`= 2 − j8 + j3 − j²·12`
`= 2 − j8 + j3 + 12`   (since `j² = −1`)
`= 14 − j5`

### Example 3 — Conjugate pairs
A 2nd-order system has poles at `s = −2 ± j5`. Find the magnitude and angle of the pole
`−2 + j5`.

- `r = √((−2)² + 5²) = √(4 + 25) = √29 ≈ 5.39`
- `θ = atan2(5, −2) ≈ 111.8°`

Note the poles come as a **complex-conjugate pair** — this always happens for real systems,
and it's what guarantees the time response is a real-valued (not complex) oscillation.

---

## Problems

Work these by hand; solutions are at the bottom.

1. Convert `s = 3 + j4` to polar form (give `r` and `θ` in degrees).
2. Convert `s = 5·e^(j·30°)` to rectangular form.
3. Compute `(1 + j2) + (3 − j5)`.
4. Compute `(4 + j)(2 − j3)`.
5. Compute `(6 + j8) / (1 + j)` (hint: multiply top and bottom by the conjugate of the denominator).
6. Find the magnitude and angle of `s = −3 − j3`. Which half-plane is it in?
7. A system has poles at `s = −1 ± j2`. Without simulating, describe its response:
   stable or unstable? oscillatory or not? Why?
8. Simplify `j^1, j^2, j^3, j^4, j^5`. What's the pattern?

---

## Quiz

1. The imaginary unit `j` satisfies:
   - (a) `j = 1`  (b) `j² = −1`  (c) `j² = 1`  (d) `j = 0`

2. A continuous-time system is stable when all poles have:
   - (a) positive real part  (b) zero imaginary part  (c) negative real part  (d) magnitude > 1

3. The magnitude of `s = σ + jω` is:
   - (a) `σ + ω`  (b) `√(σ² + ω²)`  (c) `σ² + ω²`  (d) `|σ| + |ω|`

4. Multiplying two complex numbers in polar form means:
   - (a) add magnitudes, add angles  (b) multiply magnitudes, multiply angles
   - (c) multiply magnitudes, add angles  (d) multiply magnitudes, subtract angles

5. Euler's formula states `e^(jθ) =`:
   - (a) `cos θ − j sin θ`  (b) `cos θ + j sin θ`  (c) `sin θ + j cos θ`  (d) `j·cos θ`

6. The poles of a real physical system always appear:
   - (a) on the real axis only  (b) in complex-conjugate pairs (when complex)
   - (c) in the right half-plane  (d) at the origin

---

## Coding exercise

See [`code/01_complex_numbers.py`](code/01_complex_numbers.py): convert between forms, plot
points on the complex plane, and write a `classify_pole()` function that labels a pole as
stable/unstable and oscillatory/non-oscillatory.

---

## Solutions to Problems

1. `r = √(9+16) = 5`, `θ = atan2(4,3) ≈ 53.13°`. So `5·e^(j·53.13°)`.
2. `σ = 5cos30° = 5(√3/2) ≈ 4.33`, `ω = 5sin30° = 2.5`. So `≈ 4.33 + j2.5`.
3. `(1+3) + j(2−5) = 4 − j3`.
4. `(4+j)(2−j3) = 8 −j12 + j2 −j²3 = 8 −j12 + j2 + 3 = 11 − j10`.
5. Multiply by conjugate `(1−j)`: numerator `(6+j8)(1−j) = 6 −j6 +j8 −j²8 = 6 −j6 +j8 +8 = 14 + j2`. Denominator `(1+j)(1−j) = 1 − j² = 2`. Result `= 7 + j1`.
6. `r = √(9+9) = √18 ≈ 4.24`, `θ = atan2(−3,−3) = −135°` (third quadrant). Real part `−3 < 0` → **left half-plane** (stable mode).
7. Poles `−1 ± j2`: real part `−1 < 0` → **stable** (decaying). Nonzero imaginary part `±2` → **oscillatory**. Response ≈ `e^(−t)·cos(2t)` type decaying oscillation.
8. `j¹=j, j²=−1, j³=−j, j⁴=1, j⁵=j`. Pattern repeats every 4 powers.

## Answers to Quiz

1. (b)  2. (c)  3. (b)  4. (c)  5. (b)  6. (b)
