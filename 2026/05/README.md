<div align="center">
  <img src="./assets/banner.svg" alt="Advent of Code 2026 · Day 05 — Rhythmic Factory" width="100%">
</div>

> [!IMPORTANT]
> **The code was written 100% by a human.** Every line of the solutions in this repository was written by hand, without any kind of help from artificial intelligence: no generated code, no hints, no suggestions.
> AI was only used afterwards, to turn that finished, hand-written code into this README (the text and the diagrams).

## 🧩 The puzzle

A machine has a numeric display that starts at `0` and a row of buttons, given as one line of bracketed tokens
such as `[9] [*9] [/2] [1->9] [oct] [bksp]`. Each button changes the number on the display:

- `[9]` types a digit at the end (on a display showing `0`, the digit replaces it);
- `[*9]` multiplies and `[/2]` divides (integer division);
- `[1->9]` turns every digit `1` into a `9`;
- `[oct]` rewrites the number in base 8;
- `[bksp]` deletes the last digit (a single digit becomes `0`).

| Part | Question |
| :--: | -------- |
| ⭐ 1 | Pressing from 1 to 3 buttons (in any order, with repeats), what is the sum of all the different values the display can show at the end? |
| ⭐ 2 | With a display that only holds 4 digits, what is the sum of every value that can be reached from `0` by any number of presses? |

## 💡 The idea

Every token is parsed into an `Op` with a `kind` (`APPEND`, `MULTIPLY`, `DIVIDE`, `REPLACE`, `OCT`, `BKSP`) and its
arguments. An `Engine` keeps the display as a **list of digit characters** and has one method per kind; `run` looks
each op up in a dictionary and calls it, then returns the display as an `int`.

<div align="center">
  <img src="./assets/sequences.svg" alt="The display going 0, 9, 81, 121, 929 with the buttons 9, *9, oct and 1->9, and how part 1 enumerates sequences" width="100%">
</div>

### Part 1

`itertools.product(operations, repeat=r)` for `r` in `1..3`, chained together, gives every ordered sequence of
presses. Each sequence runs on a new `Engine()` with no digit limit, the results go into a `set`, and the answer
is the sum of that set.

### Part 2

A **breadth-first search** over display values. The queue and the `visited` set start with `0`. For each value
taken from the queue, every button is pressed once on a new `Engine(max_digits=4)` that was `set` to that value;
any result not seen before is added to `visited` and to the queue. The answer is `sum(visited)`.

The digit limit is what makes the search end: when an operation would produce more than 4 digits,
`_safe_limit` keeps the old value, and `append` ignores a fifth digit.

<div align="center">
  <img src="./assets/reachable.svg" alt="BFS from 0 on the example: 0 to 9, then 99, 81, 4 and 11, then 49, 36 and 2 from 4; values above 4 digits keep the display unchanged" width="100%">
</div>

## 🛠️ Implementations

| Language | Highlights |
| -------- | ---------- |
| [Python](./python) | `Op` parses each token by its shape (`isnumeric`, `*`, `/`, `oct`, `bksp`, otherwise `a->b`). `Engine` stores the display as a list of characters, so `REPLACE` swaps digits in place and `BKSP` slices off the last one. `OCT` uses the format spec `f'{n:o}'`. Part 1 brute-forces all 1–3 press sequences with `itertools.product`; part 2 is a BFS with a `list` queue and a 4-digit `Engine`. |

```python
# part 1: every sequence of 1 to 3 presses, distinct results summed
part_one = sum(set([Engine().run(comb) for comb in chain.from_iterable(product(operations, repeat=r) for r in range(1, 4))]))
```

## ⏱️ Complexity

With `b` buttons and `V` reachable values (at most `10⁴`, because of the 4-digit limit):

| | Time | Memory |
| - | :--: | :----: |
| Part 1 | `O(b³)` sequences, each of at most 3 ops | `O(b³)` for the set of results |
| Part 2 | `O(V · b)` presses | `O(V)` for `visited` and the queue |

## ▶️ Running

`python/main.py` reads `./test.txt` from the current directory, or `./input.txt` when `run` is passed as an argument.

```bash
cd python && python3 main.py        # example (test.txt)
cd python && python3 main.py run    # real input (input.txt)
```
