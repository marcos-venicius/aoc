<div align="center">
  <img src="./assets/banner.svg" alt="Advent of Code 2026 · Day 01 — Dusty Shed" width="100%">
</div>

> [!IMPORTANT]
> **The code was written 100% by a human.** Every line of the solutions in this repository was written by hand, without any kind of help from artificial intelligence: no generated code, no hints, no suggestions.
> AI was only used afterwards, to turn that finished, hand-written code into this README (the text and the diagrams).

## 🧩 The puzzle

The input is a list of whole numbers, one per line, and many of them repeat.
Both parts are about how often each number shows up: one part looks at the most common numbers, the other at the rarest ones.

| Part | Question |
| :--: | -------- |
| ⭐ 1 | What is the product of the three numbers that appear most often? |
| ⭐ 2 | What is the product of the three numbers that appear least often? |

## 💡 The idea

Both parts come from the same **frequency table**:

1. Read the whole file, split it on whitespace and turn every piece into an `int`.
2. Count the occurrences of each value with `collections.Counter`.
3. Sort the `(value, count)` pairs by count, from the rarest to the most common.

After that, each part is just a slice of the sorted list:

- **Part 1** multiplies the values of the last three pairs (`data[-1]`, `data[-2]`, `data[-3]`).
- **Part 2** multiplies the values of the first three pairs (`data[0]`, `data[1]`, `data[2]`).

On the example (`test.txt`, 21 numbers), the six distinct values appear between 1 and 6 times:

<div align="center">
  <img src="./assets/frequencies.svg" alt="Bar chart of the example frequencies sorted by count: 55, 45 and 78 are the rarest, 76, 43 and 57 the most common" width="100%">
</div>

## 🛠️ Implementations

| Language | Highlights |
| -------- | ---------- |
| [Python](./python) | A single script with no functions: one line parses, counts and sorts the input, and two lines compute the products. The input file is chosen with a walrus assignment: `test.txt` by default, `input.txt` when `run` is passed. |

```python
data = sorted(Counter(list(map(int, open(INPUT, 'r').read().strip().split()))).items(), key=lambda x: x[1])

part_one = data[-1][0] * data[-2][0] * data[-3][0]
part_two = data[0][0] * data[1][0] * data[2][0]
```

## ⏱️ Complexity

With `n` numbers in the input and `u` distinct values:

| | Time | Memory |
| - | :--: | :----: |
| Both parts | `O(n + u log u)` | `O(n)` |

## ▶️ Running

The script reads `./test.txt` from the current directory, or `./input.txt` when `run` is passed as an argument.

```bash
cd python
python3 main.py        # example (test.txt)
python3 main.py run    # real input (input.txt)
```
