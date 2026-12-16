#!/usr/bin/env python3

import sys
from itertools import chain, product

INPUT = './test.txt' if (TEST := 'run' not in sys.argv) else './input.txt'


class Op:
    def __init__(self, raw: str):
        raw = raw[1:-1]

        if raw.isnumeric():
            self.kind = 'APPEND'
            self.args = [raw]
        elif raw.startswith('*'):
            self.kind = 'MULTIPLY'
            self.args = [raw[1:]]
        elif raw.startswith('/'):
            self.kind = 'DIVIDE'
            self.args = [raw[1:]]
        elif raw == 'oct':
            self.kind = 'OCT'
            self.args = []
        elif raw == 'bksp':
            self.kind = 'BKSP'
            self.args = []
        else:
            a, b = raw.split('->')
            self.kind = 'REPLACE'
            self.args = [a, b]

    def __repr__(self):
        if self.kind in ('OCT', 'BKSP'):
            return self.kind
        if self.kind == 'REPLACE':
            return f'{self.kind}({self.args[0]},{self.args[0]})'
        return f'{self.kind}({self.args[0]})'

class Engine:
    def __init__(self, max_digits=-1):
        self.value = ['0']
        self.max_digits = max_digits

    def _safe_limit(self, new_value):
        if self.max_digits == -1:
            return [c for c in str(new_value)]

        if len(str(new_value)) > self.max_digits:
            return self.value

        return [c for c in str(new_value)]

    def _is_safe(self, size):
        if self.max_digits == -1:
            return True

        return size <= self.max_digits

    def _is_empty(self):
        return len(self.value) == 1 and self.value[0] == '0'

    def append(self, n):
        if self._is_empty():
            self.value[0] = n
        elif self._is_safe(len(self.value) + 1):
            self.value.append(n)

    def set(self, n):
        self.value = self._safe_limit(n)

    def multiply(self, n):
        self.value = self._safe_limit(int(n) * int(''.join(self.value)))

    def divide(self, n):
        self.value = self._safe_limit(int(''.join(self.value)) // int(n))

    def replace(self, old, new):
        for i, v in enumerate(self.value):
            if v == old:
                self.value[i] = new

    def oct(self):
        n = int(''.join(self.value))

        self.value = self._safe_limit(int(f'{n:o}'))

    def bksp(self):
        if self._is_empty():
            return

        if len(self.value) == 1:
            self.value = ['0']
        else:
            self.value = self.value[:-1]

    def reset(self):
        self.value = ['0']

    def run(self, ops):
        MAP = {
            'APPEND': self.append,
            'MULTIPLY': self.multiply,
            'DIVIDE': self.divide,
            'OCT': self.oct,
            'BKSP': self.bksp,
            'REPLACE': self.replace
        }

        for op in ops:
            MAP[op.kind](*op.args)

        return int(''.join(self.value))

operations = [Op(op) for op in open(INPUT, 'r').read().strip().split(' ')] 

part_one = sum(set([Engine().run(comb) for comb in chain.from_iterable(product(operations, repeat=r) for r in range(1, 4))]))

print('P1:', part_one)

visited = {0}
queue = [0]

while queue:
    current = queue.pop(0)

    for operation in operations:
        engine = Engine(max_digits=4)
        engine.set(current)

        next_value = engine.run([operation])

        if next_value not in visited:
            visited.add(next_value)
            queue.append(next_value)


print('P2:', sum(visited))
