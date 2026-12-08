# NIE-KOP: Combinatorial Optimization

Homework assignments for **NIE-KOP (Combinatorial Optimization)** at the Faculty of Information Technology, Czech Technical University in Prague (2025).

Five assignments on two NP-hard problems, the **0/1 knapsack problem** and **weighted MAX-SAT**. They cover exact algorithms, heuristics, an approximation scheme and simulated annealing, each evaluated experimentally and written up in a report.

| # | Assignment | Methods | Report |
|---|---|---|---|
| 1 | [Knapsack decision problem: exact solutions](01-knapsack-decision-exact) | Brute force, Branch & Bound | [PDF](01-knapsack-decision-exact/report.pdf) |
| 2 | [Knapsack optimisation: exact and approximation methods](02-knapsack-exact-and-approximation) | Branch & Bound, dynamic programming, cost/weight heuristics, FPTAS | [PDF](02-knapsack-exact-and-approximation/report.pdf) |
| 3 | [Knapsack optimisation: experimental evaluation](03-knapsack-experimental-evaluation) | Complexity and robustness of brute force, Branch & Bound, dynamic programming and the cost/weight heuristic on generated instances | [PDF](03-knapsack-experimental-evaluation/report.pdf) |
| 4 | [Knapsack optimisation: simulated annealing](04-knapsack-simulated-annealing) | Simulated annealing, influence of its parameters | [PDF](04-knapsack-simulated-annealing/report.pdf) |
| 5 | [Weighted MAX-SAT: simulated annealing](05-weighted-maxsat-simulated-annealing) | Simulated annealing with penalties, restarts and clause-guided moves; white box tuning and black box evaluation | [PDF](05-weighted-maxsat-simulated-annealing/report.pdf) |

## Structure

```
├── kop/                    the algorithms, shared by all assignments
│   ├── knapsack.py         brute force, Branch & Bound, dynamic programming, heuristics, FPTAS, simulated annealing
│   ├── maxsat.py           weighted MAX-SAT: reading instances, clause checks, simulated annealing
│   └── instances.py        reading knapsack instance and solution files
├── data/
│   ├── knapsack/           NK, ZKC, ZKW (optimisation) and NR, ZR (decision) instance sets
│   └── maxsat/             wuf instance sets A, M, N, Q, R with known optima
├── 01-…/ … 05-…/           one folder per assignment:
│   ├── README.md           assignment, approach and main findings
│   ├── report.pdf
│   ├── notebooks/          experiments and plots, importing the algorithms from kop/
│   ├── results/            experiment output (where saved)
│   └── figures/            the figures used in the report
└── requirements.txt
```

The algorithms live in `kop/`; the notebooks only run experiments and make plots. The instance sets were provided by the course. The instances in assignment 3 were made with the course's instance generator, which is not included here.

## Running the notebooks

```bash
pip install -r requirements.txt
jupyter notebook
```

Open a notebook from its own `notebooks/` folder: paths to the data and the `kop/` package are resolved from there. Each notebook has its settings (algorithm, instance set, parameter values) at the top.

The full experiments are slow, because everything is plain Python and runs over hundreds of instances per set. Lower the instance sizes or ranges at the top of a notebook for a quick run.
