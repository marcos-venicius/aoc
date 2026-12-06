#!/usr/bin/env python3

import sys

INPUT = './test.txt' if (TEST := 'run' not in sys.argv) else './input.txt'

data = open(INPUT, 'r').read().strip()

barcodes = data.splitlines()
big_barcode = data.replace('\n', '')

def minimum_instructions(barcode):
    for k in range(1, len(barcode) + 1):
        slots = [None] * k
        valid = True

        for i, color in enumerate(barcode):
            if color == '?': continue

            slot = i % k

            if slots[slot] is None:
                slots[slot] = color
            elif slots[slot] != color:
                valid = False
                break

        if valid:
            return k

    raise Exception("what's going on?")

print('P1:', sum(minimum_instructions(barcode) for barcode in barcodes))
print('P2:', minimum_instructions(big_barcode))
