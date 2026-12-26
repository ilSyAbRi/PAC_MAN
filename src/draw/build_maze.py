import pygame
import maze
class MazeBuilder():
    def __init__(self, grid):
        self.grid = grid
        self.rows_nb = len(grid)
        self.cols_nb = len(grid[0])

        self.cell_size = 38
        self.wall_thickness = 5

        self.image_width = self.rows_nb * self.cell_size * self.wall_thickness
        self.image_height = self.cols_nb * self.cell_size * self.wall_thickness

        self.screen_x = 132
        self.screen_y = 238

if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((800, 800))
    image_game = pygame.image.load("game_celeste1.png")
    maze = 

    fake_grid = [[0] * 14 for _ in range(10)]

