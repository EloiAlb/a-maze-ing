from mlx import Mlx
from utils.colors import Colors
import random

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
    def def_frontiers(matrix) -> list:
        height = len(matrix)
        width = len(matrix[0])
        frontiers = []


        i = 0
        while i < height:
            j = 0
            while j < width:
                if j + 1 < width:
                    if matrix[i][j + 1].is_visited and matrix[i][j + 1].is_pattern == 0:
                        matrix[i][j].is_frontier = 1
                        frontiers.append(matrix[i][j].cords)
                if j > 0:
                    if matrix[i][j - 1].is_visited and matrix[i][j - 1].is_pattern == 0:
                        matrix[i][j].is_frontier = 1
                        frontiers.append(matrix[i][j].cords)

                if i + 1 < height:
                    if matrix[i + 1][j].is_visited and matrix[i + 1][j].is_pattern == 0:
                        matrix[i][j].is_frontier = 1
                        frontiers.append(matrix[i][j].cords)

                if i > 0:
                    if matrix[i - 1][j].is_visited and matrix[i - 1][j].is_pattern == 0:
                        matrix[i][j].is_frontier = 1
                        frontiers.append(matrix[i][j].cords)
                j = j + 1
            i = i + 1
        return frontiers



    @staticmethod
    def mark_visited(matrix, cords):
        cord_x, cord_y = cords
        for col in matrix:
            for row in col:
                x, y = row.cords
                if x == cord_x and y == cord_y:
                    row.is_visited = 1
                    row.is_frontier = 0


    def prim(self):
        matrix = list(self.grid)
        # s = random.seed(self.config['SEED'])
        row = random.choice(matrix)

        while True:
            start = random.choice(row)
            if not start.is_pattern:
                break
        
        self.mark_visited(matrix, start.cords)
        frontiers = self.def_frontiers(matrix)

        
        # while len(frontiers) > 0:
        #     pass


        return matrix





    @staticmethod
    def open_wall(cell, neighbor) -> None:
        """Open the wall between two neighbouring cells, on both sides."""
        x, y = cell.cords
        nx, ny = neighbor.cords
        for dx, dy, wall, opposite in DIRECTIONS.values():
            if (x + dx, y + dy) == (nx, ny):
                cell.walls &= ~wall
                neighbor.walls &= ~opposite

    @staticmethod
    def unvisited_neighbors(matrix, cell) -> list:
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

    def dfs(self):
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

