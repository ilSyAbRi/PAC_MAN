import logging

WALL_NORTH: int = 1
WALL_EAST: int = 2
WALL_SOUTH: int = 4
WALL_WEST: int = 8
ALL_WALLS = 15

Direction = tuple[int, int]

UP: Direction = (0, -1)
DOWN: Direction = (0, 1)
RIGHT: Direction = (1, 0)
LEFT: Direction = (-1, 0)
STOP: Direction = (0, 0)

DIRECTIONS = {UP, DOWN, LEFT, RIGHT}


WALL_BIT = {
    UP: WALL_NORTH,
    RIGHT: WALL_EAST,
    DOWN: WALL_SOUTH,
    LEFT: WALL_WEST
}

class Maze:
    def __init__(self, grid):
        self.grid = grid
        self.height = len(grid)
        self.width = len(grid[0])
        self.open_cells = self._get_open_cells()
        self.center = self._get_center()
        self.corners = self._get_corners()

    @classmethod
    def generate(cls, size, seed):
        try:
            from mazegenerator import MazeGenerator
        except ImportError as e:
            logging.warning(f"couldn't import MazeGenerator, Error: {e}")
            return None
        try:
            maze_generator = MazeGenerator(size,
                                perfect=False,
                                seed = seed)
        except Exception as e:
            logging.warning(f"Maze generation failed, Error:{e}")
            return None
        return cls(maze_generator.maze)

    def _get_open_cells(self):
        return {
        (x,y)
        for x in range(self.width)
        for y in range(self.height)
        if self.grid[y][x] != ALL_WALLS
        }

    def _get_center(self):
        mid_x = self.width // 2
        mid_y = self.height // 2

        best_x = mid_x
        best_y = mid_y

        if (mid_x, mid_y) not in self.open_cells:
            best_distance  = self.width * self.height
            for y in range(self.height):
                for x in range(self.width):
                    if (x, y) in self.open_cells:
                        distance = abs(mid_x - x) + abs(mid_y - y)
                        if distance < best_distance:
                            best_distance = distance
                            best_x = x
                            best_y = y
            return (best_x, best_y)
        return (mid_x, mid_y)

    def _get_corners(self):
        last_column = self.width - 1
        last_row = self.height - 1
        corners = {(0, 0),
                    (last_column, 0),
                    (0, last_row),
                    (last_column, last_row)}
        return corners

    def can_move(self, pos, direction):

        if direction not in DIRECTIONS:
            return False

        x, y = pos
        xdir, ydir = direction

        new_x = x + xdir
        new_y = y + ydir

        if not (self.width > new_x >= 0 and self.height > new_y >= 0):
            return False

        curent_cell = self.grid[y][x]

        if (new_x, new_y) not in self.open_cells:
            return False

        if curent_cell & WALL_BIT[direction] != 0:
            return False

        return True

    def neighbors(self, pos):
        neighs = []
        for dir in DIRECTIONS:
            if self.can_move(pos, dir):
                x, y = pos
                dx, dy = dir
                nx, ny = x + dx, y + dy
                neighs.append((nx, ny))
        return neighs
