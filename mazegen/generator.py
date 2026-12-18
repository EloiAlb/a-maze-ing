"""Maze generation, reusable without MiniLibX (see MazeGenerator)."""

import random
import sys
from enum import Enum

# direction -> (dx, dy, wall of the cell, wall of the neighbour)
# walls: North = 1, East = 2, South = 4, West = 8
DIRECTIONS = {
    'N': (0, -1, 1, 4),
    'E': (1, 0, 2, 8),
    'S': (0, 1, 4, 1),
    'W': (-1, 0, 8, 2),
}

class Wall(Enum):
    NORTH = 1
    EAST = 2
    SOUTH = 4
    WEST = 8

class Cell():
    walls = 15
    cords: tuple[int] = (0, 0)
    is_pattern = 0
    is_visited = 0
    is_frontier = 0
    is_entry = 0,
    is_exit = 0
    is_solution = 0



class MazeGenerator():
    def __init__(self, config: dict):
        self.config = config
        self.solution = []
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

    @staticmethod
    def remove_wall_aux(node, side, matrix):
        x, y = node

        for row in matrix:
            for node in row:
                node_x, node_y = node.cords
                if node_x == x and node_y == y:
                    node.walls -= side
        

    def remove_wall(self, current: Cell, neighbor: Cell, matrix: list):
        curr_x, curr_y = current
        neigh_x, neigh_y = neighbor

        if neigh_x == curr_x + 1:
            self.remove_wall_aux(current, Wall.EAST.value, matrix) 
            self.remove_wall_aux(neighbor, Wall.WEST.value, matrix)
        elif neigh_x == curr_x -1:
            self.remove_wall_aux(current, Wall.WEST.value, matrix) 
            self.remove_wall_aux(neighbor, Wall.EAST.value, matrix)
        elif neigh_y == curr_y + 1:
            self.remove_wall_aux(current, Wall.SOUTH.value, matrix) 
            self.remove_wall_aux(neighbor, Wall.NORTH.value, matrix)
        elif neigh_y == curr_y - 1:
            self.remove_wall_aux(current, Wall.NORTH.value, matrix) 
            self.remove_wall_aux(neighbor, Wall.SOUTH.value, matrix)            

        


    def prim(self):
        matrix = list(self.grid)
        row = self.rng.choice(matrix)

        while True:
            start = random.choice(row)
            if not start.is_pattern:
                break
        
        self.mark_visited(matrix, start.cords)
        
        frontiers = self.def_unvisited_neighbors(matrix)

        while len(frontiers) > 0:
            current = frontiers.pop(self.rng.randint(0, len(frontiers) - 1))

            visited_neighbors = self.def_visited_neighbors(current, matrix)

            if len(visited_neighbors) > 0:
                neighbor = visited_neighbors.pop(random.randint(0, len(visited_neighbors) - 1))

                self.remove_wall(current, neighbor, matrix)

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

    def dfs(self) -> list[list[Cell]]:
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

    # def solve(self, matrix: list[list[Cell]]) -> str:
    #     """Find the shortest path from ENTRY to EXIT (breadth-first search).

    #     Visits the nearest cells first, so the first path that reaches a
    #     cell is the shortest one. self.solution gets the cells of the path.

    #     Returns:
    #         The path as N, E, S, W letters ('' if the exit is unreachable).
    #     """
    #     entry = self.config['ENTRY']
    #     paths = {entry: ''}  # cell -> letters to go there from the entry
    #     queue = [entry]
    #     while queue:
    #         x, y = queue.pop(0)
    #         for letter, (dx, dy, wall, _) in DIRECTIONS.items():
    #             neighbor = (x + dx, y + dy)
    #             is_open = not matrix[y][x].walls & wall
    #             if is_open and neighbor not in paths:
    #                 paths[neighbor] = paths[(x, y)] + letter
    #                 queue.append(neighbor)
    #     path = paths.get(self.config['EXIT'], '')

    #     # follow the letters from the entry to list the cells of the path
    #     x, y = entry
    #     self.solution = [entry]
    #     for letter in path:
    #         dx, dy, _, _ = DIRECTIONS[letter]
    #         x, y = x + dx, y + dy
    #         self.solution.append((x, y))
    #     return path

    def solve(self, matrix: list[list[Cell]]) -> str:
        """Find the shortest path and mark its cells as part of the solution."""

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
        matrix[y][x].is_solution = True

        for letter in path:
            dx, dy, _, _ = DIRECTIONS[letter]
            x += dx
            y += dy
            self.solution.append((x, y))
            matrix[y][x].is_solution = True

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
