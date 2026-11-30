# PageRank & Graph Analytics

Educational research implementation · Python

## Research objective

Compute stationary importance on weighted directed graphs.

## Mathematical formulation

The transition matrix P normalises outgoing edge weights; dangling rows become uniform. The stationary vector solves x = αPᵀx + (1−α)1/n.

## Numerical implementation

Power iteration uses a dense matrix-vector product (O(n²) per iteration); a direct linear solve provides an independent reference (O(n³)).

## Reproduce

From the repository root, install dependencies with `python -m pip install -r requirements.txt`, then run:

```bash
python projects/pagerank/model.py
python -m pytest -q
python extended_experiments.py
```

## Validation protocol

Compare damping values and the L1 difference against the direct solution.

## Experimental results

Synthetic inputs only.

Direct reference L1 error: 3.07e-13.

![Computed experiment](experiment.png)

## Limitations

Dense storage is unsuitable for very large graphs; sparse matrices and personalised teleportation are natural extensions.

## References

Page et al., The PageRank Citation Ranking (1999).

## Development status

Research and learning implementation; not production software.
