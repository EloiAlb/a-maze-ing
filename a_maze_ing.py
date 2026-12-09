import sys
from generator.maze import MazeGenerator
from interface import run

config: dict = {
    'WIDTH': 5,
    'HEIGHT': 5,
    'ENTRY': 0.0,
    'EXIT': 19.14,
    'OUTPUT_FILE': 'maze.txt',
    'PERFECT': True
}

def main():
    matrix = MazeGenerator(config)
    
    run(config, matrix.grid)


if __name__ == "__main__":

    main()


