# Topic 4 — Linear Algebra

## Why this matters for control

Classical control (Phases 1–3) works one input, one output, in the `s`-domain. **Modern
control** (Phase 4) describes a system by its internal **state vector** and a set of
matrices `(A, B, C, D)`. There, *everything* is linear algebra: the system's dynamics live
in the matrix `A`, and — the key link — **the eigenvalues of `A` are the poles of the
system**. Stability, response speed, and oscillation all read off the eigenvalues. Get
comfortable with matrices and eigenvalues now and state-space will feel natural later.

---

## Concepts

### 1. Vectors and matrices

- A **vector** `x ∈ ℝⁿ` is an ordered list of numbers — in control, the *state* (e.g.
  position and velocity: `x = [p, v]ᵀ`).
- A **matrix** `A ∈ ℝ^(m×n)` is a linear map: `x ↦ Ax`. It rotates/scales/shears vectors.

### 2. Matrix operations

| Operation | Notes |
|-----------|-------|
| Addition | element-wise; same shape |
| Scalar multiply | element-wise |
| **Matrix multiply** `AB` | `(m×n)(n×p) = (m×p)`; **not commutative** (`AB ≠ BA`) |
| Transpose `Aᵀ` | flip rows/columns |
| Identity `I` | `AI = IA = A` |
| **Inverse** `A⁻¹` | `AA⁻¹ = I`; exists iff `det(A) ≠ 0` |

Matrix multiply is the core: the state update `x_next = A·x` *is* a matrix-vector product.

### 3. Determinant

`det(A)` is a scalar measuring how the map scales volume.
- `det(A) = 0` → matrix is **singular** (no inverse), columns are linearly dependent.
- 2×2: `det([[a,b],[c,d]]) = ad − bc`.

### 4. Linear independence, rank, vector spaces

- Vectors are **linearly independent** if none is a combination of the others.
- **Rank** = number of independent rows/columns = dimension of the space they span.
- **Full rank** matrices are invertible (square case). Rank shows up directly in control as
  the test for **controllability** and **observability** in Phase 4.

### 5. Eigenvalues and eigenvectors — the heart of it

For a square matrix `A`, a nonzero vector `v` and scalar `λ` form an
**eigenvector/eigenvalue** pair if:

```
A·v = λ·v
```

Meaning: `A` acts on `v` by pure scaling (no change in direction). Find `λ` from the
**characteristic equation**:

```
det(A − λI) = 0
```

> **The control-theory link:** for a state-space system `ẋ = Ax + Bu`, the eigenvalues of
> `A` are exactly the **poles** of the system. So:
> - all eigenvalues have **negative real part** → stable (same left-half-plane rule as Topic 1)
> - complex eigenvalues → oscillatory modes
> - eigenvalue real part → decay/growth rate

This is why this whole topic exists: eigenvalues *are* poles, just computed from a matrix
instead of a transfer-function denominator.

### 6. Computing eigenvalues (2×2)

For `A = [[a,b],[c,d]]`, the characteristic equation is:
```
λ² − (a+d)·λ + (ad − bc) = 0
λ² − trace(A)·λ + det(A) = 0
```
where `trace(A) = a+d`. Solve the quadratic for the two eigenvalues.

---

## Worked Examples

### Example 1 — Matrix multiply
`A = [[1,2],[3,4]]`, `x = [5, 6]ᵀ`. Then
`Ax = [1·5 + 2·6, 3·5 + 4·6]ᵀ = [17, 39]ᵀ`.

### Example 2 — Determinant and inverse (2×2)
`A = [[2,1],[1,2]]`. `det = 2·2 − 1·1 = 3 ≠ 0`, so invertible.
`A⁻¹ = (1/det)·[[d,−b],[−c,a]] = (1/3)·[[2,−1],[−1,2]]`.

### Example 3 — Eigenvalues, stable system
`A = [[0, 1], [−2, −3]]` (a typical 2nd-order state matrix).
- `trace = 0 + (−3) = −3`, `det = 0·(−3) − 1·(−2) = 2`.
- Characteristic eq: `λ² − (−3)λ + 2 = λ² + 3λ + 2 = 0` → `(λ+1)(λ+2)=0` → `λ = −1, −2`.
- Both negative real → **stable**, non-oscillatory (real eigenvalues). Note these are
  exactly the roots you'd get from the ODE `y'' + 3y' + 2y = 0`. Same poles, two methods.

### Example 4 — Complex eigenvalues, oscillation
`A = [[0,1],[−5,−2]]`. `trace = −2`, `det = 5`.
`λ² + 2λ + 5 = 0` → `λ = −1 ± j2`. Negative real part → **stable**; nonzero imaginary part
→ **oscillatory** (decaying oscillation). Matches the ODE `y'' + 2y' + 5y = 0` from Topics 2–3.

---

## Problems

1. Multiply `A = [[2,0],[1,3]]` by `x = [4, −1]ᵀ`.
2. Compute `AB` and `BA` for `A=[[1,1],[0,1]]`, `B=[[1,0],[1,1]]`. Are they equal?
3. Find `det` of `[[3,2],[6,4]]`. Is the matrix invertible?
4. Find the inverse of `[[4,3],[3,2]]` (or state it doesn't exist).
5. Find the eigenvalues of `A = [[2,0],[0,−5]]` (diagonal — read them off).
6. Find the eigenvalues of `A = [[0,1],[−6,−5]]`. Is the system stable?
7. Find the eigenvalues of `A = [[0,1],[−4,0]]`. Describe the resulting motion.
8. A state matrix has eigenvalues `+1` and `−3`. Is the system stable? Explain.

---

## Quiz

1. Matrix multiplication is:
   - (a) always commutative  (b) generally **not** commutative  (c) only defined for square matrices  (d) the same as element-wise multiply

2. A square matrix is invertible if and only if its determinant is:
   - (a) positive  (b) zero  (c) nonzero  (d) equal to 1

3. An eigenvector `v` of `A` satisfies:
   - (a) `Av = 0`  (b) `Av = v`  (c) `Av = λv`  (d) `Aᵀv = v`

4. In a state-space model `ẋ = Ax + Bu`, the poles equal the:
   - (a) entries of `B`  (b) eigenvalues of `A`  (c) determinant of `A`  (d) rank of `A`

5. The characteristic equation of `A` is:
   - (a) `det(A) = 0`  (b) `det(A − λI) = 0`  (c) `Av = 0`  (d) `trace(A) = 0`

6. A state-space system is stable when all eigenvalues of `A` have:
   - (a) positive real part  (b) negative real part  (c) zero imaginary part  (d) magnitude > 1

---

## Coding exercise

See [`code/04_linear_algebra.py`](code/04_linear_algebra.py): do matrix operations with
NumPy, compute eigenvalues with `numpy.linalg.eig`, and write an `is_stable()` function that
decides stability from a state matrix `A` — then confirm it agrees with the transfer-function
poles for the same system.

---

## Solutions to Problems

1. `[2·4 + 0·(−1), 1·4 + 3·(−1)]ᵀ = [8, 1]ᵀ`.
2. `AB = [[2,1],[1,1]]`, `BA = [[1,1],[1,2]]`. **Not equal** — multiplication doesn't commute.
3. `det = 3·4 − 2·6 = 0`. **Not invertible** (singular).
4. `det = 4·2 − 3·3 = −1`. `A⁻¹ = (1/−1)[[2,−3],[−3,4]] = [[−2,3],[3,−4]]`.
5. Diagonal → eigenvalues are the diagonal entries: `λ = 2, −5`.
6. `λ² + 5λ + 6 = 0` → `(λ+2)(λ+3)=0` → `λ=−2,−3`. Both negative → **stable**.
7. `λ² + 4 = 0` → `λ = ±j2`. Pure imaginary → **undamped oscillation** at 2 rad/s, never decays (marginally stable).
8. **Unstable** — the eigenvalue `+1` has positive real part, producing a growing `e^(t)` mode. One unstable mode is enough to make the whole system unstable.

## Answers to Quiz

1. (b)  2. (c)  3. (c)  4. (b)  5. (b)  6. (b)
