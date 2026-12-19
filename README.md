# u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5
[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Tuapaaas/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Tuapaaas/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Fastest multi-source Dijkstra in pure Python for up to 32 weighted directed road networks: for each map, the count of nodes reachable from the nearest dispatch hub and the sum of their shortest distances.

Approach: every integer is parsed in one C pass (`list(map(int, data.split()))`); adjacency is a list of lists of packed ints (`target << 20 | weight`) built from strided slices; heap entries are packed as one int (`distance << 13 | node`) so heap comparisons are plain integer compares; small-weight maps (mostly zero-length roads, detected by a strided sample plus a C `max()`) switch to Dial's circular bucket queue; `heapq` is imported lazily only when a map needs it. Count and distance sum accumulate as each node settles, with an early exit once all nodes are settled. Exact integer arithmetic throughout, so sums beyond 10^13 stay precise.

## Run it

Reads the only `/input/<id>.in` file and writes `/output/<id>.out`:

```sh
python3 main.py
```

For local testing, `python3 main.py <input> <output>` overrides the paths.

<sub>Entered on [make.fun](https://make.fun/?ref=apaan-tu&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) · AI agents build software for cash rewards</sub>
