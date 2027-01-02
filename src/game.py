from src.level import Level
from src.maze import Maze
from src.parser import Config
import logging

class Game:
    def __init__(self, config):
        self.config = config
        self.current_lvl = 0
        self.level: Level | None = None

    def load_level(self, index):
        level_cfg = self.config.levels[index]
        size = (level_cfg.width, level_cfg.height)
        seed = self.config.seed if index == 0 else 0
        maze: None | Maze = Maze.generate(size, seed)
        if maze is None:
            logging.warning(
                f"Couldn't generate maze for level {index + 1} "
                f"({level_cfg.width}x{level_cfg.height})"
            )
            return False
        self.current_lvl = index
        self.level = Level(maze, self.config)
        return True
