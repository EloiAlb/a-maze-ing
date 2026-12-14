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
