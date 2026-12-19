#!/usr/bin/env python3

from lib import aoc_read_file_as_lines, aoc_is_test_mode, aoc_remove_empty_lines

if aoc_is_test_mode():
    print('MODE: TEST\n\n')

lines = aoc_remove_empty_lines(aoc_read_file_as_lines())

print(lines)

print('P1:', None)
print('P2:', None)
