# Portfolio Optimisation

Educational research implementation · Python

## Research objective

Find long-only efficient allocations under synthetic expected returns and covariance.

## Mathematical formulation

Minimise wᵀΣw subject to sum(w)=1, w≥0 and optionally μᵀw=target. Covariance must be positive semidefinite.

## Numerical implementation

SLSQP solves the constrained quadratic objective. The frontier starts at the global minimum variance portfolio and ends at the maximum expected return.

## Reproduce

From the repository root, install dependencies with `python -m pip install -r requirements.txt`, then run:

```bash
python projects/portfolio-optimisation/model.py
python -m pytest -q
python extended_experiments.py
```

## Validation protocol

Check weights, target returns and volatility; plot the efficient frontier.

## Experimental results

Synthetic inputs only.

Minimum variance point: (0.0743137509673749, 0.16389858174521027, [0.5882353649316885, 0.254901323775463, 0.15686331129284864]); maximum return point: (0.14, 0.34641016151377546, [6.270096332904223e-18, 0.0, 1.0]).

![Computed experiment](experiment.png)

## Limitations

Estimated returns and covariance are uncertain; no transaction costs, turnover constraints or out-of-sample validation.

## References

Markowitz, Portfolio Selection (1952).

## Development status

Research and learning implementation; not production software.
