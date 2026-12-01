#!/usr/bin/env python3

import sys
from collections import Counter

INPUT = './test.txt' if (TEST := 'run' not in sys.argv) else './input.txt'

data = sorted([(k, v) for k, v in dict(Counter(list(map(int, open(INPUT, 'r').read().strip().split())))).items()], key=lambda x: x[1], reverse=True)

part_one = data[0][0] * data[1][0] * data[2][0]
part_two = data[-1][0] * data[-2][0] * data[-3][0]

print('P1:', part_one)
print('P2:', part_two)
