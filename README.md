*This project has been created as part of the 42 curriculum by ealbespy, besaipid.*

# A-Maze-ing

## Description

A-Maze-ing is a maze generator written in Python. It reads a configuration
file, generates a random maze containing a visible "42", writes it to a file
with one hexadecimal digit per cell, and displays it in a window with the
MiniLibX.

The goal is to discover maze algorithms (generation and shortest path), and to
write a generator that can be reused in another project: the `mazegen` package.

Features:

- two generation algorithms: depth-first search and Prim;
- perfect mazes (one single path), or boards with several routes, usable by a
  Pac-Man-like game;
- reproducible mazes thanks to a seed;
- shortest path from the entry to the exit.

## Instructions

Requirements: Linux with a graphical display, uv, Python 3.11 or later (needed by
the pinned version of flake8), and the system library `libxcb-keysyms1`, used
by the MiniLibX.

```bash
make install    # create .venv and install the dependencies with uv
make run        # start the program with config.txt
make debug      # start it in pdb, the Python debugger
make lint       # flake8 and mypy
make clean      # remove the caches
```

To start the program without `make`, activate the virtual environment first:

```bash
source .venv/bin/activate
python3 a_maze_ing.py config.txt
```

Replace `config.txt` with another file name to use another configuration.

Keys, in the window:

| Key | Action |
|---|---|
| `1` | generate a new maze |
| `2` | show or hide the shortest path |
| `3` | change the colours, including the walls |
| `4` | quit |

To check the output file with the script given by the subject:

```bash
.venv/bin/python maze_analyzer.py maze.txt
```

## Configuration file

One `KEY=VALUE` pair per line. Empty lines and lines starting with `#` are
ignored. An unknown key, a key given twice or an invalid value is an error.

| Key | Required | Value | Example |
|---|---|---|---|
| `WIDTH` | yes | number of columns, 1 to 100 | `WIDTH=20` |
| `HEIGHT` | yes | number of rows, 1 to 100 | `HEIGHT=15` |
| `ENTRY` | yes | entry cell, `x,y` | `ENTRY=0,0` |
| `EXIT` | yes | exit cell, `x,y`, different from the entry | `EXIT=12,13` |
| `OUTPUT_FILE` | yes | name of the output file | `OUTPUT_FILE=maze.txt` |
| `PERFECT` | yes | `True` or `False` | `PERFECT=True` |
| `SEED` | no | 0 to 1000000; random when absent | `SEED=42` |
| `ALGORITHM` | no | `dfs` (default) or `prim` | `ALGORITHM=prim` |

Coordinates start at `0,0`, in the top left corner. The entry and the exit
cannot be inside the "42". Under 9x7 cells, the maze is generated without the
"42" and a message is printed. With `PERFECT=False`, the smallest maze is 2x3.

### Output file

Each cell is one hexadecimal digit, the sum of its closed walls: North = 1,
East = 2, South = 4, West = 8. After an empty line come the entry, the exit and
the shortest path, written with the letters `N`, `E`, `S` and `W`.

## Algorithms

### Depth-first search (default)

Also called recursive backtracker. From the entry, walk to a random unvisited
neighbour and open the wall between the two cells. When stuck, go back one
cell. The maze is finished when there is nothing left to visit.

Why this algorithm:

- it opens one wall per new cell, so the maze is always connected and perfect;
- it makes long winding corridors, which are pleasant to solve;
- it is short and easy to explain: we use a list as a stack instead of a
  recursive function, so large mazes do not reach Python's recursion limit.

### Prim

The maze grows from the entry: at each step, a random cell next to the maze is
attached to it. It gives shorter corridors and more dead-ends, so the two
algorithms produce mazes with a different look.

### Boards with several routes (`PERFECT=False`)

After the generation, `braid` opens one more wall at the dead-ends. Each wall
opened adds a loop. A wall is closed again if opening it creates a 3x3 open
area, which the subject forbids.

### Shortest path

`solve` uses a breadth-first search: it explores the cells by increasing
distance from the entry, so the first path that reaches the exit is a shortest
one.

## Reusable code

The `mazegen/` folder does not depend on the display or on the configuration
file. It is available as a package at the root of the repository, ready to be
installed in another project. The full documentation is in
[mazegen/README.md](mazegen/README.md), and it is also included in the package.

### Build the package (optional)

The `.whl` file is already in the repository. To build it again from the
sources, at the root of the repository:

```bash
make install
.venv/bin/python -m build --outdir .
```

### Use it in another project

1. Create an empty project with its own virtual environment, and install the
   package (replace `path/to` with the location of this repository):

```bash
mkdir demo && cd demo
python3 -m venv venv
source venv/bin/activate
pip install path/to/mazegen-1.0.0-py3-none-any.whl
```

2. Create a file `test.py`:

```python
from mazegen import MazeGenerator

config = {
    "WIDTH": 12,                  # size
    "HEIGHT": 8,
    "ENTRY": (0, 0),
    "EXIT": (11, 7),
    "PERFECT": True,              # False: several routes
    "SEED": 7,                    # None: random maze
    "OUTPUT_FILE": "maze.txt",
}

generator = MazeGenerator(config)
maze = generator.dfs()            # or generator.prim()
generator.write_output(maze)      # write the maze in OUTPUT_FILE

print(maze[0][0].walls)           # closed walls of the cell x=0, y=0
print(generator.solve(maze))      # shortest path, as letters
print(generator.solution)         # shortest path, as (x, y) cells
```

3. Run it, then check the maze with the script given by the subject:

```bash
python test.py
cat maze.txt
python path/to/maze_analyzer.py maze.txt
```

4. Leave the virtual environment:

```bash
deactivate
```

## Team and project management

### Roles

- **besaipid**: MiniLibX display (window, drawing, colours, keys), cell grid
  and "42" pattern, Prim's algorithm.
- **ealbespy**: configuration file, depth-first search, boards with several
  routes, shortest path, output file, Makefile and `mazegen` package.

### Planning

We did not write a detailed schedule. We split the work in two parts, the
display on one side and the configuration and generation on the other, and
expected to finish the display first, around 12 December.

The display took longer than expected, and we added steps along the way: the
split into two packages, the boards with several routes, and the move from pip
to uv. How it went:

| Dates | Work |

| 8 to 13 December  | window and drawing of the maze |
| 14 to 18 December | configuration, depth-first search, shortest path, output file, split between `mazegen` and `interface`, Prim, Makefile, `PERFECT=False` |
| 19 to 21 December | cleaning, lint, docstrings, package and documentation |

### What worked well, what could be improved

What worked well:

- separating the generation from the display: each of us could work on one part,
  and the generator can be reused alone;
- checking the mazes with the analysis script given by the subject;
- validating the whole configuration before generating anything.

What could be improved:

- choosing the tools together from the start, instead of changing from pip to uv
  near the end;
- the speed of the display: the window is drawn pixel by pixel, which takes a few
  seconds.

The main difficulty was working with the MiniLibX, which was complicated to use.
If we had to do this project again, we would display the maze in the terminal
instead.

### Tools

Git and GitHub, uv and venv, flake8, mypy, pdb, pydantic (validation of the
configuration), and the `maze_analyzer.py` script given by the subject.

## Resources

- [Python tutorial: classes](https://docs.python.org/3/tutorial/classes.html)
- [Python tutorial: virtual environments](https://docs.python.org/3/tutorial/venv.html)
- [PEP 257](https://peps.python.org/pep-0257/): how to write docstrings

We also used:

- the subject and the files provided with it (MiniLibX, analysis script);
- the documentation of the libraries and tools of the project;
- general explanations of maze generation and shortest path algorithms;
- discussions between us to compare ideas and review the code.

### Use of AI

AI assistants were used for:

- **documentation**: docstrings, this README and the package documentation;

- **checks**: testing thousands of mazes against the rules of the subject.

## License

MIT, see [LICENSE.md](LICENSE.md).
