    # The subject

├── en.subject.pdf


    # general instructions and considerations
├── INSTRUCTIONS.md 

    # this folder where we work with graph interface
├── interface
│   ├── __init__.py # for imports
    |__ colors.py # here are macro definitions for colors
│   └── interface.py

    # if we see a problem in a code of each other we rite it here 
├── issues.md

    # the main file
├── main
│   ├── a_maze_ing.py # main
│   └── config.txt # the file from where we parse configs

    # this folder where we work with generation of the maze

├── maze
│   ├── __init__.py # for imports
│   └── maze.py #the class Maze and Cell will be here


├── mlx-2.2
│   ├── fedora
│   │   └── mlx-2.2-py3-none-any.whl
│   ├── src
│   │   └── mlx_CLXV-2.2.tgz
│   └── ubuntu
│       └── mlx-2.2-py3-none-any.whl

    # in this folder we save the output, to the file maze.txt
├── output

    # we do parsing and validation in this folder, it imports errors
├── parse
│   └── parse_and_validate.py

    # the main README.md
├── README.md

    # for pip
├── requirements.txt

    # solution algorithms
├── solve

    # we can test particular functions or clases here before implementing
├── tests
│   └── test.py

    # utils functions, clases and data
└── utils
    ├── errors.py # custom Errors
    └── __init__.py


    # files to ignore from our pc, like caches
|__.gitignore 


    # makefile
|__ make 





Please read this documentation, this is to create a 


https://harm-smits.github.io/42docs/libs/minilibx/introduction.html?utm_source=chatgpt.com


here, if u ask AI, t will help u to go one by one


Block 1 — Introduction to MiniLibX
Completed

    What is MiniLibX?

    How MiniLibX works.

    Installing and importing MLX.

    Understanding the basic structure of an MLX program.

    Block 2 — Creating a Window
    Completed

    mlx_init()

    mlx_new_window()

    Understanding MLX pointers.

    Window dimensions and title.

    Basic program execution.

    Block 3 — Drawing Pixels and Shapes
    In progress

    mlx_pixel_put()

    Understanding coordinates (X, Y).

    Understanding hexadecimal colors.

    Drawing pixels using loops.

    Drawing squares and rectangles.

    Creating reusable drawing functions.

    Understanding window destruction and cleanup.

    Block 4 — Events and Keyboard Input

    Understanding the event system.

    mlx_hook()

    Keyboard events.

    Mouse events.

    Window close events.

    Event loop with mlx_loop().

    Block 5 — Images and Image Buffers

    mlx_new_image()

    mlx_get_data_addr()

    Understanding bits per pixel.

    Understanding line length and endian.

    Writing pixels directly into image memory.

    mlx_put_image_to_window().

    Block 6 — Movement and Interaction

    Moving objects with keyboard input.

    Updating coordinates.

    Redrawing the screen.

    Understanding animation.

    Managing game state.

    Block 7 — Rendering and Optimization

    Rendering loops.

    Double buffering.

    Avoiding unnecessary redraws.

    Handling image memory correctly.

    Organizing rendering functions.

    Block 8 — Final Mini Project

    Combining everything.

    Building a small graphical application.

    Handling input and events.

    Rendering objects.

    Cleaning up resources properly.
