#!/usr/bin/env python3
"""Multi-source Dijkstra over up to 32 directed road networks.

Each map: N nodes, M one-way roads with non-negative lengths, S
dispatch hubs. One heap Dijkstra seeded with every hub at distance
0 gives each node's distance to its nearest hub; the answer is the
count of reachable nodes and the sum of their distances.
"""
import os
import sys
from heapq import heappush, heappop

INF = 1 << 62


def solve_text(text):
    """Parse every map and answer reachable count plus distance sum."""
    nums = list(map(int, text.split()))
    if not nums:
        return ""
    pos = 0
    t = nums[pos]
    pos += 1
    out = []
    for _ in range(t):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos : pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = nums[pos]
            v = nums[pos + 1]
            w = nums[pos + 2]
            pos += 3
            adj[u].append((v, w))
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h] != 0:
                dist[h] = 0
                heappush(heap, (0, h))
        push = heappush
        pop = heappop
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        count = 0
        total = 0
        for d in dist:
            if d != INF:
                count += 1
                total += d
        out.append(f"{count} {total}")
    return "\n".join(out) + "\n"


def main():
    args = sys.argv[1:]
    if len(args) >= 2:
        with open(args[0], "r", encoding="utf-8") as f:
            data = f.read()
        with open(args[1], "w", encoding="utf-8") as f:
            f.write(solve_text(data))
        return
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(in_dir):
        os.makedirs(out_dir, exist_ok=True)
        for name in sorted(os.listdir(in_dir)):
            if name.endswith(".in"):
                with open(os.path.join(in_dir, name), "r", encoding="utf-8") as f:
                    data = f.read()
                with open(os.path.join(out_dir, name[:-3] + ".out"), "w", encoding="utf-8") as f:
                    f.write(solve_text(data))
        return
    sys.stdout.write(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()
