# PageRank & Graph Analytics

## Objective
Power iteration on directed graphs, including dangling nodes.

## Method
Stationary distribution: p = d Pᵀp + (1−d)u.

## Run from repository root
```sh
python projects/pagerank/model.py
```

## Validation
Run the repository test suite (`python -m pytest -q`) and C++ checks as applicable.

## Limitations
Dense matrices limit scalability; damping must be between zero and one.

## Next steps
Extend the model, document experiments and independently verify results before presenting this as completed personal work.
