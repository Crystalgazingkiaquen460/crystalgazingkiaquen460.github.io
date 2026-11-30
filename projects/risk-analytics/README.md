# Financial Risk Analytics

## Objective
Historical VaR, expected shortfall and rolling out-of-sample exceedances.

## Method
Loss L=−return. VaR is an empirical quantile; ES averages the worst tail with fractional boundary weight.

## Run from repository root
```sh
python projects/risk-analytics/model.py
```

## Validation
Run the repository test suite (`python -m pytest -q`) and C++ checks as applicable.

## Limitations
Historical scenarios are not forecasts; small samples produce unstable tails.

## Next steps
Extend the model, document experiments and independently verify results before presenting this as completed personal work.
