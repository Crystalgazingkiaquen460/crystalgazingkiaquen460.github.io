# Quantitative Finance & Engineering

A collection of six educational reference implementations for independent study and extension. Not production trading software.

## Projects
- [PageRank & Graph Analytics](projects/pagerank/README.md) - Power iteration on directed graphs, including dangling nodes.
- [Derivatives Pricing Engine](projects/option-pricing/README.md) - Black–Scholes benchmark and seeded risk-neutral Monte Carlo with confidence intervals.
- [Limit Order Book & Matching Engine](projects/order-book/README.md) - Price-time priority, partial fills, cancellation and integer tick prices.
- [Portfolio Optimisation](projects/portfolio-optimisation/README.md) - Long-only minimum variance allocation using constrained optimisation.
- [Financial Risk Analytics](projects/risk-analytics/README.md) - Historical VaR, expected shortfall and rolling out-of-sample exceedances.
- [PDE Option Pricing Solver](projects/pde-pricing/README.md) - Implicit finite differences for the Black–Scholes PDE with tridiagonal solves.

## Setup
```sh
python -m pip install -r requirements.txt
python -m pytest -q
g++ -std=c++17 -Wall -Wextra -Werror projects/order-book/main.cpp -o order-book
./order-book
```

## Provenance
These reference implementations were generated with assistance for learning. Review, extend and document your own contributions before claiming authorship.

## Reproducible experiments
Run `python experiments.py` to regenerate [numerical results](RESULTS.md). Inputs are synthetic.

## V4 extensions

Open [the browser laboratory](lab.html) for six interactive demonstrations. Extended Python implementations are in each project’s `advanced.py`; the C++ replay engine is in `projects/order-book/replay.cpp`. These are educational reference implementations for ongoing study, not production trading systems.

Run `python -m pytest -q` from the root. See individual project notes for examples and limitations.
