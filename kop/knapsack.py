"""Knapsack algorithms: exact, heuristic, approximation and simulated annealing.

All optimisation functions take lists of item weights and values (costs) and the
knapsack capacity.
"""

import math
import random
from itertools import combinations

# ---------------------------------------------------------------- decision version (homework 1)


def knapsack_decision_bf(weights, values, capacity, n, B, call_count):
    """Is there a subset with weight <= capacity and value >= B? Brute force recursion.
    call_count[0] counts the recursive calls (the complexity measure)."""
    call_count[0] += 1  # Increment the call count
    if B == 0:
        return True
    if n == 0 or capacity == 0:
        return False
    if values[n - 1] >= B and weights[n - 1] <= capacity:
        return True
    if weights[n - 1] > capacity:
        return knapsack_decision_bf(weights, values, capacity, n - 1, B, call_count)
    exclude_item = knapsack_decision_bf(weights, values, capacity, n - 1, B, call_count)
    include_item = knapsack_decision_bf(weights, values, capacity - weights[n - 1], n - 1, B - values[n - 1], call_count)
    return exclude_item or include_item


def knapsack_decision_bb(weights, values, capacity, n, B, call_count):
    """Decision version with Branch & Bound: prune when the remaining items cannot reach B."""
    call_count[0] += 1  # Increment the call count
    if sum(values[:n]) < B:
        return False
    if B == 0:
        return True
    if n == 0 or capacity == 0:
        return False
    if values[n - 1] >= B and weights[n - 1] <= capacity:
        return True
    if weights[n - 1] > capacity:
        return knapsack_decision_bb(weights, values, capacity, n - 1, B, call_count)
    exclude_item = knapsack_decision_bb(weights, values, capacity, n - 1, B, call_count)
    include_item = knapsack_decision_bb(weights, values, capacity - weights[n - 1], n - 1, B - values[n - 1], call_count)
    return exclude_item or include_item


# ---------------------------------------------------------------- exact methods


def knapsack_brute_force(weights, values, capacity):
    """Tries every subset. Returns (optimal value, number of subsets evaluated)."""
    n = len(weights)
    max_value = 0
    subset_count = 0  # Counter for subsets

    # Generate all possible combinations of items
    for i in range(1, n + 1):
        for subset in combinations(range(n), i):
            subset_count += 1
            total_weight = sum(weights[j] for j in subset)
            total_value = sum(values[j] for j in subset)
            if total_weight <= capacity:
                max_value = max(max_value, total_value)

    return max_value, subset_count


def ks_branch_bound(weights, values, capacity):
    """Depth-first Branch & Bound: cuts branches that are overweight or cannot beat the
    best solution so far. Returns (optimal value, item selection, number of visited states)."""
    count = [0]
    n = len(weights)
    solution = {
        "value": 0,
        "subset": [0] * n,
    }

    def recursion(index, current_value, current_weight, subset):
        count[0] += 1
        if current_weight > capacity:
            return
        if index == n:
            if current_value > solution["value"]:
                solution["value"] = current_value
                solution["subset"] = subset[:]
            return
        if current_value + sum(values[index:]) <= solution["value"]:
            return
        subset[index] = 1
        recursion(index + 1, current_value + values[index], current_weight + weights[index], subset)
        subset[index] = 0
        recursion(index + 1, current_value, current_weight, subset)

    recursion(0, 0, 0, solution["subset"])

    return solution["value"], solution["subset"], count[0]


def ks_dynamic_programming_cap(weights, values, capacity):
    """Dynamic programming by capacity (table items x capacity).
    Returns (optimal value, item selection, number of table cells computed)."""
    n = len(weights)
    count = [0]
    dp = [[0 for x in range(capacity + 1)] for x in range(n + 1)]
    for i in range(n + 1):
        for j in range(capacity + 1):
            count[0] += 1
            if i == 0 or j == 0:
                dp[i][j] = 0
            elif weights[i - 1] <= j:
                dp[i][j] = max(values[i - 1] + dp[i - 1][j - weights[i - 1]], dp[i - 1][j])
            else:
                dp[i][j] = dp[i - 1][j]

    # Solution reconstruction
    i = n
    j = capacity
    subset = [0] * n
    while i > 0 and j > 0:
        if dp[i][j] != dp[i - 1][j]:
            subset[i - 1] = 1
            j -= weights[i - 1]
        i -= 1

    return dp[n][capacity], subset, count[0]


def ks_dynamic_programming_cost(weights, values, capacity):
    """Dynamic programming by cost: minimal weight for every reachable total value.
    Returns (optimal value, item selection). Used by the FPTAS."""
    n = len(weights)
    max_cost = sum(v for v, w in zip(values, weights) if w <= capacity)
    dp = [[0 for x in range(max_cost + 1)] for x in range(n + 1)]
    for i in range(n + 1):
        for j in range(max_cost + 1):
            if i == 0:
                if j == 0:
                    dp[i][j] = 0
                else:
                    dp[i][j] = math.inf
            elif values[i - 1] <= j:
                dp[i][j] = min(weights[i - 1] + dp[i - 1][j - values[i - 1]], dp[i - 1][j])
            else:
                dp[i][j] = dp[i - 1][j]

    # Find cost for dp[n][j] <= capacity and reconstruct solution
    j = max_cost
    while dp[n][j] > capacity:
        j -= 1
    cost = j

    subset = [0] * n
    for i in range(n, 0, -1):
        if dp[i][j] != dp[i - 1][j]:
            subset[i - 1] = 1
            j -= values[i - 1]

    return cost, subset


# ---------------------------------------------------------------- heuristics and approximation


def ks_simple_heuristic(weights, values, capacity):
    """Greedy: add items in order of decreasing value/weight ratio while they fit.
    Returns (value, item selection)."""
    n = len(weights)
    order = sorted(range(n), key=lambda x: values[x] / weights[x], reverse=True)
    current_weight = 0

    solution = {
        "value": 0,
        "subset": [0] * n,
    }

    for i in order:
        if current_weight + weights[i] <= capacity:
            current_weight += weights[i]
            solution["value"] += values[i]
            solution["subset"][i] = 1

    return solution["value"], solution["subset"]


def ks_extended_heuristic(weights, values, capacity):
    """Best of the greedy solution and the single most valuable item that fits.
    Returns (value, item selection)."""
    n = len(weights)
    order = sorted(range(n), key=lambda x: values[x], reverse=True)

    single_sol = {
        "value": 0,
        "subset": [0] * n,
    }

    heur_sol = {
        "value": 0,
        "subset": [0] * n,
    }

    for i in order:
        if weights[i] <= capacity:
            single_sol["value"] = values[i]
            single_sol["subset"][i] = 1
            break

    heur_sol["value"], heur_sol["subset"] = ks_simple_heuristic(weights, values, capacity)

    if single_sol["value"] >= heur_sol["value"]:
        return single_sol["value"], single_sol["subset"]
    else:
        return heur_sol["value"], heur_sol["subset"]


def ks_fptas(weights, values, capacity, epsilon):
    """FPTAS: scale the values down by K = epsilon * c_max / n and solve exactly with
    dynamic programming by cost. Returns (item selection, approximate value)."""
    n = len(weights)
    order = sorted(range(n), key=lambda x: values[x], reverse=True)
    c_MAX = 0
    for i in order:
        if weights[i] <= capacity:
            c_MAX = values[i]
            break

    if c_MAX == 0:
        return [0] * n, 0

    K = (epsilon * c_MAX) / n
    values_adj = [math.floor(v / K) for v in values]

    max_cost, best_solution = ks_dynamic_programming_cost(weights, values_adj, capacity)

    return best_solution, max_cost * K


# ---------------------------------------------------------------- simulated annealing (homework 4)


def random_neighbor(state):
    """Flip one random item in or out of the knapsack."""
    new = state.copy()
    i = random.randint(0, len(state) - 1)
    new[i] = 1 - new[i]
    return new


def simulated_annealing(weights, values, capacity, t_start, t_final, k, alpha):
    """Simulated annealing with a penalty for overweight states.

    t_start / t_final: start and final temperature, alpha: cooling coefficient,
    k: inner iterations per temperature as a factor of the instance size (N = k * n).
    Returns (best item selection, best value)."""
    if capacity <= 0:
        return [0 for _ in range(len(weights))], 0

    # Number of items
    instance_size = len(weights)

    # Generate initial state
    random.seed(42)
    state = [random.randint(0, 1) for _ in range(instance_size)]
    weight = sum(w * s for w, s in zip(weights, state))
    cost = sum(v * s for v, s in zip(values, state)) - max(5000 * (weight - capacity), 0)

    # Initialize best solution found
    best_state = [0 for _ in range(instance_size)]
    best_cost = 0

    # Initialize temperature and number of iterations
    N = round(k * instance_size)
    t = t_start

    while t > t_final:
        for _ in range(N):
            # Generate a random neighbor
            new = random_neighbor(state)
            weight_new = sum(w * s for w, s in zip(weights, new))
            cost_new = sum(v * s for v, s in zip(values, new)) - max(5000 * (weight_new - capacity), 0)

            # Either accept or reject the new state
            delta = cost_new - cost
            if delta > 0:
                state = new
                cost = cost_new
            elif random.random() < math.exp(delta / t):
                state = new
                cost = cost_new

            # Update best solution found
            weight = sum(w * s for w, s in zip(weights, state))
            if cost > best_cost and weight <= capacity:
                best_state = state.copy()
                best_cost = cost

        # Decrease temperature
        t = t * alpha

    return best_state, best_cost
