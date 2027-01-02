
from src.maze import Maze
from src.parser import Config
from src.characters import Player, Ghost, GHOSTS
import random

class Level:
    def __init__(self, maze: Maze, config: Config):
        self.config = config
        self.maze = maze
        self.player = Player(maze.center)
        self.pacgums_pos = self._place_pacgums()
        self.super_pacgums_pos = set(maze.corners)
        self.ghosts = self._create_ghosts()
        self.time_remaining = config.level_time_limit

    def _create_ghosts(self):
        locations = list(self.maze.corners)
        random.shuffle(locations)
        return [Ghost(locations.pop(), name, color) for name, color in GHOSTS.items()]

    def _place_pacgums(self):
        available = self.maze.open_cells - self.maze.corners - {self.player.spawn_pos}
        if self.config.pacgum_count >= len(available):
            return available
        else:
            return set(
                random.sample(list(available), self.config.pacgum_count))

    def debug_print(self) -> None:
        for y in range(self.maze.height):
            for x in range(self.maze.width):
                pos = (x, y)
                if (x,y) not in self.maze.open_cells:
                    print("███|", end="")
                elif pos == self.player.current_pos:
                    print(" P |", end="")
                elif pos in [self.ghosts[i].current_pos for i in range(len(self.ghosts))]:
                    print("GH |", end="")
                elif pos in self.super_pacgums_pos:
                    print("SP |", end="")
                elif pos in self.pacgums_pos:
                    print(" . |", end="")
                else:
                    print("   |", end="")
            print()
