import pygame
class MazeBuilder:
    def __init__(self, grid):
        self.grid = grid
        self.rows_nb = len(grid)
        self.cols_nb = len(grid[0])

        self.cell_size = 38
        self.wall_thickness = 5

        self.maze_width = self.cols_nb * self.cell_size
        self.maze_height = self.rows_nb * self.cell_size

        self.screen_x = 132
        self.screen_y = 238

        self.maze_image = pygame.Surface((self.maze_width, self.maze_height), pygame.SRCALPHA)

if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((800, 800))
    image_game = pygame.image.load("game_celeste1.png")
    fake_grid = [[0] * 14 for _ in range(10)]
    maze = MazeBuilder(fake_grid)

    for x in range(50):
        for y in range(50):
            maze.maze_image.set_at((x, y), (165, 118, 86, 255))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.blit(image_game,(0, 60))
        screen.blit(maze.maze_image, (maze.screen_x, maze.screen_y))
        pygame.display.flip()
    pygame.quit()



