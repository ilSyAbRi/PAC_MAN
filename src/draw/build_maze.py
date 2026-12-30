

class BuildMaze:
    def __init__(self, screen, grid):
        self.screen = screen
        self.grid = grid

        self.rows = len(grid)
        self.cols = len(grid[0])

        self.cell = 50
        while True:
            maze_width = self.cols * self.cell + self.wall
            maze_height = self.rows * self.cell + self.wall
            if maze_width <= 580 and maze_height <= 490:
                break
            self.cell = self.cell - 1
        self.start_x = 110
        self.start_y = 200
        self.wall = 4
        self.wall_color = (88, 74, 118)

    def get_walls(self, values):
        """
        West = 8
        South = 4
        East = 2
        North = 1
        """
        west = False
        south = False
        east = False
        north = False

        if values >= 8:
            west = True
            values -= 8
        if values >= 4:
            south = True
            values -= 4
        if values >= 2:
            east = True
            values -= 2
        if values >= 1:
            north = True
            values -= 1

        return (west,south,east,north)

    def draw_rectangle(self, rect_x, rect_y, width, height, color):
        for x in range(len(rect_x, rect_x + width)):
            for y in range(len(rect_y, rect_y + height)):
                self.screen.set_at((x, y), color)

    def draw(self):
        for row in range(self.rows):
            for col in range(self.cols):
                pass
        pass
