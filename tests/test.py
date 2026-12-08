from mlx import Mlx

mlx = Mlx()

# mlx_ptr = mlx.mlx_init()

# wind_ptr = mlx.mlx_new_window(
#     mlx_ptr,
#     800,
#     600,
#     'my first window'
# )

# mlx.mlx_string_put(
#     mlx_ptr,
#     wind_ptr,
#     50,
#     50,
#     0xFFFFFF,
#     'Hello from MinilibX'

# )

# mlx.mlx_pixel_put(mlx_ptr, wind_ptr, 100, 100, 0xFF0000)
# mlx.mlx_pixel_put(mlx_ptr, wind_ptr, 101, 100, 0x00FF00)
# mlx.mlx_pixel_put(mlx_ptr, wind_ptr, 102, 100, 0x0000FF)

# mlx.mlx_loop(mlx_ptr)

# mlx.mlx_loop_exit(mlx_ptr)

if __name__ == "__main__":
    print(dir(mlx))
