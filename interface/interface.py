from mlx import Mlx
from utils.colors import Colors

# def interface_data(config: dict) -> dict:
#     data: dict = {}
#     data['WIDTH'] = (config['WIDTH'] * 5) + (config['WIDTH'] * 20) + 20
#     if data['WIDTH'] < 800:
#         data['WIDTH'] = 800
#     data['HEIGHT'] = (config['HEIGHT'] * 5 ) + (config['HEIGHT'] * 20) + 50
#     if data['HEIGHT'] < 600:
#         data['HEIGHT'] = 600
#     data['MENU_X'] = data['WIDTH'] - data['WIDTH'] + 15
#     data['MENU_Y'] = data['HEIGHT'] - 30

#     data['CENTER'] = (data['HEIGHT'] // 2, data['WIDTH'] // 2)
#     print(data['CENTER'])

#     return data


# def draw_square(mlx, mlx_ptr, mlx_window, x, y, size, color):
#     for py in range(y, y + size):
#         for px in range(x, x + size):
#             mlx.mlx_pixel_put(
#                 mlx_ptr,
#                 mlx_window,
#                 px,
#                 py,
#                 color
#             )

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


# def run(config: dict, matrix: list):
#     data = interface_data(config)

#     mlx = Mlx()
#     mlx_ptr = mlx.mlx_init()
#     mlx_window = mlx.mlx_new_window(
#         mlx_ptr,
#         data['WIDTH'],
#         data['HEIGHT'],
#         "A-maze-ing"
#     )


#     draw_rectangle(
#         mlx,
#         mlx_ptr,
#         mlx_window,
#         0,
#         0,
#         data['WIDTH'],
#         data['HEIGHT'],
#         0xFF4169E1)

#     X0, Y0 = data['CENTER']
#     # draw_square(
#     #     mlx,
#     #     mlx_ptr,
#     #     mlx_window,
#     #     395,
#     #     295,
#     #     20,
#     #     0xFFFFFFFF)


#     mlx.mlx_string_put(
#         mlx_ptr,
#         mlx_window,
#         data['MENU_X'],
#         data['MENU_Y'],
#         0xFFFFFFFF,
#         '1: regenerate   |   2: path  |   3: color  |  4: quit'
#     )


#     # this what prints the maze in the center of the window
#     def draw_maze():
#         draw_rectangle()

  
#     def close_window(mlx, mlx_ptr, win_ptr):
#         mlx.mlx_destroy_window(mlx_ptr, win_ptr)
#         mlx.mlx_loop_exit(mlx_ptr)
#         mlx.mlx_release(mlx_ptr)

#     def on_close(param):
#         close_window(mlx, mlx_ptr, mlx_window)
#         return 0


#     mlx.mlx_hook(mlx_window, 33, 0, on_close, None)
#     mlx.mlx_loop(mlx_ptr)


def compute_layout(config: dict) -> dict:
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


def create_window_and_context(layout: dict) -> dict:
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


def draw_maze(window: dict, layout: dict, matrix: list):
    x_cursor = layout['offset_x'] + layout['wall_px']
    y_cursor = layout['offset_y'] + layout['wall_px']
    print(x_cursor, y_cursor)
    for cols in matrix:
        for row in cols:
            draw_rectangle(
                window['mlx'],
                window['mlx_ptr'],
                window['window_ptr'],
                x_cursor,
                y_cursor,
                layout['cell_size'],
                layout['cell_size'],
                Colors.RED.value if row.is_pattern else Colors.BLACK.value)
            x_cursor += (layout['wall_px'] + layout['cell_size'])
        y_cursor += layout['wall_px'] + layout['cell_size']
        x_cursor = layout['offset_x'] + layout['wall_px']



def draw_menu(window: dict, layout: dict, matrix: list):
    window['mlx'].mlx_string_put(
        window['mlx_ptr'],
        window['window_ptr'],
        20,
        layout['win_h'] - 35,
        Colors.WHITE.value,
        '1: regenerate   |   2: path  |   3: color  |  4: quit'
    )

def draw_scene(window: dict, layout: dict, matrix: list) -> None:
    draw_rectangle(
        window['mlx'],
        window['mlx_ptr'],
        window['window_ptr'],
        0,
        0,
        layout['win_w'],
        layout['win_h'],
        Colors.FOREST_GREEN.value)

    draw_rectangle(
        window['mlx'],
        window['mlx_ptr'],
        window['window_ptr'],
        layout['offset_x'],
        layout['offset_y'],
        layout['maze_w'],
        layout['maze_h'],
        Colors.WHITE.value)
    
    draw_maze(window, layout, matrix)

    draw_menu(window, layout, matrix)



def handle_key(keycode: int, ctx: dict) -> int:
    pass


def close_app(window: dict) -> int:
    def close_window(mlx, mlx_ptr, win_ptr):
        mlx.mlx_destroy_window(mlx_ptr, win_ptr)
        mlx.mlx_loop_exit(mlx_ptr)
        mlx.mlx_release(mlx_ptr)

    def on_close(param):
        close_window(window['mlx'], window['mlx_ptr'], window['window_ptr'])
        return 0
    window['mlx'].mlx_hook(window['window_ptr'], 33, 0, on_close, None)


def run(config: dict, matrix: list) -> None:
    layout = compute_layout(config)

    window = create_window_and_context(layout)

    draw_scene(window, layout, matrix)

    close_app(window)
    window['mlx'].mlx_loop(window['mlx_ptr'])





class Cell():
    walls = 15
    cords: tuple[int] = (0, 0)
    is_pattern = 0




def grid(config):
    matrix = []
    for y in range(config['HEIGHT']):
        row = []
        for  x in range(config['WIDTH']):
            cords = (x, y)
            obj = Cell()
            obj.cords = cords
            row.append(obj)
        matrix.append(row)
    return matrix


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
    else:
        print('The maze is too small to fit the 42 pattern')
        return matrix


if __name__ == "__main__":
    print("=== Testing interace ===")


    config: dict = {
    'WIDTH': 10,
    'HEIGHT': 10, 
    'ENTRY': 0.0,
    'EXIT': 19.19,
    'OUTPUT_FILE': 'maze.txt',
    'PERFECT': True
    }

    matrix = fit_42(config, grid(config))
    run(config, matrix)
    # layout = compute_layout(config)
    # print(layout)

    # window = create_window_and_context(layout)
    # matrix = grid(config)


    # matrix = fit_42(config, matrix)
    # draw_scene(window, layout, matrix)

    # print()
