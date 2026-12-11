# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![make.fun rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/maelaozera/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![make.fun reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/maelaozera/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

An exact 0/1 knapsack solver in Python 3.13 (standard library only), built
for speed: it reads a batch of cases from `/input/<id>.in` and writes one
maximum total value per case to `/output/<id>.out`.

## How it works

- **Fast parsing**: the whole input is read as bytes and split once, then
  converted with a single `map(int, ...)`.
- **Filtering**: items heavier than the capacity and zero-value items
  are dropped; they can never be part of an optimal solution.
- **All-fit shortcut**: if the usable items' total weight fits the
  capacity, the answer is their total value.
- **Cheapest exact method per case**, chosen by estimated cost:
  - meet-in-the-middle for `n <= 30`,
  - a vectorised DP over capacity when `n * W` is small,
  - a vectorised DP over value when `n * total value` is small,
  - a Pareto-frontier DP as a fallback.
- Deterministic, no randomness, no network, no modules beyond the
  standard library.
