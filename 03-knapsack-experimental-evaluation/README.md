# 3. Knapsack optimisation: experimental evaluation

How do the knapsack algorithms behave when the *kind* of instance changes? Instance sets were generated in which one parameter is varied at a time (instance size, maximum cost and weight, capacity ratio, cost/weight correlation, granularity, item order), and four algorithms were measured on them:

- **Brute force** and **Branch & Bound**: complexity as the number of visited states.
- **Dynamic programming**: complexity as the number of computed table cells.
- **Cost/weight heuristic**: runtime and relative error against the dynamic programming optimum.

## Findings

- Brute force and Branch & Bound guarantee the optimum but become expensive quickly as instances grow. Branch & Bound is also sensitive to the order of the items, which makes it less robust.
- Dynamic programming scales efficiently and is robust across instance types, making it the best choice when an exact solution is needed for larger instances.
- The cost/weight heuristic is very fast and robust in most scenarios, but its accuracy drops for specific instance types, such as a strong correlation between cost and weight.

![Branch & Bound complexity vs instance size](figures/branch_bound/bb_instancesize_compl.png)

## Contents

| | |
|---|---|
| `notebooks/` | one notebook per algorithm; choose the experiment with `EXPERIMENT` at the top |
| `instances/<algorithm>/<experiment>/` | the generated instance sets, one file per parameter value (folder names as in the report) |
| `figures/<algorithm>/` | figures from the report |
| [`report.pdf`](report.pdf) | the full report |

The instances were made with the course's instance generator, which is not included in this repository.
