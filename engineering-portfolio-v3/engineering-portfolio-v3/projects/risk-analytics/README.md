# Financial Risk Analytics

Educational research implementation · Python

## Research objective

Estimate downside risk and compare historical and Gaussian assumptions.

## Mathematical formulation

Loss L=−R; VaR is the confidence quantile of L and ES averages the worst tail mass. Gaussian ES uses the normal density at the quantile.

## Numerical implementation

Historical risk sorts losses and uses fractional tail weights. Rolling backtests use only preceding observations. Stress tests calculate −wᵀshock.

## Reproduce

From the repository root, install dependencies with `python -m pip install -r requirements.txt`, then run:

```bash
python projects/risk-analytics/model.py
python -m pytest -q
python extended_experiments.py
```

## Validation protocol

Compare historical and Gaussian VaR across confidence levels and inspect rolling exceedances.

## Experimental results

Synthetic inputs only.

{'observations': 1750, 'exceedances': 87, 'rate': 0.04971428571428571}

![Computed experiment](experiment.png)

## Limitations

Synthetic returns are not market evidence; Gaussian tails may underestimate extreme losses; exceedance counts alone do not validate a model.

## References

McNeil, Frey and Embrechts, Quantitative Risk Management (2015).

## Development status

Research and learning implementation; not production software.
