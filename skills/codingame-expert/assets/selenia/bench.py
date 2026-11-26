"""Headless paired Selenia benchmark using the pinned official referee.

Trusted agents only; not a sandbox. No official game files are redistributed.
"""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import random
import shutil
import statistics
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
COMMIT = 'd1cc8a14b1f43692f5ce52c17946ef9039d4cb0e'
URL = 'https://github.com/CodinGame/FallChallenge2024-SeleniaCity.git'


def execute(command, cwd, timeout=120):
    started = time.perf_counter()
    with subprocess.Popen(command, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          text=True, encoding='utf-8', errors='replace') as process:
        try:
            stdout, stderr = process.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            if os.name == 'nt':
                subprocess.run(['taskkill', '/PID', str(process.pid), '/T', '/F'],
                               capture_output=True, timeout=10)
            else:
                # Java may have children; callers must run only trusted agents.
                process.kill()
            process.kill()
            process.communicate()
            raise RuntimeError('whole-game timeout; no score accepted') from None
        if process.returncode:
            raise RuntimeError(f'exit {process.returncode}: {stderr[-1500:]}')
    return stdout, time.perf_counter() - started


def git(upstream, *args):
    return execute(['git', '-c', f'safe.directory={upstream.as_posix()}', *args], upstream)[0].strip()


def prepare(upstream, maven, repository):
    if not upstream.exists():
        upstream.parent.mkdir(parents=True, exist_ok=True)
        execute(['git', 'clone', '--no-checkout', URL, str(upstream)], upstream.parent, timeout=180)
        git(upstream, 'checkout', '--detach', COMMIT)
    if git(upstream, 'rev-parse', 'HEAD') != COMMIT:
        raise RuntimeError(f'Expected referee commit {COMMIT}; refusing to alter an existing checkout')
    shutil.copyfile(ROOT / 'BenchmarkMain.java', upstream / 'src/test/java/BenchmarkMain.java')
    execute([maven, '-q', f'-Dmaven.repo.local={repository}', 'test-compile',
             'dependency:build-classpath', '-Dmdep.outputFile=target/classpath.txt'], upstream, timeout=300)


def result_record(raw):
    summaries = [s for s in raw.get('summaries', []) if s]
    text = '\n'.join(summaries)
    # The runner includes empty animation frames between actual player turns.
    outputs = [s for s in raw.get('outputs', {}).get('0', []) if s]
    metadata = json.loads(raw['metadata'])
    points = float(metadata['points'])
    if not math.isfinite(points) or points < 0:
        raise ValueError('invalid referee points')
    # The winner flag is not the raw score. Timeout can retain partial points.
    normal_end = ('Congratulations! Your final score is ' in text or
                  'Your solution did not score any points.' in text)
    warnings = [s for s in summaries if 'Warning:' in s or 'warning not displayed' in s
                or 'warnings not displayed' in s]
    timed_out = 'timeout' in text.lower() or 'timed out' in text.lower()
    complete = normal_end and len(outputs) == 20 and not timed_out
    return dict(points=points, game_won=raw.get('scores', {}).get('0') == 1,
                completed=complete, valid=complete and not warnings,
                action_warning_frames=len(warnings), timeout=timed_out,
                turns=len(outputs), final_summary=summaries[-1] if summaries else '')


def benchmark(upstream, cases, agents, repeats, seed, output):
    if git(upstream, 'rev-parse', 'HEAD') != COMMIT:
        raise RuntimeError('unexpected referee commit')
    # Only our test adapter may differ. Refuse a modified referee/config.
    if git(upstream, 'status', '--porcelain', '--untracked-files=no'):
        raise RuntimeError('tracked referee files were modified')
    dependencies = (upstream / 'target/classpath.txt').read_text().strip()
    cp = os.pathsep.join([dependencies, str(upstream / 'target/classes'),
                          str(upstream / 'target/test-classes')])
    output.mkdir(parents=True, exist_ok=True)
    tasks = [(repeat, case, name) for repeat in range(repeats) for case in cases for name in agents]
    random.Random(seed).shuffle(tasks)
    records = []
    for repeat, case, name in tasks:
        case_path = upstream / 'config' / case
        agent_path = Path(agents[name]).resolve()
        if not case_path.is_file() or not agent_path.is_file():
            raise ValueError('missing test case or agent')
        raw_path = output / f'{name}-{case.removesuffix(".json")}-{repeat}.json'
        raw_path.unlink(missing_ok=True)
        # The official Java runner accepts a command string; quote individual paths.
        if os.name == 'nt':
            command = subprocess.list2cmdline([sys.executable, str(agent_path)])
        else:
            import shlex
            command = shlex.join([sys.executable, str(agent_path)])
        record = dict(agent=name, case=case, repeat=repeat, valid=False,
                      referee_commit=COMMIT, case_sha256=hashlib.sha256(case_path.read_bytes()).hexdigest(),
                      agent_sha256=hashlib.sha256(agent_path.read_bytes()).hexdigest())
        try:
            _, elapsed = execute(['java', '-cp', cp, 'BenchmarkMain', case, command, str(raw_path)],
                                 upstream, timeout=60)
            record.update(result_record(json.loads(raw_path.read_text(encoding='utf-8'))))
            record.update(wall_seconds=elapsed, trace=str(raw_path))
        except (RuntimeError, OSError, ValueError, KeyError) as error:
            record['error'] = str(error)
        records.append(record)
        print(json.dumps(record, ensure_ascii=False), flush=True)
    summary = {}
    for name in agents:
        selected = [r for r in records if r['agent'] == name]
        eligible = all(r['valid'] for r in selected)
        scores = [r.get('points', 0) for r in selected]
        summary[name] = dict(eligible=eligible, completed=sum(r.get('completed', False) for r in selected),
                             games=len(selected), mean_total_points=sum(scores) / repeats,
                             median_wall_seconds=statistics.median(r.get('wall_seconds', 60) for r in selected))
    differences = []
    names = list(agents)
    if len(names) == 2:
        for repeat in range(repeats):
            for case in cases:
                pair = {r['agent']: r for r in records if r['repeat'] == repeat and r['case'] == case}
                if all(pair[name]['valid'] for name in names):
                    differences.append(dict(case=case, repeat=repeat,
                                            candidate_minus_baseline=pair[names[1]]['points'] - pair[names[0]]['points']))
    report = dict(referee_commit=COMMIT, order_seed=seed, repeats=repeats, cases=cases,
                  note='Public Selenia cases, not confirmed ODC validators. Wall time includes JVM startup.',
                  summary=summary, paired_differences=differences, records=records)
    (output / 'report.json').write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(json.dumps(summary, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--upstream', type=Path, default=ROOT / 'upstream')
    parser.add_argument('--prepare', action='store_true')
    parser.add_argument('--maven', default=shutil.which('mvn.cmd') or shutil.which('mvn') or 'mvn')
    parser.add_argument('--maven-repository', type=Path, default=ROOT / 'cache/maven-repository')
    parser.add_argument('--cases', nargs='+', default=['test1.json', 'test2.json', 'test12.json'])
    parser.add_argument('--agent', action='append', help='name=path/to/python_bot.py; two agents give paired differences')
    parser.add_argument('--repeats', type=int, default=2)
    parser.add_argument('--seed', type=int, default=20261126, help='execution-order seed; cases are fixed')
    parser.add_argument('--output', type=Path, default=ROOT / 'reports/latest')
    args = parser.parse_args()
    if args.repeats < 1:
        parser.error('repeats must be positive')
    upstream = args.upstream.resolve()
    if args.prepare:
        prepare(upstream, str(Path(args.maven).resolve()) if Path(args.maven).exists() else args.maven,
                args.maven_repository.resolve())
    agents = dict(item.split('=', 1) for item in args.agent) if args.agent else {
        'wait': str(ROOT / 'wait_bot.py'), 'direct': str(ROOT / 'direct_bot.py')}
    if any(not name or any(c not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-' for c in name)
           for name in agents):
        parser.error('agent names must contain only letters, digits, underscore or hyphen')
    benchmark(upstream, args.cases, agents, args.repeats, args.seed, args.output.resolve())


if __name__ == '__main__':
    main()
