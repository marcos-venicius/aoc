import sys

INPUT = './test.txt' if (TEST := 'run' not in sys.argv) else './input.txt'

def aoc_read_file_as_lines() -> list[str]:
    return open(INPUT, 'r').read().strip().splitlines()

def aoc_remove_empty_lines(lines: list[str]) -> list[str]:
    return [line for line in lines if line.strip() != '']

def aoc_lines_as_int(lines: list[str]) -> list[int]:
    return [int(line) for line in lines]

def aoc_split_each_line_by_delimiter(lines: list[str], delimiter=' ') -> list[list[str]]:
    return [line.split(delimiter) for line in lines]

def aoc_is_test_mode():
    return TEST
