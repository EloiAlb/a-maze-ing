from mlx import Mlx
from utils.colors import Colors
from mazegen.generator import MazeGenerator
import sys
import random
from typing import Any


class Interface():
    def __init__(self, maze: MazeGenerator):
        self.maze = maze
        self.randomize_colors()
        self.solution_visible = False

    def randomize_colors(self) -> None:
        choices = [
            color for color in Colors
            if color not in (Colors.RED, Colors.WHITE, Colors.BLACK)
        ]
        normal, visited, frontier, solution, wall = random.sample(choices, 5)

        self.node_colors = {
            'normal': normal.value,
            'visited': visited.value,
            'frontier': frontier.value,
            'solution': solution.value,
        }
        self.wall_color = wall.value

    def compute_layout(self) -> dict:
        config: dict = self.maze.config
        layout = {
            'maze_w': 0,
            'maze_h': 0,
            'win_w': 0,
            'win_h': 0,
            'offset_x': 10,
            'offset_y': 10,
            'cell_size': 50,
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
        layout['offset_y'] = (layout['win_h'] - layout['maze_h']) // 2

        return layout

    @staticmethod
    def draw_rectangle(
            mlx: Any,
            mlx_ptr: Any,
            mlx_window: Any,
            x: Any, y: Any,
            width: Any,
            height: Any,
            color: Any) -> None:
        for py in range(y, y + height):
            for px in range(x, x + width):
                mlx.mlx_pixel_put(
                    mlx_ptr,
                    mlx_window,
                    px,
                    py,
                    color
                )

    def draw_menu(self, window: dict, layout: dict, matrix: list) -> None:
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

    def def_color(self, node: Any, background: Any) -> Any:
        if background:
            return self.node_colors['visited']
        if node.is_pattern:
            return Colors.WHITE.value

        if node.cords in (
            tuple(self.maze.config['ENTRY']),
            tuple(self.maze.config['EXIT']),
        ):
            return Colors.RED.value

        if node.is_solution:
            return self.node_colors['solution']
        if node.is_frontier:
            return self.node_colors['frontier']
        if node.is_visited:
            return self.node_colors['visited']
        return self.node_colors['normal']

    def draw_maze(self, window: dict, layout: dict, matrix: list) -> None:
        wall_px = layout['wall_px']
        cell_size = layout['cell_size']
        step = wall_px + cell_size

        self.draw_rectangle(
            window['mlx'],
            window['mlx_ptr'],
            window['window_ptr'],
            layout['offset_x'],
            layout['offset_y'],
            layout['maze_w'],
            layout['maze_h'],
            self.def_color(matrix[0][0], 1)
        )

        # Draw cell floors.
        for y, row in enumerate(matrix):
            for x, cell in enumerate(row):
                cell_x = layout['offset_x'] + wall_px + x * step
                cell_y = layout['offset_y'] + wall_px + y * step

                self.draw_rectangle(
                    window['mlx'],
                    window['mlx_ptr'],
                    window['window_ptr'],
                    cell_x,
                    cell_y,
                    cell_size,
                    cell_size,
                    self.def_color(cell, 0)
                )

        for y, row in enumerate(matrix):
            for x, cell in enumerate(row):
                cell_x = layout['offset_x'] + wall_px + x * step
                cell_y = layout['offset_y'] + wall_px + y * step
                walls = cell.walls

                if walls & 1:  # North
                    self.draw_rectangle(
                        window['mlx'], window['mlx_ptr'], window['window_ptr'],
                        cell_x, cell_y - wall_px, cell_size, wall_px,
                        self.wall_color
                    )

                if walls & 8:  # West
                    self.draw_rectangle(
                        window['mlx'], window['mlx_ptr'], window['window_ptr'],
                        cell_x - wall_px, cell_y, wall_px, cell_size,
                        self.wall_color
                    )

                if y == len(matrix) - 1 and walls & 4:  # Outer South
                    self.draw_rectangle(
                        window['mlx'], window['mlx_ptr'], window['window_ptr'],
                        cell_x, cell_y + cell_size, cell_size, wall_px,
                        self.wall_color
                    )

                if x == len(row) - 1 and walls & 2:  # Outer East
                    self.draw_rectangle(
                        window['mlx'], window['mlx_ptr'], window['window_ptr'],
                        cell_x + cell_size, cell_y, wall_px, cell_size,
                        self.wall_color
                    )

    def draw_solution(self, window: dict, layout: dict, matrix: list) -> None:
        self.maze.solve(matrix)

        for x, y in self.maze.solution:
            matrix[y][x].is_solution = True

        self.draw_scene(window, layout, matrix)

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

    def on_off_solution(
            self, window: dict,
            layout: dict,
            matrix: list) -> None:
        if self.solution_visible:
            for row in matrix:
                for cell in row:
                    cell.is_solution = False
            self.solution_visible = False
        else:
            self.maze.solve(matrix)
            for x, y in self.maze.solution:
                matrix[y][x].is_solution = True
            self.solution_visible = True

        self.draw_scene(window, layout, matrix)

    def handle_command(self, command: int, context: dict) -> int:
        if command == 49:
            if self.maze.config['ALGORITHM'] == 'prim':
                context['matrix'] = self.maze.prim()
            else:
                context['matrix'] = self.maze.dfs()
            try:
                self.maze.write_output(context['matrix'])
            except OSError as error:
                print(f"Error: cannot write the output file: {error}",
                      file=sys.stderr)
            self.draw_scene(
                context['window'],
                context['layout'],
                context['matrix'])

        if command == 50:
            self.on_off_solution(
                context['window'],
                context['layout'],
                context['matrix']
            )
            return 0

        if command == 51:
            self.randomize_colors()
            self.draw_scene(
                context['window'],
                context['layout'],
                context['matrix']
            )
        if command == 52:
            return self.close_app(context['window'])

        return 0

    def close_app(self, window: dict) -> int:
        window['mlx'].mlx_loop_exit(window['mlx_ptr'])
        return 0

    def run(self) -> None:
        context = {}
        matrix = self.maze.grid

        layout = self.compute_layout()
        window = self.create_window_and_context(layout)
        context = {
            'window': window,
            'layout': layout,
            'matrix': matrix
        }

        window['mlx'].mlx_hook(
            window['window_ptr'], 2, 1, self.handle_command, context)

        self.handle_command(49, context)

        window['mlx'].mlx_hook(
            window['window_ptr'],
            33,
            0,
            lambda _param: self.close_app(window),
            None
            )

        window['mlx'].mlx_loop(window['mlx_ptr'])
        window['mlx'].mlx_destroy_window(
            window['mlx_ptr'],
            window['window_ptr'],
        )
        window['mlx'].mlx_release(window['mlx_ptr'])
