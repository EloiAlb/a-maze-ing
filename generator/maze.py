from mlx import Mlx

class Cell():
    North = 0
    East = 0
    South = 0
    West = 0
    cords: tuple[int] = (0, 0)


class MazeGenerator():
    def __init__(self, config: dict):
        self.config = config

    @property
    def grid(self):
        matrix = []
        for y in range(self.config['HEIGHT']):
            row = []
            for  x in range(self.config['WIDTH']):
                cords = (x, y)
                obj = Cell()
                obj.cords = cords
                row.append(obj)
            matrix.append(row)
        return matrix


    def show(self):
        print(self.config)





if __name__ == "__main__":
    print("=== Hello from maze.py ===")

