<div align="center">
  <img src="./assets/banner.svg" alt="Advent of Code 2026 · Day 02 — Fulminating Farmland" width="100%">
</div>

> [!IMPORTANT]
> **The code was written 100% by a human.** Every line of the solutions in this repository was written by hand, without any kind of help from artificial intelligence: no generated code, no hints, no suggestions.
> AI was only used afterwards, to turn that finished, hand-written code into this README (the text and the diagrams).

## 🧩 The puzzle

A robot drives along a road of coloured waypoints that repeat forever in the same order: red, orange, yellow, green, blue, violet (`roygbv`), then red again.
It starts on a red waypoint and its program is a string of colour letters: each letter tells it to drive forward to the next waypoint of that colour.
The distance of a move is the number of waypoints it drives past to get there.

| Part | Question |
| :--: | -------- |
| ⭐ 1 | What is the total distance the robot drives to run the whole program? |
| ⭐ 2 | What is the total distance once the instructions of the program are put in a different order? |

## 💡 The idea

The six colours form a **cycle**, so a move is just "how many steps forward from my colour to the target colour", a number from `1` to `6`.
Asking for the same colour again is never `0`: the robot has to drive a whole lap, `6` steps.

- **Part 1** walks the program in its original order, starting on red, and adds up the steps.
- **Part 2** runs the same walk on a **sorted copy** of the program. Both languages give every colour a key (`o`=1, `y`=2, `g`=3, `b`=4, `v`=5, `r`=6) and sort by it from the highest to the lowest, so the letters come out grouped as `r`, `v`, `b`, `g`, `y`, `o`.

On the example (`test.txt`, `rybryb`):

<div align="center">
  <img src="./assets/cycle.svg" alt="Colour cycle r o y g b v and the step-by-step distances of rybryb and of its sorted version rrbbyy" width="100%">
</div>

## 🛠️ Implementations

| Language | Highlights |
| -------- | ---------- |
| [Python](./python) | Simulates the drive: an index into `['r', 'o', 'y', 'g', 'b', 'v']` moves forward one waypoint at a time (`idx = (idx + 1) % len(curr)`), counting every step, until it lands on the wanted colour. The `do ... while` shape of the loop is what makes a repeated colour cost a full lap. The sort key comes from a `dict` built over the rotated list `['o', 'y', 'g', 'b', 'v', 'r']`. |
| [MCA](./mca) | Written in the author's own language [MCA](https://github.com/marcos-venicius/MCA). No simulation: it `zip`s the program with itself shifted by one (with `r` in front as the start) and computes each move in closed form, `mod(to - from - 1, 6) + 1`. The sort key is built with a `reduce` over the letters of `COLORS`, using the same `mod(i - 1, 6) + 1` trick. |

```python
for c in lst:
    while True:
        d += 1

        idx = (idx + 1) % len(curr)

        if curr[idx] == c:
            break
```

```
find = \(lst) -> sum(map(zip(concat([COLORS[0]], lst), lst), \(p) -> math.mod(index_of(COLORS, p[1]) - index_of(COLORS, p[0]) - 1, len(COLORS)) + 1))

println('P1:', find(data))
println('P2:', find(sort(data, key: \(c) -> MAP[c], reverse: true)))
```

## ⏱️ Complexity

With `n` letters in the program (each move is at most 6 steps):

| | Time | Memory |
| - | :--: | :----: |
| Part 1 | `O(n)` | `O(n)` (the program is read into a list) |
| Part 2 | `O(n log n)` (the sort) | `O(n)` |

## ▶️ Running

Both versions read `./test.txt` from the current directory, or `./input.txt` when `run` is passed as an argument.

```bash
cd python
python3 main.py        # example (test.txt)
python3 main.py run    # real input (input.txt)
```

```bash
cd mca
mca main.mca           # example (test.txt)
mca main.mca run       # real input (input.txt)
```
