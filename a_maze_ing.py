import os
import sys

from interface import Interface
from mazegen import MazeGenerator
from parse.parse_and_validate import parse_config
from utils.errors import ConfigError


def main() -> None:
    """Read the config file given as argument, then build and show the maze."""
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py config.txt", file=sys.stderr)
        sys.exit(1)
    try:
        config = parse_config(sys.argv[1])
        maze = MazeGenerator(config)
    except (ConfigError, ValueError) as error:
        print(f"Error in {sys.argv[1]}:\n{error}", file=sys.stderr)
        sys.exit(1)
    if not os.environ.get("DISPLAY"):
        print("Error: no graphical display found, cannot open the window",
              file=sys.stderr)
        sys.exit(1)
    Interface(maze).run()


if __name__ == "__main__":
    main()
