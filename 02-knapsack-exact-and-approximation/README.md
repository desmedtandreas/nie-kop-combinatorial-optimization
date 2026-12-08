# 2. Knapsack optimisation: exact and approximation methods

Finding the maximum value that fits in the knapsack, compared on runtime and accuracy on the NK, ZKC and ZKW instance sets (sizes 4 to 40):

- **Exact:** Branch & Bound, dynamic programming (decomposition by capacity).
- **Approximate:** simple cost/weight heuristic (greedy by value/weight ratio), extended heuristic (best of the greedy solution and the single most valuable item), and an **FPTAS** (dynamic programming by cost on scaled values, with a chosen maximum error ε).

All algorithms are in [`kop/knapsack.py`](../kop/knapsack.py).

## Findings

- Branch & Bound's runtime grows exponentially with the instance size; dynamic programming grows only slightly (pseudo-polynomial, O(n·M)); the cost/weight heuristic is almost instant.
- The simple heuristic keeps the average error below 20% on NK and ZKC, but on ZKW instances its maximum error approaches 100%.
- The extended heuristic fixes those outliers: its maximum error never exceeded 50%, in line with its theoretical guarantee.
- The FPTAS is faster than exact dynamic programming for every ε tested, and gets faster as the allowed error grows.

![Runtime comparison](figures/runtime_comp.png)

## Contents

| | |
|---|---|
| `notebooks/experiments.ipynb` | runs every algorithm on all instance sets and saves solutions, runtimes and relative errors |
| `notebooks/analysis.ipynb` | runtime and error plots per algorithm and instance set |
| `results/` | one CSV per algorithm and instance set |
| `figures/` | figures from the report |
| [`report.pdf`](report.pdf) | the full report |
