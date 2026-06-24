# Topic 3 — Laplace Transforms

## Why this matters for control

The Laplace transform is **the** central tool of classical control. It turns calculus
(differential equations) into algebra (polynomials in `s`). Differentiation becomes
multiplication by `s`; solving an ODE becomes solving a linear equation. The ratio of
output to input in the `s`-domain *is* the **transfer function** — the object you'll design
controllers around for the rest of the course.

---

## Concepts

### 1. Definition

The (one-sided) Laplace transform of a time function `f(t)`, `t ≥ 0`:

```
F(s) = L{f(t)} = ∫₀^∞ f(t)·e^(−st) dt
```

`s = σ + jω` is the complex variable from Topic 1. You rarely compute this integral by
hand — you use a **table** plus a few **properties**.

### 2. Transform table (memorize the top rows)

| `f(t)` (t ≥ 0) | `F(s)` |
|----------------|--------|
| `δ(t)` (impulse) | `1` |
| `1` (unit step) | `1/s` |
| `t` (ramp) | `1/s²` |
| `tⁿ` | `n!/s^(n+1)` |
| `e^(−at)` | `1/(s+a)` |
| `sin(ωt)` | `ω/(s²+ω²)` |
| `cos(ωt)` | `s/(s²+ω²)` |
| `e^(−at)sin(ωt)` | `ω/((s+a)²+ω²)` |
| `e^(−at)cos(ωt)` | `(s+a)/((s+a)²+ω²)` |

### 3. Key properties

| Property | Rule |
|----------|------|
| **Linearity** | `L{a·f + b·g} = a·F(s) + b·G(s)` |
| **Differentiation** | `L{f'(t)} = sF(s) − f(0)` |
| | `L{f''(t)} = s²F(s) − s·f(0) − f'(0)` |
| **Integration** | `L{∫₀ᵗ f dτ} = F(s)/s` |
| **Time delay** | `L{f(t−T)} = e^(−sT)·F(s)` |
| **`s`-shift** | `L{e^(−at)f(t)} = F(s+a)` |
| **Final value theorem** | `lim_(t→∞) f(t) = lim_(s→0) s·F(s)`  (if stable) |
| **Initial value theorem** | `lim_(t→0⁺) f(t) = lim_(s→∞) s·F(s)` |

The differentiation rule is the magic one: derivatives → multiply by `s` (minus initial
conditions). That's how an ODE collapses into algebra.

### 4. The solve-an-ODE recipe

1. **Transform** every term of the ODE (use the differentiation rule; initial conditions
   come along for free).
2. **Solve algebraically** for `Y(s)`.
3. **Partial-fraction** `Y(s)` into table-friendly pieces.
4. **Inverse-transform** each piece back to `y(t)`.

### 5. Partial fractions

To invert `Y(s) = N(s)/D(s)`, factor the denominator and split into simple terms:

```
(s+3)/((s+1)(s+2)) = A/(s+1) + B/(s+2)
```
**Cover-up method:** `A = (s+3)/(s+2)` evaluated at `s=−1` → `(2)/(1) = 2`;
`B = (s+3)/(s+1)` at `s=−2` → `(1)/(−1) = −1`. So it inverts to `2e^(−t) − e^(−2t)`.

The roots of the denominator `D(s)` are the **poles** — they set the modes `e^(pole·t)`,
exactly as in Topic 2. Laplace just bookkeeps the initial conditions automatically.

### 6. Final Value Theorem in practice

To find a system's steady-state value without solving fully: multiply by `s`, let `s→0`.
e.g. `Y(s) = 3/(s(s+1))` → `s·Y = 3/(s+1)` → at `s→0` gives `3`. (Matches the step response
rising to 3 from Topic 2.) **Only valid if the system is stable** (poles in left half-plane).

---

## Worked Examples

### Example 1 — Transform with initial conditions
Transform `y' + 2y = 0`, `y(0) = 5`.

`[sY(s) − y(0)] + 2Y(s) = 0` → `sY − 5 + 2Y = 0` → `Y(s)(s+2) = 5` → `Y(s) = 5/(s+2)`.
Inverse (table): **`y(t) = 5e^(−2t)`**. (Same answer as Topic 2, Example 1 — but pure algebra.)

### Example 2 — Step response of a first-order system
Solve `y' + y = 3·(unit step)`, `y(0)=0`.

Transform: `sY + Y = 3/s` → `Y(s) = 3/(s(s+1))`.
Partial fractions: `3/(s(s+1)) = A/s + B/(s+1)`. Cover-up: `A = 3/(s+1)|_{s=0}=3`;
`B = 3/s|_{s=−1} = −3`. So `Y = 3/s − 3/(s+1)`.
Inverse: **`y(t) = 3 − 3e^(−t) = 3(1 − e^(−t))`**. (Matches Topic 2, Example 3.)

Check with FVT: `s·Y = 3/(s+1) → 3` as `s→0`. ✓

### Example 3 — Capstone: 2nd-order ODE via Laplace
Solve `y'' + 2y' + 5y = 0`, `y(0)=1`, `y'(0)=0`.

Transform:
`[s²Y − s·y(0) − y'(0)] + 2[sY − y(0)] + 5Y = 0`
`s²Y − s − 0 + 2sY − 2 + 5Y = 0`
`Y(s²+2s+5) = s + 2`
`Y(s) = (s+2)/(s²+2s+5)`.

Complete the square in the denominator: `s²+2s+5 = (s+1)² + 4 = (s+1)² + 2²`.
Rewrite numerator around `(s+1)`: `(s+2) = (s+1) + 1`. So
```
Y(s) = (s+1)/((s+1)²+2²) + (1/2)·[2/((s+1)²+2²)]
```
Inverse (last two table rows, `a=1, ω=2`):
**`y(t) = e^(−t)cos 2t + 0.5·e^(−t)sin 2t`** — identical to Topic 2, Example 2. ✅

This is the **Phase 0 milestone**: same 2nd-order ODE solved by hand (Topic 2) and by
Laplace (here), and reproduced numerically in `code/03_laplace_transforms.py`.

---

## Problems

1. Find `L{4 + 3t}`.
2. Find `L{2e^(−3t)}`.
3. Find `L{sin 4t}` and `L{cos 4t}`.
4. Use the differentiation property to transform `y' + 3y = 0`, `y(0) = 2`, and find `Y(s)`.
5. Inverse-transform `Y(s) = 6/((s+1)(s+3))` using partial fractions.
6. Inverse-transform `Y(s) = 1/(s²+9)`.
7. Solve `y' + 4y = 8` (unit-step-scaled input), `y(0)=0`, via Laplace. Use FVT to check the steady state.
8. Solve `y'' + 4y = 0`, `y(0)=0`, `y'(0)=2`, via Laplace.

---

## Quiz

1. The Laplace transform converts:
   - (a) algebra into calculus  (b) differentiation into multiplication by `s`
   - (c) `s` into `t`  (d) poles into zeros

2. `L{f'(t)}` equals:
   - (a) `F(s)`  (b) `sF(s)`  (c) `sF(s) − f(0)`  (d) `F(s)/s`

3. The Laplace transform of the unit step is:
   - (a) `1`  (b) `1/s`  (c) `1/s²`  (d) `s`

4. The Laplace transform of a unit impulse `δ(t)` is:
   - (a) `0`  (b) `1`  (c) `1/s`  (d) `∞`

5. The poles of `Y(s)` are:
   - (a) roots of the numerator  (b) roots of the denominator
   - (c) always real  (d) the initial conditions

6. The Final Value Theorem `lim_(s→0) sF(s)` is valid only when:
   - (a) the input is a step  (b) `f(0)=0`  (c) the system is stable  (d) always

---

## Coding exercise

See [`code/03_laplace_transforms.py`](code/03_laplace_transforms.py): use **SymPy** to take
symbolic Laplace/inverse transforms and partial fractions, then confirm the capstone ODE
solution numerically and plot it against the closed-form result.

---

## Solutions to Problems

1. `L{4} + L{3t} = 4/s + 3/s²`.
2. `2/(s+3)`.
3. `sin 4t → 4/(s²+16)`; `cos 4t → s/(s²+16)`.
4. `sY − 2 + 3Y = 0` → `Y(s) = 2/(s+3)` (→ `y=2e^(−3t)`).
5. `6/((s+1)(s+3)) = A/(s+1)+B/(s+3)`. Cover-up: `A=6/(s+3)|_{−1}=3`, `B=6/(s+1)|_{−3}=−3`. → `3e^(−t) − 3e^(−3t)`.
6. `1/(s²+9) = (1/3)·3/(s²+3²)` → `(1/3) sin 3t`.
7. `sY + 4Y = 8/s` → `Y = 8/(s(s+4)) = A/s+B/(s+4)`, `A=8/4=2`, `B=8/(−4)=−2`. → `y=2(1−e^(−4t))`. FVT: `sY=8/(s+4)→2` as `s→0`. ✓ Steady state **2**.
8. `s²Y − 0 − 2 + 4Y = 0` → `Y=2/(s²+4)=(2/2)·2/(s²+2²)` → `y = sin 2t`.

## Answers to Quiz

1. (b)  2. (c)  3. (b)  4. (b)  5. (b)  6. (c)
