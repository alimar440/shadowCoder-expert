"""Differential runner for deterministic, trusted batch programs (standard library only).

Commands are JSON arrays of arguments, never shell commands.
Generator receives seed as its last argument and prints a complete input.
Comparison defaults to whitespace-separated tokens; use --exact for byte equality.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import time


def command(value):
    result = json.loads(value)
    if not isinstance(result, list) or not result or not all(isinstance(x, str) for x in result):
        raise argparse.ArgumentTypeError("expected nonempty JSON array of strings")
    return result


def run(args, data, timeout):
    start = time.perf_counter()
    result = subprocess.run(args, input=data, capture_output=True, timeout=timeout)
    if result.returncode:
        raise RuntimeError(f"exit={result.returncode}, stderr={result.stderr.decode(errors='replace')[:2000]}")
    return result.stdout, time.perf_counter() - start


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("candidate", "oracle", "generator"):
        parser.add_argument("--" + name, required=True, type=command)
    parser.add_argument("--cases", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--timeout", type=float, default=2)
    parser.add_argument("--out", type=Path, default=Path("stress-failures"))
    parser.add_argument("--exact", action="store_true")
    args = parser.parse_args()
    if args.cases < 1 or args.timeout <= 0:
        parser.error("cases and timeout must be positive")
    max_time = 0.0
    for seed in range(args.seed, args.seed + args.cases):
        data = b""
        candidate = oracle = b""
        try:
            data, _ = run(args.generator + [str(seed)], b"", args.timeout)
            oracle, _ = run(args.oracle, data, args.timeout)
            candidate, elapsed = run(args.candidate, data, args.timeout)
            max_time = max(max_time, elapsed)
            a, b = (candidate, oracle) if args.exact else (candidate.split(), oracle.split())
            if a != b:
                raise ValueError("output mismatch")
        except (OSError, subprocess.TimeoutExpired, RuntimeError, ValueError) as error:
            args.out.mkdir(parents=True, exist_ok=True)
            prefix = args.out / f"seed-{seed}-{time.time_ns()}"
            prefix.with_suffix(".in").write_bytes(data)
            prefix.with_suffix(".actual").write_bytes(candidate)
            prefix.with_suffix(".expected").write_bytes(oracle)
            prefix.with_suffix(".json").write_text(json.dumps({
                "seed": seed, "error": str(error), "candidate": args.candidate,
                "oracle": args.oracle, "generator": args.generator,
                "timeout": args.timeout, "exact": args.exact,
            }, indent=2), encoding="utf-8")
            print(f"FAIL seed={seed}: {error}; artifacts={prefix}", file=sys.stderr)
            return 1
    print(f"PASS cases={args.cases} seed={args.seed} max_candidate_seconds={max_time:.6f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
