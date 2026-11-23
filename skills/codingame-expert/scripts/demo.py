"""Test both autonomous submissions against independent Bellman-Ford.

Modes generate/oracle accept a seed/input for stress.py. Default runs full suite.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import random
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]


def encode(n, edges, s, t):
    return (f"{n} {len(edges)} {s} {t}\n" + "".join(f"{u} {v} {w}\n" for u, v, w in edges)).encode()


def generate(seed):
    rng = random.Random(seed)
    n = rng.randint(1, 9)
    edges = [(rng.randrange(n), rng.randrange(n), rng.choice([0, 1, 2, 10, 10**12]))
             for _ in range(rng.randrange(n * n + 1))]
    return encode(n, edges, rng.randrange(n), rng.randrange(n))


def oracle(data):
    numbers = list(map(int, data.split()))
    n, m, s, t = numbers[:4]
    edges = [numbers[i:i+3] for i in range(4, 4+3*m, 3)]
    distance = [None] * n
    distance[s] = 0
    for _ in range(n - 1):
        previous = distance[:]
        for u, v, w in edges:
            if previous[u] is not None:
                value = previous[u] + w
                if distance[v] is None or value < distance[v]:
                    distance[v] = value
        if distance == previous:
            break
    return str(-1 if distance[t] is None else distance[t])


def execute(command, data, timeout=10):
    result = subprocess.run(command, input=data, capture_output=True, timeout=timeout)
    if result.returncode:
        raise RuntimeError(f"{command}: exit={result.returncode}: {result.stderr.decode(errors='replace')}")
    return result.stdout.decode().strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", nargs="?", choices=["test", "generate", "oracle"], default="test")
    parser.add_argument("seed_arg", nargs="?", type=int, default=0)
    parser.add_argument("--cases", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=1729)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    if args.mode == "generate":
        sys.stdout.buffer.write(generate(args.seed_arg)); return
    if args.mode == "oracle":
        print(oracle(sys.stdin.buffer.read())); return
    if args.cases < 1:
        parser.error("cases must be positive")
    spec = importlib.util.spec_from_file_location("submission", ROOT / "assets/shortest_path.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    fixed = [
        (encode(1, [], 0, 0), "0"),
        (encode(2, [], 0, 1), "-1"),
        (encode(4, [(0, 3, 99), (0, 1, 2), (1, 2, 0), (2, 3, 3)], 0, 3), "5"),
        (encode(3, [(0, 0, 0), (0, 1, 9), (0, 1, 0), (1, 0, 0), (1, 2, 0)], 0, 2), "0"),
        (encode(3, [(0, 1, 10**12), (1, 2, 10**12)], 0, 2), str(2*10**12)),
        (encode(2, [(1, 0, 1)], 0, 1), "-1"),
    ]
    report = {"seed": args.seed, "random_cases_per_language": args.cases,
              "fixed_cases_per_language": len(fixed), "languages": {}, "sanitizers": "not run"}
    with tempfile.TemporaryDirectory(prefix="codingame-demo-") as tmp:
        commands = {"python": [sys.executable, str(ROOT / "assets/shortest_path.py")]}
        compiler = shutil.which("g++")
        if compiler:
            binary = str(Path(tmp) / "shortest_path.exe")
            compile_result = subprocess.run([compiler, "-std=c++14", "-O2", "-Wall", "-Wextra", "-Wshadow",
                                             str(ROOT / "assets/shortest_path.cpp"), "-o", binary],
                                            capture_output=True, timeout=60)
            if compile_result.returncode:
                raise RuntimeError(compile_result.stderr.decode(errors="replace"))
            commands["cpp"] = [binary]
            report["compiler"] = execute([compiler, "--version"], b"").splitlines()[0]
        else:
            report["cpp"] = "SKIPPED: g++ unavailable"
        for language, command in commands.items():
            for data, expected in fixed:
                actual = execute(command, data)
                if actual != expected:
                    raise AssertionError((language, data, actual, expected))
            start = time.perf_counter()
            for seed in range(args.seed, args.seed + args.cases):
                data = generate(seed)
                # All random cases pass through stdin/stdout, including the Python parser.
                actual = execute(command, data)
                expected = oracle(data)
                if actual != expected:
                    failure = Path.cwd() / f"demo-failure-{language}-{seed}.in"
                    failure.write_bytes(data)
                    raise AssertionError(f"seed={seed} actual={actual} expected={expected} input={failure}")
            random_seconds = time.perf_counter() - start
            n = 100000
            large = encode(n, [(i, i+1, 10**12) for i in range(n-1)], 0, n-1)
            start = time.perf_counter()
            actual = execute(command, large)
            elapsed = time.perf_counter() - start
            if actual != str((n-1)*10**12):
                raise AssertionError((language, "large chain", actual))
            report["languages"][language] = {"status": "PASS", "random_seconds": random_seconds,
                                             "chain_n": n, "chain_seconds": elapsed}
        try:
            module.solve(encode(2, [(0, 1, -1)], 0, 1))
        except ValueError:
            report["python_negative_weight_guard"] = "PASS"
        else:
            raise AssertionError("negative weights accepted")
    content = json.dumps(report, indent=2)
    if args.report:
        args.report.write_text(content + "\n", encoding="utf-8")
    print(content)


if __name__ == "__main__":
    main()
