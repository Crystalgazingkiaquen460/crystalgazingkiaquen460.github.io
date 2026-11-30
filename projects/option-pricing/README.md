# Derivatives Pricing Engine

## Objective
Black–Scholes benchmark and seeded risk-neutral Monte Carlo with confidence intervals.

## Method
Risk-neutral terminal price: S(T)=S(0) exp((r−σ²/2)T+σ√T Z). Discount the call payoff.

## Run from repository root
```sh
python projects/option-pricing/model.py
```

## Validation
Run the repository test suite (`python -m pytest -q`) and C++ checks as applicable.

## Limitations
European calls only; constant volatility and rates.

## Next steps
Extend the model, document experiments and independently verify results before presenting this as completed personal work.
