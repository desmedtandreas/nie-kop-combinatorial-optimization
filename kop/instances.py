"""Reading knapsack instance and solution files (.dat).

Instance line:  id n M [B] w1 c1 w2 c2 ... wn cn   (B only for decision instances)
Solution line:  id n optimum x1 x2 ... xn
"""

import pandas as pd


def instance_size(path):
    """Number of items n, read from the first line of an instance file."""
    with open(path) as f:
        return int(f.readline().split()[1])


def inst_header(n, decision=False):
    header = ["size", "M"]
    if decision:
        header.append("B")
    for i in range(1, n + 1):
        header.append(f"w{i}")
        header.append(f"c{i}")
    return header


def sol_header(n):
    header = ["index", "size", "sol"]
    for i in range(1, n + 1):
        header.append(f"x{i}")
    return header


def read_instances(path, n=None, decision=False):
    """One row per instance; the instance id becomes the index."""
    n = n or instance_size(path)
    df = pd.read_csv(path, sep=" ", names=inst_header(n, decision))
    if decision:
        df.index = -df.index  # decision instance ids are negative (-1, -2, ...)
    return df


def read_solutions(path, n=None):
    """Optimal value ('sol') and item selection per instance id."""
    n = n or instance_size(path)
    header = sol_header(n)
    df = pd.read_csv(path, sep=" ", names=header, usecols=range(len(header)))
    df.drop_duplicates(subset=["index"], inplace=True)
    df.set_index("index", inplace=True)
    return df
