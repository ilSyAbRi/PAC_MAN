import time
import pygame
from mazegenerator import MazeGenerator


class MazeBuilder:
    def __init__(self, screen, grid):
        self.screen = screen
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])

        self.cell = min(580 // self.cols, 490 // self.rows)
        self.wall = 4
        self.start_x = 400 - (self.cols * self.cell + self.wall) // 2
        self.start_y = 444 - (self.rows * self.cell + self.wall) // 2
        self.wall_color = (76, 98, 128)

    def get_walls(self, value):
        west = False
        south = False
        east = False
        north = False

        if value >= 8:
            west = True
            value = value - 8
        if value >= 4:
            south = True
            value = value - 4
        if value >= 2:
            east = True
            value = value - 2
        if value >= 1:
            north = True

        return north, east, south, west

    def draw_rect(self, start_x, start_y, width, height, color):
        for x in range(start_x, start_x + width):
            for y in range(start_y, start_y + height):
                self.screen.set_at((x, y), color)

    def draw(self):
        for row in range(self.rows):
            for col in range(self.cols):
                x = self.start_x + col * self.cell
                y = self.start_y + row * self.cell
                value = self.grid[row][col]

                if value == 15:
                    self.draw_rect(
                        x, y, self.cell + self.wall, self.cell + self.wall, self.wall_color
                    )
                    continue

                north, east, south, west = self.get_walls(value)
                if north:
                    self.draw_rect(x, y, self.cell + self.wall, self.wall, self.wall_color)
                if south:
                    self.draw_rect(
                        x, y + self.cell, self.cell + self.wall, self.wall, self.wall_color
                    )
                if west:
                    self.draw_rect(x, y, self.wall, self.cell + self.wall, self.wall_color)
                if east:
                    self.draw_rect(
                        x + self.cell, y, self.wall, self.cell + self.wall, self.wall_color
                    )


if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((800, 800))
    pygame.display.set_caption("Maze (Press N for Next Level)")
    image_game = pygame.image.load("game_celeste1.png")
    image_hud = pygame.image.load("hud_celeste1.png")

    level_sizes = [
        (14, 10), (16, 12), (18, 14), (20, 16), (22, 18),
        (24, 20), (26, 22), (28, 24), (30, 26), (32, 28),
    ]
    level_idx = 0
    grid = MazeGenerator(level_sizes[level_idx], perfect=False, seed=42).maze
    maze = MazeBuilder(screen, grid)
    needs_redraw = True

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_n:
                level_idx = (level_idx + 1) % len(level_sizes)
                seed = 42 if level_idx == 0 else 0
                grid = MazeGenerator(level_sizes[level_idx], perfect=False, seed=seed).maze
                maze = MazeBuilder(screen, grid)
                needs_redraw = True

        if needs_redraw:
            screen.fill((0, 0, 0))
            screen.blit(image_game, (0, 60))
            screen.blit(image_hud, (0, 0))
            maze.draw()
            pygame.display.flip()
            needs_redraw = False

        time.sleep(1 / 60)

    pygame.quit()
