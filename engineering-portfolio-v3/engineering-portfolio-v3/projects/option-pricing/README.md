# Derivatives Pricing Engine

Educational research implementation · Python

## Research objective

Price European calls using three independent methods and evaluate sensitivities.

## Mathematical formulation

Under the risk-neutral measure, S(T)=S(0) exp((r−σ²/2)T+σ√T Z). The discounted expected payoff is E[e^(−rT) max(S(T)−K,0)].

## Numerical implementation

Black–Scholes is the analytical benchmark; Monte Carlo estimates the mean and standard error; the CRR tree discounts risk-neutral successor values backwards. Greeks are analytical derivatives, with vega and rho per unit change.

## Reproduce

From the repository root, install dependencies with `python -m pip install -r requirements.txt`, then run:

```bash
python projects/option-pricing/model.py
python -m pytest -q
python extended_experiments.py
```

## Validation protocol

Compare tree and Monte Carlo estimates with the analytical value; check delta by central finite differences.

## Experimental results

Synthetic inputs only.

Black–Scholes: 10.450584; CRR (1000 steps): 10.448584.

{'delta': 0.6368306511756191, 'gamma': 0.018762017345846895, 'vega': 37.52403469169379, 'theta': -6.414027546438197, 'rho': 53.232481545376345}

![Computed experiment](experiment.png)

## Limitations

Constant volatility, no dividends, European exercise; confidence intervals are approximate and not a guarantee.

## References

Black and Scholes (1973); Cox, Ross and Rubinstein (1979); Glasserman, Monte Carlo Methods in Financial Engineering (2004).

## Development status

Research and learning implementation; not production software.
