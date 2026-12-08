from mlx import Mlx

def main():
    mlx = Mlx()
    mlx_ptr = mlx.mlx_init()

    mlx_window = mlx.mlx_new_window(
        mlx_ptr,
        500,
        300,
        'My First MLX Project'
    )

    # Draw a white square
    for y in range(50, 70):
        for x in range(50, 70):
            mlx.mlx_pixel_put(
                mlx_ptr,
                mlx_window,
                x,
                y,
                0xFFFFFFFF
            )

    def close_window(mlx, mlx_ptr, win_ptr):
        mlx.mlx_destroy_window(mlx_ptr, win_ptr)
        mlx.mlx_loop_exit(mlx_ptr)
        mlx.mlx_release(mlx_ptr)

    def on_close(param):
        close_window(mlx, mlx_ptr, mlx_window)
        return 0

    mlx.mlx_hook(mlx_window, 33, 0, on_close, None)
    mlx.mlx_loop(mlx_ptr)

if __name__ == "__main__":
    main()
 
