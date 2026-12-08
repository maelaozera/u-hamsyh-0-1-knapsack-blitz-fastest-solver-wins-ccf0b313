"""Exact 0/1 knapsack solver.

Reads one batch file from /input/<id>.in and writes one answer per case
to /output/<id>.out. Python 3.13, standard library only, no network.

Per case the solver picks the cheapest exact method for the bound the
case meets: meet-in-the-middle (n <= 30), a vectorised DP over capacity
(n * W small), a vectorised DP over value (n * total value small), or the
trivial sum when every usable item fits. Items heavier than the capacity
and zero-value items are dropped first, since they can never be used.
(No single-item dominance prune: a "dominated" item can still belong to
an optimal solution together with its dominator.)
"""

import os
import sys
from bisect import bisect_right

INF = 1 << 62
CELL_LIMIT = 2000000


def dp_capacity(items, W):
    """0/1 knapsack by DP over capacity, vectorised with comprehensions."""
    dp = [0] * (W + 1)
    for wt, v in items:
        take = [x + v for x in dp[:W + 1 - wt]]
        dp = dp[:wt] + [a if a >= b else b for a, b in zip(dp[wt:], take)]
    return dp[W]


def dp_value(items, W, V):
    """0/1 knapsack by DP over value: dp[j] = min weight for value j."""
    dp = [INF] * (V + 1)
    dp[0] = 0
    for wt, v in items:
        take = [x + wt for x in dp[:V + 1 - v]]
        dp = dp[:v] + [a if a <= b else b for a, b in zip(dp[v:], take)]
    for j in range(V, -1, -1):
        if dp[j] <= W:
            return j
    return 0


def meet_in_middle(items, W):
    """Exact meet-in-the-middle for n <= 30."""
    n = len(items)
    half = n // 2
    subs = [(0, 0)]
    for wt, v in items[:half]:
        subs += [(w + wt, val + v) for w, val in subs if w + wt <= W]
    subs.sort(key=lambda x: (x[0], -x[1]))
    pw = []
    pv = []
    best = -1
    for w, val in subs:
        if val > best:
            best = val
            pw.append(w)
            pv.append(val)
    ans = 0
    subs = [(0, 0)]
    for wt, v in items[half:]:
        subs += [(w + wt, val + v) for w, val in subs if w + wt <= W]
    for w, val in subs:
        i = bisect_right(pw, W - w) - 1
        if i >= 0:
            tot = val + pv[i]
            if tot > ans:
                ans = tot
    return ans


def pareto(items, W):
    """Pareto-frontier DP; fallback for cases no other method covers."""
    frontier = [(0, 0)]
    for wt, v in items:
        merged = frontier + [(w + wt, val + v) for w, val in frontier
                             if w + wt <= W]
        merged.sort(key=lambda x: (x[0], -x[1]))
        pruned = []
        best = -1
        for w, val in merged:
            if val > best:
                best = val
                pruned.append((w, val))
        frontier = pruned
    return frontier[-1][1] if frontier else 0


def solve_case(items, W):
    """items: usable items (weight <= W, value > 0) as (weight, value)."""
    if not items:
        return 0
    total_w = 0
    total_v = 0
    for wt, v in items:
        total_w += wt
        total_v += v
    if total_w <= W:
        return total_v
    n = len(items)
    nW = n * W
    nV = n * total_v
    cap_cost = nW if nW <= CELL_LIMIT else INF
    val_cost = nV if nV <= CELL_LIMIT else INF
    # Meet-in-the-middle costs about 2**(n/2) subset steps, each dearer
    # than one DP cell, hence the weight of 8 per subset.
    mitm_cost = (1 << (n // 2 + 3)) if n <= 30 else INF
    if mitm_cost <= cap_cost and mitm_cost <= val_cost:
        return meet_in_middle(items, W)
    if cap_cost <= val_cost:
        return dp_capacity(items, W)
    if val_cost != INF:
        return dp_value(items, W, total_v)
    return pareto(items, W)


def main(argv):
    if len(argv) >= 3:
        in_path = argv[1]
        out_path = argv[2]
    else:
        in_dir = argv[1] if len(argv) >= 2 else os.environ.get(
            "MAKEFUN_INPUT_DIR", os.environ.get("INPUT_DIR", "/input"))
        in_name = None
        for name in os.listdir(in_dir):
            if name.endswith(".in"):
                in_name = name
                break
        in_path = os.path.join(in_dir, in_name)
        out_dir = os.environ.get(
            "MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, in_name[:-3] + ".out")
    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))
    t = nums[0]
    idx = 1
    out = []
    for _ in range(t):
        n_in = nums[idx]
        W = nums[idx + 1]
        idx += 2
        items = []
        for _ in range(n_in):
            wt = nums[idx]
            v = nums[idx + 1]
            idx += 2
            if wt <= W and v > 0:
                items.append((wt, v))
        out.append(str(solve_case(items, W)))
    with open(out_path, "w") as f:
        f.write("\n".join(out))
        f.write("\n")


if __name__ == "__main__":
    main(sys.argv)
