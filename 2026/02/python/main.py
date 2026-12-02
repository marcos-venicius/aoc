#!/usr/bin/env python3

import sys

INPUT = './test.txt' if (TEST := 'run' not in sys.argv) else './input.txt'

data = open(INPUT, 'r').read().strip()

d = 0
curr = ['r', 'o', 'y', 'g', 'b', 'v']
idx = 0

for c in data:
    while True:
        d += 1

        idx = (idx + 1) % len(curr)

        if curr[idx] == c:
            break

print('P1:', d)
print('P2:', None)
