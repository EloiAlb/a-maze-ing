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


if u do:

from mlx import Mlx

mlx = Mlx()

the mlx will be main object to work with

with doing:

print( dir(mlx) )

u can see all its methods and attributes
