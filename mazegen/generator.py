"""Maze generation, reusable without MiniLibX (see MazeGenerator)."""

import random
import sys
from enum import Enum
from typing import Any

# direction -> (dx, dy, wall of the cell, wall of the neighbour)
# walls: North = 1, East = 2, South = 4, West = 8
DIRECTIONS = {
    'N': (0, -1, 1, 4),
    'E': (1, 0, 2, 8),
    'S': (0, 1, 4, 1),
    'W': (-1, 0, 8, 2),
}


class Wall(Enum):
    """Bit values representing the four walls of a maze cell."""
    NORTH = 1
    EAST = 2
    SOUTH = 4
    WEST = 8


class Cell():
    """Store a maze cell's walls, coordinates, and generation state."""
    walls = 15
    cords = (0, 0)
    is_pattern = 0
    is_visited = 0
    is_frontier = 0
    is_entry = 0,
    is_exit = 0
    is_solution = 0


class MazeGenerator():
    """Generate, solve, and write mazes from a validated configuration."""
    def __init__(self, config: dict):
        """Initialize the generator and validate the maze configuration.

        Args:
            config: Validated settings including dimensions, entry, exit, seed,
                and whether the maze must be perfect.

        Raises:
            ValueError: If the maze is too small or an
            endpoint lies in the "42"
                pattern.
        """
        self.config = config
        self.solution: list = []
        self.rng = random.Random(config['SEED'])
        self.check_size()
        self.check_pattern()

    def check_size(self) -> None:
        """Check that a maze with PERFECT=False can have its 2 loops.

        Raises:
            ValueError: if the maze is too small.
        """
        width, height = self.config['WIDTH'], self.config['HEIGHT']
        too_small = width < 2 or height < 2 or width * height < 6
        if too_small and not self.config['PERFECT']:
            raise ValueError(f"a {width}x{height} maze is too small for "
                             "PERFECT=False (at least 2x3 is needed)")

    def check_pattern(self) -> None:
        """Check the entry and the exit against the "42" pattern.

        Prints an error when the maze is too small to draw the "42".

        Raises:
            ValueError: if the entry or the exit is a cell of the "42".
        """
        if self.config['WIDTH'] < 9 or self.config['HEIGHT'] < 7:
            print("Error: the maze is too small to draw the '42' pattern "
                  "(at least 9x7 is needed)", file=sys.stderr)
            return
        matrix = self.grid
        for name in ('ENTRY', 'EXIT'):
            x, y = self.config[name]
            if matrix[y][x].is_pattern:
                raise ValueError(f"{name} ({x},{y}) is inside the "
                                 "'42' pattern")

    @property
    def grid(self) -> Any:
        """Create a fresh maze grid and mark its "42" pattern.

        Returns:
            A two-dimensional list of initialized maze cells.
        """
        matrix = []
        for y in range(self.config['HEIGHT']):
            row = []
            for x in range(self.config['WIDTH']):
                cords = (x, y)
                obj = Cell()
                obj.cords = cords
                row.append(obj)
            matrix.append(row)

        return self.fit_42(self.config, matrix)

    @staticmethod
    def fit_42(config: dict, matrix: list) -> list:
        """Mark the required "42" pattern in a maze grid when it fits.

        Args:
            config: Maze settings containing its width and height.
            matrix: Grid of cells to mark.

        Returns:
            The same grid, with pattern cells marked
            when the maze is large enough.
        """
        if config['WIDTH'] >= 9 and config['HEIGHT'] >= 7:
            x = config['WIDTH'] // 2
            y = config['HEIGHT'] // 2

            for row in matrix:
                for cell in row:
                    cell_x, cell_y = cell.cords
                    if cell_y == y - 2 and (
                            (cell_x == x - 3) or (
                                cell_x > x and cell_x <= x + 3)):
                        cell.is_pattern = 1
                    elif cell_y == y - 1 and (
                            (cell_x == x - 3) or (cell_x == x + 3)):
                        cell.is_pattern = 1
                    elif cell_y == y and (
                            cell_x >= x - 3
                            and cell_x <= x + 3) and cell_x != x:
                        cell.is_pattern = 1
                    elif cell_y == y + 1 and (
                            (cell_x == x - 1) or (cell_x == x + 1)):
                        cell.is_pattern = 1
                    elif cell_y == y + 2 and (
                            (cell_x == x - 1) or (
                                cell_x >= x + 1 and cell_x <= x + 3)):
                        cell.is_pattern = 1
        return matrix

    def prim(self) -> Any:
        """Generate a maze using randomized Prim's algorithm.

        If the maze is not required to be perfect, braid it to add passages.

        Returns:
            The generated two-dimensional maze grid.
        """
        matrix = self.grid
        width = self.config['WIDTH']
        height = self.config['HEIGHT']

        start_x, start_y = self.config['ENTRY']
        start = matrix[start_y][start_x]
        start.is_visited = 1

        visited = {(start_x, start_y)}
        frontier: set[tuple[int, int]] = set()

        def add_frontiers(x: int, y: int) -> None:
            """Add eligible neighbours of a cell to the frontier set.

            Args:
                x: The cell's horizontal coordinate.
                y: The cell's vertical coordinate.

            Returns:
                None.
            """
            for dx, dy, _, _ in DIRECTIONS.values():
                nx, ny = x + dx, y + dy
                if not (0 <= nx < width and 0 <= ny < height):
                    continue
                cell = matrix[ny][nx]
                if cell.is_pattern or (nx, ny) in visited:
                    continue
                cell.is_frontier = 1
                frontier.add((nx, ny))

        add_frontiers(start_x, start_y)

        while frontier:
            x, y = self.rng.choice(tuple(frontier))
            frontier.remove((x, y))

            cell = matrix[y][x]
            visited_neighbors = [
                matrix[ny][nx]
                for dx, dy, _, _ in DIRECTIONS.values()
                if 0 <= (nx := x + dx) < width
                and 0 <= (ny := y + dy) < height
                and (nx, ny) in visited
            ]

            if not visited_neighbors:
                continue

            self.open_wall(cell, self.rng.choice(visited_neighbors))
            cell.is_visited = 1
            cell.is_frontier = 0
            visited.add((x, y))
            add_frontiers(x, y)

        if not self.config['PERFECT']:
            self.braid(matrix)

        return matrix

    @staticmethod
    def open_wall(cell: Cell, neighbor: Cell) -> None:
        """Open the wall between two neighbouring cells, on both sides."""
        x, y = cell.cords
        nx, ny = neighbor.cords
        for dx, dy, wall, opposite in DIRECTIONS.values():
            if (x + dx, y + dy) == (nx, ny):
                cell.walls &= ~wall
                neighbor.walls &= ~opposite

    @staticmethod
    def closed_neighbors(matrix: list[list[Cell]],
                         cell: Cell) -> list[Cell]:
        """Return the neighbours behind a closed wall, except the 42."""
        height = len(matrix)
        width = len(matrix[0])
        x, y = cell.cords
        neighbors = []
        for dx, dy, wall, _ in DIRECTIONS.values():
            nx, ny = x + dx, y + dy
            if cell.walls & wall and 0 <= nx < width and 0 <= ny < height:
                neighbor = matrix[ny][nx]
                if not neighbor.is_pattern:
                    neighbors.append(neighbor)
        return neighbors

    def dfs(self) -> Any:
        """Build the maze with a depth-first search.

        Walk to a random unvisited neighbour, opening the wall; when
        stuck, go back one cell. The stack is the path walked so far.
        """
        matrix = self.grid
        x, y = self.config['ENTRY']
        start = matrix[y][x]
        start.is_visited = 1
        stack = [start]
        while stack:
            current = stack[-1]
            neighbors = self.closed_neighbors(matrix, current)
            unvisited = [cell for cell in neighbors if not cell.is_visited]
            if unvisited:
                chosen = self.rng.choice(unvisited)
                self.open_wall(current, chosen)
                chosen.is_visited = 1
                stack.append(chosen)
            else:
                stack.pop()
        if not self.config['PERFECT']:
            self.braid(matrix)
        return matrix

    def braid(self, matrix: list[list[Cell]]) -> None:
        """Open walls to remove the dead-ends and get at least 2 loops.

        The maze is perfect at the start: each wall opened adds one loop.
        """
        cells = [cell for row in matrix for cell in row
                 if not cell.is_pattern]
        self.rng.shuffle(cells)
        loops = 0
        for cell in cells:
            # 3 closed walls out of 4: 15 minus the open one (8, 4, 2 or 1)
            dead_end = cell.walls in (7, 11, 13, 14)
            if not dead_end and loops >= 2:
                continue
            neighbors = self.closed_neighbors(matrix, cell)
            self.rng.shuffle(neighbors)
            for neighbor in neighbors:
                before = cell.walls, neighbor.walls
                self.open_wall(cell, neighbor)
                if not self.in_open_area(matrix, cell):
                    loops += 1
                    break
                # 3x3 open area: close the wall, try the next neighbour
                cell.walls, neighbor.walls = before

    def in_open_area(self, matrix: list[list[Cell]], cell: Cell) -> bool:
        """Tell whether one of the 3x3 blocks around the cell is open."""
        height = len(matrix)
        width = len(matrix[0])
        x, y = cell.cords
        for top in range(y - 2, y + 1):
            for left in range(x - 2, x + 1):
                inside = (top >= 0 and left >= 0
                          and top + 3 <= height and left + 3 <= width)
                if inside and self.is_open_block(matrix, left, top):
                    return True
        return False

    @staticmethod
    def is_open_block(matrix: list[list[Cell]], left: int, top: int) -> bool:
        """Tell whether the 3x3 block has no wall between its cells."""
        for y in range(top, top + 3):
            for x in range(left, left + 3):
                walls = matrix[y][x].walls
                if x < left + 2 and walls & 2:  # wall on the east
                    return False
                if y < top + 2 and walls & 4:  # wall on the south
                    return False
        return True

    def solve(self, matrix: list[list[Cell]]) -> str:
        """
        Find the shortest path and mark its cells as part of the solution.
        """

        entry = self.config['ENTRY']
        exit_ = self.config['EXIT']
        paths = {entry: ''}
        queue = [entry]

        while queue:
            x, y = queue.pop(0)

            for letter, (dx, dy, wall, _) in DIRECTIONS.items():
                neighbor = (x + dx, y + dy)
                nx, ny = neighbor

                if not (0 <= ny < len(matrix) and 0 <= nx < len(matrix[ny])):
                    continue

                if matrix[y][x].walls & wall or neighbor in paths:
                    continue

                paths[neighbor] = paths[(x, y)] + letter
                queue.append(neighbor)

        # The exit is unreachable: leave every cell unmarked.
        if exit_ not in paths:
            self.solution = []
            return ''

        path = paths[exit_]
        x, y = entry
        self.solution = [(x, y)]

        for letter in path:
            dx, dy, _, _ = DIRECTIONS[letter]
            x += dx
            y += dy
            self.solution.append((x, y))

        return path

    def write_output(self, matrix: list[list[Cell]]) -> None:
        """Write the maze to OUTPUT_FILE, in the format of the subject.

        One hexadecimal digit per cell (its closed walls), one line per
        row, then an empty line, the entry, the exit and the shortest path.

        Raises:
            OSError: if the file cannot be written.
        """
        path = self.solve(matrix)
        lines = [''.join(f'{cell.walls:x}' for cell in row)
                 for row in matrix]
        entry_x, entry_y = self.config['ENTRY']
        exit_x, exit_y = self.config['EXIT']
        lines += ['', f'{entry_x},{entry_y}', f'{exit_x},{exit_y}', path]
        with open(self.config['OUTPUT_FILE'], 'w', encoding='utf-8') as file:
            file.write('\n'.join(lines) + '\n')
