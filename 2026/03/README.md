<div align="center">
  <img src="./assets/banner.svg" alt="Advent of Code 2026 · Day 03 — Foggy Forest" width="100%">
</div>

> [!IMPORTANT]
> **The code was written 100% by a human.** Every line of the solutions in this repository was written by hand, without any kind of help from artificial intelligence: no generated code, no hints, no suggestions.
> AI was only used afterwards, to turn that finished, hand-written code into this README (the text and the diagrams).

## 🧩 The puzzle

The input is a map of a forest: `#` is a tree and `.` is open ground.
The puzzle is about **squares** whose four corners all stand on trees, of any size.

| Part | Question |
| :--: | -------- |
| ⭐ 1 | How many squares, aligned with the rows and columns of the map, have a tree on every corner? |
| ⭐ 2 | How many squares have a tree on every corner when tilted squares count as well? |

## 💡 The idea

Both parts are solved in one pass over the map in Python: for every tree, the code looks for the squares that have that tree as a corner.
The example below is the 5×5 map used by the Odin visualization (`odin/test.txt`).

<div align="center">
  <img src="./assets/squares.svg" alt="Part 1 finds the one grid-aligned square of the 5x5 example by going right then down; part 2 turns vectors by 90 degrees and finds five squares, four of them tilted" width="100%">
</div>

### Part 1

From a tree at `(x, y)`, `get_next_trees` lists every tree further right on the same row.
For each of them, at distance `d`, the square is complete when both cells `d` rows below, `(x, y + d)` and `(x + d, y + d)`, are trees too (and still inside the map).
Each square is reached exactly once, from its top-left corner, so a plain counter is enough.

### Part 2

From a tree `a`, `find_squares_from_pos` tries **every other tree** `b` of the map as the next corner.
The two missing corners come from turning a vector by 90°: `get_next_vertice(a, b)` returns `b + (y, -x)`, where `(x, y) = a - b`.
So `c = get_next_vertice(a, b)` and `d = get_next_vertice(b, c)`, and the square is kept when `c` and `d` are both trees inside the map.

The same square is found again from its other corners, so every square is turned into a key, its four corners **sorted**, and stored in a `set`.
The answer is the size of that set.

### The Odin visualization

The Odin program does not print an answer: it is a [raylib](https://www.raylib.com) window (`AOC 2026 - 03 part 02`) that draws the map of `test.txt` and shows the part 2 search, using the same `get_next_vertice` / `find_squares_from_pos` logic as the Python version.

- **Click a tree** to draw every square that has it as a corner, each one in a different colour. A green bar at the bottom means squares were found, a red bar (gone after 2 seconds) means none.
- Press <kbd>A</kbd> to start (or stop) an animation that moves through every cell, row by row, every 0.3 seconds, drawing the squares of each one.
- Press <kbd>C</kbd> to clear the drawing and <kbd>Q</kbd> to quit.

The author recorded the visualization running on the 5×5 example:

> [!TIP]
> [🎬 Watch the recording of the Odin visualization (demo.webm)](./assets/demo.webm)

## 🛠️ Implementations

| Language | Highlights |
| -------- | ---------- |
| [Python](./python) | Solves both parts in the same double loop over the map. Part 1 counts grid-aligned squares from their top-left corner; part 2 collects every square from `find_squares_from_pos` into a `set` of sorted corner tuples (`get_key`). |
| [Odin](./odin) | A visualization of part 2 with `vendor:raylib`: a 420×420 window, 24 px cells (trees in dark green, ground in brown), squares drawn with `DrawLineEx` through the cell centres. A small `Mode` (`STALE`, `SELECTED`, `ANIM`) and `State` (`STALE`, `FOUND`, `NOT_FOUND`) drive the clicks, the animation and the status bar. |

```python
def get_next_vertice(a, b):
    x = a[0] - b[0]
    y = a[1] - b[1]

    return (b[0] + y, b[1] - x)
```

```odin
c := get_next_vertice(pos, b)

if !is_filled(board, c) do continue

d := get_next_vertice(b, c)

if !is_filled(board, d) do continue

append(&squares, [4]Pos{pos, b, c, d})
```

## ⏱️ Complexity

With a map of `W × H = N` cells and `T` trees:

| | Time | Memory |
| - | :--: | :----: |
| Part 1 | `O(T · W)` (a scan of the rest of the row per tree) | `O(1)` besides the map |
| Part 2 | `O(T · N)` (every tree tried against every cell) | `O(S)`, the set of `S` squares found |
| Odin (one click) | `O(N)` | `O(squares of that tree)` |

## ▶️ Running

**Python** reads `./test.txt` from the current directory, or `./input.txt` when `run` is passed as an argument.

```bash
cd python
python3 main.py        # example (test.txt)
python3 main.py run    # real input (input.txt)
```

**Odin** always reads `test.txt` from the current directory and opens a raylib window (raylib ships with Odin as `vendor:raylib`).

```bash
cd odin
odin run .
```
