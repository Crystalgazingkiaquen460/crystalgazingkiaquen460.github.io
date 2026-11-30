# Portfolio Optimisation

## Objective
Long-only minimum variance allocation using constrained optimisation.

## Method
Minimise wᵀΣw subject to sum(w)=1 and w≥0.

## Run from repository root
```sh
python projects/portfolio-optimisation/model.py
```

## Validation
Run the repository test suite (`python -m pytest -q`) and C++ checks as applicable.

## Limitations
Covariance is assumed known; no transaction costs or estimation uncertainty.

## Next steps
Extend the model, document experiments and independently verify results before presenting this as completed personal work.
