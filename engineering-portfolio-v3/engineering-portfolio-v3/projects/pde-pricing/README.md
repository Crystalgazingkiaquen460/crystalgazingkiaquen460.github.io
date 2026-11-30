# PDE Option Pricing Solver

Educational research implementation · Python

## Research objective

Solve the Black–Scholes PDE with implicit Euler and Crank–Nicolson.

## Mathematical formulation

In time to maturity τ, Vτ = σ²S²VSS/2 + rSVS − rV. Initial payoff max(S−K,0); boundaries V(0)=0 and V(Smax)=Smax−Ke^(−rτ).

## Numerical implementation

Central spatial differences produce a tridiagonal operator. Implicit Euler and theta=1/2 Crank–Nicolson solve a banded linear system at each time step.

## Reproduce

From the repository root, install dependencies with `python -m pip install -r requirements.txt`, then run:

```bash
python projects/pde-pricing/model.py
python -m pytest -q
python extended_experiments.py
```

## Validation protocol

Compare absolute errors against Black–Scholes over successively finer grids.

## Experimental results

Synthetic inputs only.

Analytical benchmark: 10.450584; CN fine grid: 10.446724.

![Computed experiment](experiment.png)

## Limitations

Finite domain truncation, interpolation and nonsmooth payoff affect convergence; no American exercise or adaptive mesh.

## References

Wilmott, Howison and Dewynne, The Mathematics of Financial Derivatives (1995).

## Development status

Research and learning implementation; not production software.
