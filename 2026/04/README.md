<div align="center">
  <img src="./assets/banner.svg" alt="Advent of Code 2026 · Day 04 — Perilous Pier" width="100%">
</div>

> [!IMPORTANT]
> **The code was written 100% by a human.** Every line of the solutions in this repository was written by hand, without any kind of help from artificial intelligence: no generated code, no hints, no suggestions.
> AI was only used afterwards, to turn that finished, hand-written code into this README (the text and the diagrams).

## 🧩 The puzzle

The input is a list of colour barcodes, one per line, written with one letter per colour (`r`, `g`, `b`, `y`,
`v`, `o`). Some positions are unreadable and show `?`. Each barcode is made by repeating a short sequence of
colours, and the question is how short that sequence can be.

| Part | Question |
| :--: | -------- |
| ⭐ 1 | What is the sum, over all barcodes, of the shortest repeating length that fits each one? |
| ⭐ 2 | Joining all the lines into one long barcode, what is the shortest repeating length that fits it? |

## 💡 The idea

Both parts use the same function, `minimum_instructions`. It tries every length `k` from `1` up to the length of
the barcode. For a given `k`, character `i` belongs to slot `i % k`, and a list of `k` slots remembers the first
colour seen in each one. `?` is skipped, so it fits any slot. If a slot meets a second, different colour, that `k`
is rejected and the next one is tried; the first `k` that goes through the whole barcode is returned.

On the example line `?y??v?or`, `k = 1` fails at once (`y` then `v`), `k = 2` and `k = 3` each have a slot with
two colours, and `k = 4` is the first length where every slot agrees:

<div align="center">
  <img src="./assets/period.svg" alt="The barcode ?y??v?or folded into rows of width 2, 3 and 4; only width 4 has no slot with two different colours" width="100%">
</div>

- **Part 1** calls the function once per line (`data.splitlines()`) and sums the results.
- **Part 2** removes the newlines (`data.replace('\n', '')`) and calls it once on the whole input as a single barcode.

## 🛠️ Implementations

| Language | Highlights |
| -------- | ---------- |
| [Python](./python) | A single function shared by both parts: an outer loop over `k`, a `slots` list of size `k` filled lazily, and an early `break` on the first conflicting colour. If no `k` were ever valid it would raise an exception. |

```python
slot = i % k

if slots[slot] is None:
    slots[slot] = color
elif slots[slot] != color:
    valid = False
    break
```

## ⏱️ Complexity

With `n` the length of a barcode and `k` the length found:

| | Time | Memory |
| - | :--: | :----: |
| Part 1 | `O(k · n)` per line, summed over all lines | `O(k)` for the slots |
| Part 2 | `O(k · n)` on the joined barcode | `O(n)` for the joined string |

## ▶️ Running

`python/main.py` reads `./test.txt` from the current directory, or `./input.txt` when `run` is passed as an argument.

```bash
cd python && python3 main.py        # example (test.txt)
cd python && python3 main.py run    # real input (input.txt)
```
