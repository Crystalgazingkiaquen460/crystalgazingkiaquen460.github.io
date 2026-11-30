# Reproducible experiment results

Synthetic inputs; no live market data.

## PageRank
| Damping | Scores | Iterations |
|---|---|---|
| 0.5 | [0.375, 0.3125, 0.3125] | 25 |
| 0.85 | [0.393617, 0.303191, 0.303191] | 47 |
| 0.95 | [0.397959, 0.30102, 0.30102] | 59 |
## Monte Carlo
Analytical benchmark: 10.450584.
| Paths | Price | Standard error | 95% interval |
|---|---|---|---|
| 1000 | 9.911980 | 0.448345 | [9.033223, 10.790736] |
| 10000 | 10.345182 | 0.147663 | [10.055763, 10.634601] |
| 100000 | 10.420541 | 0.046770 | [10.328872, 10.512210] |
## Portfolio optimisation
| Correlation | Weights | Volatility |
|---|---|---|
| -0.5 | [0.631579, 0.368421] | 0.119208 |
| 0 | [0.692308, 0.307692] | 0.166410 |
| 0.5 | [0.857143, 0.142857] | 0.196396 |
## Risk analytics
| Confidence | VaR | ES | Backtest exceedances |
|---|---|---|---|
| 0.95 | 0.016856 | 0.020975 | 45/750 |
| 0.99 | 0.023336 | 0.027066 | 13/750 |
## PDE convergence
| Grid steps (space and time) | Price | Absolute error |
|---|---|---|
| 40 | 10.160216 | 0.290368 |
| 80 | 10.374679 | 0.075904 |
| 160 | 10.428509 | 0.022075 |
| 320 | 10.443439 | 0.007145 |

## V4 local verification

27 Python tests passed; both C++ executables compiled with C++17, `-Wall -Wextra -Werror -O2` and passed their built-in checks. Browser demonstrations are separate implementations and have not undergone browser end-to-end testing. Earlier figures describe the original experiments, not the new extensions.
