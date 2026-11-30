# Limit Order Book & Matching Engine

## Objective
Price-time priority, partial fills, cancellation and integer tick prices.

## Method
Orders cross when bid ≥ ask; execute at resting price, then consume FIFO at that price.

## Run from repository root
```sh
g++ -std=c++17 -Wall -Wextra projects/order-book/main.cpp -o order-book && ./order-book
```

## Validation
Run the repository test suite (`python -m pytest -q`) and C++ checks as applicable.

## Limitations
Single-threaded simulation; no exchange connectivity or persistence.

## Next steps
Extend the model, document experiments and independently verify results before presenting this as completed personal work.
