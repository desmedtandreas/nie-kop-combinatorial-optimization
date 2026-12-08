# 1. Knapsack decision problem: exact solutions

**Question:** is there a subset of items with total weight ≤ capacity *M* and total value ≥ threshold *B*?

Two exact algorithms are compared on the NR (random) and ZR ('nasty') decision instances, with the number of recursive calls as the measure of computational complexity:

- **Brute force**: recursively include or exclude every item.
- **Branch & Bound**: the same recursion, but a branch is cut off as soon as the remaining items can no longer reach *B*.

Both are in [`kop/knapsack.py`](../kop/knapsack.py) (`knapsack_decision_bf`, `knapsack_decision_bb`).

## Findings

- Complexity grows exponentially with the instance size: instances of size 25 already took more than an hour for 500 instances.
- Instances differ a lot in difficulty; the maximum complexity is far above the average, and the hardest instances lie close to the constraints.
- Branch & Bound clearly lowers the *average* complexity on random instances, but barely the *maximum*: on the hardest instances both algorithms perform alike.

![Branch & Bound complexity on ZR instances](figures/bb/comp_compl_ZR.png)

## Contents

| | |
|---|---|
| `notebooks/experiments.ipynb` | runs brute force or Branch & Bound (`ALGORITHM`) on NR or ZR (`INSTANCE_SET`) and saves the result and call count per instance |
| `notebooks/analysis.ipynb` | average and maximum complexity per instance size, histogram of the complexity |
| `results/` | `<algorithm>/<instance set>/size_<n>_results.csv` |
| `figures/` | figures from the report |
| [`report.pdf`](report.pdf) | the full report |
