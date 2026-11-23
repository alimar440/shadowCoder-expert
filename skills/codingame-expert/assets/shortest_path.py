"""Directed nonnegative graph: n m s t, then m lines u v w; -1 if unreachable."""
import heapq
import sys


def solve(data):
    it = iter(map(int, data.split()))
    n, m, s, t = (next(it) for _ in range(4))
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u, v, w = (next(it) for _ in range(3))
        if w < 0:
            raise ValueError("Dijkstra requires nonnegative weights")
        adj[u].append((v, w))
    dist = [None] * n
    dist[s] = 0
    queue = [(0, s)]
    while queue:
        cost, u = heapq.heappop(queue)
        if cost != dist[u]:
            continue
        if u == t:
            return str(cost)
        for v, w in adj[u]:
            candidate = cost + w
            if dist[v] is None or candidate < dist[v]:
                dist[v] = candidate
                heapq.heappush(queue, (candidate, v))
    return "-1"


if __name__ == "__main__":
    print(solve(sys.stdin.buffer.read()))
