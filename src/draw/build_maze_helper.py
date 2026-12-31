import pygame


class BuildMaze:
    def __init__(self, screen, maze_grid):
        self.screen = screen
        self.maze_grid = maze_grid

        self.num_rows = len(maze_grid)
        self.num_cols = len(maze_grid[0])

        self.wall_thickness = 4
        self.wall_color = (88, 74, 118)
        self.cell_size = 50
        while (self.num_cols * self.cell_size) > 580 or (
            self.num_rows * self.cell_size
        ) > 490:
            self.cell_size -= 1

        maze_width = self.num_cols * self.cell_size
        maze_height = self.num_rows * self.cell_size

        self.maze_start_x = 400 - (maze_width // 2)
        self.maze_start_y = 444 - (maze_height // 2)
        self.surface = None

    def get_walls(self, cell_value):
        """
        West = 8
        South = 4
        East = 2
        North = 1
        """
        has_west = False
        has_south = False
        has_east = False
        has_north = False

        if cell_value >= 8:
            has_west = True
            cell_value -= 8
        if cell_value >= 4:
            has_south = True
            cell_value -= 4
        if cell_value >= 2:
            has_east = True
            cell_value -= 2
        if cell_value >= 1:
            has_north = True
            cell_value -= 1

        return (has_west, has_south, has_east, has_north)

    def draw_pixel(self, start_x, start_y, pixels_right, pixels_down):
        for current_x in range(start_x, start_x + pixels_right):
            for current_y in range(start_y, start_y + pixels_down):
                self.surface.set_at((current_x, current_y), self.wall_color)

    def draw_horizontal_wall(self, start_x, start_y, length):
        self.draw_pixel(start_x, start_y, length, self.wall_thickness)

    def draw_vertical_wall(self, start_x, start_y, length):
        self.draw_pixel(start_x, start_y, self.wall_thickness, length)

    def draw_block_42(self, start_x, start_y, size):
        self.draw_pixel(start_x, start_y, size, size)

    def draw(self):
        if self.surface is None:
            self.surface = pygame.Surface((800, 800), pygame.SRCALPHA)
            line_length = self.cell_size + self.wall_thickness
            for row in range(self.num_rows):
                for col in range(self.num_cols):
                    cell_x = self.maze_start_x + (col * self.cell_size)
                    cell_y = self.maze_start_y + (row * self.cell_size)
                    cell_value = self.maze_grid[row][col]

                    if cell_value == 15:
                        self.draw_block_42(cell_x, cell_y, line_length)
                        continue

                    has_west, has_south, has_east, has_north = self.get_walls(
                        cell_value
                    )
                    if has_north:
                        self.draw_horizontal_wall(cell_x, cell_y, line_length)
                    if has_south:
                        self.draw_horizontal_wall(
                            cell_x, cell_y + self.cell_size, line_length
                        )
                    if has_west:
                        self.draw_vertical_wall(cell_x, cell_y, line_length)
                    if has_east:
                        self.draw_vertical_wall(
                            cell_x + self.cell_size, cell_y, line_length
                        )
        self.screen.blit(self.surface, (0, 0))
