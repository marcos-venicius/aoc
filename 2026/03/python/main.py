#!/usr/bin/env python3

import sys

INPUT = './test.txt' if (TEST := 'run' not in sys.argv) else './input.txt'

data = open(INPUT, 'r').read().strip().splitlines()

H = len(data)
W = len(data[0])

def get_next_trees(x, y):
    points = []

    for i in range(1, W - x):
        if data[y][x + i] == '#':
            points.append(x + i)

    return points

count = 0

for y in range(H):
    for x in range(W):
        if data[y][x] == '.':
            continue

        next_trees = get_next_trees(x, y)

        for next_tree in next_trees:
            distance = next_tree - x

            if y + distance >= H:
                continue

            if data[y + distance][x] != '#':
                continue

            if data[y + distance][next_tree] != '#':
                continue

            count += 1
        
print('P1:', count)
print('P2:', None)
