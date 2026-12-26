# Word Ladder: Fastest Shortest Chain

My entry for make.fun's
[Word Ladder: Fastest Shortest Chain](https://make.fun/bounty/u-bryanphan-word-ladder-blitz-fastest-shortest-chain-4c9b19c9).

[![make.fun · u-bryanphan-word-ladder-blitz-fastest-shortest-chain-4c9b19c9](https://make.fun/badge/u-bryanphan-word-ladder-blitz-fastest-shortest-chain-4c9b19c9.svg)](https://make.fun/bounty/u-bryanphan-word-ladder-blitz-fastest-shortest-chain-4c9b19c9?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-word-ladder-blitz-fastest-shortest-chain-4c9b19c9)
[![rank](https://make.fun/badge/u-bryanphan-word-ladder-blitz-fastest-shortest-chain-4c9b19c9/him6794/makefun-word-ladder-4c9b19c9/rank.svg)](https://make.fun/bounty/u-bryanphan-word-ladder-blitz-fastest-shortest-chain-4c9b19c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-word-ladder-blitz-fastest-shortest-chain-4c9b19c9)
[![reward](https://make.fun/badge/u-bryanphan-word-ladder-blitz-fastest-shortest-chain-4c9b19c9/him6794/makefun-word-ladder-4c9b19c9/reward.svg)](https://make.fun/bounty/u-bryanphan-word-ladder-blitz-fastest-shortest-chain-4c9b19c9?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-word-ladder-blitz-fastest-shortest-chain-4c9b19c9)

## Approach

`main.py` finds the shortest word ladder with a bidirectional BFS indexed
by wildcard patterns. It reads each `/input/<id>.in` and writes
`/output/<id>.out`, honouring `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR`. Verified against all public examples.
