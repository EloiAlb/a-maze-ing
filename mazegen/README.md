# mazegen

Reusable maze generator from the A-Maze-ing project (42). It only needs the
Python standard library: no display, no configuration file.

## Install

```bash
pip install mazegen-1.0.0-py3-none-any.whl
```

## Basic example

```python
from mazegen import MazeGenerator

config = {
    "WIDTH": 20,
    "HEIGHT": 15,
    "ENTRY": (0, 0),
    "EXIT": (19, 14),
    "PERFECT": True,
    "SEED": 42,
    "OUTPUT_FILE": "maze.txt",
}

generator = MazeGenerator(config)
maze = generator.dfs()          # or generator.prim()
path = generator.solve(maze)    # "EESS...": the shortest path
generator.write_output(maze)    # optional: writes OUTPUT_FILE
```

## Parameters

| Key | Type | Meaning |
|---|---|---|
| `WIDTH`, `HEIGHT` | `int` | size of the maze, in cells |
| `ENTRY`, `EXIT` | `(x, y)` | two different cells inside the maze |
| `PERFECT` | `bool` | `True`: one single path; `False`: at least 2 loops |
| `SEED` | `int` or `None` | same seed, same mazes; `None`: random |
| `OUTPUT_FILE` | `str` | only needed by `write_output` |

The generator does not check the types of the values. It raises a
`ValueError` when `ENTRY` or `EXIT` is inside the "42" pattern, or when the
maze is too small for `PERFECT=False` (at least 2x3). Under 9x7, the maze is
generated without the "42" and a message is printed.

Each call to `dfs()` or `prim()` on the same generator returns a new maze.

## Read the maze

`dfs()` and `prim()` return a list of rows of `Cell`: use `maze[y][x]`.
`x` grows to the east, `y` grows to the south.

| Attribute | Meaning |
|---|---|
| `cell.walls` | closed walls: North = 1, East = 2, South = 4, West = 8 |
| `cell.cords` | position `(x, y)` |
| `cell.is_pattern` | 1 if the cell belongs to the "42" |

```python
if maze[0][0].walls & 2:
    print("the east wall of the cell (0, 0) is closed")
```

## Read the solution

`solve(maze)` returns the shortest path as letters (`N`, `E`, `S`, `W`), or
an empty string if there is none. After the call, `generator.solution` holds
the same path as a list of `(x, y)` cells, entry and exit included.

## License

MIT, see `LICENSE.md`.
