"""Maze generation, reusable without MiniLibX (see MazeGenerator)."""

from collections import deque
import random
import sys

# direction -> (dx, dy, wall of the cell, wall of the neighbour)
# walls: North = 1, East = 2, South = 4, West = 8
DIRECTIONS = {
    'N': (0, -1, 1, 4),
    'E': (1, 0, 2, 8),
    'S': (0, 1, 4, 1),
    'W': (-1, 0, 8, 2),
}


class Cell():
    walls = 15
    cords: tuple[int] = (0, 0)
    is_pattern = 0
    is_visited = 0
    is_frontier = 0



class MazeGenerator():
    def __init__(self, config: dict):
        self.config = config
        self.solution = []
        # one random generator for the whole maze: same SEED -> same mazes
        self.rng = random.Random(config['SEED'])
        self.check_pattern()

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
    def grid(self):
        matrix = []
        for y in range(self.config['HEIGHT']):
            row = []
            for  x in range(self.config['WIDTH']):
                cords = (x, y)
                obj = Cell()
                obj.cords = cords
                row.append(obj)
            matrix.append(row)
        
        return self.fit_42(self.config, matrix)

    @staticmethod
    def fit_42(config: dict, matrix: list):
        if config['WIDTH'] >= 9 and config['HEIGHT'] >= 7:
            x = config['WIDTH'] // 2
            y = config['HEIGHT'] // 2

            for row in matrix:
                for cell in row:
                    cell_x, cell_y = cell.cords
                    if cell_y == y - 2 and ((cell_x == x - 3) or (cell_x > x and cell_x <= x + 3)):
                        cell.is_pattern = 1
                    elif cell_y == y - 1 and ((cell_x == x - 3) or (cell_x == x + 3)):
                        cell.is_pattern = 1
                    elif cell_y == y and (cell_x >= x - 3 and cell_x <= x + 3) and cell_x != x:
                        cell.is_pattern = 1
                    elif cell_y == y + 1 and ((cell_x == x - 1) or (cell_x == x + 1)):
                        cell.is_pattern = 1
                    elif cell_y == y + 2 and ((cell_x == x -1) or (cell_x >= x + 1 and cell_x <= x + 3)):
                        cell.is_pattern = 1
        return matrix



    @staticmethod
    def def_unvisited_neighbors(matrix) -> list:
        height = len(matrix)
        width = len(matrix[0])
        frontiers = []


        i = 0
        while i < height:
            j = 0
            while j < width:
                if j + 1 < width:
                    if matrix[i][j + 1].is_visited and matrix[i][j + 1].is_pattern == 0:
                        if matrix[i][j].is_visited == 0:
                            matrix[i][j].is_frontier = 1
                            frontiers.append(matrix[i][j].cords)
                if j > 0:
                    if matrix[i][j - 1].is_visited and matrix[i][j - 1].is_pattern == 0:
                        if matrix[i][j].is_visited == 0:
                            matrix[i][j].is_frontier = 1
                            frontiers.append(matrix[i][j].cords)

                if i + 1 < height:
                    if matrix[i + 1][j].is_visited and matrix[i + 1][j].is_pattern == 0:
                        if matrix[i][j].is_visited == 0:
                            matrix[i][j].is_frontier = 1
                            frontiers.append(matrix[i][j].cords)

                if i > 0:
                    if matrix[i - 1][j].is_visited and matrix[i - 1][j].is_pattern == 0:
                        if matrix[i][j].is_visited == 0:
                            matrix[i][j].is_frontier = 1
                            frontiers.append(matrix[i][j].cords)
                j = j + 1
            i = i + 1
        return frontiers




    @staticmethod
    def def_visited_neighbors(cords, matrix) -> list:
        height = len(matrix)
        width = len(matrix[0])
        cord_x, cord_y = cords
        visited_neighbors = []

        i = 0
        while i < height:
            j = 0
            while j < width:
                if j + 1 < width:
                    if cord_y == i and cord_x == j + 1:
                        if matrix[i][j].is_visited and matrix[i][j].is_pattern == 0:
                            visited_neighbors.append(matrix[i][j].cords)
                if j > 0:
                    if cord_y == i and cord_x == j - 1:
                        if matrix[i][j].is_visited and matrix[i][j].is_pattern == 0:
                            visited_neighbors.append(matrix[i][j].cords)
                if i + 1 < height:
                    if cord_y == i + 1 and cord_x == j:
                        if matrix[i][j].is_visited and matrix[i][j].is_pattern == 0:
                            visited_neighbors.append(matrix[i][j].cords)
                if i > 0:
                    if i - 1 == cord_y and cord_x == j:
                        if matrix[i][j].is_visited and matrix[i][j].is_pattern == 0:
                            visited_neighbors.append(matrix[i][j].cords)

                j = j + 1
            i = i + 1
        return visited_neighbors


    @staticmethod
    def mark_visited(matrix, cords):
        cord_x, cord_y = cords
        for col in matrix:
            for row in col:
                x, y = row.cords
                if x == cord_x and y == cord_y:
                    row.is_visited = 1
                    row.is_frontier = 0


    def remove_wall(current: Cell, neighbor: Cell):
        pass


    def prim(self):
        if self.config['SEED'] is None:
            random.seed(random.randint(0, 1000000))
        else:
            random.seed(self.config['SEED'])

        matrix = list(self.grid)
        row = random.choice(matrix)


        while True:
            start = random.choice(row)
            if not start.is_pattern:
                break
        
        self.mark_visited(matrix, start.cords)
        
        frontiers = self.def_unvisited_neighbors(matrix)

        
        # while len(frontiers) > 0:
        current = frontiers.pop(random.randint(0, len(frontiers) - 1))

        visited_neighbors = self.def_visited_neighbors(current, matrix)

        if len(visited_neighbors) > 0:
            neighbor = visited_neighbors.pop(random.randint(0, len(visited_neighbors) - 1))

            # self.remove_wall(current, neighbor)

            self.mark_visited(matrix, current)
            frontiers = self.def_unvisited_neighbors(matrix)
            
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
    def unvisited_neighbors(matrix: list[list[Cell]],
                            cell: Cell) -> list[Cell]:
        """Return the neighbours not visited yet and not part of the 42."""
        height = len(matrix)
        width = len(matrix[0])
        x, y = cell.cords
        neighbors = []
        for dx, dy, _, _ in DIRECTIONS.values():
            nx, ny = x + dx, y + dy
            if 0 <= nx < width and 0 <= ny < height:
                neighbor = matrix[ny][nx]
                if not neighbor.is_visited and not neighbor.is_pattern:
                    neighbors.append(neighbor)
        return neighbors

    def dfs(self) -> list[list[Cell]]:
        """Recursive backtracker (depth-first search), with a stack.

        Start at the entry, go to a random unvisited neighbour and open
        the wall between them; when stuck, go back to the previous cell.
        The stack replaces recursion, so big mazes do not hit Python's
        recursion limit.
        """
        matrix = self.grid
        x, y = self.config['ENTRY']
        start = matrix[y][x]
        start.is_visited = 1
        stack = [start]
        while stack:
            current = stack[-1]
            neighbors = self.unvisited_neighbors(matrix, current)
            if not neighbors:
                stack.pop()
                continue
            chosen = self.rng.choice(neighbors)
            self.open_wall(current, chosen)
            chosen.is_visited = 1
            stack.append(chosen)
        return matrix

    def solve(self, matrix: list[list[Cell]]) -> str:
        """Find the shortest path from ENTRY to EXIT (breadth-first search).

        Explores the cells in order of distance from the entry, so the
        first time the exit is reached, it is by a shortest path.
        The cells of the path are stored in self.solution.

        Returns:
            The path as N, E, S, W letters ('' if the exit is unreachable).
        """
        start = self.config['ENTRY']
        end = self.config['EXIT']
        # cell -> (the cell we came from, the letter of the move), or None
        previous: dict[tuple[int, int],
                       tuple[tuple[int, int], str] | None] = {start: None}
        queue = deque([start])
        while queue:
            x, y = queue.popleft()
            if (x, y) == end:
                break
            walls = matrix[y][x].walls
            for letter, (dx, dy, wall, _) in DIRECTIONS.items():
                nxt = (x + dx, y + dy)
                if not walls & wall and nxt not in previous:
                    previous[nxt] = ((x, y), letter)
                    queue.append(nxt)
        if end not in previous:
            self.solution = []
            return ''
        # walk back from the exit to the entry
        cells = [end]
        letters: list[str] = []
        step = previous[end]
        while step is not None:
            cell, letter = step
            cells.append(cell)
            letters.append(letter)
            step = previous[cell]
        self.solution = cells[::-1]
        return ''.join(reversed(letters))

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
