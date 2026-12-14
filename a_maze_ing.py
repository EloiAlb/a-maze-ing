import sys
from generator.maze import MazeGenerator

config: dict = {
    'WIDTH': 10,
    'HEIGHT': 10,
    'ENTRY': 0.0,
    'EXIT': 19.14,
    'OUTPUT_FILE': 'maze.txt',
    'PERFECT': True,
    'SEED': 11
}

def main():
    maze = MazeGenerator(config)
    
    maze.interface.run()

if __name__ == "__main__":

    main()
