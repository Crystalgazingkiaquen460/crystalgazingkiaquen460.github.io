# Limit Order Book & Matching Engine

## Objective
Simulate a single-instrument continuous double auction with integer price ticks and quantities.

## Architecture
Ordered maps index bid and ask price levels; FIFO deques store resting orders. A set rejects reused order IDs. Incoming orders execute against the best eligible opposing price, then join the resting book if quantity remains. Execution uses the maker price.

## Complexity
Best-price access is constant time; inserting or removing a price level costs O(log L) for L levels. Cancellation scans resting orders, O(N) worst case. A production design would use an ID-to-order index and stable iterators.

## Build and validate
```bash
g++ -std=c++17 -O2 -Wall -Wextra projects/order-book/main.cpp -o book
./book
```
Assertions cover price priority, FIFO, partial fills, cancellation and duplicate IDs. The executable also times 100,000 submissions on an alternating crossing-order workload.

## Benchmark
100000 submissions in 0.0147221 seconds (single-thread synthetic workload)
Matching, FIFO, partial fills, cancellation and duplicate-ID checks passed

Timing is machine-dependent, includes assertion checks and does not represent exchange latency. No network, persistence, concurrency, market orders or regulatory controls are implemented.

## Further work
Indexed cancellation, randomized invariant tests, market-depth snapshots and percentile latency under varied workloads.
