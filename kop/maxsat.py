"""Weighted MAX-SAT: reading instances and simulated annealing (homework 5)."""

import math
import random

# ---------------------------------------------------------------- instance loading


def parse_cnf_file(file_path):
    """Read a weighted CNF file (.mwcnf). Returns (num_vars, num_clauses, weights, clauses)."""
    weights = []
    clauses = []
    num_vars = 0
    num_clauses = 0

    with open(file_path) as f:
        for line in f:
            line = line.strip()
            if line.startswith("c"):  # Skip comments
                continue
            elif line.startswith("p"):  # Problem line
                _, _, num_vars, num_clauses = line.split()
                num_vars, num_clauses = int(num_vars), int(num_clauses)
            elif line.startswith("w"):  # Weights
                weights = list(map(int, line[1:].split()))[:-1]  # Remove trailing zero
            else:  # Clauses
                clause = list(map(int, line.split()))[:-1]  # Remove trailing zero
                clauses.append(clause)

    return num_vars, num_clauses, weights, clauses


def load_custom_file(file_path):
    """Read a file with known optima: {instance name: optimal weight}."""
    instance_optimum_map = {}
    with open(file_path) as file:
        for line in file:
            parts = line.split()
            instance = parts[0]
            optimum = int(parts[1])
            instance_optimum_map[instance] = optimum

    return instance_optimum_map


# ---------------------------------------------------------------- clause evaluation


def is_clause_satisfied(clause, state):
    for literal in clause:
        var = abs(literal)
        value = state[var - 1]
        if (literal > 0 and value == 1) or (literal < 0 and value == 0):
            return 1
    return 0


def is_cnf_satisfied(cnf_clauses, state):
    for clause in cnf_clauses:
        if not is_clause_satisfied(clause, state):
            return 0
    return 1


def amount_clauses_satisfied(cnf_clauses, state):
    satisfied = 0
    for clause in cnf_clauses:
        if is_clause_satisfied(clause, state):
            satisfied += 1
    return satisfied


# ---------------------------------------------------------------- neighbourhood


def flip_clause(clause, state):
    """Flip a random variable of the given clause."""
    new = state.copy()
    variable_to_flip = abs(random.choice(clause)) - 1
    new[variable_to_flip] = 1 - new[variable_to_flip]
    return new


def random_neighbor(state):
    """Flip one random variable."""
    new = state.copy()
    i = random.randint(0, len(state) - 1)
    new[i] = 1 - new[i]
    return new


def random_neighbor_2(clauses, state, n):
    """Look at a sample of len(clauses) / n clauses and flip a variable of the first
    unsatisfied one; fall back to a random flip. n = 0 always uses the random flip."""
    if n == 0:
        return random_neighbor(state)
    clauses_to_check = round(len(clauses) / n)
    sampled_clauses = random.sample(clauses, min(clauses_to_check, len(clauses)))

    for clause in sampled_clauses:
        if not is_clause_satisfied(clause, state):
            state = flip_clause(clause, state)
            return state

    return random_neighbor(state)


# ---------------------------------------------------------------- simulated annealing


def simulated_annealing(weights, clauses, t_start, t_final, k, alpha, penalty_f, penalty_increase, n):
    """Simulated annealing for weighted MAX-SAT.

    The objective is the weight of the true variables minus a penalty for every
    unsatisfied clause (penalty_f * sum(weights) per clause).
    t_start: initial temperature, t_final: freezing point (number of iterations without
    a change in the solution), k: inner iterations as a factor of the number of
    variables, alpha: cooling coefficient, penalty_increase: added to penalty_f at each
    restart (at most 5 restarts), n: clause sampling for random_neighbor_2.

    Returns (best_state, best_weight, objective per iteration, penalty per iteration,
    tail_length, restarts)."""
    # Number of items
    instance_size = len(weights)
    amount_clauses = len(clauses)

    # Generate initial state
    # random.seed(42)
    state = [random.randint(0, 1) for _ in range(instance_size)]
    weight = sum(w * s for w, s in zip(weights, state))
    max_weight = sum(weights)
    penalty = penalty_f * max_weight * (amount_clauses - amount_clauses_satisfied(clauses, state))

    # Initialize best solution found
    best_state = [0 for _ in range(instance_size)]
    best_weight = 0
    t_best = t_start

    # Initialize temperature and number of iterations
    N = round(k * instance_size)
    t = t_start

    restart = 0
    results = []
    penalties = []
    tail_length = 0
    tail_sol = None
    while tail_length < t_final:
        for _ in range(N):
            # Generate a random neighbor
            state_new = random_neighbor_2(clauses, state, n)
            weight_new = sum(w * s for w, s in zip(weights, state_new))
            penalty_new = penalty_f * max_weight * (amount_clauses - amount_clauses_satisfied(clauses, state_new))

            # Either accept or reject the new state
            delta = (weight_new - penalty_new) - (weight - penalty)
            if delta > 0:
                state = state_new
                weight = weight_new
                penalty = penalty_new
            elif random.random() < math.exp(delta / t):
                state = state_new
                weight = weight_new
                penalty = penalty_new

            results.append(weight - penalty)
            penalties.append(penalty)
            if (weight - penalty) == tail_sol:
                tail_length += 1
            else:
                tail_length = 0
                tail_sol = weight - penalty
            if weight > best_weight and penalty == 0:
                best_state = state.copy()
                best_weight = weight
                t_best = t

        # Decrease temperature
        t = t * alpha
        if tail_length >= t_final and penalty != 0 and restart < 5:
            t = t_best
            tail_length = 0
            tail_sol = None
            if best_state != 0:
                state = best_state
                weight = best_weight
            else:
                state = [random.randint(0, 1) for _ in range(instance_size)]
                weight = sum(w * s for w, s in zip(weights, state))
            penalty_f = penalty_f + penalty_increase
            restart += 1

    return best_state, best_weight, results, penalties, tail_length, restart
