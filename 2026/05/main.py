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
    def __init__(self):
        self.value = ['0']

    def _is_empty(self):
        return len(self.value) == 1 and self.value[0] == '0'

    def append(self, n):
        if self._is_empty():
            self.value[0] = n
        else:
            self.value.append(n)

    def multiply(self, n):
        self.value = [c for c in str(int(n) * int(''.join(self.value)))]

    def divide(self, n):
        self.value = [c for c in str(int(''.join(self.value)) // int(n))]

    def replace(self, old, new):
        for i, v in enumerate(self.value):
            if v == old:
                self.value[i] = new

    def oct(self):
        n = int(''.join(self.value))

        self.value = [c for c in f'{n:o}']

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

combs = list(chain.from_iterable(product(operations, repeat=r) for r in range(1, 4)))

engine = Engine()

numbers = set()

for comb in combs:
    n = engine.run(comb)
    numbers.add(n)

    engine.reset()

print('P1:', sum(numbers))
print('P2:', None)
