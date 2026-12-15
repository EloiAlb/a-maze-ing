from mlx import Mlx
from utils.colors import Colors
from utils.errors import ConfigError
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
        self.interface = self.Interface(self)
        self.solution = []
        # one random generator for the whole maze: same SEED -> same mazes
        self.rng = random.Random(config['SEED'])
        self.check_pattern()

    def check_pattern(self) -> None:
        """Check the entry and the exit against the "42" pattern.

        Prints an error when the maze is too small to draw the "42".

        Raises:
            ConfigError: if the entry or the exit is a cell of the "42".
        """
        if self.config['WIDTH'] < 9 or self.config['HEIGHT'] < 7:
            print("Error: the maze is too small to draw the '42' pattern "
                  "(at least 9x7 is needed)", file=sys.stderr)
            return
        matrix = self.grid
        for name in ('ENTRY', 'EXIT'):
            x, y = self.config[name]
            if matrix[y][x].is_pattern:
                raise ConfigError(f"{name} ({x},{y}) is inside the "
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

    class Interface():
        def __init__(self, maze):
            self.maze = maze


        def compute_layout(self) -> dict:
            config: dict = self.maze.config
            layout = {
                'maze_w': 0,
                'maze_h': 0,
                'win_w': 0,
                'win_h': 0,
                'offset_x': 10,
                'offset_y': 10,
                'cell_size': 40,
                'wall_px': 5,
            }

            layout['maze_w'] = config['WIDTH'] * (
                layout['cell_size'] + layout['wall_px']
                ) + layout['wall_px']
            layout['maze_h'] = config['HEIGHT'] * (
                layout['cell_size'] + layout['wall_px']
                ) + layout['wall_px']

            layout['win_w'] = max(800, layout['maze_w'] + layout['offset_x']) + 20

            layout['win_h'] = max(600, layout['maze_h'] + layout['offset_y']) + 70

            layout['offset_x'] = (layout['win_w'] - layout['maze_w']) // 2
            layout['offset_y'] =  (layout['win_h'] - layout['maze_h']) // 2

            return layout
        
        @staticmethod
        def draw_rectangle(mlx, mlx_ptr, mlx_window, x, y, width, height, color):
            for py in range(y, y + height):
                for px in range(x, x + width):
                    mlx.mlx_pixel_put(
                        mlx_ptr,
                        mlx_window,
                        px,
                        py,
                        color
                    )


        def draw_menu(self, window: dict, layout: dict, matrix: list):
            window['mlx'].mlx_string_put(
                window['mlx_ptr'],
                window['window_ptr'],
                20,
                layout['win_h'] - 35,
                Colors.WHITE.value,
                '1: regenerate   |   2: path  |   3: color  |  4: quit'
            )


        def create_window_and_context(self, layout: dict) -> dict:
            window = {}

            window['mlx'] = Mlx()
            window['mlx_ptr'] = window['mlx'].mlx_init()
            window['window_ptr'] = window['mlx'].mlx_new_window(
                window['mlx_ptr'],
                layout['win_w'],
                layout['win_h'],
                "A-maze-ing"
            )
            return window

        @staticmethod
        def def_color(node):
            if node.is_pattern:
                return Colors.BLACK.value
            elif node.is_frontier:
                return Colors.PINK.value
            elif node.is_visited and not node.is_pattern:
                return Colors.YELLOW.value
            else:
                return Colors.RED.value
    
        def draw_maze(self, window: dict, layout: dict, matrix: list):
            x_cursor = layout['offset_x'] + layout['wall_px']
            y_cursor = layout['offset_y'] + layout['wall_px']
            for cols in matrix:
                for row in cols:
                    color = self.def_color(row)
                    self.draw_rectangle(
                        window['mlx'],
                        window['mlx_ptr'],
                        window['window_ptr'],
                        x_cursor,
                        y_cursor,
                        layout['cell_size'],
                        layout['cell_size'],
                        color
                        )
                    x_cursor += (layout['wall_px'] + layout['cell_size'])
                y_cursor += layout['wall_px'] + layout['cell_size']
                x_cursor = layout['offset_x'] + layout['wall_px']

        @staticmethod
        def draw_menu(window: dict, layout: dict, matrix: list):
            window['mlx'].mlx_string_put(
                window['mlx_ptr'],
                window['window_ptr'],
                20,
                layout['win_h'] - 35,
                Colors.WHITE.value,
                '1: regenerate   |   2: path  |   3: color  |  4: quit'
            )



        def draw_scene(self, window: dict, layout: dict, matrix: list) -> None:
            self.draw_rectangle(
                window['mlx'],
                window['mlx_ptr'],
                window['window_ptr'],
                0,
                0,
                layout['win_w'],
                layout['win_h'],
                Colors.FOREST_GREEN.value)

            self.draw_rectangle(
                window['mlx'],
                window['mlx_ptr'],
                window['window_ptr'],
                layout['offset_x'],
                layout['offset_y'],
                layout['maze_w'],
                layout['maze_h'],
                Colors.WHITE.value)
            
            self.draw_maze(window, layout, matrix)

            self.draw_menu(window, layout, matrix)



        def handle_command(self, command: int, context: dict) -> int:
            if command == 49:
                context['matrix'] = self.maze.prim()
                self.draw_scene(context['window'], context['layout'], context['matrix'])
            if command == 53:
                context['matrix'] = self.maze.dfs()
                try:
                    self.maze.write_output(context['matrix'])
                except OSError as error:
                    print(f"Error: cannot write the output file: {error}",
                          file=sys.stderr)
                self.draw_scene(context['window'], context['layout'], context['matrix'])
  
        
        def close_app(self, window: dict) -> int:
            def close_window(mlx, mlx_ptr, win_ptr):
                mlx.mlx_destroy_window(mlx_ptr, win_ptr)
                mlx.mlx_loop_exit(mlx_ptr)
                mlx.mlx_release(mlx_ptr)


            def on_close(param):
                close_window(window['mlx'], window['mlx_ptr'], window['window_ptr'])
                return 0

            window['mlx'].mlx_hook(window['window_ptr'], 33, 0, on_close, None)

        def run(self) -> None:
            context = {}
            config = self.maze.config
            matrix = self.maze.grid

            layout = self.compute_layout()
            window = self.create_window_and_context(layout)
            context = {
                'window': window,
                'layout': layout,
                'matrix': matrix
            }    

            window['mlx'].mlx_hook(window['window_ptr'], 2, 1, self.handle_command, context)

            self.draw_scene(window, layout, matrix)

            self.close_app(window)
            
            window['mlx'].mlx_loop(window['mlx_ptr'])




if __name__ == "__main__":
    print("=== Hello from maze.py ===")

