from mlx import Mlx
from enum import Enum

# class Colors(Enum):
#     DARK_BLUE    = '0xFF00008B'
#     NAVY         = '0xFF000080'
#     ROYAL_BLUE   = '0xFF4169E1'
#     SKY_BLUE     = '0xFF87CEEB'
#     DARK_GREEN   = '0xFF006400'
#     FOREST_GREEN = '0xFF228B22'
#     LIME         = '0xFF00FF00'
#     CRIMSON      = '0xFFDC143C'
#     TOMATO       = '0xFFFF6347'
#     GOLD         = '0xFFFFD700'
#     ORANGE       = '0xFFFFA500'
#     PURPLE       = '0xFF800080'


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

# def draw_rectangle(mlx, mlx_ptr, mlx_window, x, y, width, height, color):
#     for py in range(y, y + height):
#         for px in range(x, x + width):
#             mlx.mlx_pixel_put(
#                 mlx_ptr,
#                 mlx_window,
#                 px,
#                 py,
#                 color
#             )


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


def compute_layout(config: dict, matrix: list) -> dict:
    layout = {
        'maze_w': 0,
        'maze_h': 0,
        'win_w': 0,
        'win_h': 0,
        'offset_x': 0,
        'offset_y': 0,
        'cell_size': 20,
        'wall_px': 3,
    }

    layout['maze_w'] = config['WIDTH'] ,
    layout['maze_h'] = 0,
    layout['win_w'] = 
    layout['win_h'] = 0,
    layout['offset_x'] = 0,
    layout['offset_y'] = 0,




def create_window_and_context(layout: dict, config: dict, matrix: list) -> dict:
    pass


def draw_scene(ctx: dict) -> None:
    pass


def handle_key(keycode: int, ctx: dict) -> int:
    pass


def close_app(ctx: dict) -> int:
    pass


def run(config: dict, matrix: list) -> None:
    pass

if __name__ == "__main__":
    print("=== Testing interace ===")

