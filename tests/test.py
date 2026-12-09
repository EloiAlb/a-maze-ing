from mlx import Mlx


def draw_square(mlx, mlx_ptr, mlx_window, x, y, size, color):
    for py in range(y, y + size):
        for px in range(x, x + size):
            mlx.mlx_pixel_put(
                mlx_ptr,
                mlx_window,
                px,
                py,
                color
            )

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


def main():
    mlx = Mlx()
    mlx_ptr = mlx.mlx_init()

    mlx_window = mlx.mlx_new_window(
        mlx_ptr,
        1000,
        800,
        "My First MLX Project"
    )


    mlx.mlx_string_put(
        mlx_ptr,
        mlx_window,
        220,
        750,
        0x00FFFFFF,
        '1: regenerate      2: path     3: color    4: quit'
    )



    def close_window(mlx, mlx_ptr, win_ptr):
        mlx.mlx_destroy_window(mlx_ptr, win_ptr)
        mlx.mlx_loop_exit(mlx_ptr)
        mlx.mlx_release(mlx_ptr)

    def on_close(param):
        close_window(mlx, mlx_ptr, mlx_window)
        return 0

    draw_square(mlx, mlx_ptr, mlx_window, 50, 50, 10, 0x00FFFFFFFF)
    draw_rectangle(mlx, mlx_ptr, mlx_window, 20, 20, 5, 200, 0xFFFFFFFF)

    def do_command(mlx, mlx_ptr, mlx_window, x, y, text):
        mlx.mlx_string_put(mlx_ptr, mlx_window, x, y, 0x00FFFFFF, text)

    def on_key_press(keycode, param):
        if keycode == 119:  # W
            do_command(mlx, mlx_ptr, mlx_window, 250, 100, "Move up")
        elif keycode == 115:  # S
            do_command(mlx, mlx_ptr, mlx_window, 250, 350, "Move down")

        elif keycode == 97:  # A
            do_command(mlx, mlx_ptr, mlx_window, 100, 200, "Move left")

        elif keycode == 100:  # D
            do_command(mlx, mlx_ptr, mlx_window, 400, 200, "Move right")



    def on_key_release(keycode, param):
        if keycode == 65307:
            mlx.mlx_string_put(mlx_ptr, mlx_window, 50, 50, 0x00FFFFFF, "Escape pressed")

    mlx.mlx_hook(mlx_window, 33, 0, on_close, None)
    mlx.mlx_hook(mlx_window, 2, 1, on_key_press, None)
    mlx.mlx_hook(mlx_window, 3, 2, on_key_release, None)
    mlx.mlx_loop(mlx_ptr)

if __name__ == "__main__":
    main()
 
