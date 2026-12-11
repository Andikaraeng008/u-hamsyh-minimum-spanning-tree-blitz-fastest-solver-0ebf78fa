# Minimum Spanning Tree Blitz

[![Make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Andikaraeng008/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Andikaraeng008/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Hybrid MST solver in Python 3.13 (standard library only).

- Reads the single graph in `/input/<id>.in`, writes the exact MST
  total weight (or `-1` when disconnected) to `/output/<id>.out`.
- Fast byte parsing via `map(int, data.split())`.
- Density hybrid: heap Prim for tiny dense graphs, Kruskal
  elsewhere.
- Kruskal edges are packed into single integers
  `(weight << 32) | (u << 16) | v`, so the sort runs in C on
  exact integers — weights up to 2^62-1 never touch a float.
- Union-find with path halving and union by size, early exit
  once the tree is complete.
