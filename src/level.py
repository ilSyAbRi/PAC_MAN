from src.maze import Maze
from src.parser import Config
from src.characters import Player, Ghost, GHOSTS
import random

class Level:
    def __init__(self, maze: Maze, config: Config):
        self.maze = maze
        self.player = Player(maze.center)
        self.super_pacgums_pos = set(maze.corners)
        self.spawnpos_per_namecolor = list(zip(
            maze.corners ,GHOSTS.items()))
        self.ghosts = [Ghost(spawn_pos, name, color)
                    for spawn_pos,(name, color) in self.spawnpos_per_namecolor]
        self.time_remaining = config.level_time_limit
        available = list(
            maze.open_cells - {maze.center} - maze.corners)
        smallest = min(len(available), config.pacgum_count)
        self.pacgums_pos = set(
            random.sample(available, smallest))

    def debug_print(self) -> None:
        for y in range(self.maze.height):
            for x in range(self.maze.width):
                pos = (x, y)
                if (x,y) not in self.maze.open_cells:
                    print("███|", end="")
                elif pos == self.player.spawn_pos:
                    print(" P |", end="")
                elif pos in self.ghosts:
                    print("GH |", end="")
                elif pos in self.super_pacgums_pos:
                    print("SP |", end="")
                elif pos in self.pacgums_pos:
                    print(" . |", end="")
                else:
                    print("   |", end="")
            print()
