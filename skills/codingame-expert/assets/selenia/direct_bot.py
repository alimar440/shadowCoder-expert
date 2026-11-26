"""Feasible direct-tube baseline, not an optimal Selenia City solver."""
from collections import Counter
from math import isqrt
import sys


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def on_segment(p, a, b):
    return (cross(a, b, p) == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
            and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))


def main():
    read = sys.stdin.readline
    buildings = {}
    demand = {}
    while True:
        line = read()
        if not line:
            return
        resources = int(line)
        tubes = {}
        degree = Counter()
        for _ in range(int(read())):
            a, b, capacity = map(int, read().split())
            if capacity:
                tubes[tuple(sorted((a, b)))] = capacity
                degree[a] += 1
                degree[b] += 1
        used = set()
        for _ in range(int(read())):
            pod = list(map(int, read().split()))
            used.add(pod[0])
        for _ in range(int(read())):
            fields = list(map(int, read().split()))
            kind, identity, x, y = fields[:4]
            buildings[identity] = (kind, (x, y))
            if kind == 0:
                demand[identity] = Counter(fields[5:])
        candidates = []
        for pad, people in demand.items():
            a = buildings[pad][1]
            for module, (kind, b) in buildings.items():
                if kind and people[kind] and tuple(sorted((pad, module))) not in tubes:
                    cost = isqrt(100 * ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2))
                    # Only a ranking estimate. The official referee computes actual scores.
                    priority = -min(people[kind], 100) / (cost + 1000)
                    candidates.append((priority, pad, module, cost))
        actions = []
        for _, pad, module, cost in sorted(candidates):
            if resources < cost + 1000 or degree[pad] >= 5 or degree[module] >= 5:
                continue
            a, b = buildings[pad][1], buildings[module][1]
            if any(identity not in (pad, module) and on_segment(point, a, b)
                   for identity, (_, point) in buildings.items()):
                continue
            if any(cross(a, b, buildings[c][1]) * cross(a, b, buildings[d][1]) < 0
                   and cross(buildings[c][1], buildings[d][1], a)
                   * cross(buildings[c][1], buildings[d][1], b) < 0 for c, d in tubes):
                continue
            pod_id = next((i for i in range(1, 501) if i not in used), None)
            if pod_id is None:
                break
            actions.extend([f'TUBE {pad} {module}', f'POD {pod_id} {pad} {module} {pad}'])
            resources -= cost + 1000
            tubes[tuple(sorted((pad, module)))] = 1
            degree[pad] += 1
            degree[module] += 1
            used.add(pod_id)
        print(';'.join(actions) if actions else 'WAIT', flush=True)


if __name__ == '__main__':
    main()
