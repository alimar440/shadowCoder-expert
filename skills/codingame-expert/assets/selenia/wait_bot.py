"""Protocol-only baseline: deliberately scores zero; no global stdin read."""
import sys

read = sys.stdin.readline
while read():
    for _ in range(int(read())):
        read()
    for _ in range(int(read())):
        read()
    for _ in range(int(read())):
        read()
    print('WAIT', flush=True)
