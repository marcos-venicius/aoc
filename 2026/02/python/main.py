#!/usr/bin/env python3

import sys

INPUT = './test.txt' if (TEST := 'run' not in sys.argv) else './input.txt'


data = [x for x in open(INPUT, 'r').read().strip()]

curr = ['o', 'y', 'g', 'b', 'v', 'r']
MAP = dict([(c, i + 1) for i, c in enumerate(curr)])

curr = ['r', 'o', 'y', 'g', 'b', 'v']

def find(lst):
    d = 0
    idx = 0

    for c in lst:
        while True:
            d += 1

            idx = (idx + 1) % len(curr)

            if curr[idx] == c:
                break

    return d

print('P1:', find(data))

input_part_two = sorted(data, key=lambda c: MAP[c], reverse=True)

print('P2:', find(input_part_two))
