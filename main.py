"""Fastest multi-source Dijkstra for up to 32 weighted road networks.

Reads the only /input/<id>.in file, writes /output/<id>.out with one
"<reachable_count> <sum_of_shortest_distances>" line per map.

Speed choices:
- every integer parsed in one C pass: list(map(int, data.split()))
- adjacency as list of lists of packed ints (target << 20 | weight;
  weights are <= 10^6 < 2^20), built from strided slices zipped together
- heap entries packed as one int (distance << 13 | node; nodes < 8192),
  so heap comparisons are plain integer compares in C
- small-weight maps (mostly zero-length roads) use Dial's circular
  bucket queue instead of a heap; a strided sample of the weights
  detects them almost for free and a full C max() confirms
- heapq is imported lazily, only if some map actually needs the heap,
  so its compile time is skipped on bucket-only tests
- count and distance sum accumulated as each node settles, with an early
  exit once every node is settled
"""

import os
import sys

INF = 1 << 62


def solve(data):
    a = list(map(int, data.split()))
    out = []
    append = out.append
    heapify = heappop = heappush = None  # imported on first heap map
    p = 1
    for _ in range(a[0]):
        n = a[p]
        m = a[p + 1]
        s = a[p + 2]
        p += 3
        hubs = a[p:p + s]
        p += s
        if m == 0:
            append(f"{s} 0")
            continue
        adj = [[] for _ in range(n)]
        end = p + 3 * m
        ws = a[p + 2:end:3]
        for u, v, w in zip(a[p:end:3], a[p + 1:end:3], ws):
            adj[u].append((v << 20) | w)
        p = end

        dist = [INF] * n
        count = 0
        total = 0
        # Dial's algorithm needs the true maximum road length; sample the
        # weights first so ordinary maps pay only a tiny strided max().
        mw = max(ws) if max(ws[::997]) <= 8 else 9
        if mw <= 8:
            # Circular buckets: queued distances lie within [d, d + mw],
            # so mw + 1 buckets never collide. Zero-length roads append
            # to the bucket currently being drained.
            size = mw + 1
            buckets = [[] for _ in range(size)]
            for h in hubs:
                dist[h] = 0
                buckets[0].append(h)
            d = 0
            bi = 0
            pending = s
            while pending:
                b = buckets[bi]
                while b:
                    u = b.pop()
                    pending -= 1
                    if dist[u] != d:
                        continue  # outdated entry, settled shorter already
                    count += 1
                    total += d
                    if count == n:
                        pending = 0
                        break
                    for e in adj[u]:
                        v = e >> 20
                        w = e & 1048575
                        nd = d + w
                        if nd < dist[v]:
                            dist[v] = nd
                            idx = bi + w
                            if idx >= size:
                                idx -= size
                            buckets[idx].append(v)
                            pending += 1
                d += 1
                bi += 1
                if bi == size:
                    bi = 0
        else:
            if heappush is None:
                from heapq import heapify, heappop, heappush
            heap = []
            for h in hubs:
                dist[h] = 0
                heap.append(h)  # packed entry: distance 0 << 13 | hub
            heapify(heap)
            while heap:
                e = heappop(heap)
                d = e >> 13
                u = e & 8191
                if d != dist[u]:
                    continue  # outdated entry; node already settled shorter
                count += 1
                total += d
                if count == n:
                    break
                for e in adj[u]:
                    v = e >> 20
                    nd = d + (e & 1048575)
                    if nd < dist[v]:
                        dist[v] = nd
                        heappush(heap, (nd << 13) | v)
        append(f"{count} {total}")
    return "\n".join(out) + "\n"


def main():
    argv = sys.argv
    if len(argv) > 2:  # local testing override; the grader passes no args
        inp, outp = argv[1], argv[2]
    else:
        name = [f for f in os.listdir("/input") if f.endswith(".in")][0]
        inp = "/input/" + name
        outp = "/output/" + name[:-3] + ".out"
    with open(inp, "rb") as f:
        data = f.read()
    with open(outp, "w") as f:
        f.write(solve(data))


main()
