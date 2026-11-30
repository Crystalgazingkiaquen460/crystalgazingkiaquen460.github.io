# PDE Option Pricing Solver

## Objective
Implicit finite differences for the Black–Scholes PDE with tridiagonal solves.

## Method
In time-to-maturity τ, Vτ=½σ²S²VSS+rSVS−rV. Backward Euler produces a tridiagonal system.

## Run from repository root
```sh
python projects/pde-pricing/model.py
```

## Validation
Run the repository test suite (`python -m pytest -q`) and C++ checks as applicable.

## Limitations
European calls, constant coefficients and truncated spatial domain.

## Next steps
Extend the model, document experiments and independently verify results before presenting this as completed personal work.
