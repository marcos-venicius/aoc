#!/usr/bin/env python3

import sys

INPUT = './test.txt' if (TEST := 'run' not in sys.argv) else './input.txt'

data = open(INPUT, 'r').read().strip().splitlines()

H = len(data)
W = len(data[0])

def get_key(square):
    return tuple(sorted(square, key=lambda p: (min(p), max(p), p)))

def is_filled(p):
    if p[0] < 0 or p[0] >= W:
        return False
    if p[1] < 0 or p[1] >= H:
        return False

    return data[p[1]][p[0]] == '#'

def get_next_vertice(a, b):
    x = a[0] - b[0]
    y = a[1] - b[1]

    return (b[0] + y, b[1] - x)

def find_squares_from_pos(p):
    if not is_filled(p):
        return []

    squares = []

    for y in range(H):
        for x in range(W):
            if (p[0] == x and p[1] == y) or data[y][x] != '#':
                continue

            b = (x, y)

            c = get_next_vertice(p, b)

            if not is_filled(c):
                continue

            d = get_next_vertice(b, c)

            if not is_filled(d):
                continue

            squares.append([p, b, c, d])

    return squares


def get_next_trees(x, y):
    points = []

    for i in range(1, W - x):
        if data[y][x + i] == '#':
            points.append(x + i)

    return points

count = 0
squares_found = set()

for y in range(H):
    for x in range(W):
        if data[y][x] == '.':
            continue

        for square in find_squares_from_pos((x, y)):
            squares_found.add(get_key(square))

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
print('P2:', len(squares_found))
