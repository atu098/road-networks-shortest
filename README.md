# road-networks-shortest

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/atu098/road-networks-shortest/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/atu098/road-networks-shortest/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Fastest Python shortest paths across up to 32 weighted directed road
maps. `main.py` reads the only file in `/input` (or
`$MAKEFUN_INPUT_DIR`), runs one multi-source Dijkstra per map from all
its hubs at once — packed-integer roads and heap entries, a Dial
bucket ring for tiny-length maps — and writes one
"reachable-count distance-sum" line per map to `/output/<id>.out`
(or `$MAKEFUN_OUTPUT_DIR`). Pure standard library, deterministic.

Verified against the kit's three public examples and randomized
brute-force comparisons including zero-length, parallel and
self-loop roads, unreachable parts, and a largest-size map
(5,000 nodes, 25,000 roads, 10 hubs).

Run: `python3 -P -s main.py`
