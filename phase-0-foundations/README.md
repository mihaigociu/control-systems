# Phase 0 — Mathematical Foundations

The math toolkit the rest of the control-systems curriculum depends on. Work through the
five topics **in order** — each builds on the previous one.

## Topics

| # | Topic | Notes | Code |
|---|-------|-------|------|
| 1 | Complex numbers & the complex plane | [01-complex-numbers.md](01-complex-numbers.md) | [code/01_complex_numbers.py](code/01_complex_numbers.py) |
| 2 | Differential equations | [02-differential-equations.md](02-differential-equations.md) | [code/02_differential_equations.py](code/02_differential_equations.py) |
| 3 | Laplace transforms | [03-laplace-transforms.md](03-laplace-transforms.md) | [code/03_laplace_transforms.py](code/03_laplace_transforms.py) |
| 4 | Linear algebra | [04-linear-algebra.md](04-linear-algebra.md) | [code/04_linear_algebra.py](code/04_linear_algebra.py) |
| 5 | Basic signals | [05-signals.md](05-signals.md) | [code/05_signals.py](code/05_signals.py) |

## How each topic file is organized

1. **Concepts** — the explanation, with the control-systems "why does this matter" angle.
2. **Worked examples** — fully solved, step by step.
3. **Problems** — practice by hand; full solutions at the bottom of the file.
4. **Quiz** — quick multiple-choice self-check; answers at the bottom.
5. **Coding exercise** — pointer to the matching Python file.

## Working the coding exercises

Activate the project virtual environment first:

```bash
source venv/bin/activate          # from the repo root
python phase-0-foundations/code/01_complex_numbers.py
```

Each code file has two parts:
- **DEMO** — runnable examples you can read and execute immediately.
- **EXERCISES** — functions with `TODO` and `raise NotImplementedError`. Fill them in,
  then run the file; a small self-check at the bottom tells you if your answers are right.

Prefer Jupyter? Launch `jupyter notebook` and paste sections into cells.

## Milestone for Phase 0

> **Solve a 2nd-order ODE both by hand and via the Laplace transform**, then reproduce the
> solution numerically in Python and plot it.

This is covered by the worked examples in topics 2 and 3 and the capstone exercise in
`code/03_laplace_transforms.py`.

## Suggested pace

~2 weeks. Roughly 2–3 days per topic: one pass on concepts + worked examples, one pass on
problems + quiz, one pass on the coding exercise.
