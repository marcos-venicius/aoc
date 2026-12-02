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

Both parts come from the same **frequency table**: how many times each value shows up.
Part 1 takes the three values with the highest counts, part 2 the three with the lowest counts, and each part multiplies those three values.

The two languages build and read that table in different ways:

- **Python** reads the whole file, splits it on whitespace, turns every piece into an `int`, counts the values with `collections.Counter` and sorts the `(value, count)` pairs by count, from the rarest to the most common. Part 1 multiplies the values of the last three pairs (`data[-1]`, `data[-2]`, `data[-3]`) and part 2 the values of the first three (`data[0]`, `data[1]`, `data[2]`).
- **C** reads the whole file into a buffer, parses the digits of each line into an array of `int`s, and uses every number as an index into a fixed `counter[1000]` array, incrementing that slot. Nothing is sorted: `most_common` and `least_common` scan the 1000 slots, skip the empty ones, and return the index with the highest (or lowest) count. Each one is called three times, passing the indices already picked so that they are skipped.

On the example (`test.txt`, 21 numbers), the six distinct values appear between 1 and 6 times:

<div align="center">
  <img src="./assets/frequencies.svg" alt="Bar chart of the example frequencies sorted by count: 55, 45 and 78 are the rarest, 76, 43 and 57 the most common" width="100%">
</div>

## 🛠️ Implementations

| Language | Highlights |
| -------- | ---------- |
| [Python](./python) | A single script with no functions: one line parses, counts and sorts the input, and two lines compute the products. The input file is chosen with a walrus assignment: `test.txt` by default, `input.txt` when `run` is passed. |
| [C](./c) | No sorting: the values index a static `int counter[1000]`, and the top and bottom three are found with repeated linear scans over it. The file is loaded with `fseek`/`ftell`/`fread`, and the input file is picked at compile time with a `#define TEST` switch. |

```python
data = sorted(Counter(list(map(int, open(INPUT, 'r').read().strip().split()))).items(), key=lambda x: x[1])

part_one = data[-1][0] * data[-2][0] * data[-3][0]
part_two = data[0][0] * data[1][0] * data[2][0]
```

```c
for (size_t i = 0; i < numbers_size; i++) counter[numbers[i]]++;

int a = most_common(-1, -1);
int b = most_common(a, -1);
int c = most_common(a, b);

int x = least_common(-1, -1);
int y = least_common(x, -1);
int z = least_common(x, y);
```

## ⏱️ Complexity

With `n` numbers in the input, `u` distinct values and `K = 1000` counter slots in C:

| | Time | Memory |
| - | :--: | :----: |
| Python | `O(n + u log u)` | `O(n)` |
| C | `O(n + K)` (six scans of the `K` slots) | `O(n + K)` |

## ▶️ Running

**Python** reads `./test.txt` from the current directory, or `./input.txt` when `run` is passed as an argument.

```bash
cd python
python3 main.py        # example (test.txt)
python3 main.py run    # real input (input.txt)
```

**C** takes no arguments: it reads `./input.txt` from the current directory, because `main.c` has `#define TEST 0`. Change it to `#define TEST 1` to read `./test.txt` instead.

```bash
cd c
cc main.c -o main
./main                 # real input (input.txt)
```
