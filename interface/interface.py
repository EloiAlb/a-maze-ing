from mlx import Mlx
from utils.colors import Colors
import sys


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
            return Colors.WHITE.value
        elif node.is_frontier:
            return Colors.PINK.value
        elif node.is_visited and not node.is_pattern:
            return Colors.YELLOW.value
        else:
            return Colors.RED.value

    def draw_maze(self, window: dict, layout: dict, matrix: list) -> None:
        wall_px = layout['wall_px']
        cell_size = layout['cell_size']
        step = wall_px + cell_size

        entry = tuple(self.maze.config['ENTRY'])
        exit_cell = tuple(self.maze.config['EXIT'])

        def cell_color(cell) -> int:
            if cell.cords == entry:
                return Colors.RED.value
            if cell.cords == exit_cell:
                return Colors.RED.value
            return self.def_color(cell)

    # Draw each cell and fill the gap after it when its east or south
    # wall is open. The maze background remains black for closed walls.
        for y, row in enumerate(matrix):
            for x, cell in enumerate(row):
                cell_x = layout['offset_x'] + wall_px + x * step
                cell_y = layout['offset_y'] + wall_px + y * step
                color = cell_color(cell)
                walls = cell.walls

                self.draw_rectangle(
                    window['mlx'], window['mlx_ptr'], window['window_ptr'],
                    cell_x, cell_y, cell_size, cell_size, color
                )

                # Open passage to the east.
                if not (walls & 2) and x + 1 < len(row):
                    self.draw_rectangle(
                        window['mlx'], window['mlx_ptr'], window['window_ptr'],
                        cell_x + cell_size, cell_y, wall_px, cell_size, color
                    )

                # Open passage to the south.
                if not (walls & 4) and y + 1 < len(matrix):
                    self.draw_rectangle(
                        window['mlx'], window['mlx_ptr'], window['window_ptr'],
                        cell_x, cell_y + cell_size, cell_size, wall_px, color
                )

    def draw_solution(self, window: dict, layout: dict, matrix: list) -> None:
        path = self.maze.solve(matrix)
        path_cells = self.maze.solution

        if not path_cells:
            print("No path found.")
            return

        print(f"Solution: {path}")

        wall_px = layout['wall_px']
        cell_size = layout['cell_size']
        step = wall_px + cell_size
        path_color = Colors.DODGER_BLUE.value

        # Color the cells in the solution.
        for x, y in path_cells:
            cell_x = layout['offset_x'] + wall_px + x * step
            cell_y = layout['offset_y'] + wall_px + y * step

            self.draw_rectangle(
                window['mlx'], window['mlx_ptr'], window['window_ptr'],
                cell_x, cell_y, cell_size, cell_size, path_color
            )

        # Color the gaps between consecutive path cells, making the route
        # appear continuous.
        for (x1, y1), (x2, y2) in zip(path_cells, path_cells[1:]):
            cell_x = layout['offset_x'] + wall_px + x1 * step
            cell_y = layout['offset_y'] + wall_px + y1 * step

            if x2 == x1 + 1:  # next cell is east
                gap_x = cell_x + cell_size
                gap_y = cell_y
                gap_w, gap_h = wall_px, cell_size
            elif x2 == x1 - 1:  # next cell is west
                gap_x = cell_x - wall_px
                gap_y = cell_y
                gap_w, gap_h = wall_px, cell_size
            elif y2 == y1 + 1:  # next cell is south
                gap_x = cell_x
                gap_y = cell_y + cell_size
                gap_w, gap_h = cell_size, wall_px
            else:  # next cell is north
                gap_x = cell_x
                gap_y = cell_y - wall_px
                gap_w, gap_h = cell_size, wall_px

            self.draw_rectangle(
                window['mlx'], window['mlx_ptr'], window['window_ptr'],
                gap_x, gap_y, gap_w, gap_h, path_color
            )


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
            Colors.BLACK.value)
        
        self.draw_maze(window, layout, matrix)

        self.draw_menu(window, layout, matrix)



    def handle_command(self, command: int, context: dict) -> int:
        if command == 49:
            if self.maze.config['ALGORITHM'] == 'prim':
                context['matrix'] = self.maze.prim()
            else:
                context['matrix'] = self.maze.dfs()
            self.draw_scene(context['window'], context['layout'], context['matrix'])
        if command == 50:
            self.draw_solution(context['window'], context['layout'], context['matrix'])
        if command == 53:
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
