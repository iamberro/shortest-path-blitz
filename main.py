#!/usr/bin/env python3
"""Shortest Path Blitz — make.fun entry.
Bounty: u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

Reads one case from /input/<id>.in and writes the answers to
/output/<id>.out. Each query asks for the least total weight of a directed
path from s to t (or -1 when t is unreachable); weights are non-negative
integers up to 10**12, so path totals can pass 2**53 and are kept as exact
Python ints, never floats.

Method: one Dijkstra run per distinct query source, with queries grouped
by source and each run stopped as soon as every target of that source has
been settled. The bounty caps the reach (reachable nodes plus edges, summed
over the case's sources) at 160,000, so the total work stays bounded; a
binary heap plus early exit keeps every hidden test inside its time cap.
Standard library only, no network, one process.
"""

import os
from heapq import heappush, heappop

INF = 10 ** 30


def main():
    in_dir = "/input"
    # Pick the case deterministically: the first .in file, sorted. The old
    # code took os.listdir()[0], which is arbitrary when several files are
    # present and crashes with IndexError when the directory is empty.
    candidates = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    if not candidates:
        raise SystemExit("no .in case file found in /input")
    name = candidates[0]
    case_id = name[:-3] if name.endswith(".in") else name.rsplit(".", 1)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().split()

    it = iter(data)
    n = int(next(it))
    m = int(next(it))
    q = int(next(it))

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = int(next(it))
        v = int(next(it))
        w = int(next(it))
        adj[u].append((v, w))

    # Group query indices by source; per source, group indices by target.
    by_src = {}
    for i in range(q):
        s = int(next(it))
        t = int(next(it))
        by_src.setdefault(s, []).append((i, t))

    ans = [-1] * q

    for s, qlist in by_src.items():
        targets = {}
        for i, t in qlist:
            if t == s:
                ans[i] = 0
            else:
                targets.setdefault(t, []).append(i)
        if not targets:
            continue

        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        remaining = set(targets)
        push = heappush
        pop = heappop
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if u in remaining:
                for i in targets[u]:
                    ans[i] = d
                remaining.discard(u)
                if not remaining:
                    break
            du = d
            for v, w in adj[u]:
                nd = du + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))

    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", case_id + ".out"), "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
