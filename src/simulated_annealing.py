"""Pembentukan kelompok KKN dengan simulated annealing (pertukaran antar-kelompok)."""
import math
import numpy as np
from balance_constraints import load_students, group_cost, total_cost


def initial_solution(df, n_groups, seed=42):
    rng = np.random.default_rng(seed)
    idx = rng.permutation(len(df))
    groups = [df.iloc[idx[i::n_groups]].reset_index(drop=True) for i in range(n_groups)]
    return groups


def optimize(df=None, n_groups=8, iterations=4000, t0=1.0, t_end=0.005, seed=42):
    if df is None:
        df = load_students()
    rng = np.random.default_rng(seed)
    groups = initial_solution(df, n_groups, seed)
    costs = [group_cost(g) for g in groups]
    cur_total = sum(costs)
    best = [g.copy() for g in groups]; best_cost = cur_total
    history = []
    for it in range(iterations):
        temp = t0 * (t_end / t0) ** (it / iterations)
        a, b = rng.choice(n_groups, size=2, replace=False)
        if len(groups[a]) == 0 or len(groups[b]) == 0:
            continue
        i = int(rng.integers(len(groups[a]))); j = int(rng.integers(len(groups[b])))
        ga, gb = groups[a].copy(), groups[b].copy()
        row_a = ga.iloc[i].copy(); row_b = gb.iloc[j].copy()
        cols = df.columns
        ga.iloc[i] = [row_b[c] for c in cols]; gb.iloc[j] = [row_a[c] for c in cols]
        new_costs = group_cost(ga) + group_cost(gb)
        delta = new_costs - (costs[a] + costs[b])
        if delta < 0 or rng.random() < math.exp(-delta / max(temp, 1e-9)):
            groups[a], groups[b] = ga, gb
            costs[a] = group_cost(ga); costs[b] = group_cost(gb)
            cur_total = sum(costs)
            if cur_total < best_cost:
                best_cost = cur_total; best = [g.copy() for g in groups]
        if it % 200 == 0:
            history.append(cur_total)
    # urutkan agar mudah diekspor
    best = sorted(best, key=lambda g: -g["gpa"].mean())
    return {"groups": best, "best_cost": float(best_cost), "history": history,
            "initial_cost": float(total_cost(initial_solution(df, n_groups, seed)))}


if __name__ == "__main__":
    res = optimize(iterations=2000)
    print("biaya awal:", round(res["initial_cost"], 3), "-> akhir:", round(res["best_cost"], 3))
