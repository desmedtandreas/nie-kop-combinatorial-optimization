# 4. Knapsack optimisation: simulated annealing

Simulated annealing for the knapsack problem: start from a random selection, repeatedly flip one item in or out, always accept improvements and accept worse states with a probability that shrinks as the temperature cools. Overweight states are penalised. Implemented in [`kop/knapsack.py`](../kop/knapsack.py) (`simulated_annealing`).

The experiments measure the influence of each parameter on runtime and relative error, on the NK instances of size 35:

- start temperature
- final temperature
- cooling coefficient
- number of inner iterations per temperature, *N = k · instance size*

## Findings

- Start temperatures above 2000 increase the runtime with diminishing returns in quality.
- Final temperatures below 100 cost runtime without a proportional improvement.
- Slower cooling gives better results at the cost of longer computations.
- Quality improves significantly up to *k* = 0.8, after which the runtime grows disproportionately. Scaling *N* with the instance size keeps the algorithm usable across instance sizes.

![Influence of the cooling coefficient](figures/alpha.png)

## Contents

| | |
|---|---|
| `notebooks/experiments.ipynb` | varies one parameter (`parameter`, `values`) and plots runtime against relative error |
| `figures/` | figures from the report |
| [`report.pdf`](report.pdf) | the full report |

The NK instances are in [`data/knapsack/NK`](../data/knapsack/NK).
