"""Exact reduction: maximum-weight independent set on a bipartite graph.

Self-contained demonstration and differential tests; standard library only.
"""
import argparse
from collections import deque
import itertools
import json
from pathlib import Path
import random
import time


class Dinic:
    def __init__(self, n):
        self.graph = [[] for _ in range(n)]

    def add(self, u, v, capacity):
        # This network never contains self-loops; input loops fail bipartiteness.
        self.graph[u].append([v, len(self.graph[v]), capacity])
        self.graph[v].append([u, len(self.graph[u]) - 1, 0])

    def flow(self, source, sink, bound):
        total = 0
        while True:
            level = [-1] * len(self.graph)
            level[source] = 0
            queue = deque([source])
            while queue:
                u = queue.popleft()
                for v, _, capacity in self.graph[u]:
                    if capacity > 0 and level[v] < 0:
                        level[v] = level[u] + 1
                        queue.append(v)
            if level[sink] < 0:
                return total
            pointers = [0] * len(self.graph)
            while True:
                pushed = self._augment(source, sink, bound, level, pointers)
                if not pushed:
                    break
                total += pushed

    def _augment(self, source, sink, bound, level, pointers):
        nodes, path, limits = [source], [], [bound]
        while nodes:
            u = nodes[-1]
            if u == sink:
                pushed = limits[-1]
                for parent, index in path:
                    edge = self.graph[parent][index]
                    edge[2] -= pushed
                    self.graph[edge[0]][edge[1]][2] += pushed
                return pushed
            while pointers[u] < len(self.graph[u]):
                index = pointers[u]
                v, _, capacity = self.graph[u][index]
                if capacity > 0 and level[v] == level[u] + 1:
                    path.append((u, index))
                    nodes.append(v)
                    limits.append(min(limits[-1], capacity))
                    break
                pointers[u] += 1
            else:
                nodes.pop()
                limits.pop()
                if path:
                    parent, _ = path.pop()
                    pointers[parent] += 1
        return 0

    def reachable(self, source):
        seen = {source}
        queue = deque([source])
        while queue:
            for v, _, capacity in self.graph[queue.popleft()]:
                if capacity > 0 and v not in seen:
                    seen.add(v)
                    queue.append(v)
        return seen


def optimized(weights, conflicts):
    n = len(weights)
    if any(not isinstance(w, int) or w < 0 for w in weights):
        raise ValueError("weights must be nonnegative integers")
    adjacency = [[] for _ in range(n)]
    for u, v in conflicts:
        if not (0 <= u < n and 0 <= v < n):
            raise ValueError("invalid vertex")
        adjacency[u].append(v)
        adjacency[v].append(u)
    colors = [-1] * n
    for root in range(n):
        if colors[root] >= 0:
            continue
        colors[root] = 0
        queue = deque([root])
        while queue:
            u = queue.popleft()
            for v in adjacency[u]:
                if colors[v] == colors[u]:
                    raise ValueError("conflict graph is not bipartite")
                if colors[v] < 0:
                    colors[v] = 1 - colors[u]
                    queue.append(v)
    source, sink = n, n + 1
    network = Dinic(n + 2)
    infinity = sum(weights) + 1
    for v, weight in enumerate(weights):
        network.add(source, v, weight) if colors[v] == 0 else network.add(v, sink, weight)
    for u, v in conflicts:
        if colors[u] == 1:
            u, v = v, u
        network.add(u, v, infinity)
    cut = network.flow(source, sink, infinity)
    reachable = network.reachable(source)
    selected = {v for v in range(n) if (v in reachable) == (colors[v] == 0)}
    return sum(weights) - cut, selected


def exhaustive(weights, conflicts):
    # Independent definition-based oracle: no coloring, cover, flow or reduction.
    best = 0
    for mask in range(1 << len(weights)):
        if all(not ((mask >> u & 1) and (mask >> v & 1)) for u, v in conflicts):
            best = max(best, sum(w for v, w in enumerate(weights) if mask >> v & 1))
    return best


def greedy_mutant(weights, conflicts):
    selected = set()
    adjacency = [set() for _ in weights]
    for u, v in conflicts:
        adjacency[u].add(v)
        adjacency[v].add(u)
    for v in sorted(range(len(weights)), key=lambda v: (-weights[v], v)):
        if not adjacency[v] & selected:
            selected.add(v)
    return sum(weights[v] for v in selected)


def check(weights, edges, expected=None):
    value, selected = optimized(weights, edges)
    if expected is None:
        expected = exhaustive(weights, edges)
    if value != expected or sum(weights[v] for v in selected) != value:
        raise AssertionError(f"wrong objective: {weights}, {edges}, {value}, {expected}")
    if any(u in selected and v in selected for u, v in edges):
        raise AssertionError("reconstructed selection violates a conflict")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=1729)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    if args.cases < 1:
        parser.error("cases must be positive")
    fixed = [([], [], 0), ([0], [], 0), ([7, 0, 11], [], 18),
             ([4, 9], [(0, 1), (0, 1), (1, 0)], 9),
             ([8, 1, 5, 5], [(0, 2), (0, 3), (1, 2), (1, 3)], 10),
             ([10**30, 10**30 + 1], [(0, 1)], 10**30 + 1)]
    for weights, edges, expected in fixed:
        check(weights, edges, expected)
    checked = 0
    possible = [(0, 2), (0, 3), (1, 2), (1, 3)]
    for weights in itertools.product(range(3), repeat=4):
        for mask in range(16):
            check(weights, [edge for i, edge in enumerate(possible) if mask >> i & 1])
            checked += 1
    for case_seed in range(args.seed, args.seed + args.cases):
        rng = random.Random(case_seed)
        n = rng.randint(1, 12)
        split = rng.randint(0, n)
        weights = [rng.choice([0, 1, 2, 7, 10**12]) for _ in range(n)]
        edges = [(u, v) for u in range(split) for v in range(split, n) if rng.random() < 0.4]
        permutation = list(range(n))
        rng.shuffle(permutation)
        relabeled = [0] * n
        for v, weight in enumerate(weights):
            relabeled[permutation[v]] = weight
        changed = [(permutation[u], permutation[v]) for u, v in edges]
        try:
            check(relabeled, changed)
        except AssertionError:
            failure = Path.cwd() / f"hard-failure-{case_seed}.json"
            failure.write_text(json.dumps({"seed": case_seed, "weights": relabeled, "conflicts": changed}), encoding="utf-8")
            raise
    rejected = 0
    for weights, edges in [([1, 1, 1], [(0, 1), (1, 2), (2, 0)]), ([1], [(0, 0)]), ([-1], [])]:
        try:
            optimized(weights, edges)
        except ValueError:
            rejected += 1
        else:
            raise AssertionError("invalid reduction premise accepted")
    weights, edges, expected = fixed[4]
    greedy = greedy_mutant(weights, edges)
    if greedy >= expected:
        raise AssertionError("greedy counterexample is ineffective")
    half = 1000
    weights = [101] * half + [100] * half
    edges = [(u, half + (u + shift) % half) for u in range(half) for shift in range(10)]
    # Matching edges bound any feasible selection by 101 per pair; all left attains it.
    started = time.perf_counter()
    check(weights, edges, half * 101)
    report = {"status": "PASS", "seed": args.seed, "fixed": len(fixed),
              "exhaustive_small_instances": checked, "random_differential_cases": args.cases,
              "invalid_premises_rejected": rejected,
              "greedy_counterexample": {"greedy": greedy, "exact": expected},
              "large": {"vertices": 2 * half, "edges": len(edges), "known_optimum": half * 101,
                        "seconds": time.perf_counter() - started},
              "limits": "Validates this reduction and implementation, not general skill-solving ability."}
    content = json.dumps(report, indent=2)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(content + "\n", encoding="utf-8")
    print(content)


if __name__ == "__main__":
    main()
